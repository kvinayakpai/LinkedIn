# LinkedIn shared links

Every public link harvested from my LinkedIn posts and shares (export of 2026-12-25, 2,639 shares).

Links come from two places in each post:
- `shared_url`: the link attached to a share.
- `in_commentary`: any http(s) link written in the commentary.

Files:
- `Links/data/links.csv`: one row per link per post (1,340 rows): date, share link, URL, domain, source.
- `Links/data/unique_links.csv` and `.json`: one row per distinct URL (1,197), with how many times it was shared and first and last seen dates. Sorted by times shared.

Notes:
- 676 links are `lnkd.in` short links, which LinkedIn uses for redirects. They are kept as written, not resolved.
- Some links are shortened or tracking links (`okt.to`, `bit.ly`, `share.google`). They are not resolved or checked.
- Links are as exported. Being listed here does not mean I endorse the page.

## Checking links

`tools/check_links.py` checks every distinct URL and writes `Links/data/link_status.csv`
with a status for each: `ok`, `redirect`, `blocked` (401/403/429, which often means the site blocks bots, not that the page is gone), `broken` (other HTTP errors such as 404 or 410), or `error` (no connection). For `lnkd.in` links it reads the destination from LinkedIn's warning page, records it in `lnkd_destination` and reports the status of that destination; `unverified` means no destination could be read. Run it on a machine with internet access:

    python3 tools/check_links.py --write-clean

`--write-clean` also writes `Links/data/unique_links_working.csv`, which leaves out broken and errored links. The original `unique_links.csv` is not changed, so nothing is lost.

The "Check links" workflow on GitHub Actions runs this and commits the results.
