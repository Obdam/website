# website
Personal website. Custom theme written with tears by me.

## Working on the site

You need [Hugo](https://gohugo.io/installation/), at least the version in
`themes/obdamTheme/theme.toml`, and Python 3 for the checks. Lighthouse also needs Node.js
and Chrome or Chromium.

```bash
make            # Show all commands
make serve      # Run the site locally
make check      # Build the site and look for mistakes
make lighthouse # Test accessibility, SEO, best practices and performance
```

The checks and Lighthouse also run on every pull request and before every deployment. The
pages Lighthouse tests and the scores they need are in `lighthouserc.json`.
