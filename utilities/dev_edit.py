"""Inline developer edit mode: the server half.

`./run-server` exposes a small JSON API under /bjc-r/__dev__/ that lets the
page you are looking at read and rewrite its own source file. The browser half
is llab/script/dev-edit.js, which only loads on localhost.

    GET  /bjc-r/__dev__/status          who is editing, where issues go
    GET  /bjc-r/__dev__/source?path=    a page's source, mapped to elements
    GET  /bjc-r/__dev__/log?path=       the recorded edits to a page
    POST /bjc-r/__dev__/edit            replace one span of a page's source
    POST /bjc-r/__dev__/llm             ask Claude to propose a replacement

How a rendered element finds its source: `annotate` stamps every start tag
with `data-dev-src="<offset>"`, the character offset of that tag in the file.
The attribute rides along through everything llab does to the DOM, so a click
resolves to an offset, and `SourceMap` knows where that element ends.

Every write is recorded, with the author's name and a timestamp, as one JSON
line in EDIT_LOG. Notes are not kept there: they are written into the page as
`<div class="todo">` boxes, so they are in front of whoever edits the HTML.
"""

import bisect
import hashlib
import json
import os
import re
import subprocess
import tempfile
import threading
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

REPO_ROOT = Path(__file__).resolve().parent.parent
URL_PREFIX = "/bjc-r"
API_PREFIX = URL_PREFIX + "/__dev__/"

# The sidecar recording who changed what, and when. One JSON object per line,
# so two people's entries merge without conflict (see .gitattributes).
EDIT_LOG = REPO_ROOT / ".dev" / "edit-log.jsonl"

SOURCE_ATTRIBUTE = "data-dev-src"
EDITABLE_SUFFIXES = (".html", ".htm")

# A page can hold megabytes of markup; nothing legitimate sends more than this.
MAX_BODY_BYTES = 4 * 1024 * 1024
# Enough of a change to recognize it in the log without storing whole pages.
LOG_SNIPPET_CHARS = 2000
LOG_KINDS = ("edit", "note-add", "note-edit", "note-resolve")

# The page must come from this machine. A hostname is checked, not just the
# socket, because any site can point a DNS name at 127.0.0.1 ("DNS rebinding")
# and would otherwise be talking to this API as if it were same-origin.
# Keep in step with llab.isLocalEnvironment in llab/loader.js.
TRUSTED_HOSTS = ("localhost", "127.0.0.1", "::1")
TRUSTED_HOST_SUFFIXES = (".runloop.ai",)  # Superconductor dev boxes
# A header no cross-site form or <img> can set, and which makes a cross-site
# fetch() ask permission first (this server never grants it).
REQUIRED_HEADER = "X-BJC-Dev"

LLM_MODEL = "claude-opus-5-5"
LLM_SYSTEM_PROMPT = """\
You edit HTML for the Beauty and Joy of Computing (BJC) curriculum, a static \
site of hand-written HTML lab pages.

You are given one snippet from a page and an instruction from a curriculum \
developer. Reply with the full replacement for that snippet and nothing else: \
no explanation, no Markdown code fence. The reply is written straight into the \
file in place of the snippet.

Change only what the instruction asks for. Keep the surrounding markup, class \
names, attributes, indentation and line breaks exactly as they are, including \
anything that looks unusual. Leave any <div class="todo">, "comment" or \
"commentBig" note in place unless the instruction asks you to remove it.\
"""

VOID_ELEMENTS = frozenset(
    "area base br col embed hr img input link meta param source track wbr".split())
# Elements that never get a source attribute: they are not page content.
UNMAPPED_ELEMENTS = frozenset("html head body title meta link base script style".split())

# A start tag that ends an element left open, as browsers do. `closes` is what
# gets ended; the search for it stops at the nearest `within`.
P_CLOSERS = frozenset(
    "address article aside blockquote details div dl fieldset figcaption figure "
    "footer form h1 h2 h3 h4 h5 h6 header hr main nav ol p pre section table ul".split())
