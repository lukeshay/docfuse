#!/usr/bin/env python3
"""End-to-end tests: run the binary on real folders, and request pages from its server.

    blood build docfuse.main -o ./docfuse && python3 test/e2e.py
"""
import datetime, json, os, re, shutil, socket, subprocess, sys, tempfile, time, tomllib, urllib.error, urllib.request
import email.utils, xml.etree.ElementTree

EXE = ".exe" if sys.platform == "win32" else ""
BIN = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "docfuse").removesuffix(EXE) + EXE
failed = 0


def check(name, ok, detail=""):
    global failed
    failed += not ok
    print("ok  " if ok else "FAIL", name, "" if ok else f"\n     {detail}")


def write(root, path, text):
    path = os.path.join(root, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(text if isinstance(text, bytes) else text.encode())


def read(root, path):
    with open(os.path.join(root, path), encoding="utf-8", newline="") as f:
        return f.read()


def run(cwd, *args):
    r = subprocess.run([BIN, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout, r.stderr


def tree(root):
    return sorted(os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/") for d, _, files in os.walk(root) for f in files)


def get(port, path, method="GET"):
    try:
        with urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}{path}", method=method), timeout=5) as r:
            return r.status, r.headers.get("Content-Type"), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type"), e.read()


def until(test, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        try:
            if test():
                return True
        except OSError:
            pass
        time.sleep(0.1)
    return False


def site(tmp, name, url="https://example.com/base"):
    root = os.path.join(tmp, name)
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    write(root, "docfuse.toml", f"name = 'Fish & Chips'\nurl = '{url}'\ndescription = 'About'\n[build]\nsrc = 'docs'\nout = 'site'\n[serve]\nport = {port}\n")
    write(root, "docs/01-index.md", "---\ntitle: Home\n---\n\n# Welcome\n")
    write(root, "docs/02-guide/01-start.md", "---\ntitle: Start <here>\nsection: Guide\ndescription: Own\n---\n\n## Go\n")
    write(root, "docs/02-guide/10-end.md", "+++\ntitle = 'End'\nsection = 'Guide'\npath = 'the/end.html'\n+++\n")
    write(root, "docs/img/a b.png", b"\x89PNG\x00\xff")
    return root, port


def test_build(tmp):
    root, _ = site(tmp, "build")
    write(root, "site/old.html", "old")
    code, out, err = run(root, "build")
    check("build succeeds", code == 0 and err == "", err)
    check("build writes each page and file, and removes old ones", tree(os.path.join(root, "site")) == ["docfuse.css", "docfuse.js", "guide/start.html", "guide/start.md", "img/a b.png", "index.html", "index.md", "search.json", "sitemap.xml", "the/end.html", "the/end.md"], tree(root))
    page = read(root, "site/guide/start.html")
    today = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(root, "docs/02-guide/01-start.md")))
    for want in [
        "<title>Start &lt;here&gt;</title>", 'content="Own"', 'content="Fish &amp; Chips"', 'href="/base/docfuse.css"', 'src="/base/docfuse.js"', 'localStorage.getItem("docfuse-color-mode")', '<h2 id="go">Go<a class="heading-link" href="#go"',
        'href="/base/the/end.html"', '<h2>Guide</h2>', f"Last modified {today.day} {today:%B %Y}",
    ]:
        check(f"page has {want}", want in page, page)
    active = re.findall(r'href="([^"]+)" aria-current="page"', page)
    check("the nav marks the current page", active == ["/base/guide/start.html"], active)
    check("it links the pages before and after", re.findall(r'rel="(prev|next)" href="([^"]+)"', page) == [("prev", "/base/index.html"), ("next", "/base/the/end.html")], page)
    check("it lists its headings", re.findall(r'<nav class="toc".*?</nav>', page, re.S) and '<li><a href="#go">Go</a></li>' in page, page)
    check("a page without headings has no list", 'class="toc"' not in read(root, "site/index.html"))
    check("the first page has nothing before it", re.findall(r'rel="(prev|next)"', read(root, "site/index.html")) == ["next"])
    def cards(root, path="site/guide/start.html"):
        return dict(re.findall(r'<meta (?:name|property)="((?:og|twitter):[^"]+)" content="([^"]*)" />', read(root, path)))
    card = cards(root)
    check("link cards describe the page", card == {
        "og:type": "website", "og:site_name": "Fish &amp; Chips", "og:title": "Start &lt;here&gt;", "og:description": "Own", "og:url": "https://example.com/base/guide/start.html",
        "twitter:card": "summary", "twitter:title": "Start &lt;here&gt;", "twitter:description": "Own",
    }, card)
    start = read(root, "docs/02-guide/01-start.md")
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "image: img/a b.png\ntitle:"))
    run(root, "build")
    card = cards(root)
    check("a page can have a card image", card["og:image"] == card["twitter:image"] == "https://example.com/base/img/a%20b.png" and card["twitter:card"] == "summary_large_image", card)
    check("only that page has it", "og:image" not in cards(root, "site/index.html"))
    conf = read(root, "docfuse.toml")
    write(root, "docfuse.toml", "image = 'https://cdn.example.com/x.png'\n" + conf)
    run(root, "build")
    check("the config sets it for the rest", cards(root, "site/index.html")["og:image"] == "https://cdn.example.com/x.png" and cards(root) == card)
    write(root, "docfuse.toml", conf)
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "image: nope.png\ntitle:"))
    code, _, err = run(root, "build")
    check("a missing image is an error", code == 1 and "01-start.md" in err and "nope.png" in err, err)
    write(root, "docs/02-guide/01-start.md", start)
    write(root, "docfuse.toml", conf + "[links]\n'API & more' = 'https://example.com/api?a&b'\nEnd = '02-guide/10-end.md'\nPicture = 'img/a b.png'\n")
    code, _, err = run(root, "build")
    check("the sidebar has extra links", code == 0 and all('<li><a href="https://example.com/api?a&amp;b" class="external">API &amp; more</a></li>\n              <li><a href="/base/the/end.html">End</a></li>\n              <li><a href="/base/img/a%20b.png">Picture</a></li>\n' in read(root, f"site/{p}") for p in ["index.html", "guide/start.html"]), err or read(root, "site/index.html"))
    for bad in ["Lost = 'nope.html'", "Lost = ''", "Lost = 1"]:
        write(root, "docfuse.toml", conf + f"[links]\n{bad}\n")
        code, _, err = run(root, "build")
        check(f"{bad} is an error", code == 1 and "docfuse.toml" in err, err)
    write(root, "docfuse.toml", conf)
    write(root, "docs/02-guide/01-start.md", start + "\n[Home](../01-index.md#welcome) [End](10-end.md)\n")
    run(root, "build")
    check("pages are published as Markdown", read(root, "site/guide/start.md") == "# Start <here>\n\n## Go\n\n[Home](https://example.com/base/index.md#welcome) [End](https://example.com/base/the/end.md)\n" and 'href="/base/guide/start.md"' in read(root, "site/guide/start.html"), read(root, "site/guide/start.md"))
    check("links to Markdown files go to their pages", '<a href="/base/index.html#welcome">Home</a> <a href="/base/the/end.html">End</a>' in read(root, "site/guide/start.html"))
    write(root, "docs/02-guide/01-start.md", start)
    write(root, "docs/404.md", "---\ntitle: Lost\n---\n\n# Not here\n\n[Home](01-index.md)\n")
    run(root, "build")
    lost = read(root, "site/404.html")
    check("404.md becomes the 404 page", "<h1 id=\"not-here\">Not here</h1>" in lost and '<a href="/base/index.html">Home</a>' in lost and 'href="/base/guide/start.html"' in lost, lost)
    check("it's not listed or linked", not re.findall(r'aria-current=|rel="(?:prev|next)"', lost) and not any("404.html" in read(root, f"site/{p}") for p in ["index.html", "guide/start.html", "the/end.html", "sitemap.xml"]))
    os.remove(os.path.join(root, "docs/404.md"))
    run(root, "build")
    write(root, "docs/02-guide/01-start.md", start.replace("section: Guide\n", ""))
    write(root, "docs/03-how-to/deep/a.md", "---\ntitle: A\n---\n")
    write(root, "docs/03-how-to/b.md", "---\ntitle: B\n---\n")

    def headings():
        code, _, err = run(root, "build")
        return err if code else re.findall("<h2>(.*?)</h2></summary>", read(root, "site/index.html"))

    check("folders are sections", headings() == ["Guide", "How to", "Deep"], headings())
    write(root, "docs/03-how-to/section.toml", 'name = "How & why"\n')
    write(root, "docs/02-guide/section.toml", 'name = "Not Guide"\n')
    check("section.toml names them, and front matter wins", headings() == ["Not Guide", "Guide", "How &amp; why", "Deep"], headings())
    check("it isn't copied", not os.path.exists(os.path.join(root, "site/how-to/section.toml")) and os.path.exists(os.path.join(root, "site/how-to/b.html")))
    write(root, "docs/02-guide/section.toml", 'name = ""\n')
    check("an empty name is no section", headings() == ["Guide", "How &amp; why", "Deep"], headings())
    for bad in ["name = 1", "name ="]:
        write(root, "docs/02-guide/section.toml", bad)
        check(f"{bad} is an error", "section.toml" in headings(), headings())
    os.remove(os.path.join(root, "docs/02-guide/section.toml"))
    write(root, "docs/03-how-to/section.toml", 'order = ["deep", "b"]\n')
    conf = read(root, "docfuse.toml")
    write(root, "docfuse.toml", "order = ['how-to', 'guide']\n" + conf)
    check("sections and pages can have an order", headings() == ["Deep", "How to", "Guide"], headings())
    write(root, "docfuse.toml", "order = ['how-to', 'nope']\n" + conf)
    check("an unknown name in it is an error", "docfuse.toml" in headings() and "nope" in headings(), headings())
    write(root, "docfuse.toml", conf)
    write(root, "docs/03-how-to/section.toml", 'order = ["lost"]\n')
    check("in a section too", "03-how-to/section.toml" in headings() and "lost" in headings(), headings())
    write(root, "docs/section.toml", 'order = ["guide"]\n')
    check("the top's order is in docfuse.toml", "goes in docfuse.toml" in headings(), headings())
    os.remove(os.path.join(root, "docs/section.toml"))
    shutil.rmtree(os.path.join(root, "docs/03-how-to"))
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "redirect_from: [old/a b, 'gone/', /x.html]\ntitle:"))
    write(root, "docs/02-guide/10-end.md", "+++\ntitle = 'End'\nsection = 'Guide'\npath = 'the/end.html'\nredirect_from = 'end.html'\n+++\n\n[Old](../x.html)\n")
    code, _, err = run(root, "build")
    old = [read(root, f"site/{p}") for p in ["old/a b.html", "gone/index.html", "x.html"]]
    check("old addresses go to the page", code == 0 and old[0] == old[1] == old[2] and 'content="0; url=/base/guide/start.html"' in old[0] and 'location.replace("/base/guide/start.html"' in old[0] and 'rel="canonical" href="https://example.com/base/guide/start.html"' in old[0] and "/base/the/end.html" in read(root, "site/end.html"), err or old[0])
    check("they're not listed", "/x.html" not in read(root, "site/sitemap.xml") + read(root, "site/index.html") + read(root, "site/search.json"))
    for taken in ["index.html", "img/a b.png", "end.html"]:
        write(root, "docs/02-guide/01-start.md", start.replace("title:", f"redirect_from: {taken}\ntitle:"))
        code, _, err = run(root, "build")
        check(f"{taken} can't be redirected", code == 1 and taken in err, err)
    write(root, "docs/02-guide/01-start.md", start)
    write(root, "docs/02-guide/10-end.md", "+++\ntitle = 'End'\nsection = 'Guide'\npath = 'the/end.html'\n+++\n")
    run(root, "build")
    check("sections start open", read(root, "site/index.html").count("<details open>") == 1)
    write(root, "docfuse.toml", conf + "[options]\ncollapse_sections = true\n")
    run(root, "build")
    check("or only the current one does", "<details>" in read(root, "site/index.html") and "<details open>" in read(root, "site/guide/start.html"))
    check("no logo, no picture", 'class="logo' not in page)
    write(root, "docfuse.toml", "logo = 'img/a b.png'\n" + conf)
    run(root, "build")
    check("the logo is by the name", '<img class="logo" src="/base/img/a%20b.png" alt="" /><span>' in read(root, "site/guide/start.html"))
    write(root, "docfuse.toml", "logo = 'img/a b.png'\nlogo_dark = 'https://cdn.example.com/d.svg'\n" + conf)
    run(root, "build")
    check("dark mode can have its own", '<img class="logo logo-dark" src="https://cdn.example.com/d.svg"' in read(root, "site/index.html"))
    write(root, "docfuse.toml", "logo = 'nope.svg'\n" + conf)
    code, _, err = run(root, "build")
    check("a missing logo is an error", code == 1 and "docfuse.toml" in err and "nope.svg" in err, err)
    write(root, "docfuse.toml", "head = \'\'\'\n<script src=\"https://example.com/$a.js\"></script>\n<meta name=\"x\" content=\"y\" />\n\'\'\'\n" + conf)
    run(root, "build")
    check("every page has the extra tags", all('<script src="https://example.com/$a.js"></script>\n<meta name="x" content="y" />\n  </head>' in read(root, f"site/{p}") for p in ["index.html", "guide/start.html"]), read(root, "site/index.html"))
    write(root, "docfuse.toml", conf)
    check("no banner, no box", 'class="banner"' not in page)
    write(root, "docfuse.toml", "banner = 'New: *it* [a](02-guide/01-start.md#go) [b](the/end.html?x&y) [c](https://example.com/)'\n" + conf)
    code, _, err = run(root, "build")
    banner = '<p>New: <em>it</em> <a href="/base/guide/start.html#go">a</a> <a href="/base/the/end.html?x&amp;y">b</a> <a href="https://example.com/">c</a></p>'
    check("every page has the banner", code == 0 and all(banner in read(root, f"site/{p}") for p in ["index.html", "guide/start.html"]), err or read(root, "site/index.html"))
    check("search doesn't", "New:" not in read(root, "site/search.json"))
    write(root, "docfuse.toml", "banner = '[a](nope.md)'\n" + conf)
    code, _, err = run(root, "build")
    check("its links are checked", code == 1 and "docfuse.toml: " in err and "nope.md" in err, err)
    write(root, "docfuse.toml", conf)
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "toc: false\nsearch: false\ntitle:"))
    run(root, "build")
    check("a page can hide its contents and stay out of search", 'class="toc"' in page and 'class="toc"' not in read(root, "site/guide/start.html") and "start.html" not in read(root, "site/search.json") and "start.html" in read(root, "site/index.html") and "start.html" in read(root, "site/sitemap.xml"))
    write(root, "docs/02-guide/01-start.md", start)
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "badge: <New> & co\nbadge_variant: tip\ntitle:"))
    run(root, "build")
    shown = [read(root, f"site/{p}") for p in ["index.html", "guide/start.html"]]
    check("a page can have a badge, only in the sidebar", all(p.count("&lt;New&gt;") == 1 and 'Start &lt;here&gt; <span class="badge badge-tip">&lt;New&gt; &amp; co</span></a></li>' in p for p in shown) and "New" not in read(root, "site/search.json") + read(root, "site/guide/start.md"), shown[0])
    write(root, "docs/02-guide/01-start.md", start.replace("title:", "badge: New\nbadge_variant: nope\ntitle:"))
    code, _, err = run(root, "build")
    check("an unknown kind of badge is an error", code == 1 and "01-start.md" in err and "badge_variant" in err, err)
    write(root, "docs/02-guide/01-start.md", start)
    check("no edit_url, no edit link", "edit-link" not in page)
    for slash in ["", "/"]:
        write(root, "docfuse.toml", f"edit_url = 'https://git.example.com/a&b/edit/docs{slash}'\n" + conf)
        run(root, "build")
        check("pages link to their file", 'href="https://git.example.com/a&amp;b/edit/docs/02-guide/01-start.md">Edit this page</a>' in read(root, "site/guide/start.html"))
    write(root, "docfuse.toml", conf)
    check("no accounts, no links", "social-links" not in page)
    with open(os.path.join(root, "docfuse.toml"), "a") as f:
        f.write("[social]\ngithub = 'lukeshay/docfuse'\ntwitter = 'docfuse'\n")
    run(root, "build")
    page = read(root, "site/guide/start.html")
    check("accounts are linked", re.findall(r'<a rel="me" href="([^"]+)" title="[^"]+" aria-label="([^"]+)"><svg ', page[page.find("<footer"):]) == [("https://github.com/lukeshay/docfuse", "GitHub"), ("https://x.com/docfuse", "X")], page)
    check("X is credited in previews", 'name="twitter:site" content="@docfuse"' in page)
    check("no custom.css, no link", "custom.css" not in page)
    check("no icon, no link", 'rel="icon"' not in page)
    write(root, "docs/favicon.svg", "<svg xmlns='http://www.w3.org/2000/svg'/>")
    write(root, "docs/favicon.ico", b"\0")
    write(root, "docs/img/favicon.png", b"\0")
    write(root, "docs/custom.css", ":root { --accent: teal; }")
    run(root, "build")
    page = read(root, "site/guide/start.html")
    check("the icons at the root are linked", [line.strip() for line in page.split("\n") if 'rel="icon"' in line] == ['<link rel="icon" href="/base/favicon.ico" sizes="32x32" />', '<link rel="icon" href="/base/favicon.svg" type="image/svg+xml" sizes="any" />'], page)
    check("custom.css comes after the default", 0 < page.find('href="/base/docfuse.css"') < page.find('href="/base/custom.css"'), page)
    check("files are copied exactly", open(os.path.join(root, "site/img/a b.png"), "rb").read() == b"\x89PNG\x00\xff")
    check("the sitemap has every page", re.findall("<loc>(.*)</loc>", read(root, "site/sitemap.xml")) == [f"https://example.com/base/{p}" for p in ["index.html", "guide/start.html", "the/end.html"]])
    index = json.loads(read(root, "site/search.json"))
    check("search covers every page and heading", [(e["page"], e["heading"], e["href"]) for e in index] == [
        ("Home", "", "/base/index.html"), ("Start <here>", "", "/base/guide/start.html"), ("Start <here>", "Go", "/base/guide/start.html#go"), ("End", "", "/base/the/end.html"),
    ], index)
    code, out, err = run(tmp, "--cwd", root, "--verbose", "build")
    check("--cwd and --verbose", code == 0 and "page /guide/start.html" in err, out + err)

    root, _ = site(tmp, "nourl", "")
    write(root, "docs/01-index.md", "---\ntitle: Home\nimage: img/a b.png\n---\n")
    code, _, err = run(root, "build")
    check("a card image without a url is a warning", code == 0 and "url" in err and "og:image" not in read(root, "site/index.html"), err)
    check("links work without a url", 'href="/docfuse.css"' in read(root, "site/guide/start.html"))


