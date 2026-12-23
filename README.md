# bjc-r [EDC][edc] | [Berkeley][berkeley]

[The Beauty and Joy of Computing](https://bjc.berkeley.edu) curriculum repository.

## Cloning this Repo

All content for BJC Labs lives inside this repository.

```sh
git clone git@github.com:bjc-edc/bjc-r
```

## The Awkward Forking History:

There are *two* primary `bjc-r` repositories.

* This repo ([`bjc-edc/bjc-r`][edc-gh]) contains the high school AP CSP course, Middle School, and spanish translations of curricula
* [`cs10/bjc-r`][cs10-gh] is ued primary for CS10 at UC Berkeley. [https://cs10.org/bjc-r][cs10]
* [`beautyjoy/bjc-r`][bjc-gh] is a mirror of this (bjc-edc/bjc-r) repository, just for hosting.

[edc-gh]: https://github.com/bjc-edc/bjc-r/
[cs10-gh]: https://github.com/cs10/bjc-r/
[bjc-gh]: https://github.com/beautyjoy/bjc-r/

## Viewing the Site

The public content is viewable at the following two locations:

* [https://bjc.berkeley.edu/bjc-r][berkeley]
* [https://bjc.edc.org/bjc-r][edc]

However, the repository is setup so that any fork can be run using GitHub pages.
The main BJC repo can be viewed in a live state, [here](gh), or you can use your own fork by visiting the following url: `http://[username].github.io/bjc-r/`, where you replace `[username]` with your GitHub account name.

## Running Your Own (Local) Server
While GitHub pages are convenient, you'll likely want to run your own web server
to make viewing changes much more quick and easy. Use `./run-server` — it is the
supported way to develop locally, on every platform.

```sh
./run-server
```

That's it. It opens [http://localhost:8000/bjc-r][localhost] in your browser, and
Control-C stops it. The only requirement is Python 3; on Windows, run it from
PowerShell or WSL.

The server mirrors the URL layout of the real site, so absolute links like
`/bjc-r/img/...` resolve exactly as they do in production.

Caching is disabled for the files you actually edit — `.html`, `.css`, `.js`,
`.topic`, and `.xml`, the same set `.htaccess` marks no-cache in production — so
a reload always shows the file you just saved and you should never need a hard
refresh. Images and other assets cache normally, which keeps page loads fast.

| Command | What it does |
| --- | --- |
| `./run-server` | Serve over http on port 8000 |
| `./run-server 9000` | Use a different port |
| `./run-server --https` | Serve over https (see below) |
| `./run-server --no-open` | Don't open a browser window |
| `./run-server --make-cert` | Replace the https certificate |
| `./run-server --read-only` | Turn off the in-page edit mode (below) |
| `./run-server --help` | List every option |

If the port is already in use, the server says so and tells you how to find what
is holding it (`lsof -i tcp:8000`).

### Serving over https

A few things — service workers, some clipboard and media APIs — only work on a
secure origin. `./run-server --https` covers those cases:

```sh
./run-server --https
```

The first run generates a self-signed certificate for `localhost` in
`utilities/certs/` (gitignored). It is good for 30 days and is regenerated
automatically once it is within a week of expiring, so it can never silently go
stale. To replace it at any time, run `./run-server --make-cert`.

Because the certificate signs itself, your browser will warn you the first time.
Click through it, or teach macOS to trust it once:

```sh
security add-trusted-cert -r trustRoot -k ~/Library/Keychains/login.keychain-db utilities/certs/localhost.pem
```

(You'll need to re-run that after each regeneration. If you'd rather not, a tool
like [mkcert](https://github.com/FiloSottile/mkcert) can install a local CA once
and issue certificates your browser trusts without a prompt.)

## Editing Pages in the Browser

When a page is served by `./run-server`, an **✎ Edit page** button appears in
the bottom-left corner. It turns on an edit mode for that page:

* **Click anything on the page** to open it. From there you can:
  * **Leave a note.** It is saved into the HTML as a `<div class="todo">` box
    right after the content you clicked, signed with your name, the date, and
    any tags you give it:

    ```html
    <div class="todo" data-author="Ada Lovelace" data-date="2026-12-21T22:56:39Z" data-tags="content question">Is this still true in Snap! 11?</div>
    ```

    Notes are ordinary todo boxes, so they show up for anyone authoring the
    HTML by hand and stay hidden on the published site, like every other
    todo box.
  * **Edit the HTML** of that element and save it straight to the file. Use
    **↑ Parent** to widen the selection.
* **The panel on the right lists every note on the page** (including the
  `todo`, `comment` and `commentBig` boxes that were already there). You can
  tag a note, jump to it, or resolve it, which deletes it. Tick some notes (or
  none, for all of them) and:
  * **Open a GitHub issue**: opens a pre-filled new issue on this checkout's
    `origin` repository, with the tags as labels. Nothing is sent until you
    submit it on GitHub.
  * **Copy as an LLM prompt**: gives you a prompt, with the notes and the
    source around them, to paste into a coding agent.
* **Ask Claude** (optional) proposes a rewrite of the element you have open,
  for you to review before saving. It appears when the Anthropic SDK is
  installed (`pip install anthropic`) and you are signed in
  (`ant auth login`, or set `ANTHROPIC_API_KEY`).

Your name comes from `git config user.name`; you can change it in the panel.
Every save is also recorded, with that name and the time, in
`.dev/edit-log.jsonl`, which the panel shows as the page's edit history. Commit
it along with your changes if you want the team to have that history.

Nothing is committed for you: saves change the files in your checkout, so
review them with `git diff` as usual. If a file changes on disk while the page
is open, the next save is refused until you reload, so an edit never lands in
the wrong place.

The edit mode only exists on your own machine. It is not loaded on the
published site, the server only accepts edits from pages it served itself, and
`./run-server --read-only` turns it off entirely. Topic pages are built from
`.topic` files, so there is nothing to edit on them; open a lab page instead.

## Contributing

### [Review the Contributing and Authorship Guide][contributing].

However, for the most part, all you need to do is write some HTML.
To contribute:
1. Create your own fork of `bjc-r`.
2. Create a new branch for your feature.
3. Work away!
4. Create a pull request.
5. Get feedback on the pull request and make changes as needed.
6. Be super awesome! :)

Of course, submitting issues is always welcome and encouraged! These issues can be bugs, questions, improvements or anything you'd like to share.

## Index and Summary Pages

See `utilities/build-tools/README.md` for information on how to build the index and summary pages.

```sh
bundle exec ruby utilities/build-tools/rebuild-all.rb
```

## UC Berkeley Deployment Process

@beautyjoy/bjc-r serves bjc.berkeley.edu/bjc-r from the `main` branch.

## License
[CC-BY-NC-SA 3.0][cc]

![CC_IMG][cc_img]

<!-- Links for the doc -->
[contributing]: docs/README.md
[cc]: https://creativecommons.org/licenses/by-nc-sa/3.0/
[cc_img]: https://i.creativecommons.org/l/by-nc-sa/3.0/88x31.png
[cs10]: https://cs10.org/bjc-r
[localhost]: http://localhost:8000/bjc-r
[berkeley]: https://bjc.berkeley.edu/bjc-r/
[edc]: https://bjc.edc.org/bjc-r