TABLE_SCOPE = frozenset({"table"})
# Where a search up the open elements stops: an end tag inside a table cell
# cannot end something outside the table.
SCOPE = frozenset({"table", "td", "th", "caption", "object"})
IMPLIED_END_RULES = {
    "a": (frozenset({"a"}), SCOPE),
    "button": (frozenset({"button"}), SCOPE),
    "li": (frozenset({"li"}), frozenset({"ul", "ol"})),
    "dt": (frozenset({"dt", "dd"}), frozenset({"dl"})),
    "dd": (frozenset({"dt", "dd"}), frozenset({"dl"})),
    "option": (frozenset({"option"}), frozenset({"select"})),
    "tr": (frozenset({"tr", "td", "th"}), TABLE_SCOPE),
    "td": (frozenset({"td", "th"}), frozenset({"tr", "table"})),
    "th": (frozenset({"td", "th"}), frozenset({"tr", "table"})),
    "thead": (frozenset({"thead", "tbody", "tfoot", "tr", "td", "th"}), TABLE_SCOPE),
    "tbody": (frozenset({"thead", "tbody", "tfoot", "tr", "td", "th"}), TABLE_SCOPE),
    "tfoot": (frozenset({"thead", "tbody", "tfoot", "tr", "td", "th"}), TABLE_SCOPE),
}
P_SCOPE = SCOPE | {"button"}
# How far up an end tag looks for the element it ends. A stray </li> ends
# nothing outside its own list; a stray </td> nothing outside its table.
END_TAG_SCOPES = {
    "p": P_SCOPE,
    "li": SCOPE | {"ul", "ol"},
    "table": frozenset(),
    "caption": TABLE_SCOPE, "thead": TABLE_SCOPE, "tbody": TABLE_SCOPE,
    "tfoot": TABLE_SCOPE, "tr": TABLE_SCOPE, "td": TABLE_SCOPE, "th": TABLE_SCOPE,
}


class DevEditError(Exception):
    """A request that cannot be carried out; `status` is the HTTP status."""

    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


class SourceMap(HTMLParser):
    """Finds where each element of an HTML file starts and ends.

    `elements` maps the offset of an element's start tag to a dict of `tag`,
    `tag_end` (just past the start tag), `end` (just past the element),
    `line`, and `parent` (the start offset of the enclosing element, or None).

    This follows the tags as written rather than building the browser's exact
    tree, so it also handles the markup people actually write: an unclosed
    <p> or <li> ends where the browser would end it.
    """

    def __init__(self, text):
        # Character references must stay as written; they are offsets too.
        super().__init__(convert_charrefs=False)
        self.text = text
        self.elements = {}
        self._open = []  # start offsets of the elements not yet ended
        self._line_starts = [0]
        for match in re.finditer("\n", text):
            self._line_starts.append(match.end())
        self.feed(text)
        self.close()
        self._end_open_elements(0, len(text))

    def _offset(self):
        line, column = self.getpos()
        return self._line_starts[line - 1] + column

    def _end_open_elements(self, keep, end):
        """End every open element above stack depth `keep`, as of `end`."""
        # An element ended by what follows it stops at its own last character,
        # not after the whitespace leading up to the next tag.
        end = len(self.text[:end].rstrip())
        while len(self._open) > keep:
            element = self.elements[self._open.pop()]
            element["end"] = max(end, element["tag_end"])

    def _find_open(self, tags, scope):
        """The stack depth of the nearest open `tags` element, or None."""
        for depth in range(len(self._open) - 1, -1, -1):
            tag = self.elements[self._open[depth]]["tag"]
            if tag in tags:
                return depth
            if tag in scope:
                return None
        return None

    def _apply_implied_ends(self, tag, start):
        if tag in P_CLOSERS:
            depth = self._find_open(frozenset({"p"}), P_SCOPE)
            if depth is not None:
                self._end_open_elements(depth, start)
        if tag in IMPLIED_END_RULES:
            closes, scope = IMPLIED_END_RULES[tag]
            depth = self._find_open(closes, scope)
            if depth is not None:
                self._end_open_elements(depth, start)

    def _start(self, tag, is_void):
        start = self._offset()
        tag_end = start + len(self.get_starttag_text())
        self._apply_implied_ends(tag, start)
        self.elements[start] = {
            "tag": tag,
            "tag_end": tag_end,
            "end": tag_end,
            "line": self.getpos()[0],
            "parent": self._open[-1] if self._open else None,
        }
        if not is_void:
            self._open.append(start)

    def handle_starttag(self, tag, attrs):
        self._start(tag, tag in VOID_ELEMENTS)

    def handle_startendtag(self, tag, attrs):
        # <br /> and friends. A self-closed non-void tag (<div />) is really
        # an open tag to a browser, so only void elements end here.
        self._start(tag, tag in VOID_ELEMENTS)

    def handle_endtag(self, tag):
        start = self._offset()
        depth = self._find_open(frozenset({tag}), END_TAG_SCOPES.get(tag, SCOPE))
        if depth is None:
            return  # a stray end tag; browsers ignore it too
        closing = self.text.find(">", start)
        end = len(self.text) if closing == -1 else closing + 1
        # Anything still open inside it ends where this end tag begins.
        self._end_open_elements(depth + 1, start)
        self.elements[self._open.pop()]["end"] = end