def test_dates(tmp):
    root, _ = site(tmp, "dates")
    def git(*args, date="2020-03-05T12:00:00"):
        env = os.environ | {"GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date, "GIT_CONFIG_GLOBAL": os.devnull}
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args], cwd=root, env=env, check=True, capture_output=True)
    def dates():
        code, _, err = run(root, "build")
        assert code == 0, err
        return [re.search("Last modified ([^<]+)<", read(root, f"site/{p}"))[1] for p in ["index.html", "guide/start.html", "the/end.html"]]
    def today():
        return f"{datetime.date.today().day} {datetime.date.today():%B %Y}"
    git("init", "-q")
    check("without commits, dates come from the files", dates() == [today()] * 3)
    git("add", "docs/01-index.md", "docs/02-guide/01-start.md")
    git("commit", "-qm", "one")
    write(root, "docs/01-index.md", "---\ntitle: Home\n---\n\nTwo\n")
    git("commit", "-qam", "two", date="2021-11-20T12:00:00")
    got = dates()
    check("dates come from Git, or the file if it isn't committed", got == ["20 November 2021", "5 March 2020", today()], got)
    write(root, "docs/02-guide/01-start.md", "---\ntitle: Start\n---\n\nEdited\n")
    got = dates()
    check("or if it has changed since", got == ["20 November 2021", today(), today()], got)


