"""Check the built site for mistakes that Hugo does not report.

Usage: python3 tests/check_site.py public
"""

import json
import re
import sys
from collections import Counter
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

SITE_URL = "https://cas.obdam.xyz/"


class Page(HTMLParser):
    def __init__(self, path, site_directory):
        super().__init__()
        self.name = path.relative_to(site_directory).as_posix()
        self.url = urljoin(SITE_URL, self.name.removesuffix("index.html"))
        self.elements = []
        self.title = ""
        self.structured_data = []
        self.open_text_element = None
        self.source = path.read_text(encoding="utf-8")
        self.feed(self.source)

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        self.elements.append((tag, attributes))
        if tag == "title":
            self.open_text_element = "title"
        elif attributes.get("type") == "application/ld+json":
            self.open_text_element = "structured data"
            self.structured_data.append("")

    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            self.open_text_element = None

    def handle_data(self, text):
        if self.open_text_element == "title":
            self.title += text
        elif self.open_text_element == "structured data":
            self.structured_data[-1] += text

    def find_all(self, tag):
        return [attributes for name, attributes in self.elements if name == tag]

    def is_redirect(self):
        return any(meta.get("http-equiv") == "refresh" for meta in self.find_all("meta"))

    def identifiers(self):
        return {attributes["id"] for _, attributes in self.elements if "id" in attributes}

    def links(self):
        for _, attributes in self.elements:
            for name in ("href", "src"):
                if attributes.get(name):
                    yield attributes[name]
            for candidate in (attributes.get("srcset") or "").split(","):
                if candidate.strip():
                    yield candidate.split()[0]


def check_internal_links(pages, site_directory):
    pages_by_name = {page.name: page for page in pages}
    for page in pages:
        for link in page.links():
            target = urlsplit(urljoin(page.url, link))
            if target.netloc != urlsplit(SITE_URL).netloc:
                continue
            file = site_directory / unquote(target.path).lstrip("/")
            if file.is_dir():
                if not target.path.endswith("/"):
                    yield f"{page.name}: the link to {link} needs a slash at the end to avoid a redirect"
                file /= "index.html"
            if not file.is_file():
                yield f"{page.name}: broken link to {link}"
                continue
            target_page = pages_by_name.get(file.relative_to(site_directory).as_posix())
            if target_page and target.fragment:
                if unquote(target.fragment) not in target_page.identifiers():
                    yield f"{page.name}: no element matches the link to {link}"


def check_main_heading(pages, site_directory):
    for page in pages:
        count = len(page.find_all("h1"))
        if count != 1 and not page.is_redirect():
            yield f"{page.name}: expected one h1, found {count}"


def check_heading_levels(pages, site_directory):
    for page in pages:
        previous_level = 0
        for tag, attributes in page.elements:
            if re.fullmatch("h[1-6]", tag):
                level = int(tag[1])
                if level > previous_level + 1:
                    name = attributes.get("id") or "without an address"
                    yield f"{page.name}: the {tag} {name} skips a heading level"
                previous_level = level


def check_alternative_text(pages, site_directory):
    for page in pages:
        for image in page.find_all("img"):
            if "alt" not in image:
                yield f"{page.name}: no alt attribute on {image.get('src')}"


def check_image_location(pages, site_directory):
    for page in pages:
        for image in page.find_all("img"):
            address = urljoin(page.url, image.get("src") or "")
            if not address.startswith(SITE_URL):
                yield f"{page.name}: image from another site, {address}"


def check_preview_image(pages, site_directory):
    largest_size = 1_000_000
    for page in pages:
        if page.is_redirect():
            continue
        metadata = {meta.get("property"): meta.get("content") for meta in page.find_all("meta")}
        file = site_directory / urlsplit(metadata.get("og:image") or "").path.lstrip("/")
        if not file.is_file():
            yield f"{page.name}: no preview image"
        elif file.stat().st_size > largest_size:
            yield f"{page.name}: the preview image is larger than {largest_size:,} bytes"
        if not metadata.get("og:image:alt"):
            yield f"{page.name}: no description of the preview image"


def check_code_block_colours(pages, site_directory):
    for page in pages:
        count = sum("style" in attributes for tag, attributes in page.elements if tag in ("pre", "span"))
        if count:
            yield f"{page.name}: {count} code elements with inline styles, expected classes"


