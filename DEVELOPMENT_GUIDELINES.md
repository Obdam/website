# Development Guidelines for https://cas.obdam.xyz/

These are the rules for working on this website, for people and for AI assistants. Where it helps, a rule is followed by the reason behind it.

## About the Site

This is the personal website and blog of a developer from the Netherlands. The tone is technical and opinionated: think Hacker News with a European, Dutch perspective.

It is built with Hugo and a custom theme, to stay in control, to learn, and to follow web standards.

## Principles

- **Keep it simple.** Do one thing well, and prefer small pieces that work together.
- **Make it readable for people.** Someone who has not seen the code before should be able to follow it.
- **Reuse.** Build an element once, and use it everywhere.
- **HTML and CSS first.** The content must work without JavaScript.
- **Avoid dependencies**, unless they are clearly worth it.
- **Leaving Hugo stays possible.** See [Hugo](#hugo).
- **Respect slow connections.** Pages stay small, and load nothing from other sites.

## Way of Working

Run `make` to see all commands.

### One Change at a Time

- A commit holds one change, together with its check and its documentation.
- The site must work after every commit.
- The message says what changed and why. The code already shows how.

### AI Assistants

- Prepare one change, explain it, and suggest a commit message. Then wait: Cas reviews and commits.
- Never stage, commit, pull, push or resolve conflicts. Reading the history, branches and changes is fine.
- Say what was tested, what was not, and what is still wrong.
- Ask before changing texts, the design, or anything that is hard to undo.

### Checking a Change

Always run `make check`. For a visible change, also test:

- [ ] all four combinations of theme (dark, light) and palette (Ocean, Forest)
- [ ] a screen of 320px wide
- [ ] the keyboard: everything reachable, in a logical order, with a visible focus ring
- [ ] the page without JavaScript
- [ ] accessibility, with axe

Lighthouse must score 100 for accessibility, SEO and best practices, and at least 90 for performance. Run it with `make lighthouse`. Pull requests and deployments fail below that.

A new kind of mistake deserves a new check in `tests/check_site.py`. A new type of page belongs in `lighthouserc.json`.

## Code Style

- Write names in full: `--font-size-small`, not `--font-size-sm`.
- Use hyphens in CSS class names, and underscores in file names. Names that Hugo or another tool prescribes are the exception.
- Comments explain why, never what. If the code needs an explanation of what it does, improve the code first.
- Do not repeat yourself, but do not build a framework for two buttons either.

## Hugo

Use Hugo's own features where they are the logical choice, but keep the content independent of them:

- Content is plain Markdown with front matter, without shortcodes.
- CSS, icons and JavaScript are ordinary files that work anywhere.
- Discuss a feature first if it would be hard to move to another generator. The only exception so far is `{.timeline}` in `about.md`.

### Templates

- `baseof.html` holds the structure of every page. Other templates only fill in `main`.
- Each partial in `_partials/` does one thing. Reusable parts, such as `article_card.html`, receive only the values they need through a `dict`. Parts of the page itself, such as the head and header, receive the whole page.
- Keep logic in templates to a minimum. Put values in front matter or `config.toml`.
- Stop the build with `errorf` when something is missing, instead of publishing a broken page.

### Content

- Start an article with `make article name=my_article`. Text and images live together in one folder.
- Use tags consistently. They are the only taxonomy.
- For a tag with brackets, keep the brackets in the folder name: `content/tags/data-build-tool-(dbt)/`. Otherwise Hugo creates a second tag.
- When an address changes, add the old one to `aliases`.

### Dates, Times and Units

- Write dates as `YYYY-MM-DD` and times on the 24-hour clock, such as `2026-01-15 13:00`.
- Use the metric system.

### Images

- Only use images that we made or are allowed to use. Do not load images from other sites.
- Describe every image. A decorative image gets an empty description: `alt=""`.
- Hugo makes WebP versions of up to 1600px, and never enlarges an image. SVG files stay as they are.
- `image` and `image_description` in the front matter set the preview of a shared link.
- Diagrams need a background of their own, because the page can be dark or light.

## HTML

- Use the element that fits the meaning: `<article>`, `<nav>`, `<button>` for actions, `<a>` for navigation.
- One `<h1>` per page, and no skipped heading levels.
- Link to the final address of a page, with a slash at the end.
- Tables are for data only, with `<thead>`, `<tbody>` and `scope`.
- Form fields have a `<label>` with a `for` attribute.

## CSS

| File | Contents |
|------|----------|
| `base.css` | Fonts, variables, and the style of plain HTML elements |
| `layout.css` | Structure of the page and spacing of long texts |
| `components.css` | Everything with a class of its own, such as cards and navigation |
| `code_block.css` | Code blocks, only loaded by articles |

- Plain CSS, without a preprocessor. Hugo joins and minifies the files, and puts them in the page itself, so nothing has to load before it is drawn.
- Use the variables from `base.css` instead of fixed values.
- Name a class after what it shows: `.article-card`, not `.blue-box`.
- Avoid long selectors.
- Start with the small screen. From 48em (768px) the text is larger.
- Animate colour, `transform` and `opacity`, not sizes or positions.

### Browsers

Use features that all major browsers have supported for about 2.5 years ("Baseline Widely available"). In older browsers the content must stay readable, even if the design is gone.

### Colours

- A colour has a name (`--yale-blue`) and a purpose (`--accent-color`). Only use the purpose in components.
- `light-dark(<light>, <dark>)` holds the value for both themes. A palette sets only the four `--accent-…` variables.
- Dark with Ocean is the default, whatever the system of the visitor prefers.
- Use soft white and near-black instead of pure white and black, to reduce glare.
- Do not change the font weight between themes. Letters would change width, and the text would move.

## JavaScript

Use HTML and CSS first. Use JavaScript only when they cannot do the job, or when doing it without JavaScript takes a workaround that is harder to understand or less accessible.

There are two scripts:

- `theme_script.html` applies the saved theme and palette before the page is drawn. It is part of the page, because a separate file would first show the default theme.
- `toggles.js` handles the theme and palette buttons, because HTML and CSS cannot remember a choice between pages.

When adding JavaScript:

- Write plain, modern JavaScript, without a framework.
- Load it with `type="module"`. It then waits for the page, and its variables stay private.
- Expect that a browser may refuse to store something.
- Hide controls that need JavaScript when it is off, with `@media (scripting: none)`.
- Use `const`, or `let` when a value changes, and `===`.

## Icons

Icons are SVG files in `assets/icons/`. They become part of the page, so they need no extra download and follow the text colour.

To add one:

1. Take an icon from [Font Awesome Free](https://fontawesome.com/search?o=r&m=free) or a similar set, and check its licence.
2. Save it as `assets/icons/<name>.svg`, with only `xmlns` and `viewBox` on the `<svg>` element.
3. Set `fill="currentColor"` on the `<path>` element.
4. Use it in a template. `class` is optional:

```go-html-template
{{ partial "icon.html" (dict "name" "calendar" "class" "article-metadata-icon") }}
```

`icon.html` hides icons from screen readers. If an icon is the only content of a link or button, describe that link or button with `aria-label`.

## Accessibility

The site follows WCAG 2.1 AA.

- **Contrast:** at least 4.5:1 for text, and 3:1 for large text, icons and borders that carry meaning. This applies to all four theme and palette combinations.
- **Focus:** never remove the focus ring without a replacement.
- **Links:** the text makes sense on its own. No "click here".
- **Motion:** respect `prefers-reduced-motion`.
- **Zoom:** the page still works at 200% text size.
- **High contrast:** in forced colours, everything with a meaning stays visible.

Automatic tools find only part of the problems. Try a screen reader now and then, such as VoiceOver or NVDA.

## Typography

Background for design choices, with the values this site uses.

| Topic | Good range | This site |
|-------|------------|-----------|
| Characters per line | 45–75, never above 80 | About 72 on desktop, 53 on a phone |
| Line height of text | 1.4–1.6 | 1.6 |
| Line height of headings | 1.1–1.3 | 1.2 |
| Text size | At least 16px | 16px on a phone, 20px on larger screens |
| Letter spacing of large headings | -0.01em to -0.02em | -0.02em |

- Sizes follow the minor third scale: every step is 1.2 times the previous one. Use the `--font-size-…` variables.
- Spacing follows steps of 0.25rem. Use the `--space-…` variables.
- Use `rem`, so the text follows the preferred size of the visitor.
- Align text to the left. Justified text leaves uneven gaps.
- Inter is for text, and Noto Sans Mono for headings, code and details such as dates. A site in only monospace is tiring to read.

## Search Engines

- Every page has its own title and description. Keep a title under 60 characters and a description under 160.
- Open Graph tags describe a shared link. X reads them too, so it only needs `twitter:card`.
- `structured_data.html` describes the homepage (`WebSite`), About (`ProfilePage`) and articles (`BlogPosting`).
- An article that also appears elsewhere keeps this site as its canonical address, and mentions where it was first published.
- The feed only contains articles.
- IndexNow tells Bing and others about the pages after every deployment.

### No Use for AI

The content is not for AI: not for training, not for search, and not for answers.

- `robots.txt` refuses every crawler by default. Only search engines and link previews are named as exceptions. Check that a new exception is not used for AI.
- Keep the settings that refuse AI use: `Content-Signal` in `robots.txt`, and the two `Bingbot` tags in `search_metadata.html`.
- Google's setting is not in the code. It is in Search Console, under Settings > Search generative AI.
- This is a request. Crawlers that ignore it cannot be stopped on GitHub Pages.

## Performance

| Measure | Target |
|---------|--------|
| Largest Contentful Paint | Under 2.5 seconds |
| Interaction to Next Paint | Under 200 milliseconds |
| Cumulative Layout Shift | Under 0.1 |

- Give images a width and height, so the text does not jump.
- The first image on a page loads right away, and the others only when needed.
- Fonts come from this site, and are loaded early. The files are reduced to what the site uses: Inter has the weights 400 to 700, and Noto Sans Mono only 400.