def test_changelog(tmp):
    root, _ = site(tmp, "log")
    conf = read(root, "docfuse.toml")
    run(root, "build")
    check("no changelog, no page or feed", not any("changelog" in read(root, "site/" + p) for p in ["index.html", "sitemap.xml"]) and not os.path.exists(os.path.join(root, "site/changelog.html")))
    on = "changelog = 'CHANGELOG.md'\nedit_url = 'https://github.com/u/r/edit/main/docs'\n" + conf
    write(root, "docfuse.toml", on)
    code, _, err = run(root, "build")
    check("a missing changelog is an error", code == 1 and "docfuse.toml" in err and "CHANGELOG.md" in err and "exist" in err, err)
    log = """# Changelog

All changes. See [1.2.0](#120---2026-01-31).

## [Unreleased]

### Added

- Soon

## [1.2.0] - 2026-01-31

### Added

- `a < b` & "c" \x1b [start](docs/02-guide/01-start.md#go) [picture](docs/img/a%20b.png) [gone](docs/gone.md) [license](LICENSE) ![shot](shots/a.png) [up](#110-2025-12-01)

### Fixed

> ## Quoted

## [1.1.0](https://github.com/u/r/compare/v1.0.0...v1.1.0) (2025-12-01)

### Added

- Text

## 1.0.0

First

[1.2.0]: https://github.com/u/r/compare/v1.1.0...v1.2.0
"""
    write(root, "CHANGELOG.md", log.replace("\n", "\r\n"))
    write(root, "docs/02-guide/01-start.md", "---\ntitle: Start\n---\n\n## Go\n\n[New](../../CHANGELOG.md#1-2-0) [Feed](../changelog.xml)\n")
    code, _, err = run(root, "build")
    check("the changelog builds", code == 0 and err == "", err)
    page = read(root, "site/changelog.html")
    start = read(root, "site/guide/start.html")
    toc = page[page.find('<nav class="toc"'):]
    check("the contents list its releases", re.findall(r'<a href="#([^"]+)">([^<]+)</a>', toc) == [("unreleased", "Unreleased"), ("1-2-0", "1.2.0 - 2026-01-31"), ("quoted", "Quoted"), ("1-1-0", "1.1.0 (2025-12-01)"), ("1-0-0", "1.0.0")], toc)
    ids = re.findall(r' id="([^"]+)"', page[page.find("<main"):page.find("</main>")])
    check("each heading has its own id", len(ids) == len(set(ids)) and {"1-2-0-added", "1-1-0-added"} <= set(ids), ids)
    for want in ['<a href="/base/guide/start.html#go">start</a>', '<a href="/base/img/a%20b.png">picture</a>', '<a href="https://github.com/u/r/blob/main/docs/gone.md">gone</a>', '<a href="https://github.com/u/r/blob/main/LICENSE">license</a>', '<img src="https://github.com/u/r/raw/main/shots/a.png" alt="shot" />', '<a href="#1-1-0">up</a>', 'href="https://github.com/u/r/edit/main/CHANGELOG.md">Edit this page</a>', 'type="application/rss+xml">RSS feed</a>']:
        check(f"the changelog has {want}", want in page, page)
    check("pages can link to it", '<a href="/base/changelog.html#1-2-0">New</a>' in start, start)
    check("it's in the sidebar, after the sections", start.find("<h2>Guide</h2>") < start.find('<li><a href="/base/changelog.html">Changelog</a></li>') < start.find("</nav>"), start)
    check("but isn't a page to read next", 'rel="next"' not in read(root, "site/the/end.html") and 'rel="prev"' not in page)
    check("every page has the feed", all('<link rel="alternate" type="application/rss+xml" title="Fish &amp; Chips changelog" href="/base/changelog.xml" />' in p for p in [page, start]) and "RSS feed" not in start)
    check("search has one entry for each release", [e["heading"] for e in json.loads(read(root, "site/search.json")) if "changelog" in e["href"]] == ["", "Unreleased", "1.2.0 - 2026-01-31", "Quoted", "1.1.0 (2025-12-01)", "1.0.0"])
    check("it's published as Markdown", "[start](https://example.com/base/guide/start.md#go)" in read(root, "site/changelog.md"), read(root, "site/changelog.md"))
    check("it's in the sitemap", "https://example.com/base/changelog.html" in read(root, "site/sitemap.xml"))
    feed = xml.etree.ElementTree.fromstring(read(root, "site/changelog.xml"))
    items = feed.findall("channel/item")
    check("the feed is RSS", feed.tag == "rss" and feed.get("version") == "2.0" and feed.findtext("channel/title") == "Fish & Chips changelog" and feed.findtext("channel/link") == "https://example.com/base/changelog.html" and feed.findtext("channel/description"))
    check("it has each release", [(i.findtext("title"), i.findtext("link"), i.findtext("guid")) for i in items] == [(v, *[f"https://example.com/base/changelog.html#{v.replace('.', '-')}"] * 2) for v in ["1.2.0", "1.1.0", "1.0.0"]], items)
    dates = [i.findtext("pubDate") for i in items]
    check("with its date", dates == ["Sat, 31 Jan 2026 00:00:00 +0000", "Mon, 01 Dec 2025 00:00:00 +0000", None] and email.utils.parsedate_to_datetime(dates[0]).date() == datetime.date(2026, 1, 31), dates)
    text = items[0].findtext("description")
    links = re.findall(r'(?:href|src)="([^"]+)"', text)
    check("and its changes, with full links", "<code>a &lt; b</code> &amp; &quot;c&quot;" in text and "Quoted</h2>\n</blockquote>" in text and "1.1.0 (" not in text and len(links) == 6 and all(x.startswith("https://") for x in links) and "https://example.com/base/changelog.html#1-1-0" in links, text)
    write(root, "docfuse.toml", on.replace("main/docs", "main/pages"))
    run(root, "build")
    page = read(root, "site/changelog.html")
    check("links that can't be worked out are text", "gone</a> license shot <a" in page and "edit-link" not in page and "edit-link" in read(root, "site/index.html"), page)
    write(root, "docfuse.toml", on.replace("url = 'https://example.com/base'", "url = ''"))
    write(root, "docs/02-guide/01-start.md", "---\ntitle: Start\n---\n")
    code, _, err = run(root, "build")
    check("without a url there's no feed", code == 0 and "changelog.xml" not in tree(os.path.join(root, "site")) and "rss" not in read(root, "site/changelog.html"), err)
    write(root, "docfuse.toml", on)
    for path, text in {"docs/changelog.md": "---\ntitle: Mine\n---\n", "docs/changelog.html": "mine", "docs/changelog.xml": "mine", "docs/old.md": "---\ntitle: Old\nredirect_from: changelog\n---\n"}.items():
        write(root, path, text)
        code, _, err = run(root, "build")
        check(f"{path} can't take its place", code == 1 and "/changelog." in err and "CHANGELOG.md" in err, err)
        os.remove(os.path.join(root, path))
    write(root, "docs/changes.md", "## 1.0.0\n\n[Home](01-index.md)\n")
    write(root, "docfuse.toml", on.replace("CHANGELOG.md", "docs/changes.md"))
    code, _, err = run(root, "build")
    check("it can be in the docs folder", code == 0 and '<a href="/base/index.html">Home</a>' in read(root, "site/changelog.html") and "changes.html" not in tree(os.path.join(root, "site")), err)


