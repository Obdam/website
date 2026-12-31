# website
Personal website. Custom theme written with tears by me.

## Checking the site

Build the site, then check it for broken links, missing headings, missing alternative
text, missing metadata and invalid structured data:

```bash
hugo --gc --minify --panicOnWarning --cleanDestinationDir
python3 tests/check_site.py public
```

The checks only need Python 3.

Lighthouse then tests every type of page for accessibility, SEO, best practices and
performance. It needs Node.js and Chrome or Chromium:

```bash
npx @lhci/cli autorun
```

Both run automatically on every pull request and before every deployment. The required
scores and tested pages are in `lighthouserc.json`.
