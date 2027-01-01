"""Tests for the edit API behind the inline developer edit mode.

    python3 -m unittest discover -s utilities/specs -p 'test_*.py'

Everything runs against a throwaway copy of a page in a temporary directory;
the real checkout is never written to.
"""

import json
import re
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dev_edit  # noqa: E402
import server  # noqa: E402

PAGE = """<!DOCTYPE html>
<html lang="en">
\t<head>
\t\t<meta charset="utf-8">
\t\t<script src="/bjc-r/llab/loader.js"></script>
\t\t<title>Test</title>
\t</head>
\t<body>
\t\t<h2>Emoji 🎉 heading</h2>
\t\t<div class="learn">
\t\t\t<p>First <strong>bold</strong> paragraph.
\t\t\t<p>Second, never closed.
\t\t\t<img src="a.png" alt="A" />
\t\t</div>
\t\t<ul>
\t\t\t<li>One
\t\t\t<li>Two</li>
\t\t</ul>
\t\t<div class="todo">An old note</div>
\t</body>
</html>
"""


def source_of(text, elements, tag, nth=0):
    starts = sorted(start for start, element in elements.items() if element["tag"] == tag)
    return text[starts[nth]:elements[starts[nth]]["end"]]


class SourceMapTest(unittest.TestCase):
    def setUp(self):
        self.elements = dev_edit.SourceMap(PAGE).elements

    def source(self, tag, nth=0):
        return source_of(PAGE, self.elements, tag, nth)

    def test_closed_elements_span_their_tags(self):
        self.assertEqual(self.source("strong"), "<strong>bold</strong>")
        self.assertEqual(self.source("h2"), "<h2>Emoji 🎉 heading</h2>")
        self.assertEqual(self.source("div", 1), '<div class="todo">An old note</div>')

    def test_void_elements_are_only_their_tag(self):
        self.assertEqual(self.source("img"), '<img src="a.png" alt="A" />')
        self.assertEqual(self.source("meta"), '<meta charset="utf-8">')

    def test_unclosed_paragraph_ends_at_the_next_paragraph(self):
        self.assertEqual(self.source("p", 0), "<p>First <strong>bold</strong> paragraph.")

    def test_unclosed_paragraph_ends_with_its_container(self):
        self.assertEqual(self.source("p", 1),
                         '<p>Second, never closed.\n\t\t\t<img src="a.png" alt="A" />')

    def test_unclosed_list_item_ends_at_the_next_item(self):
        self.assertEqual(self.source("li", 0), "<li>One")
        self.assertEqual(self.source("li", 1), "<li>Two</li>")

    def test_stray_end_tag_does_not_end_an_outer_element(self):
        text = "<ul><li>a<ol><li>b</li></li></ol>c</li></ul>"
        elements = dev_edit.SourceMap(text).elements
        self.assertEqual(source_of(text, elements, "ol"), "<ol><li>b</li></li></ol>")
        self.assertEqual(source_of(text, elements, "li", 0), "<li>a<ol><li>b</li></li></ol>c</li>")

    def test_parents(self):
        starts = {element["tag"]: start for start, element in self.elements.items()}
        self.assertEqual(self.elements[starts["strong"]]["parent"], PAGE.index("<p>First"))
        self.assertEqual(self.elements[starts["img"]]["parent"], PAGE.index("<p>Second"))

    def test_script_contents_are_not_elements(self):
        text = '<div><script>if (a < b) { document.write("<p>no</p>"); }</script></div>'
        tags = [element["tag"] for element in dev_edit.SourceMap(text).elements.values()]
        self.assertEqual(sorted(tags), ["div", "script"])


class AnnotateTest(unittest.TestCase):
    def test_removing_the_attribute_restores_the_source(self):
        annotated = dev_edit.annotate(PAGE, dev_edit.SourceMap(PAGE).elements)
        self.assertIn(f'<strong {dev_edit.SOURCE_ATTRIBUTE}="', annotated)
        self.assertEqual(annotated.count(dev_edit.SOURCE_ATTRIBUTE), 10)
        self.assertEqual(re.sub(r' data-dev-src="\d+"', "", annotated), PAGE)

    def test_page_furniture_is_left_alone(self):
        annotated = dev_edit.annotate(PAGE, dev_edit.SourceMap(PAGE).elements)
        for tag in ("<html lang=\"en\">", "<body>", "<title>", "<script src="):
            self.assertIn(tag, annotated)

    def test_self_closing_and_unquoted_tags(self):
        for tag, expected in [
            ("<br/>", '<br/ data-dev-src="0">'),
            ("<br />", '<br  data-dev-src="0"/>'),
            ('<img src="a.png"/>', '<img src="a.png" data-dev-src="0"/>'),
            ("<a href=x/>", '<a href=x/ data-dev-src="0">'),
        ]:
            self.assertEqual(dev_edit.annotate(tag, dev_edit.SourceMap(tag).elements), expected)


