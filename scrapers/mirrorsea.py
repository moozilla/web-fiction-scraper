"""
Scraper for "Upon the Mirror Sea" by mirrorsea.xyz

Fetches all chapters from https://mirrorsea.xyz/read and compiles them into an EPUB.
"""

import re
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from ebooklib import epub
from tqdm import tqdm

BASE_URL = "https://mirrorsea.xyz"
TOC_URL = f"{BASE_URL}/read"
BOOK_TITLE = "Upon the Mirror Sea"
BOOK_AUTHOR = "phaseborn"
BOOK_ID = "mirrorsea"

# Fonts served by the site:
#   Space Mono — body/UI font, used for chapter titles (h2)
#   Vollkorn   — serif reading font used for chapter body text
FONT_URLS = {
    "fonts/spacemono.woff2": f"{BASE_URL}/_next/static/media/7cb331c8ee46479c-s.p.woff2",
    "fonts/vollkorn.woff2": f"{BASE_URL}/_next/static/media/c5dc7ae9c9ee34f1-s.p.woff2",
}

CSS = """\
@font-face {
    font-family: 'Space Mono';
    font-style: normal;
    font-weight: 400;
    src: url(../fonts/spacemono.woff2) format('woff2');
}

@font-face {
    font-family: 'Vollkorn';
    font-style: normal;
    font-weight: 400 900;
    src: url(../fonts/vollkorn.woff2) format('woff2');
}

body {
    font-family: 'Vollkorn', 'Times New Roman', serif;
    line-height: 1.5em;
    text-align: justify;
}

h2 {
    font-family: 'Space Mono', monospace;
    font-size: 20px;
    text-align: left;
}

p.divider {
    text-align: center;
    margin: 2em 0;
}
"""


def get_toc() -> list[tuple[str, str]]:
    """Fetch the table of contents. Returns list of (slug, toc_title) pairs."""
    print("Fetching TOC...")
    response = requests.get(TOC_URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")
    return [
        (
            a["href"].removeprefix("/read/"),
            re.sub(r"\s+", " ", a.get_text()).strip(),
        )
        for a in soup.select("ul.TableOfContents_list___kN7F a")
    ]


def get_chapter(slug: str) -> tuple[str, str]:
    """Fetch a chapter. Returns (title, html_content)."""
    url = f"{BASE_URL}/read/{slug}"
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")

    # Title from the page's own <h2> — no leading zeros, correct capitalisation
    h2 = soup.find("h2")
    title = re.sub(r"\s+", " ", h2.get_text()).strip() if h2 else slug

    content_div = soup.select_one("div.Chapter_bodyText___qLTB")
    if content_div is None:
        return title, "<p>Content not available.</p>"

    # Inject □ □ □ dividers between <section> elements (matches the site's CSS ::after)
    sections = content_div.find_all("section", recursive=False)
    for section in sections[:-1]:
        divider = soup.new_tag("p", **{"class": "divider"})
        divider.string = "□ □ □"
        section.insert_after(divider)

    return title, str(content_div)


def create_epub(toc: list[tuple[str, str]]) -> None:
    book = epub.EpubBook()
    book.set_identifier(BOOK_ID)
    book.set_title(BOOK_TITLE)
    book.set_language("en")
    book.add_author(BOOK_AUTHOR)

    # Download and embed fonts
    print("Downloading fonts...")
    for font_path, font_url in FONT_URLS.items():
        resp = requests.get(font_url)
        resp.raise_for_status()
        book.add_item(epub.EpubItem(
            uid=Path(font_path).stem,
            file_name=font_path,
            media_type="font/woff2",
            content=resp.content,
        ))

    book.add_item(epub.EpubItem(
        uid="style",
        file_name="style/main.css",
        media_type="text/css",
        content=CSS,
    ))

    epub_chapters = []

    print("Fetching chapters...")
    for slug, toc_title in tqdm(toc, unit="chapter"):
        chapter_title, content = get_chapter(slug)

        chapter = epub.EpubHtml(title=toc_title, file_name=f"{slug}.xhtml", lang="en")
        chapter.content = f"<h2>{chapter_title}</h2>{content}"
        chapter.add_link(href="style/main.css", rel="stylesheet", type="text/css")

        book.add_item(chapter)
        epub_chapters.append(chapter)

    book.toc = epub_chapters
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav"] + epub_chapters

    output_path = Path("output")
    output_path.mkdir(parents=True, exist_ok=True)
    epub_path = output_path / f"{BOOK_ID}.epub"
    print(f"Writing {epub_path}...")
    epub.write_epub(epub_path, book, {})


def main() -> None:
    toc = get_toc()
    print(f"Found {len(toc)} chapters")
    create_epub(toc)


if __name__ == "__main__":
    main()