def test_mistakes(tmp):
    root, _ = site(tmp, "bad")
    run(root, "build")
    write(root, "docs/bad.md", "no front matter")
    code, _, err = run(root, "build")
    check("a bad page is named", code == 1 and "bad.md" in err, err)
    check("a failed build keeps the last one", "index.html" in tree(os.path.join(root, "site")))
    write(root, "docs/bad.md", "---\ntitle: x\npath: index.html\n---\n")
    code, _, err = run(root, "build")
    check("two pages can't share a path", code == 1 and "/01-index.md and /bad.md" in err, err)
    write(root, "docs/bad.md", "---\ntitle: x\n---\n\n[a](nope.md) [b](01-index.md#nope) ![c](nope.png) [d](01-index.md#welcome) `[e](nope.md)`\n")
    code, _, err = run(root, "build")
    check("broken links are errors", code == 1 and err.count("bad.md: ") == 3 and all(f"bad.md: {x} (" in err for x in ["nope.md", "/base/index.html#nope", "nope.png"]), err)
    write(root, "docs/bad.md", "---\ntitle: x\n---\n\na[^1] b[^1]\n\n[^1]: [ok](01-index.md) [c](nope.md)\n")
    code, _, err = run(root, "build")
    check("so are ones in footnotes", code == 1 and err.count("bad.md: ") == 1 and "bad.md: nope.md (" in err, err)
    check("and keep the last build", "index.html" in tree(os.path.join(root, "site")))
    conf = read(root, "docfuse.toml")
    write(root, "docfuse.toml", conf + "[options]\ncheck_links = false\n")
    code, _, err = run(root, "build")
    check("unless they're not checked", code == 0, err)
    write(root, "docs/bad.md", "---\ntitle: Soon\ndraft: true\n---\n\n[a](nope.md)\n")
    write(root, "docfuse.toml", conf)
    code, _, err = run(root, "build")
    check("drafts are left out", code == 0 and not os.path.exists(os.path.join(root, "site/bad.html")) and "Soon" not in read(root, "site/index.html") + read(root, "site/search.json") + read(root, "site/sitemap.xml"), err)
    write(root, "docs/02-guide/01-start.md", "---\ntitle: Start\n---\n\n[Soon](../bad.md)\n")
    code, _, err = run(root, "build")
    check("a link to a draft is an error that names it", code == 1 and "drafts" in err and err.rstrip().endswith("/bad.md"), err)
    write(root, "docs/bad.md", "+++\ntitle = 'x'\ndraft = 'yes'\n+++\n")
    code, _, err = run(root, "build")
    check("draft has to be true or false", code == 1 and "bad.md" in err and "draft" in err, err)
    write(root, "docfuse.toml", "name = 'x'\n[build]\nout = '.'\n")
    code, _, err = run(root, "build")
    check("out can't be the project", code == 1 and os.path.exists(os.path.join(root, "docs/01-index.md")), err)
    code, _, err = run(root, "biuld")
    check("unknown commands fail", code == 1 and "biuld" in err, err)


