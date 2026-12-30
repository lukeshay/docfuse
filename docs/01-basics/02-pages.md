---
title: Pages
description: Write pages, group them into sections, and link between them.
---

# Pages

Every Markdown file in your docs folder becomes a page. Its address comes from its folder and file name:

| File                          | Address                        |
| ----------------------------- | ------------------------------ |
| `docs/01-index.md`            | `/index.html`, your home page  |
| `docs/02-guides/01-setup.md`  | `/guides/setup.html`           |

The numbers put the pages in order and are left out of the address. See [Ordering](../02-recipes/01-ordering.md).

## Front matter

Each page starts with its settings, between two `---` lines:

```markdown title="docs/02-guides/01-setup.md" {1-4}
---
title: Setup
description: Get everything ready.
---

# Setup
```

| Setting       | What it does                                                                       |
| ------------- | ---------------------------------------------------------------------------------- |
| `title`       | Name in the sidebar and the browser tab. Required                                  |
| `section`     | Sidebar heading to list the page under, if not its folder's. See [Sections](03-configuration.md#sections)|
| `description` | Summary for search results and link previews. Defaults to the one in `docfuse.toml` |
| `image`       | Picture for the page's link card. See [Link cards](#link-cards)                     |
| `path`        | Address to use instead of the one from the file name, such as `help/faq.html`      |
| `redirect_from` | Old addresses that go to this page. See [Moving a page](#moving-a-page)           |
| `badge`       | Label after the page's name in the sidebar, such as `New`. See [Badges](#badges)     |
| `badge_variant` | Color of that label, such as `tip`                                                |
| `draft`       | `true` leaves the page out of your site. See [Drafts](#drafts)                      |
| `toc`         | `false` hides the page's [table of contents](#table-of-contents)                     |
| `search`      | `false` leaves the page out of your site's [search](#search)                         |

The settings are YAML. You can also use TOML between two `+++` lines, or JSON between two `;;;` lines.

The title isn't shown on the page itself, so start with a heading.

## Moving a page

Moving or renaming a page's file changes its address. So that old links still work, list the addresses it used to have:

```markdown title="docs/02-guides/01-setup.md" {3-5}
---
title: Setup
redirect_from:
  - guides/install.html
  - getting-started.html
---
```

Each one gets a small page that sends people to the new address, and tells search engines about it. This works on any web host. For only one address, you can write `redirect_from: guides/install.html`.

If there's already a page or file at an old address, the build stops.

## Drafts

To work on a page before it's ready, add `draft: true` to its front matter. `docfuse dev` shows it, marked as a draft in the sidebar, and `docfuse build` leaves it out.

A link to a draft goes nowhere once it's left out, so it stops the build until you publish the page or remove the link.

`docfuse dev` and `docfuse build` use the same output folder. Run `docfuse build` before you publish, so that no drafts are in it.

## Markdown

Pages use GitHub's Markdown, including tables, task lists and strikethrough.

Code blocks have colors if you name their language:

````markdown
```js
let answer = 42;
```
````

These languages have full support: Blood, C and C++, CSS, Diff, HTML, JavaScript and TypeScript, JSON (also JSONC and JSON5), Kotlin, Markdown, Objective-C, PowerShell, Python, Rust, shell (such as Bash), SQL, Swift, TOML and YAML. Others such as C#, Go, Java, PHP and Ruby have basic colors. The rest are shown plain.

To highlight lines, put their numbers in braces after the language. Use `ins` and `del` for lines that are added and removed:

````markdown
```js {1} del={3} ins={4-5}
function greet(name) {
  // Say hello
  return "Hello " + name;
  const greeting = `Hello ${name}!`;
  return greeting;
}
```
````

```js {1} del={3} ins={4-5}
function greet(name) {
  // Say hello
  return "Hello " + name;
  const greeting = `Hello ${name}!`;
  return greeting;
}
```

Separate several lines or ranges with commas, such as `{1,4-6}`.

To highlight text within lines, put it in quotes. It's highlighted everywhere it appears in the block:

````markdown
```js "name" del="var" ins="const"
var name = "Ada";
const greeting = `Hello ${name}!`;
```
````

```js "name" del="var" ins="const"
var name = "Ada";
const greeting = `Hello ${name}!`;
```

To match text that varies, use a regular expression between slashes, such as `/item-\d+/`. If it has groups in parentheses, only they're highlighted. Matches can't go over more than one line, and a pattern that isn't valid is ignored.

All of this works in any language, and `mark=` is the same as leaving out `ins=` or `del=`. It's the syntax that [Starlight](https://starlight.astro.build/guides/authoring-content/#expressive-code-features) uses.

To name the file that code is in, or anything else, give it a title:

````markdown
```js title="src/greet.js"
let answer = 42;
```
````

```js title="src/greet.js"
let answer = 42;
```

To show a change in a language's own colors, use `diff` with `lang`. The `+` and `-` aren't copied with the code:

````markdown
```diff lang="js"
  function greet(name) {
-   return "Hello " + name;
+   return `Hello ${name}!`;
  }
```
````

```diff lang="js"
  function greet(name) {
-   return "Hello " + name;
+   return `Hello ${name}!`;
  }
```

Each code block has a button to copy it. Browsers only allow this on `https://` sites and `localhost`.

To make something stand out, use one of GitHub's callouts:

```markdown
> [!NOTE]
> Worth knowing, even when skimming.
```

> [!NOTE]
> Worth knowing, even when skimming.

The kinds are `NOTE`, `TIP`, `IMPORTANT`, `WARNING` and `CAUTION`.

To let readers open and close one, add a `-` after the kind, or a `+` for it to start open. You can also give it a title:

```markdown
> [!TIP]- Why start with a number?
> It puts the pages in order. The number isn't in the address.
```

> [!TIP]- Why start with a number?
> It puts the pages in order. The number isn't in the address.

This is how Obsidian writes them. GitHub shows these as ordinary quotes.

To add a footnote, put its name in the text, and write the note on a line of its own:

```markdown
Docfuse builds plain files,[^files] so any web host will do.[^hosts]

[^files]: HTML, CSS and one small script.

[^hosts]: Such as [GitHub Pages](../02-recipes/02-github-pages.md).

    Indent anything else in the note by four spaces.
```

Docfuse builds plain files,[^files] so any web host will do.[^hosts]

[^files]: HTML, CSS and one small script.

[^hosts]: Such as [GitHub Pages](../02-recipes/02-github-pages.md).

    Indent anything else in the note by four spaces.

The name can be a number or a word without spaces. Readers see numbers, in the order that the notes are first used. The notes are listed at the end of the page, wherever you write them, and each one has a link back to its place in the text.

If you use a name without writing its note, it's shown as you typed it. A note that isn't used isn't shown.

## Tabs

To show one of several versions at a time, such as the command for each package manager, use tabs:

````markdown
<Tabs syncKey="pkg">
<TabItem label="npm">

```bash
npm install my-project
```

</TabItem>
<TabItem label="pnpm">

```bash
pnpm add my-project
```

</TabItem>
</Tabs>
````

<Tabs syncKey="pkg">
<TabItem label="npm">

```bash
npm install my-project
```

</TabItem>
<TabItem label="pnpm">

```bash
pnpm add my-project
```

</TabItem>
</Tabs>

A tab can hold any Markdown. Leave a blank line after each `<TabItem>` and before each `</TabItem>`, and don't indent what's between them.

Tabs with the same `syncKey` change together, and the reader's browser remembers the choice for other pages. Leave it out if the tabs have nothing to do with each other.

This is how [Starlight](https://starlight.astro.build/components/tabs/) writes tabs too. In other places, such as GitHub, the contents show one after another, without the labels.

## Steps

To make instructions easier to follow, put `<Steps>` around a numbered list:

```markdown
<Steps>

1. Create the config file.

2. Write your home page.

3. Start the site.

</Steps>
```

<Steps>

1. Create the config file.

2. Write your home page.

3. Start the site.

</Steps>

## File trees

To show where files go, put `<FileTree>` around a list of them:

```markdown
<FileTree>

- docs/
  - 01-index.md your home page
  - 02-guides/
    - **01-setup.md**
    - ...
- docfuse.toml

</FileTree>
```

<FileTree>

- docs/
  - 01-index.md your home page
  - 02-guides/
    - **01-setup.md**
    - ...
- docfuse.toml

</FileTree>

What's after a name is a note about it, and bold makes a file stand out. Folders are the ones that end with `/` or have a list in them, and readers can close them. For a name that means something in Markdown, such as `__init__.py`, put it between backticks.

As with tabs, leave a blank line before and after each list.

## Cards

To send readers to other pages, such as from your home page, use link cards. `<CardGrid>` puts them side by side:

```markdown
<CardGrid>
<LinkCard title="Configuration" description="Every setting in docfuse.toml." href="03-configuration.md" />
<LinkCard title="Styling" description="Change how your site looks." href="04-styling.md" />
</CardGrid>
```

<CardGrid>
<LinkCard title="Configuration" description="Every setting in docfuse.toml." href="03-configuration.md" />
<LinkCard title="Styling" description="Change how your site looks." href="04-styling.md" />
</CardGrid>

The description is optional. As with other links, use the page's Markdown file.

For a card with your own Markdown in it, use `<Card>`. Leave a blank line after `<Card>` and before `</Card>`:

```markdown
<Card title="Before you start">

Install docfuse with **Homebrew** or the install script.

</Card>
```

<Card title="Before you start">

Install docfuse with **Homebrew** or the install script.

</Card>

## Badges

To label something as new or in beta, use a badge. It can go in a sentence, a heading, a list or a table:

```markdown
Offline search <Badge text="New" variant="tip" /> works on every page.
```

Offline search <Badge text="New" variant="tip" /> works on every page.

Choose a color with `variant`. Without one, it's your site's accent color, `default`:

<Badge text="default" /> <Badge text="note" variant="note" /> <Badge text="tip" variant="tip" /> <Badge text="caution" variant="caution" /> <Badge text="danger" variant="danger" /> <Badge text="success" variant="success" />

A badge in a heading isn't part of the heading's link, and isn't shown in the table of contents.

To put one after a page's name in the sidebar, add it to the front matter:

```markdown title="docs/02-guides/01-setup.md" {3-4}
---
title: Setup
badge: New
badge_variant: tip
---
```

## HTML

HTML in a page is published as you wrote it, so only build docs from people you trust.

## Diagrams

To draw a diagram, write it in [Mermaid](https://mermaid.js.org) in a `mermaid` code block:

````markdown
```mermaid
flowchart LR
  A[Markdown] --> B(docfuse build) --> C[Your site]
```
````

```mermaid
flowchart LR
  A[Markdown] --> B(docfuse build) --> C[Your site]
```

Diagrams follow the reader's light or dark setting. If there's a mistake in one, its code is shown instead, and the browser's console says what's wrong.

Mermaid is a big script, so only pages with a diagram load it. It comes from a public server, jsDelivr. To use your own copy, put [`mermaid.min.js`](https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.min.js) at the top of your docs folder.

## Math

To write a formula in a sentence, put its [LaTeX](https://katex.org/docs/supported.html) between `$` signs. For one on its own, use `$$`:

```markdown
A circle with the radius $r$ has an area of $\pi r^2$.

$$
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
$$
```

A circle with the radius $r$ has an area of $\pi r^2$.

$$
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
$$

Put `$$` at the start and end of a line, with no blank lines in between. You can also use a `math` code block. This is how GitHub writes formulas too.

Prices such as $5 and $10 and names such as $HOME stay as they are, because a formula has no space just inside its `$` signs, and no letter or number just outside them. If something else is drawn as a formula, put a `\` before its `$`, or put it between backticks. In a table, write `\|` for a `|` in a formula.

If there's a mistake in a formula, its LaTeX is shown instead, and the browser's console says what's wrong.

Formulas are drawn by [KaTeX](https://katex.org), and only pages with one load it. Like Mermaid, it comes from jsDelivr. To use your own copy, add a folder called `katex` to the top of your docs folder. Put `katex.min.js`, `katex.min.css` and the `fonts` folder from [KaTeX's download](https://github.com/KaTeX/KaTeX/releases) in it. Leave out its `README.md`, which would become a page.

## Links

Link to another page's Markdown file. Start from the file you're in:

```markdown title="docs/02-guides/02-first-steps.md"
[Setup](01-setup.md)
[A page in another folder](../02-guides/01-setup.md)
[A heading](01-setup.md#before-you-start)
```

Docfuse changes each link to the page's address, so it works both on your site and where you keep your files, such as GitHub. You can also link to the address itself, such as `../guides/setup.html`.

A heading's link is its text in lowercase, with dashes for spaces. To get it from your site, point at the heading and use the `#` beside it.

If a link or an image goes to a page, heading or file that isn't in your site, the build stops and lists it. Links to other sites aren't checked. To turn this off, such as when something else adds pages to your site, set `check_links` to `false` in [`docfuse.toml`](03-configuration.md).

## Table of contents

On wide screens, each page lists its `##` and `###` headings on the right and marks the one being read. A page without any has no list. To hide it on a page that does, add `toc: false` to the front matter.

## Search

Every site has search, over all your pages and their headings. Open it with the button in the sidebar, `/` or Ctrl+K (Cmd+K on a Mac).

It runs in the reader's browser and doesn't use any other service. `docfuse build` writes what it looks through to `search.json`.

A page's `description` is searched too, and shown under its name in the results.

To leave a page out, add `search: false` to its front matter. The page is still in the sidebar, and other search engines can still find it.

## Markdown for AI tools

Each page has a button that copies it as Markdown, for pasting into an AI tool. The Markdown is also on your site, at the page's address with `.md` in place of `.html`, such as `/guides/setup.md`. There's a link to it at the bottom of the page.

It's what you wrote, without the front matter, so HTML comments are in it too. Links to other pages go to their Markdown.

To help AI tools find these, list them in an [`llms.txt`](#llmstxt).

## Images and other files

Anything in your docs folder that isn't Markdown is copied to the site as it is. For an image at `docs/images/logo.png`, a page in the main docs folder would use:

```markdown
![Our logo](images/logo.png)
```

If a picture is bigger than it's shown, readers can click it to see it larger. Pictures inside links aren't changed. To turn this off for one picture, write it as HTML:

```html
<img class="no-zoom" src="images/logo.png" alt="Our logo" />
```

## Favicon

To give your site an icon in browser tabs, add `favicon.svg`, `favicon.png` or `favicon.ico` to the top of your docs folder. If you add more than one, browsers use the SVG if they can.

## 404 page

To choose what people see at an address that doesn't exist, add a file called `404.md` to your docs folder:

```markdown title="docs/404.md"
---
title: Page not found
---

# Page not found

Try the list of pages, or go back to the home page.
```

It has the sidebar like any other page, but isn't listed in it. GitHub Pages and most other hosts show it on their own, and so do `docfuse dev` and `docfuse serve`.

It can appear at any address, so link to Markdown files as usual, and start the address of an image with `/` and your site's path, such as `/my-docs/images/lost.png`.

## llms.txt

[`llms.txt`](https://llmstxt.org) is a file that tells AI tools what's in your docs. To have one, write it and put it at the top of your docs folder. It's copied as it is, so it's at `/llms.txt` on your site, and so is `llms-full.txt` if you add that. For an example, see [the one for these docs](../llms.txt).

## Link cards

When someone shares a page in a chat app or on social media, the app shows a card with the page's title and description. To add a picture, put it in your docs folder and set `image` to its path from there:

```markdown title="docs/02-guides/01-setup.md" {4}
---
title: Setup
description: Get everything ready.
image: images/setup-card.png
---
```

You can also use a full address, such as `https://example.com/card.png`. Use a PNG or JPEG, as many apps don't show SVGs. 1200 by 630 pixels suits most of them.

To use one picture for every page without its own, set `image` in `docfuse.toml`.

Pictures from your docs folder need `url` to be set in [`docfuse.toml`](03-configuration.md), because apps only load them from a full address.
