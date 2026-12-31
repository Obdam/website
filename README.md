# website
Personal website. Custom theme writen with tears by me.

## Checking the site

Build the site, then check it for broken links, missing headings, missing alternative
text, missing metadata and invalid structured data:

```bash
hugo --gc --minify --panicOnWarning --cleanDestinationDir
python3 tests/check_site.py public
```

The checks only need Python 3.
