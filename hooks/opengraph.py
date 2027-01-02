from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paragraphs = []
        self.images = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "p":
            self.current = []
        elif tag == "img":
            src = dict(attrs).get("src", "")
            if src:
                self.images.append(src)

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self.current is not None:
            text = " ".join("".join(self.current).split())
            if text:
                self.paragraphs.append(text)
            self.current = None


def shorten(text, limit=180):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0] + "…"


def on_page_context(context, page, config, nav):
    parser = PageParser()
    parser.feed(page.content or "")

    if not page.meta.get("description"):
        for paragraph in parser.paragraphs:
            if len(paragraph) >= 80:
                page.meta["description"] = shorten(paragraph)
                break

    is_article = (
        page.url.startswith("notes/")
        and page.meta.get("date")
    )

    if is_article and not page.meta.get("image"):
        for src in parser.images:
            path = urlsplit(src).path.lower()
            if path.endswith((".png", ".jpg", ".jpeg", ".webp")):
                page.meta["image"] = urljoin(
                    page.canonical_url, src
                )
                break

    return context
