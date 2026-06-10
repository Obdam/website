# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

As a start, read the DEVELOPMENT_GUIDELINES.md file first. This is your development constitution.

This is a personal website built with Hugo (static site generator) using a custom theme called `obdamTheme`. The site is deployed to GitHub Pages via GitHub Actions on pushes to the `master` branch.

- **Base URL**: https://cas.obdam.xyz/
- **Hugo Version**: 0.163.0 (extended)
- **Theme**: obdamTheme (custom-built)
- **Deployment**: GitHub Pages via GitHub Actions workflow

## Development Commands

### Building and Running Locally

```bash
# Start Hugo development server with live reload
hugo server

# Build the site (output goes to ./public directory)
hugo

# Build for production with minification and garbage collection
hugo --gc --minify
```

### Content Management

```bash
# Create a new blog post in the articles section
hugo new content/articles/post-name/index.md

# Create a new page
hugo new content/page-name.md
```

## Architecture

### Directory Structure

```
.
├── config.toml              # Main Hugo configuration
├── content/                 # All content files (markdown)
│   ├── _index.md           # Homepage content
│   ├── about.md            # About page
│   └── articles/           # Blog posts
│       ├── _index.md
│       └── */index.md      # Individual posts with page bundles
├── themes/obdamTheme/      # Custom theme
│   ├── assets/
│   │   ├── css/            # Theme stylesheets (base.css, layout.css, components.css)
│   │   └── js/             # Theme scripts (theme_toggle.js)
│   ├── layouts/
│   │   ├── _default/       # Base templates (baseof.html, single.html, list.html, etc.)
│   │   ├── articles/       # Article-specific layouts
│   │   └── partials/       # Reusable components (head.html, header.html, footer.html)
│   └── static/
│       └── fonts/          # Custom fonts (Inter, Noto Sans Mono)
├── layouts/                # Project-level layout overrides
├── static/                 # Static assets copied to output
└── public/                 # Generated site (git-ignored, deployed via Actions)
```

### Theme Architecture

The custom theme (`obdamTheme`) is structured around:

1. **Base Template**: `layouts/_default/baseof.html` defines the HTML structure and includes partials for head, header, footer, and theme_toggle.js script
2. **Partials**: Modular components in `layouts/partials/` for head (meta tags, SEO, favicons, inline theme script), header (navigation, logo, theme toggle), footer (copyright, social links), and list items
3. **Content Types**: Different layouts for homepage, single pages, article posts, list pages, and taxonomy pages
4. **Styling**: Modular CSS in `assets/css/` (base.css, layout.css, components.css) processed through Hugo Pipes: concatenated, minified, and inlined into `<head>` (no render-blocking stylesheet request)
5. **Theme Toggle**: Class-based dark/light mode with inline script in `<head>` for flash-free loading, an accessible `<button>` toggle (revealed by JS), localStorage persistence, and a `prefers-color-scheme` CSS fallback for no-JS visitors

### Styling System

The theme uses CSS custom properties with:
- Light theme as default (variables defined in `:root`)
- Dark theme activated via `:root.dark-theme` class (no media queries)
- Inline script in `<head>` detects OS preference or saved preference before CSS loads
- Manual theme switching via checkbox toggle with inline SVG icons (moon/sun)
- Refined transitions using custom cubic-bezier easing (`--transition-fast`, `--transition-normal`, `--transition-slow`)
- Single primary accent: `--primary-color` (#2c29cc), consumed everywhere through the theme-aware `--accent-color`/`--accent-color-light` tokens (dark mode swaps in a lighter ramp, #7a85f5/#9aa3f8, for contrast)
- Dark mode uses softer greys (`--grey-darker`: #1a1a1a, `--grey-dark`: #252525)
- Custom fonts: Inter (main), Noto Sans Mono (headings/mono)
- Responsive design with max-width: 40rem, centered layout

### Content Organization

- Blog posts use **page bundles** (content/articles/post-name/index.md) to keep post content and assets together
- Front matter includes: title, description, date, lastmod, tags, image, draft status
- The `image` field is used for Open Graph/Twitter Card link previews (place image in same folder, reference by filename)
- Articles support tags taxonomy for categorization
- Images and resources can be placed alongside index.md in the same directory

## Deployment

The site automatically deploys to GitHub Pages when changes are pushed to `master` branch:

1. GitHub Actions workflow (`.github/workflows/hugo.yaml`) triggers on push to master
2. Workflow installs Hugo CLI (extended version 0.163.0)
3. Builds the site with `hugo --gc --minify`
4. Deploys to GitHub Pages from the `./public` directory

**Important**: The workflow uses Hugo extended version 0.163.0. When updating Hugo version, update both locally and in the workflow file.

## Configuration Notes

- Site configuration is in `config.toml` (TOML format)
- Syntax highlighting uses `github-dark` style with line numbers enabled
- Taxonomies: tags and categories are enabled
- Section pages menu is automatically generated from content sections
- SEO meta tags, Open Graph, and Twitter Cards are configured in head.html partial
- Canonical URLs, sitemap, and favicon support included