class Utf16Offsets:
    """Converts between Python string offsets and JavaScript's.

    JavaScript counts a character outside the Basic Multilingual Plane (most
    emoji) as two, so every offset that crosses the API is in those units.
    """

    def __init__(self, text):
        self.wide = [index for index, character in enumerate(text) if ord(character) > 0xFFFF]
        # Where each of those characters sits in a JavaScript string.
        self.wide_utf16 = [index + count for count, index in enumerate(self.wide)]

    def to_utf16(self, offset):
        return offset + bisect.bisect_left(self.wide, offset)

    def from_utf16(self, offset):
        return offset - bisect.bisect_left(self.wide_utf16, offset)


def annotate(text, elements, label=lambda offset: offset):
    """Returns `text` with each element's start tag stamped with its offset.

    `label` turns an offset into the value written into the attribute.
    """
    pieces = []
    position = 0
    for start in sorted(elements):
        element = elements[start]
        if element["tag"] in UNMAPPED_ELEMENTS:
            continue
        # Insert just inside the closing ">" or "/>".
        insert_at = element["tag_end"] - 1
        if text[insert_at - 1] == "/" and text[insert_at - 2] in " \t\r\n\"'":
            insert_at -= 1
        pieces.append(text[position:insert_at])
        pieces.append(f' {SOURCE_ATTRIBUTE}="{label(start)}"')
        position = insert_at
    pieces.append(text[position:])
    return "".join(pieces)


def resolve_page(url_path):
    """The source file for a page URL, which must be HTML inside the repo."""
    path = unquote(urlsplit(url_path or "").path)
    if path == URL_PREFIX or path.startswith(URL_PREFIX + "/"):
        path = path[len(URL_PREFIX):]
    file = REPO_ROOT / path.lstrip("/")
    if path.endswith("/") or path == "" or file.is_dir():
        file = file / "index.html"
    # Resolve symlinks (middle-school -> sparks) and any "..", then make sure
    # the result has not left the checkout.
    file = file.resolve()
    if not file.is_relative_to(REPO_ROOT):
        raise DevEditError(403, "That path is outside this repository.")
    if file.suffix.lower() not in EDITABLE_SUFFIXES:
        raise DevEditError(403, "Only .html files can be edited.")
    if not file.is_file():
        raise DevEditError(404, f"No such file: {file.relative_to(REPO_ROOT)}")
    return file


def read_page(file):
    """Returns (text, sha) for a file, with its line endings untouched."""
    data = file.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise DevEditError(
            422, f"{file.relative_to(REPO_ROOT)} is not UTF-8 "
                 f"(byte {error.start}); re-save it as UTF-8 to edit it here.")
    return text, hashlib.sha256(data).hexdigest()[:16]


