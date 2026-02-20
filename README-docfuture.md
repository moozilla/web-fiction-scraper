# Doc Future Scraper

Python Tumblr → EPUB scraper for [docfuture.tumblr.com](https://docfuture.tumblr.com/).

The author of Doc Future [has commented](https://www.reddit.com/r/rational/comments/k873sy/comment/gf34ttf/) that they may publish the books commercially in the future, so please do not share the EPUBs created by this scraper publicly.

### Useful Links
- [List of all Doc Future novels and other stories by W. Dow Rieder](https://docfuture.tumblr.com/post/62787551366/stories)
- https://riderius.dreamwidth.org/ — The author's new blog, has some revised chapters of Princess (not supported yet)
- [pytumblr](https://github.com/tumblr/pytumblr)
- [EbookLib](https://github.com/aerkalov/ebooklib)
- [Tumblr API reference](https://www.tumblr.com/docs/en/api/v2)
- [Lithium ebook reader](https://play.google.com/store/apps/details?id=com.faultexception.reader) (recommended Android app)

## Setup

### Create a Tumblr API key

- Login/register to Tumblr
- Create a new application at https://www.tumblr.com/oauth/register
  - For callback URL you can use any URL, e.g. [postbin](https://www.toptal.com/developers/postbin/)
- At https://www.tumblr.com/oauth/apps you can get your `OAuth Consumer Key` and `Secret Key`
- Create a file at `~/.tumblr`:

```yaml
consumer_key: YOUR_CONSUMER_KEY_HERE
consumer_secret: YOUR_CONSUMER_SECRET_HERE
oauth_token:
oauth_token_secret:
```

(Note: a full OAuth token/secret flow is available via `scrapers/setup_creds.py`, but is not required for reading posts.)

## Running

```bash
uv run scrapers/docfuture.py
```

Output is written to `output/docfuture.epub`.