def test_init(tmp):
    root = os.path.join(tmp, "my-docs")
    os.makedirs(root)
    check("version creates nothing", run(root, "version")[0] == 0 and os.listdir(root) == [])
    code, out, _ = run(root, "init")
    check("init writes a config", code == 0 and 'name = "my-docs"' in read(root, "docfuse.toml"), out)
    write(root, "docfuse.toml", "name = 'mine'\n")
    check("init keeps an existing config", run(root, "init")[0] == 0 and read(root, "docfuse.toml") == "name = 'mine'\n")
    code, _, err = run(root, "build")
    check("a missing docs folder is an error", code == 1 and "docs" in err, err)


def test_schema(tmp):
    root = os.path.join(tmp, "schema")
    os.makedirs(root)
    code, out, err = run(root, "schema")
    check("schema prints JSON, and writes nothing", code == 0 and err == "" and os.listdir(root) == [], err)
    schema = json.loads(out)
    run(root, "init")
    config = tomllib.loads(read(root, "docfuse.toml"))
    config["description"] = ""  # The one it writes is only an example.
    kinds = {"string": str, "boolean": bool, "integer": int, "array": list}

    def same(node, value):
        if node["type"] == "object":
            return sorted(node.get("properties", {})) == sorted(value) and all(same(node["properties"][k], value[k]) for k in value)
        return type(value) is kinds[node["type"]] and value == node.get("default", value)

    check("the schema has the same settings and defaults as a new config", same(schema, config), out)


