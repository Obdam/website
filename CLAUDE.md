# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

As a start, read the DEVELOPMENT_GUIDELINES.md file first. This is your development constitution.

This is a personal website built with Hugo (static site generator) using a custom theme called `obdamTheme`. The site is deployed to GitHub Pages via GitHub Actions on pushes to the `master` branch.

- **Base URL**: https://cas.obdam.xyz/
- **Hugo Version**: 0.153.1 (extended)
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
│   ├── layouts/
│   │   ├── _default/       # Base templates (baseof.html, single.html, list.html, etc.)
│   │   ├── articles/       # Article-specific layouts
│   │   └── partials/       # Reusable components (head.html, header.html, footer.html)
│   └── static/
│       ├── css/            # Theme stylesheet (stylesheet.css)
│       ├── js/             # Theme scripts (theme_toggle.js)
│       ├── fonts/          # Custom fonts (Inter, Noto Sans Mono)
│       └── font_awesome/   # Font Awesome icons
├── layouts/                # Project-level layout overrides
├── static/                 # Static assets copied to output
└── public/                 # Generated site (git-ignored, deployed via Actions)
```

### Theme Architecture

The custom theme (`obdamTheme`) is structured around:

1. **Base Template**: `layouts/_default/baseof.html` defines the HTML structure and includes partials for head, header, footer, and theme_toggle.js script
2. **Partials**: Modular components in `layouts/partials/` for head (meta tags, SEO, favicons), header (navigation, logo, theme toggle), footer (copyright, social links), and list items
3. **Content Types**: Different layouts for homepage, single pages, article posts, list pages, and taxonomy pages
4. **Styling**: CSS custom properties for theming in `static/css/stylesheet.css` with light/dark mode support via CSS variables and JavaScript toggle
5. **Theme Toggle**: JavaScript-based dark/light mode switcher (`theme_toggle.js`) that respects OS preferences and stores user preference in localStorage

### Styling System

The theme uses CSS custom properties with:
- Light theme as default
- Dark theme activated via `@media (prefers-color-scheme: dark)` or `.dark-theme` class
- Manual theme switching via checkbox toggle with Font Awesome icons (moon/sun)
- Smooth transitions for theme changes (0.3s ease)
- Primary colors: `--primary-color` (#2c29cc), `--secondary-color` (#3043EC)
- Custom fonts: Inter (main), Noto Sans Mono (headings/mono)
- Responsive design with max-width: 40rem, centered layout

### Content Organization

- Blog posts use **page bundles** (content/articles/post-name/index.md) to keep post content and assets together
- Front matter includes: title, description, date, lastmod, tags, draft status
- Articles support tags taxonomy for categorization
- Images and resources can be placed alongside index.md in the same directory

## Deployment

The site automatically deploys to GitHub Pages when changes are pushed to `master` branch:

1. GitHub Actions workflow (`.github/workflows/hugo.yaml`) triggers on push to master
2. Workflow installs Hugo CLI (extended version 0.153.1)
3. Builds the site with `hugo --gc --minify`
4. Deploys to GitHub Pages from the `./public` directory

**Important**: The workflow uses Hugo extended version 0.153.1. When updating Hugo version, update both locally and in the workflow file.

## Configuration Notes

- Site configuration is in `config.toml` (TOML format)
- Syntax highlighting uses `github-dark` style with line numbers enabled
- Taxonomies: tags and categories are enabled
- Section pages menu is automatically generated from content sections
- SEO meta tags, Open Graph, and Twitter Cards are configured in head.html partial
- Canonical URLs, sitemap, and favicon support included
