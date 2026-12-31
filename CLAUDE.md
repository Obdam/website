# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

As a start, read the DEVELOPMENT_GUIDELINES.md file first. This is your development constitution. It holds the rules; this file describes how the project is built.

This is a personal website built with Hugo (static site generator) using a custom theme called `obdamTheme`. The site is deployed to GitHub Pages via GitHub Actions on pushes to the `master` branch.

- **Base URL**: https://cas.obdam.xyz/
- **Hugo Version**: see `.github/Dockerfile`
- **Theme**: obdamTheme (custom-built)
- **Deployment**: GitHub Pages via GitHub Actions workflow

## Development Commands

Run `make` to list all commands. The most important ones:

```bash
make serve                    # Run the site locally, including drafts
make check                    # Build the site and look for mistakes
make lighthouse               # Build the site and test it with Lighthouse
make article name=my_article  # Start a new article
```

## Architecture

### Directory Structure

```
.
├── config.toml              # Main Hugo configuration
├── archetypes/             # Templates for new content
├── content/                 # All content files (markdown)
│   ├── _index.md           # Homepage content
│   ├── about.md            # About page
│   └── articles/           # Blog posts
│       ├── _index.md
│       └── */index.md      # Individual posts with page bundles
├── themes/obdamTheme/      # Custom theme
│   ├── assets/
│   │   ├── css/            # Theme stylesheets (base.css, layout.css, components.css, and code_block.css for articles)
│   │   ├── icons/          # One SVG file per icon, used through _partials/icon.html
│   │   └── js/             # Theme and palette buttons (toggles.js)
│   ├── layouts/
│   │   ├── baseof.html     # HTML structure shared by every page
│   │   ├── home.html       # Homepage
│   │   ├── page.html       # Single page, such as About
│   │   ├── section.html    # List of articles
│   │   ├── taxonomy.html   # List of all tags
│   │   ├── term.html       # Articles with one tag
│   │   ├── articles/       # Article-specific layouts
│   │   ├── _markup/        # How Markdown links and images become HTML
│   │   └── _partials/      # Reusable components (head.html, header.html, footer.html)
│   └── static/
│       ├── favicon/        # Monogram
│       ├── fonts/          # Custom fonts (Inter, Noto Sans Mono)
│       └── robots.txt      # Which crawlers are welcome
├── Makefile                # All commands for working on the site
├── tests/check_site.py     # Checks for the built site
├── lighthouserc.json       # Pages and minimum scores for Lighthouse
├── .github/                # Workflow, Dependabot and the Hugo version
└── public/                 # Generated site (git-ignored, deployed via Actions)
```

### Theme Architecture

The custom theme (`obdamTheme`) is structured around:

1. **Base Template**: `layouts/baseof.html` defines the HTML structure and includes partials for head, header, footer, and the toggles.js script
2. **Partials**: Modular components in `layouts/_partials/` for the head (`head.html` calls `security_policy.html`, `theme_script.html`, `search_metadata.html`, `structured_data.html`, `feeds.html` and `styles.html`), header (navigation, logo, theme toggle), footer (copyright, social links), icons, and the article list with its cards
3. **Content Types**: Different layouts for homepage, single pages, article posts, list pages, and taxonomy pages
4. **Styling**: Modular CSS in `assets/css/` (base.css, layout.css, components.css) processed through Hugo Pipes: concatenated, minified, and inlined into `<head>` (no render-blocking stylesheet request)
5. **Theme Toggle**: Class-based dark/light mode with inline script in `<head>` for flash-free loading, an accessible `<button>` toggle, and localStorage persistence; no-JS visitors get the site default (dark + Ocean), and CSS (`@media (scripting: none)`) hides both toggle buttons

### Styling System

The theme uses CSS custom properties with:
- Dark theme + Ocean palette as the site default (dark Ocean values defined in `:root`; no OS-preference media queries)
- Light theme activated via the `:root.light-theme` class, which only changes `color-scheme`; the `dark-theme` class remains as a JS state marker for the toggle icon swap
- Inline script in `<head>` applies saved preferences before CSS loads, falling back to the dark + Ocean default
- Manual theme switching via button toggles (theme + palette) with inline SVG icons (moon/sun)
- Refined transitions using custom cubic-bezier easing (`--transition-fast`, `--transition-normal`, `--transition-slow`)
- Two switchable accent palettes over shared neutrals (platinum `#f5f7fa` / near-black `#0d0d0d`): **Ocean** (default: main yale-blue `#2b4162` light / sky-blue `#8ab4e8` dark, secondary gold `#ffc145`) and **Forest** (main fern `#537a5a` light / fern-light `#8fbc95` dark, secondary walnut `#593e2a` / tan `#c9a27a`), switched via a `palette-forest` class on `:root` (absent = Ocean) and persisted in `localStorage.palette`; each palette's secondary hue appears only in hover states, text selection, and tag-pill fills
- Two variable layers in base.css: named colours (`--yale-blue`, `--fern`, …) → semantic variables (`--text-color`, `--accent-color`, `--accent-hover`, `--accent-secondary`, …) that hold both themes in one `light-dark(<light>, <dark>)`; a palette only sets the four `--accent-…` variables; components consume only semantic variables; flat 1px borders instead of card/pill shadows; all pairs WCAG AA in all four palette × theme combos
- Custom fonts: Inter (main), Noto Sans Mono (headings/mono)
- Responsive design with max-width: 40rem, centered layout

### Content Organization

- Blog posts use **page bundles** (content/articles/post_name/index.md) to keep post content and assets together
- Front matter includes: title, description, date, lastmod, tags, image, image_description, draft status
- The `image` field sets the link preview and the image for search engines; `image_description` describes it for people who cannot see it (place the image in the same folder, reference by filename; `_partials/article_image.html` resizes it)
- Articles support tags taxonomy for categorization
- Images and resources can be placed alongside index.md in the same directory

## Deployment

The workflow in `.github/workflows/website.yaml` runs on every pull request and on every push to `master`:

1. **Build and check**: installs Hugo, builds the site (warnings are errors), runs `tests/check_site.py` and tests the pages in `lighthouserc.json` with Lighthouse
2. **Deploy**: publishes the site to GitHub Pages, only from `master` and only when the checks pass
3. **Notify**: sends the addresses of all pages to Bing and other search engines through IndexNow

The workflow runs Hugo from its official container image. The version is set in `.github/Dockerfile`, and Dependabot proposes updates for it and for the GitHub Actions once a month.

## Configuration Notes

- Site configuration is in `config.toml` (TOML format)
- Syntax highlighting uses the `github-dark` colours in `code_block.css`, loaded only on articles, with line numbers enabled
- Taxonomies: only tags are enabled
- Navigation (`menus.main`), author details (`params.author`) and social links (`params.social`) are set in `config.toml`
- SEO meta tags, Open Graph, and Twitter Cards are set in `_partials/search_metadata.html`
- Canonical URLs, sitemap, and favicon support included