def test_server(tmp):
    root, port = site(tmp, "dev")
    write(root, "secret.txt", "secret")
    log = open(os.path.join(tmp, "dev.log"), "w+")
    p = subprocess.Popen([BIN, "dev"], cwd=root, stdout=log, stderr=log)
    try:
        check("dev builds and serves", until(lambda: get(port, "/base/")[0] == 200), open(log.name).read())
        for path, want in {
            "/base": (200, "text/html; charset=utf-8"), "/base/index.html": (200, "text/html; charset=utf-8"), "/base/guide/start": (200, "text/html; charset=utf-8"),
            "/base/docfuse.css": (200, "text/css; charset=utf-8"), "/base/docfuse.js": (200, "text/javascript; charset=utf-8"), "/base/img/a%20b.png": (200, "image/png"), "/base/guide/start.md": (200, "text/markdown; charset=utf-8"), "/base/nope": (404, None), "/": (404, None), "/base/../secret.txt": (404, None), "/base/%2e%2e/secret.txt": (404, None),
        }.items():
            got = get(port, path)[:2]
            check(f"GET {path} gives {want[0]}", got == want or got[0] == want[0] == 404, got)
        write(root, "docs/llms.txt", "# Docs\n\n- [Start](https://example.com/base/guide/start.html): caf\u00e9 & <more>\n")
        check("llms.txt is served as it is", until(lambda: get(port, "/base/llms.txt")[:2] == (200, "text/plain; charset=utf-8")) and get(port, "/base/llms.txt")[2] == read(root, "docs/llms.txt").encode() == read(root, "site/llms.txt").encode())
        write(root, "docs/404.md", "---\ntitle: Lost\n---\n\n# Not here\n")
        check("a missing page gives the site's own 404", until(lambda: b"Not here" in get(port, "/base/nope")[2]) and get(port, "/base/a/nope")[:2] == (404, "text/html; charset=utf-8"))
        check("HEAD has no body", get(port, "/base/", "HEAD")[::2] == (200, b""))
        check("POST is refused", get(port, "/base/", "POST")[0] == 405)
        code, _, err = run(root, "serve")
        check("a port in use is an error", code == 1 and str(port) in err, err)

        build = get(port, "/base/__docfuse/build")
        check("dev pages reload after a build", build[0] == 200 and build[2].isdigit() and build[2] in get(port, "/base/")[2] and build[2] in get(port, "/base/nope")[2], build)
        check("but not in what's built", "__docfuse" not in read(root, "site/index.html"))
        write(root, "docs/02-guide/01-start.md", "---\ntitle: Start\n---\n\nEdited\n")
        check("a change in a subfolder rebuilds", until(lambda: b"Edited" in get(port, "/base/guide/start")[2]))
        check("and the build has a new id", until(lambda: get(port, "/base/__docfuse/build")[2] not in [b"", build[2]]))
        write(root, "docs/03-new/a.md", "---\ntitle: New\n---\n")
        check("a new folder rebuilds", until(lambda: get(port, "/base/new/a")[0] == 200))
        write(root, "docs/04-soon.md", "---\ntitle: Soon\ndraft: true\n---\n")
        check("dev shows drafts", until(lambda: get(port, "/base/soon")[0] == 200) and b'Soon <span class="draft">Draft</span>' in get(port, "/base/")[2])
        write(root, "docs/01-index.md", "broken")
        check("a mistake is reported", until(lambda: "01-index.md" in open(log.name).read()), open(log.name).read())
        check("and the last build is still served", get(port, "/base/")[0] == 200)
        write(root, "docs/01-index.md", "---\ntitle: Home\n---\n\nFixed\n")
        check("until it's fixed", until(lambda: b"Fixed" in get(port, "/base/")[2]))
        os.remove(os.path.join(root, "docs/03-new/a.md"))
        check("a deleted page goes away", until(lambda: get(port, "/base/new/a")[0] == 404))
        conf = read(root, "docfuse.toml")
        write(root, "docfuse.toml", "banner = 'Hello there'\n" + conf)
        check("a change to the config rebuilds", until(lambda: b"Hello there" in get(port, "/base/")[2]))
        write(root, "CHANGELOG.md", "## 1.0.0\n\nOne\n")
        write(root, "docfuse.toml", "changelog = 'CHANGELOG.md'\nbanner = 'Hello there'\n" + conf)
        check("the config can add a changelog", until(lambda: b"One" in get(port, "/base/changelog")[2]))
        write(root, "CHANGELOG.md", "## 1.1.0\n\nTwo\n")
        check("a change to the changelog rebuilds", until(lambda: b"Two" in get(port, "/base/changelog")[2]))
        write(root, "docfuse.toml", "name = ")
        check("a mistake in it is reported", until(lambda: "docfuse.toml: line 1" in open(log.name).read()), open(log.name).read())
        write(root, "docs/01-index.md", "---\ntitle: Home\n---\n\nStill here\n")
        check("and the last good one is kept", until(lambda: b"Still here" in get(port, "/base/")[2]) and b"Hello there" in get(port, "/base/")[2])
        write(root, "docfuse.toml", conf.replace("/base", "/moved").replace("'site'", "'other'"))
        check("the address and folder can change", until(lambda: get(port, "/moved/")[0] == 200) and get(port, "/base/")[0] == 404 and b"Hello there" not in get(port, "/moved/")[2], open(log.name).read())
        write(root, "docs/01-index.md", "---\ntitle: Home\n---\n\nMoved\n")
        check("and pages still rebuild", until(lambda: b"Moved" in get(port, "/moved/")[2]))
        count = open(log.name).read().count("Rebuilt")
        time.sleep(1.5)
        check("it settles", open(log.name).read().count("Rebuilt") == count)
    finally:
        p.kill()
        p.wait()
        log.close()


def test_own_llms_txt(tmp):
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    linked = re.findall(r"\(https://lukeshay\.github\.io/docfuse/(.*?)\)", read(repo, "docs/llms.txt"))
    docs = os.path.join(repo, "docs")
    pages = [os.path.relpath(os.path.join(d, f), docs).replace(os.sep, "/") for d, _, files in os.walk(docs) for f in files if f.endswith(".md")]
    check("docfuse's llms.txt lists every page of its docs", sorted(linked) == sorted(re.sub(r"(^|/)\d+-", r"\1", p) for p in set(pages) - {"01-index.md", "404.md"}), linked)


if __name__ == "__main__":
    tmp = os.path.realpath(tempfile.mkdtemp())
    try:
        for test in [test_build, test_dates, test_changelog, test_mistakes, test_init, test_schema, test_own_llms_txt, test_server]:
            test(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{failed} failed" if failed else "all passed")
    sys.exit(bool(failed))
