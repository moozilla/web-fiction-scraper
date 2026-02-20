# epub-scraper

A collection of scrapers that download serialized web fiction as EPUB files.

## Setup

Install [uv](https://docs.astral.sh/uv/), then install dependencies:

```bash
uv sync
```

## Scrapers

| Script | Source | Notes |
|--------|--------|-------|
| `scrapers/docfuture.py` | [docfuture.tumblr.com](https://docfuture.tumblr.com/) | Requires Tumblr API key — see [README-docfuture.md](README-docfuture.md) |
| `scrapers/mirrorsea.py` | [mirrorsea.xyz/read](https://mirrorsea.xyz/read) | No auth required |

## Running a scraper

```bash
uv run scrapers/mirrorsea.py
uv run scrapers/docfuture.py
```

Output EPUBs are written to `output/`.
