# LinkedIn

My LinkedIn content, exported from my LinkedIn data exports. Articles are current to the export of 2026-11-29; posts and links to the export of 2026-11-02.

- `Articles/` – 97 published LinkedIn articles (HTML, each links to its original).
- `Posts/shares.csv` – all 2,544 shared posts from the export, with my commentary and any shared link.
- `Posts/index.json` – the same posts as JSON, with a `has_public_link` flag (580 posts share a link).
- `Links/`: every public link harvested from the posts and shares, with counts (see `Links/README.md`).
- `tools/search_links.py`: search the harvested links by URL text, domain, count or year.
- `tools/search_posts.py` – keyword search over the posts, optionally by year or links only.

Search examples:

    python3 -I tools/search_links.py "forbes" --year 2025
    python3 -I tools/search_links.py --top-domains 15


    python3 -I tools/search_posts.py "agentic" --year 2025
    python3 -I tools/search_posts.py "data" --links-only --limit 50

Posts are marked `MEMBER_NETWORK` in the export, meaning they were visible to LinkedIn members only.