def check_title_and_description(pages, site_directory):
    for page in pages:
        if page.is_redirect():
            continue
        if not page.title.strip():
            yield f"{page.name}: no title"
        descriptions = [
            meta for meta in page.find_all("meta")
            if meta.get("name") == "description" and (meta.get("content") or "").strip()
        ]
        if len(descriptions) != 1:
            yield f"{page.name}: expected one description, found {len(descriptions)}"


def check_date_notation(pages, site_directory):
    for page in pages:
        for date in re.findall(r">\s*(\d{1,2}[-/]\d{1,2}[-/]\d{4})\s*<", page.source):
            yield f"{page.name}: the date {date} is not written as YYYY-MM-DD"


def check_structured_data(pages, site_directory):
    expected_properties = {
        "WebSite": ["name", "url"],
        "ProfilePage": ["mainEntity"],
        "BlogPosting": ["headline", "author", "datePublished", "dateModified"],
    }
    for page in pages:
        types = []
        for text in page.structured_data:
            try:
                data = json.loads(text)
            except json.JSONDecodeError as error:
                yield f"{page.name}: invalid structured data, {error}"
                continue
            types.append(data.get("@type"))
            for name in expected_properties.get(data.get("@type"), []):
                if not data.get(name):
                    yield f"{page.name}: no {name} in the structured data"
            for name in ("datePublished", "dateModified"):
                if name in data and datetime.fromisoformat(data[name]).tzinfo is None:
                    yield f"{page.name}: {name} in the structured data has no time zone"

        is_article = any(meta.get("content") == "article" for meta in page.find_all("meta"))
        if is_article and types != ["BlogPosting"]:
            yield f"{page.name}: an article needs structured data of the type BlogPosting"


def check_feeds(pages, site_directory):
    for file in sorted(site_directory.rglob("index.xml")):
        name = file.relative_to(site_directory).as_posix()
        try:
            ElementTree.parse(file)
        except ElementTree.ParseError as error:
            yield f"{name}: invalid feed, {error}"

    addresses = [
        item.findtext("link")
        for item in ElementTree.parse(site_directory / "index.xml").iterfind("channel/item")
    ]
    if not addresses:
        yield "index.xml: the feed has no articles"
    for address in addresses:
        if not address.startswith(urljoin(SITE_URL, "articles/")):
            yield f"index.xml: {address} is not an article"


def check_crawlers(pages, site_directory):
    robots = RobotFileParser()
    robots.parse((site_directory / "robots.txt").read_text(encoding="utf-8").splitlines())
    welcome = ["Googlebot", "Bingbot", "DuckDuckBot", "Qwantbot", "LinkedInBot", "WhatsApp"]
    unwelcome = ["GPTBot", "ChatGPT-User", "ClaudeBot", "PerplexityBot", "meta-externalagent", "Google-Extended", "UnknownBot"]
    for crawler in welcome:
        if not robots.can_fetch(crawler, SITE_URL):
            yield f"robots.txt: {crawler} is refused"
    for crawler in unwelcome:
        if robots.can_fetch(crawler, SITE_URL):
            yield f"robots.txt: {crawler} is allowed"


def check_unique_addresses(pages, site_directory):
    sitemap = ElementTree.parse(site_directory / "sitemap.xml")
    addresses = Counter(element.text for element in sitemap.iterfind(".//{*}loc"))
    for address, count in addresses.items():
        if count > 1:
            yield f"sitemap.xml: {count} pages share the address {address}"


CHECKS = [
    check_internal_links,
    check_main_heading,
    check_heading_levels,
    check_alternative_text,
    check_image_location,
    check_preview_image,
    check_code_block_colours,
    check_title_and_description,
    check_date_notation,
    check_structured_data,
    check_unique_addresses,
    check_feeds,
    check_crawlers,
]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    site_directory = Path(sys.argv[1])
    pages = [Page(path, site_directory) for path in sorted(site_directory.rglob("*.html"))]
    if not pages:
        sys.exit(f"No pages found in {site_directory}. Build the site first.")

    errors = [error for check in CHECKS for error in check(pages, site_directory)]
    if errors:
        sys.exit("\n".join(errors))
    print(f"All checks passed on {len(pages)} pages.")


if __name__ == "__main__":
    main()
