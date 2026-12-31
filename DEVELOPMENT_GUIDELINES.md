# Development Guidelines for https://cas.obdam.xyz/

## Project Overview

This is a personal website and blog for a developer from the Netherlands. The tone is technical and opinionated—think Hacker News sensibility with a European/Dutch perspective. The site is built with Hugo using a custom theme, prioritising control, learning, and adherence to web standards.

## Philosophy

- Follow the Unix philosophy: do one thing well, prefer composability, keep things simple and transparent.
- Avoid dependencies unless they provide substantial value.
- Prefer progressive enhancement: core content must work without JavaScript.
- Optimise for readers on slow connections and old devices.

## Technology Stack

- **Static site generator**: Hugo
- **Templating**: Go templates (Hugo's native templating)
- **Styling**: Plain CSS (no preprocessors unless complexity demands it)
- **JavaScript**: Minimal, only where CSS cannot solve the problem
- **Build output**: Static HTML, CSS, JS served from `/public`

## Hugo Conventions

### Templates

- Use partials for reusable components (`layouts/_partials/`).
- Pass explicit context to partials using `dict` rather than the full page context.
- Keep logic minimal in templates; derive values in frontmatter or data files where possible.
- Use `baseof.html` as the single layout foundation; extend with `block` definitions.

### Content Organisation

- Use page bundles for posts with associated assets:
```
  content/posts/my-post/
  ├── index.md
  ├── cover.jpg
  └── diagram.svg
```
- Define archetypes in `archetypes/` for consistent frontmatter across content types.
- Use tags consistently. They are the only taxonomy, defined in `config.toml`.

### Dates, Times and Units

- Write dates as `YYYY-MM-DD` and times on the 24-hour clock, such as `2026-01-15 13:00`.
- Use the metric system.

### Asset Pipeline

- Process assets through Hugo Pipes:
```go-html-template
  {{ $css := resources.Get "css/main.css" | minify | fingerprint }}
  <link rel="stylesheet" href="{{ $css.RelPermalink }}">
```
- Always fingerprint production assets for cache busting.
- Use Hugo's image processing for responsive images:
```go-html-template
  {{ $img := .Resources.GetMatch "cover.*" }}
  {{ $small := $img.Resize "400x webp" }}
  {{ $large := $img.Resize "800x webp" }}
  <img 
    src="{{ $large.RelPermalink }}" 
    srcset="{{ $small.RelPermalink }} 400w, {{ $large.RelPermalink }} 800w"
    sizes="(max-width: 600px) 400px, 800px"
    alt="{{ .Params.cover_alt }}"
    loading="lazy"
  >
```

### Build Commands

- Development: `hugo server --buildDrafts --buildFuture`
- Production: `hugo --minify`
- Diagnostics: `hugo --templateMetrics --templateMetricsHints`

## HTML Standards

- Use semantic HTML5 elements: `<header>`, `<main>`, `<article>`, `<section>`, `<aside>`, `<nav>`, `<footer>`.
- One `<h1>` per page, representing the page's primary topic.
- Maintain logical heading hierarchy (no skipping levels).
- Use `<button>` for actions, `<a>` for navigation.
- Forms must have associated `<label>` elements (use `for` attribute, not implicit wrapping).
- Tables are for tabular data only; include `<thead>`, `<tbody>`, and `scope` attributes on headers.

## Typography and Readability Standards

These standards are based on research from Baymard Institute, WCAG guidelines, and established typographic best practices.

### Line Length (Measure)

- **Optimal range**: 45–75 characters per line for body text.
- Use `ch` units for content containers: `max-width: 65ch` is a safe default.
- Narrower measure (45–55ch) suits mobile; wider (65–75ch) suits desktop.
- Never exceed 80 characters; readability drops significantly beyond this.

### Line Height (Leading)

- **Body text**: 1.4–1.6 (unitless). Use `1.5` as a sensible default.
- **Headings**: 1.1–1.3 (tighter leading for large text).
- **Small text** (captions, metadata): 1.4–1.5.
- Scale line height inversely with font size: larger text needs less leading.

### Font Size

- **Minimum body text**: 16px (1rem). This is a WCAG accessibility baseline.
- Use a responsive scale: slightly smaller on mobile (16px), larger on desktop (18–20px).
- Define sizes using `rem` units to respect user preferences.

### Type Scale (Modular Scale)

Use a consistent ratio for heading sizes. Recommended scales:

| Scale Name     | Ratio  | Use Case                     |
|----------------|--------|------------------------------|
| Minor Second   | 1.067  | Dense interfaces             |
| Major Second   | 1.125  | Compact, technical content   |
| Minor Third    | 1.2    | General purpose (default)    |
| Major Third    | 1.25   | Blogs, editorial             |
| Perfect Fourth | 1.333  | Marketing, large displays    |

Example using Minor Third (1.2):
```css
--scale-ratio: 1.2;
--font-size-small: calc(1rem / var(--scale-ratio));        /* ~0.833rem */
--font-size-base: 1rem;                                  /* 16px */
--font-size-large: calc(1rem * var(--scale-ratio));        /* ~1.2rem */
--font-size-extra-large: calc(1rem * var(--scale-ratio) * var(--scale-ratio)); /* ~1.44rem */
/* Continue pattern for h1–h6 */
```

### Paragraph Spacing

- Space between paragraphs should approximate line height (creates visual "paragraph").
- Use `margin-block: 1em` or `margin-block: 1.5rem` for consistent vertical rhythm.
- First paragraph after heading: consider reducing or removing top margin.

### Letter Spacing (Tracking)

- **Body text**: Leave at default (0) or very slightly positive (0.01em).
- **Headings**: Slightly negative for large sizes (-0.01em to -0.02em).
- **All caps/small caps**: Add positive tracking (+0.05em to +0.1em).
- Never track body text negatively; it harms readability.

### Text Alignment

- **Left-aligned** (ragged right) is optimal for readability.
- Avoid justified text on the web—it creates uneven word spacing ("rivers").
- Centered text only for short headings or decorative elements, never for body copy.

### Vertical Rhythm

- Establish a baseline unit (e.g., `0.25rem` or `4px`).
- All vertical spacing should be multiples of this unit.
- Margins, padding, and line heights should align to the rhythm.

### Contrast Requirements (WCAG 2.1 AA)

- **Normal text** (under 18px or under 14px bold): minimum 4.5:1 contrast ratio.
- **Large text** (18px+ or 14px+ bold): minimum 3:1 contrast ratio.
- **UI components and graphical objects**: minimum 3:1 contrast ratio.

### Reading-Optimised Prose Class

For long-form content (articles, blog posts), apply these combined settings:
```css
.prose {
  max-width: 65ch;
  line-height: 1.6;
  font-size: 1rem;
  letter-spacing: 0.01em;
  word-spacing: 0.05em;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
```

### Dark Mode Considerations

- Dark mode is the site default. Each colour holds both themes in one `light-dark(<light>, <dark>)`, and the `light-theme` class switches `color-scheme`, instead of `@media (prefers-color-scheme)`. This avoids a flash on page load.
- An inline script in `<head>` applies the theme class before CSS loads, checking localStorage first, then falling back to the dark default.
- Counter the "light text appears heavier" effect with colour, not font-weight: use soft off-white text (e.g., #e8e8e8) instead of pure white. Changing font-weight alters glyph widths in variable fonts and reflows text when switching themes.
- Use softer dark greys (#1a1a1a) rather than pure black for reduced eye strain.
- Ensure contrast ratios remain compliant in both themes.

## CSS Standards

### Architecture

- Organise stylesheets by concern:
```
  assets/css/
  ├── base.css        /* variables, fonts, resets, typography */
  ├── layout.css      /* page structure, containers, spacing */
  └── components.css  /* navigation, cards, blog elements */
```
- CSS is processed through Hugo Pipes: concatenated, minified, and fingerprinted.
- Use CSS custom properties for theming (colours, spacing, typography scales).
- Scope component styles narrowly; avoid deep descendant selectors.

### Naming

- Use kebab-case for class names: `.article-card`, `.skip-link`.
- Write names in full, for classes as well as variables: `--font-size-small`, not `--font-size-sm`.
- Prefer descriptive, content-agnostic names: `.card` not `.blue-box`.
- Avoid overly generic names that risk collisions: `.container` is fine, `.wrapper` everywhere is not.

### Responsive Design

- Mobile-first: base styles for small screens, use `min-width` media queries to enhance.
- Breakpoints (adjust to your design):
```css
  /* Tablet */
  @media (min-width: 768px) { }
  /* Desktop */
  @media (min-width: 1024px) { }
```
- Use relative units (`rem`, `em`, `%`, `vw`) over fixed pixels where appropriate.
- Test layouts at 320px minimum width.

### Performance

- Avoid `@import` in CSS; let Hugo concatenate files.
- Minimise repaints: avoid animating layout properties (`width`, `height`, `top`, `left`); prefer `transform` and `opacity`.
- Inline critical CSS for above-the-fold content if render-blocking becomes an issue.

## Icons

This project uses **inline SVG icons** rather than icon fonts (Font Awesome, etc.) for performance and simplicity.

### Why Inline SVGs

- **No external dependencies**: No additional CSS/font files to load
- **Smaller payload**: Only include icons actually used (~5KB total vs ~700KB for Font Awesome)
- **No FOUT**: Icons render immediately with no flash of unstyled content
- **Styleable**: Icons inherit `currentColor` and respond to CSS transitions

### Adding New Icons

1. Get an SVG icon from [Font Awesome Free](https://fontawesome.com/search?o=r&m=free) or a similar open-source set, and check its licence
2. Save it as `assets/icons/<name>.svg` in the theme, with only an `xmlns` and a `viewBox` on the `<svg>` element
3. Set `fill="currentColor"` on the `<path>` element, so the icon follows the text colour
4. Use it in a template; `class` is optional and defaults to `icon`:
```go-html-template
{{ partial "icon.html" (dict "name" "calendar" "class" "article-metadata-icon") }}
```

### Icon CSS Classes

| Class | Size | Use Case |
|-------|------|----------|
| `.icon` | 1em × 1em | Default size, inherits from parent font-size |
| `.article-metadata-icon` | 0.9em × 0.9em | Blog metadata icons (date, reading time) |
| `.external-link-icon` | 0.75em × 0.75em | External link indicator |

### Styling Icons

Icons use `fill="currentColor"` to inherit text colour. Style them via CSS:
```css
.my-icon {
    width: 1.5em;
    height: 1.5em;
    vertical-align: -0.125em;  /* Align with text baseline */
    color: var(--primary-color);
    transition: color var(--transition-fast);
}
```

### Accessibility

- `icon.html` hides every icon from screen readers with `aria-hidden="true"`
- For icons that convey meaning, add visually hidden text:
```go-html-template
{{ partial "icon.html" (dict "name" "calendar") }}
<span class="visually-hidden">Description of action</span>
```

## JavaScript Standards

Use HTML and CSS first. Use JavaScript only when they cannot do the job, or when doing it without JavaScript takes a workaround that is harder to understand or less accessible.

### Current Uses

- `theme_script.html` applies the saved theme and palette before the page is drawn. It is inline, because a separate file would first show the default theme.
- `toggles.js` handles the theme and palette buttons, because HTML and CSS cannot remember a choice between pages.

### When Adding JavaScript

- Write vanilla ES6+; avoid frameworks unless complexity justifies them.
- Load scripts with `type="module"`. They then wait for the page to load, and their variables stay private.
- Keep scripts small and focused (single responsibility).
- Ensure core content remains accessible with JavaScript disabled.

### Code Style

- Use `const` by default, `let` when reassignment is necessary, never `var`.
- Use strict equality (`===`, `!==`).
- Handle errors explicitly; don't swallow exceptions silently.
- Document non-obvious logic with brief comments.

## Accessibility (WCAG 2.1 AA Target)

### Essential Requirements

- **Colour contrast**: minimum 4.5:1 for normal text, 3:1 for large text (18px+ bold or 24px+ regular) and UI components.
- **Focus states**: all interactive elements must have visible focus indicators; never use `outline: none` without a replacement.
- **Keyboard navigation**: all functionality available via keyboard; logical tab order following DOM sequence.
- **Alt text**: all images require `alt` attributes; decorative images use `alt=""`.
- **Link text**: links must be descriptive out of context; avoid "click here" or "read more" alone.
- **Skip links**: provide "skip to main content" link as first focusable element.
- **Motion**: respect `prefers-reduced-motion`; disable animations when set.
- **Language**: set `lang` attribute on `<html>` element (`lang="en"` or `lang="nl"` as appropriate).

### Testing

- Run axe DevTools or Lighthouse accessibility audit.
- Navigate entire site using keyboard only.
- Test with a screen reader (VoiceOver on macOS, NVDA on Windows).
- Verify colour contrast with a tool like WebAIM Contrast Checker.

## SEO

### Metadata (Every Page)

- Unique `<title>` under 60 characters, primary keyword near the beginning.
- Unique `<meta name="description">` under 160 characters.
- Canonical URL: `<link rel="canonical" href="{{ .Permalink }}">`.
- Open Graph tags: `og:title`, `og:description`, `og:image` with its size and description, `og:url`, `og:type`.
- `twitter:card` for the size of the preview on X, which reads the rest from the Open Graph tags.

### Structure

- Logical heading hierarchy reflecting content structure.
- Descriptive URLs derived from content titles (Hugo's default behaviour).
- Internal linking between related posts.

### Technical SEO

- Generate XML sitemap (Hugo's built-in `sitemap.xml`).
- Provide `robots.txt` allowing crawling of public content.
- Implement structured data (JSON-LD) for articles:
```html
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "{{ .Title }}",
    "datePublished": "{{ .Date.Format "2006-01-02" }}",
    "author": {
      "@type": "Person",
      "name": "Cas Obdam"
    }
  }
  </script>
```
- Validate with Google Rich Results Test.

## Performance Targets

- **Lighthouse scores**: 90+ across Performance, Accessibility, Best Practices, SEO.
- **Largest Contentful Paint (LCP)**: under 2.5 seconds.
- **Cumulative Layout Shift (CLS)**: under 0.1.
- **First Input Delay (FID)**: under 100ms.

### Optimisation Checklist

- Minify HTML, CSS, JS in production builds.
- Serve images in modern formats (WebP, AVIF) with fallbacks.
- Implement responsive images with `srcset` and `sizes`.
- Lazy-load images below the fold.
- Self-host fonts with `font-display: swap`; prefer system font stack where possible.
- Preload critical assets (hero images, primary font files).
- Configure caching headers on deployment platform (1 year for fingerprinted assets).
- Enable Brotli or gzip compression at the server/CDN level.

## Code Quality Principles

### DRY (Don't Repeat Yourself)

- Extract repeated template fragments into partials.
- Use CSS custom properties instead of repeating values.
- Create Hugo shortcodes for repeated content patterns.

### SOLID (Applied to Frontend)

- **Single responsibility**: each partial, component, or function does one thing.
- **Open-closed**: design components to be extended (via parameters, CSS custom properties) rather than modified.
- **Liskov substitution**: interchangeable components should behave consistently (e.g., all button variants respond to the same interactions).
- **Interface segregation**: partials should accept only the parameters they need.
- **Dependency inversion**: templates depend on abstractions (partials, shortcodes) rather than inline implementation.

## Git principles

- You're never allowed to commit to main, master, or any branch which is the upstream configured main branch.
- You're never allowed to pull and resolve git conflicts.
- You're only allowed to check the Git history, current local and remote branches, and current (un)staged changes for reference in writing context-driven code.

### Code Review Checklist

Before committing changes, verify:

- [ ] HTML validates (W3C validator).
- [ ] No accessibility errors in axe DevTools.
- [ ] Page works without JavaScript (core content accessible).
- [ ] Mobile layout tested at 320px width.
- [ ] Lighthouse scores meet targets.
- [ ] New images processed through Hugo Pipes with responsive variants.
- [ ] No hardcoded values that should be variables.
- [ ] Commit message describes what and why.

## File Structure Reference
```
.
├── archetypes/           # Content templates
├── assets/               # Source files processed by Hugo Pipes
│   ├── css/
│   └── js/
├── content/              # Markdown content
│   ├── articles/         # Blog posts (page bundles)
│   └── pages/
├── data/                 # Data files (YAML, JSON, TOML)
├── layouts/
│   ├── _markup/          # How Markdown links and images become HTML
│   └── _partials/        # Reusable components
├── static/               # Files copied directly to public/
├── config.toml           # Site configuration
└── DEVELOPMENT_GUIDELINES.md
```