class Utf16OffsetsTest(unittest.TestCase):
    def test_round_trip_past_an_emoji(self):
        text = "a🎉b🎉c"
        offsets = dev_edit.Utf16Offsets(text)
        self.assertEqual([offsets.to_utf16(i) for i in range(6)], [0, 1, 3, 4, 6, 7])
        for index in range(6):
            self.assertEqual(offsets.from_utf16(offsets.to_utf16(index)), index)


class RepositoryTestCase(unittest.TestCase):
    """Points dev_edit at a temporary directory holding one page."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        (self.root / "cur").mkdir()
        self.page = self.root / "cur" / "page.html"
        self.page.write_bytes(PAGE.encode("utf-8"))
        (self.root / "notes.md").write_text("not html")
        for target, value in [("REPO_ROOT", self.root),
                              ("EDIT_LOG", self.root / ".dev" / "edit-log.jsonl")]:
            patch = mock.patch.object(dev_edit, target, value)
            patch.start()
            self.addCleanup(patch.stop)
        patch = mock.patch.object(dev_edit, "git", lambda *args: "Ada Lovelace")
        patch.start()
        self.addCleanup(patch.stop)


class EditTest(RepositoryTestCase):
    def edit(self, old, new, **extra):
        source = dev_edit.page_source("/bjc-r/cur/page.html")
        start = source["text"].encode("utf-16-le").find(old.encode("utf-16-le")) // 2
        return dev_edit.apply_edit({
            "path": "/bjc-r/cur/page.html", "sha": source["sha"],
            "start": start, "end": start + len(old.encode("utf-16-le")) // 2,
            "replacement": new, **extra,
        })

    def test_edit_rewrites_only_the_requested_span(self):
        self.edit("<strong>bold</strong>", "<strong>brave</strong>")
        self.assertEqual(self.page.read_bytes().decode("utf-8"),
                         PAGE.replace("<strong>bold</strong>", "<strong>brave</strong>"))

    def test_offsets_after_an_emoji_are_javascript_offsets(self):
        source = dev_edit.page_source("/bjc-r/cur/page.html")
        strong = next(start for start, element in source["elements"].items()
                      if element["tag"] == "strong")
        # One emoji precedes it, so JavaScript counts one further than Python.
        self.assertEqual(int(strong), PAGE.index("<strong>") + 1)
        self.edit("<li>Two</li>", "<li>2</li>")
        self.assertIn("<li>2</li>\n\t\t</ul>", self.page.read_text(encoding="utf-8"))

    def test_edit_is_logged_with_author_and_time(self):
        entry = self.edit("An old note", "A new note", author="  Grace Hopper ", kind="note-edit",
                          summary="reworded")["entry"]
        logged = dev_edit.read_log("/bjc-r/cur/page.html")
        self.assertEqual(logged, [entry])
        self.assertEqual(entry["author"], "Grace Hopper")
        self.assertEqual(entry["path"], "cur/page.html")
        self.assertEqual((entry["kind"], entry["summary"]), ("note-edit", "reworded"))
        self.assertEqual((entry["before"], entry["after"]), ("An old note", "A new note"))
        self.assertEqual(entry["line"], 19)
        self.assertRegex(entry["time"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00$")

    def test_author_defaults_to_the_git_user(self):
        self.assertEqual(self.edit("One", "1")["entry"]["author"], "Ada Lovelace")

    def test_stale_page_is_refused_and_left_alone(self):
        source = dev_edit.page_source("/bjc-r/cur/page.html")
        self.page.write_text(PAGE + "<!-- saved in an editor -->", encoding="utf-8")
        with self.assertRaises(dev_edit.DevEditError) as raised:
            dev_edit.apply_edit({"path": "/bjc-r/cur/page.html", "sha": source["sha"],
                                 "start": 0, "end": 1, "replacement": "x"})
        self.assertEqual(raised.exception.status, 409)
        self.assertTrue(self.page.read_text(encoding="utf-8").endswith("editor -->"))
        self.assertEqual(dev_edit.read_log(), [])

    def test_line_endings_survive(self):
        self.page.write_bytes(PAGE.replace("\n", "\r\n").encode("utf-8"))
        self.edit("One", "1")
        self.assertEqual(self.page.read_bytes(),
                         PAGE.replace("One", "1").replace("\n", "\r\n").encode("utf-8"))

    def test_bad_requests(self):
        source = dev_edit.page_source("/bjc-r/cur/page.html")
        base = {"path": "/bjc-r/cur/page.html", "sha": source["sha"]}
        for extra in [{"start": 5, "end": 2, "replacement": ""},
                      {"start": 0, "end": 10 ** 9, "replacement": ""},
                      {"start": "0", "end": 1, "replacement": ""},
                      {"start": 0, "end": 1, "replacement": None},
                      {"start": 0, "end": 0, "replacement": ""},
                      {"start": 0, "end": 1, "replacement": "x", "kind": "rm -rf"}]:
            with self.assertRaises(dev_edit.DevEditError) as raised:
                dev_edit.apply_edit({**base, **extra})
            self.assertEqual(raised.exception.status, 400, extra)
        self.assertEqual(self.page.read_text(encoding="utf-8"), PAGE)


class ResolvePageTest(RepositoryTestCase):
    def test_url_prefix_is_optional(self):
        self.assertEqual(dev_edit.resolve_page("/bjc-r/cur/page.html?topic=a.topic#x"), self.page)
        self.assertEqual(dev_edit.resolve_page("/cur/page.html"), self.page)

    def test_directory_serves_its_index(self):
        (self.root / "index.html").write_text("<p>home</p>")
        self.assertEqual(dev_edit.resolve_page("/bjc-r/"), self.root / "index.html")

    def test_refuses_anything_but_html_inside_the_repository(self):
        outside = self.root.parent / "outside.html"
        (self.root / "cur" / "escape.html").symlink_to(outside)
        for path, status in [("/bjc-r/../../etc/passwd", 403),
                             ("/bjc-r/%2e%2e/%2e%2e/etc/hosts.html", 403),
                             ("/bjc-r/cur/escape.html", 403),
                             ("/bjc-r/notes.md", 403),
                             ("/bjc-r/cur/missing.html", 404)]:
            with self.assertRaises(dev_edit.DevEditError, msg=path) as raised:
                dev_edit.resolve_page(path)
            self.assertEqual(raised.exception.status, status, path)

    def test_non_utf8_page_is_refused(self):
        self.page.write_bytes("<p>caf\xe9</p>".encode("latin-1"))
        with self.assertRaises(dev_edit.DevEditError) as raised:
            dev_edit.page_source("/bjc-r/cur/page.html")
        self.assertEqual(raised.exception.status, 422)


class HelpersTest(unittest.TestCase):
    def test_hostname(self):
        for value, expected in [("localhost:8000", "localhost"), ("LOCALHOST", "localhost"),
                                ("[::1]:8000", "::1"), ("http://127.0.0.1:8000", "127.0.0.1"),
                                ("https://evil.example/path", "evil.example")]:
            self.assertEqual(dev_edit.hostname(value), expected)

    def test_trusted_hosts(self):
        self.assertTrue(dev_edit.is_trusted_host("localhost"))
        self.assertTrue(dev_edit.is_trusted_host("box-1.runloop.ai"))
        self.assertFalse(dev_edit.is_trusted_host("localhost.evil.example"))
        self.assertFalse(dev_edit.is_trusted_host("runloop.ai.evil.example"))

    def test_strip_code_fence(self):
        self.assertEqual(dev_edit.strip_code_fence("```html\n<p>a</p>\n```\n"), "<p>a</p>")
        self.assertEqual(dev_edit.strip_code_fence("<p>a</p>"), "<p>a</p>")

    def test_github_repository(self):
        for remote, expected in [("git@github.com:bjc-edc/bjc-r.git", "bjc-edc/bjc-r"),
                                 ("https://github.com/bjc-edc/bjc-r", "bjc-edc/bjc-r"),
                                 ("https://gitlab.com/a/b.git", "")]:
            with mock.patch.object(dev_edit, "git", lambda *args, remote=remote: remote):
                self.assertEqual(dev_edit.github_repository(), expected)


class ServerTest(RepositoryTestCase):
    """The API as a browser reaches it, through the real request handler."""

    def setUp(self):
        super().setUp()
        patch = mock.patch.object(server, "REPO_ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)
        self.start_server()

    def start_server(self, allow_edits=True):
        handler = type("Handler", (server.BJCRequestHandler,),
                       {"allow_edits": allow_edits, "log_message": lambda *args: None})
        httpd = server.DevHTTPServer(("localhost", 0), handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        self.addCleanup(httpd.server_close)
        self.addCleanup(httpd.shutdown)
        self.base = f"http://localhost:{httpd.server_address[1]}"

    def request(self, path, body=None, headers=None, method=None):
        headers = {"X-BJC-Dev": "1", **(headers or {})}
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
        request = urllib.request.Request(self.base + path, data=data, method=method,
                                         headers={k: v for k, v in headers.items() if v})
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                return response.status, response.headers, response.read()
        except urllib.error.HTTPError as error:
            return error.code, error.headers, error.read()

    def test_source_edit_and_log_round_trip(self):
        status, headers, body = self.request("/bjc-r/__dev__/source?path=/bjc-r/cur/page.html")
        self.assertEqual(status, 200)
        self.assertIsNone(headers.get("Access-Control-Allow-Origin"))
        source = json.loads(body)
        self.assertEqual(source["text"], PAGE)

        start = next(int(start) for start, element in source["elements"].items()
                     if element["tag"] == "h2")
        end = source["elements"][str(start)]["end"]
        status, _, body = self.request("/bjc-r/__dev__/edit", {
            "path": "/bjc-r/cur/page.html", "sha": source["sha"], "start": start, "end": end,
            "replacement": "<h2>Plain heading</h2>", "author": "Grace Hopper"})
        self.assertEqual(status, 200, body)
        self.assertEqual(self.page.read_text(encoding="utf-8"),
                         PAGE.replace("<h2>Emoji 🎉 heading</h2>", "<h2>Plain heading</h2>"))

        _, _, body = self.request("/bjc-r/__dev__/log?path=/bjc-r/cur/page.html")
        self.assertEqual([entry["author"] for entry in json.loads(body)["entries"]], ["Grace Hopper"])

        # The same edit again is now stale.
        status, _, _ = self.request("/bjc-r/__dev__/edit", {
            "path": "/bjc-r/cur/page.html", "sha": source["sha"], "start": start, "end": end,
            "replacement": "<h2>Again</h2>"})
        self.assertEqual(status, 409)

    def test_status(self):
        status, _, body = self.request("/bjc-r/__dev__/status")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["user"]["name"], "Ada Lovelace")

    def test_requests_from_other_sites_are_refused(self):
        edit = {"path": "/bjc-r/cur/page.html", "sha": "x", "start": 0, "end": 1, "replacement": ""}
        for headers in [{"X-BJC-Dev": ""},                         # a plain form or <img>
                        {"Host": "attacker.example"},              # DNS rebinding
                        {"Origin": "https://attacker.example"},
                        {"Sec-Fetch-Site": "cross-site"}]:
            for path, body in [("/bjc-r/__dev__/status", None), ("/bjc-r/__dev__/edit", edit)]:
                status, _, _ = self.request(path, body, headers)
                self.assertEqual(status, 403, (headers, path))
        self.assertEqual(self.page.read_text(encoding="utf-8"), PAGE)

    def test_post_must_be_json(self):
        status, _, _ = self.request("/bjc-r/__dev__/edit", {}, {"Content-Type": "text/plain"})
        self.assertEqual(status, 415)

    def test_preflight_is_never_granted(self):
        status, headers, _ = self.request("/bjc-r/__dev__/edit", method="OPTIONS")
        self.assertGreaterEqual(status, 400)
        self.assertIsNone(headers.get("Access-Control-Allow-Origin"))

    def test_unknown_endpoint(self):
        self.assertEqual(self.request("/bjc-r/__dev__/nope")[0], 404)

    def test_pages_are_served_unannotated(self):
        status, headers, body = self.request("/bjc-r/cur/page.html")
        self.assertEqual((status, body.decode("utf-8")), (200, PAGE))
        self.assertEqual(headers.get("Access-Control-Allow-Origin"), "*")

    def test_read_only_server_has_no_edit_api(self):
        self.start_server(allow_edits=False)
        self.assertEqual(self.request("/bjc-r/__dev__/status")[0], 404)
        status, _, _ = self.request("/bjc-r/__dev__/edit", {})
        self.assertEqual(status, 405)
        self.assertEqual(self.page.read_text(encoding="utf-8"), PAGE)


if __name__ == "__main__":
    unittest.main()
