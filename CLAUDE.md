# Project conventions

## Python execution
Always use `uv run` to execute scripts — never `python3` directly.

```bash
uv run scrapers/mirrorsea.py
uv run scrapers/docfuture.py
```

## Dependencies
Managed with `uv`. To add a package: `uv add <package>`. Do not edit `pyproject.toml` dependencies by hand or use pip.

## Project structure
```
scrapers/          one file per book source
output/            generated EPUBs (gitignored)
```

Each scraper is a standalone script with a `main()` entry point. Output goes to `output/<book_id>.epub`.