def write_page(file, text):
    """Replaces a file's contents in one step, keeping its permissions."""
    handle, temporary = tempfile.mkstemp(dir=file.parent, prefix=f".{file.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as output:
            output.write(text.encode("utf-8"))
        os.chmod(temporary, file.stat().st_mode & 0o777)
        os.replace(temporary, file)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def page_source(url_path):
    file = resolve_page(url_path)
    text, sha = read_page(file)
    elements = SourceMap(text).elements
    utf16 = Utf16Offsets(text).to_utf16

    def mapped(start):
        # An element directly inside <body> has no parent worth offering.
        while start is not None and elements[start]["tag"] in UNMAPPED_ELEMENTS:
            start = elements[start]["parent"]
        return start

    def describe(element):
        parent = mapped(element["parent"])
        return {
            "tag": element["tag"],
            "line": element["line"],
            "tag_end": utf16(element["tag_end"]),
            "end": utf16(element["end"]),
            "parent": None if parent is None else utf16(parent),
        }

    return {
        "path": file.relative_to(REPO_ROOT).as_posix(),
        "sha": sha,
        "text": text,
        "html": annotate(text, elements, utf16),
        "elements": {
            str(utf16(start)): describe(element)
            for start, element in elements.items()
            if element["tag"] not in UNMAPPED_ELEMENTS
        },
    }


def git(*args):
    """A git value for this checkout, or '' if git cannot provide it."""
    try:
        result = subprocess.run(
            ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True,
            timeout=5, check=False)
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def github_repository():
    """`owner/name` for the origin remote, or '' if it is not on GitHub."""
    match = re.search(r"github\.com[:/]+([^/\s]+/[^/\s]+?)(?:\.git)?/?$",
                      git("remote", "get-url", "origin"))
    return match.group(1) if match else ""


def llm_available():
    try:
        import anthropic  # noqa: F401  (optional: pip install anthropic)
    except ImportError:
        return False
    return True


def status():
    return {
        "user": {"name": git("config", "user.name"), "email": git("config", "user.email")},
        "github": {
            "repository": github_repository(),
            "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        },
        "llm": llm_available(),
        "log": EDIT_LOG.relative_to(REPO_ROOT).as_posix(),
    }


_write_lock = threading.Lock()


def clip(text):
    if len(text) <= LOG_SNIPPET_CHARS:
        return text
    return text[:LOG_SNIPPET_CHARS] + f"… [{len(text) - LOG_SNIPPET_CHARS} more characters]"


def record_edit(entry):
    EDIT_LOG.parent.mkdir(exist_ok=True)
    with EDIT_LOG.open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_log(url_path=None, limit=50):
    """The most recent edits, newest first, optionally for a single page."""
    path = resolve_page(url_path).relative_to(REPO_ROOT).as_posix() if url_path else None
    entries = []
    if EDIT_LOG.is_file():
        for line in EDIT_LOG.read_text(encoding="utf-8").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue  # a hand-edited or half-merged line
            if isinstance(entry, dict) and (path is None or entry.get("path") == path):
                entries.append(entry)
    return entries[::-1][:limit]


def apply_edit(request):
    """Replaces text[start:end] of a page and records who did it.

    `start` and `end` count as JavaScript does (see Utf16Offsets).

    `sha` must be the one the page was read with: if the file has changed
    since (in an editor, or by another tab), the offsets no longer mean what
    the browser thinks they mean, so the edit is refused rather than guessed.
    """
    file = resolve_page(request.get("path"))
    start, end = request.get("start"), request.get("end")
    replacement = request.get("replacement")
    if not (isinstance(start, int) and isinstance(end, int) and isinstance(replacement, str)
            and not isinstance(start, bool) and not isinstance(end, bool)):
        raise DevEditError(400, "An edit needs integer `start` and `end` and a string `replacement`.")
    kind = request.get("kind", "edit")
    if kind not in LOG_KINDS:
        raise DevEditError(400, f"`kind` must be one of: {', '.join(LOG_KINDS)}.")

    with _write_lock:
        text, sha = read_page(file)
        if sha != request.get("sha"):
            raise DevEditError(
                409, "This file changed on disk since the page loaded. "
                     "Nothing was saved; reload to pick up the new version.")
        offsets = Utf16Offsets(text)
        start, end = offsets.from_utf16(start), offsets.from_utf16(end)
        if not 0 <= start <= end <= len(text):
            raise DevEditError(400, "That range is outside the file.")
        before = text[start:end]
        if before == replacement:
            raise DevEditError(400, "Nothing changed.")
        write_page(file, text[:start] + replacement + text[end:])

        author = request.get("author")
        author = author.strip() if isinstance(author, str) else ""
        entry = {
            "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "author": author or git("config", "user.name") or "unknown",
            "path": file.relative_to(REPO_ROOT).as_posix(),
            "line": text.count("\n", 0, start) + 1,
            "kind": kind,
            "summary": str(request.get("summary") or "")[:300],
            "before": clip(before),
            "after": clip(replacement),
        }
        record_edit(entry)
    return {"entry": entry}


def strip_code_fence(text):
    """Removes a Markdown fence wrapped around a reply, if there is one."""
    match = re.fullmatch(r"\s*```[\w-]*\n(.*?)\n?```\s*", text, re.DOTALL)
    return match.group(1) if match else text


def propose_edit(request):
    """Asks Claude for a replacement for one snippet. Nothing is written."""
    source, instruction = request.get("source"), request.get("instruction")
    if not (isinstance(source, str) and isinstance(instruction, str) and instruction.strip()):
        raise DevEditError(400, "Asking Claude needs the `source` snippet and an `instruction`.")
    try:
        import anthropic
    except ImportError:
        raise DevEditError(
            501, "Asking Claude needs the Anthropic SDK: pip install anthropic, "
                 "then restart ./run-server.")

    page = resolve_page(request.get("path")).relative_to(REPO_ROOT).as_posix()
    prompt = (f"Page: {page}\n\n<snippet>\n{source}\n</snippet>\n\n"
              f"<instruction>\n{instruction.strip()}\n</instruction>")
    try:
        # Credentials come from the environment: `ant auth login`, or
        # ANTHROPIC_API_KEY.
        message = anthropic.Anthropic().messages.create(
            model=LLM_MODEL,
            max_tokens=16000,
            system=LLM_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
    except anthropic.AuthenticationError:
        raise DevEditError(
            502, "Claude rejected the credentials. Run `ant auth login` (or set "
                 "ANTHROPIC_API_KEY) and restart ./run-server.")
    except anthropic.APIStatusError as error:
        raise DevEditError(502, f"Claude returned an error ({error.status_code}): {error.message}")
    except anthropic.APIConnectionError:
        raise DevEditError(502, "Could not reach the Claude API.")
    except anthropic.AnthropicError as error:
        raise DevEditError(502, f"Could not call Claude: {error}")
    except TypeError:
        # What the SDK raises when it finds no credentials at all.
        raise DevEditError(
            502, "No Claude credentials found. Run `ant auth login` (or set "
                 "ANTHROPIC_API_KEY) and restart ./run-server.")

    if message.stop_reason == "refusal":
        raise DevEditError(502, "Claude declined this request.")
    if message.stop_reason == "max_tokens":
        raise DevEditError(502, "That snippet is too long for one reply; pick a smaller element.")
    reply = "".join(block.text for block in message.content if block.type == "text")
    return {"replacement": strip_code_fence(reply), "model": message.model}


def hostname(value):
    """The bare, lowercased host of a Host header or an Origin URL."""
    host = (value or "").strip().lower()
    if "://" in host:
        host = host.split("://", 1)[1]
    host = host.split("/", 1)[0]
    if host.startswith("["):  # [::1]:8000
        return host[1:].split("]", 1)[0]
    return host.rsplit(":", 1)[0] if ":" in host else host


def is_trusted_host(host):
    return host in TRUSTED_HOSTS or host.endswith(TRUSTED_HOST_SUFFIXES)


def check_request(headers):
    """Refuses any request that did not come from a page this server served."""
    host = hostname(headers.get("Host"))
    if not is_trusted_host(host):
        raise DevEditError(403, "The edit API only answers to localhost.")
    if headers.get(REQUIRED_HEADER) != "1":
        raise DevEditError(403, f"Missing the {REQUIRED_HEADER} header.")
    origin = headers.get("Origin")
    if origin and hostname(origin) != host:
        raise DevEditError(403, "The edit API does not accept cross-origin requests.")
    if headers.get("Sec-Fetch-Site") not in (None, "same-origin", "none"):
        raise DevEditError(403, "The edit API does not accept cross-site requests.")


def read_json_body(handler):
    if handler.headers.get_content_type() != "application/json":
        raise DevEditError(415, "Send JSON.")
    try:
        length = int(handler.headers.get("Content-Length", ""))
    except ValueError:
        raise DevEditError(411, "Content-Length is required.")
    if not 0 <= length <= MAX_BODY_BYTES:
        raise DevEditError(413, "That request is too large.")
    try:
        body = json.loads(handler.rfile.read(length).decode("utf-8"))
    except ValueError:
        raise DevEditError(400, "The request body is not valid JSON.")
    if not isinstance(body, dict):
        raise DevEditError(400, "The request body must be a JSON object.")
    return body


def dispatch(handler, method):
    url = urlsplit(handler.path)
    action = url.path[len(API_PREFIX):]
    query = {key: values[-1] for key, values in parse_qs(url.query).items()}

    check_request(handler.headers)
    if method == "GET":
        if action == "status":
            return status()
        if action == "source":
            return page_source(query.get("path"))
        if action == "log":
            return {"entries": read_log(query.get("path"))}
    elif method == "POST":
        body = read_json_body(handler)
        if action == "edit":
            return apply_edit(body)
        if action == "llm":
            return propose_edit(body)
    raise DevEditError(404, f"No such edit API endpoint: {method} {action}")


def handle(handler, method):
    """Answers one edit API request on a BaseHTTPRequestHandler."""
    try:
        status_code, payload = 200, dispatch(handler, method)
    except DevEditError as error:
        status_code, payload = error.status, {"error": error.message}
    except Exception as error:  # a bug here must not take the page down with it
        status_code, payload = 500, {"error": f"{type(error).__name__}: {error}"}
        # The request body may be unread, which would corrupt the next
        # request on this keep-alive connection.
        handler.close_connection = True
    if status_code >= 400:
        handler.close_connection = True

    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    handler.send_response(status_code)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.send_header("Cache-Control", "no-store")
    handler.end_headers()
    handler.wfile.write(body)
