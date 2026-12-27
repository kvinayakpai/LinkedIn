"""Build KnowledgeBase/ from the links that tools/check_links.py found working.

Each page is read (where the site's robots.txt allows) to get its title, a few keywords and a topic.
Page text is not stored. Run: python3 tools/build_kb.py  (needs internet access)
"""
import collections
import concurrent.futures as cf
import csv
import html
import json
import os
import re
import threading
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "Links", "data")
OUT = os.path.join(ROOT, "KnowledgeBase")
UA = "Mozilla/5.0 (link checker for a personal reference list)"

TOPICS = {
    "AI agents": r"agent|agents|agentic|multi-agent|mcp|copilot|claude code",
    "Generative AI and LLMs": r"llm|llms|generative ai|genai|gpt|chatgpt|claude|gemini|language models?|prompts?|prompting|rag|openai|anthropic|transformers?",
    "Machine learning and data science": r"machine learning|deep learning|neural|data scien\w+|algorithms?|regression|predictive|computer vision|tensorflow|pytorch",
    "Data engineering and platforms": r"data engineer\w*|data pipelines?|data lake\w*|data warehous\w+|spark|hadoop|kafka|snowflake|databricks|sql|database|etl|big data|data platform|data mesh",
    "Analytics and BI": r"analytics|business intelligence|dashboards?|visuali[sz]ation|tableau|power bi|reporting|metrics",
    "Knowledge graphs and ontology": r"ontolog\w+|knowledge graphs?|semantic|taxonomy|graph database|neo4j|domain model\w*",
    "AI risk, ethics and governance": r"ethics|ethical|bias|governance|regulation|privacy|safety|security|risks?|responsible ai|explainab\w+|trust|gdpr|deepfakes?",
    "Cloud, software and architecture": r"cloud|aws|azure|kubernetes|devops|microservices|architecture|developers?|programming|coding|software|open source|api",
    "Retail and consumer": r"retail\w*|consumers?|e-?commerce|shoppers?|stores?|merchandis\w+|cpg|supply chain",
    "Industry applications": r"health ?care|medical|patients?|bank\w*|insurance|financial services|manufactur\w+|telecom|energy|agricultur\w+|automotive|education",
    "Business and strategy": r"strategy|enterprises?|transformation|innovation|startups?|market\w*|revenue|customers?|ceo|investment|econom\w+",
    "Careers, learning and leadership": r"careers?|jobs?|skills?|leader\w*|learning path|hiring|talent|workplace|team\w*|manager|habits?|mindset|courses?",
}
PATTERNS = {k: re.compile(r"\b(?:%s)\b" % v, re.I) for k, v in TOPICS.items()}
STOP = set("""youtube reply a about above after again all also am an and any are as at be because been before being below between both but by can could did do does doing down during each even few for from further get had has have having he her here hers him his how however i if in into is it its just like make many may me more most much must my new no nor not now of off on once one only or other our ours out over own same she should so some such than that the their them then there these they this those through to too two under until up us use used using very was way we well were what when where which while who whom why will with would you your one three first year years time people work need needs things thing want see know says said read share sign subscribe cookies cookie privacy policy email free article content page click video watch based help helps different really going take makes made still back around every another within without across may might""".split())


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.og, self.desc, self.text = "", "", "", []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = a.get("property") or a.get("name") or ""
            if key == "og:title":
                self.og = a.get("content") or ""
            elif key in ("description", "og:description") and not self.desc:
                self.desc = a.get("content") or ""
        elif tag in ("title", "p", "h1", "h2", "h3", "li", "script", "style", "nav", "footer"):
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if not self.stack or {"script", "style", "nav", "footer"} & set(self.stack):
            return
        if self.stack[-1] == "title":
            self.title += data
        else:
            self.text.append(data)


robots, lock = {}, threading.Lock()


def open_url(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=20)


def allowed(url):
    p = urllib.parse.urlsplit(url)
    base = f"{p.scheme}://{p.netloc}"
    with lock:
        rp = robots.get(base)
    if rp is None:
        rp = urllib.robotparser.RobotFileParser()
        try:
            with open_url(base + "/robots.txt") as r:
                rp.parse(r.read(500_000).decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            rp.parse([] if e.code < 500 else ["User-agent: *", "Disallow: /"])
        except Exception:
            rp.parse([])
        with lock:
            robots[base] = rp
    return rp.can_fetch(UA, url)


VIDEO_ONLY = "video: only the title and channel were read"


def read_youtube(url):
    api = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe="")
    try:
        with open_url(api) as r:
            d = json.load(r)
        return f"{d['title']} ({d['author_name']})", "", VIDEO_ONLY
    except Exception as e:
        return "", "", f"video title could not be read ({type(e).__name__})"


def read(url):
    """Return (title, text, reason). reason is empty when the page was read."""
    host = urllib.parse.urlsplit(url).netloc.removeprefix("www.").removeprefix("m.")
    if host in ("youtube.com", "youtu.be"):
        return read_youtube(url)
    try:
        if not allowed(url):
            return "", "", "site does not allow automated reading"
        with open_url(url) as r:
            kind = r.headers.get_content_type()
            if kind != "text/html":
                return "", "", f"not a web page ({kind})"
            raw = r.read(2_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
        p = Page()
        p.feed(raw)
        title = " ".join((p.og or p.title).split())
        if re.search(r"just a moment|access denied|are you a robot|attention required|page not found|404", title, re.I):
            return "", "", "site showed a block or missing-page notice"
        text = " ".join(" ".join([p.desc] + p.text).split())
        if len(text) < 80:
            return title, text, "too little readable text"
        return title, text, ""
    except Exception as e:
        return "", "", f"could not be read ({type(e).__name__})"


def clean(s, limit):
    s = " ".join(s.split())
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0] + "…"
    return html.escape(s, quote=False).replace("[", "(").replace("]", ")").replace("|", "/").replace("*", "").replace("`", "'")


def classify(head, body):
    scores = {k: 6 * len(p.findall(head)) + min(len(p.findall(body)), 30) for k, p in PATTERNS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] >= 3 else "Other"


def keywords(title, text):
    words = [w for w in re.findall(r"[a-z][a-z\-]{2,}", (title + " " + title + " " + title + " " + text[:20000]).lower()) if w not in STOP]
    return [w for w, n in collections.Counter(words).most_common(5) if n > 1]


def without_tracking(url):
    p = urllib.parse.urlsplit(url)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True)
         if not (k.startswith("utm_") or k in ("si", "feature", "fbclid", "gclid"))]
    return urllib.parse.urlunsplit(p._replace(query=urllib.parse.urlencode(q)))


# Addresses left out because they no longer show what was shared.
EXCLUDE_HOSTS = {"det.life"}
EXCLUDE_URLS = {"https://link.me/rajabandot_link"}


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    csv.field_size_limit(10**7)
    notes = {r["ShareLink"]: r["ShareCommentary"] for r in rows(os.path.join(ROOT, "Posts", "shares.csv"))}
    shared = collections.defaultdict(list)
    for r in rows(os.path.join(DATA, "links.csv")):
        shared[r["url"]].append((r["date"], r["share_link"]))

    items = {}
    working = 0
    for r in rows(os.path.join(DATA, "link_status.csv")):
        if r["status"] not in ("ok", "redirect"):
            continue
        working += 1
        final = r["final_url_or_error"] if r["status"] == "redirect" else (r["lnkd_destination"] or r["url"])
        final = without_tracking(final)
        if urllib.parse.urlsplit(final).netloc.removeprefix("www.") in EXCLUDE_HOSTS or final in EXCLUDE_URLS:
            working -= 1
            continue
        it = items.setdefault(final, {"url": final, "shares": []})
        it["shares"] += shared[r["url"]]

    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for it, (title, text, reason) in zip(items.values(), ex.map(read, list(items))):
            dates = sorted(it.pop("shares"), reverse=True)
            note = next((notes[s] for _, s in dates if notes.get(s, "").strip()), "")
            note = " ".join(re.sub(r"https?://\S+", "", note).replace('"', " ").split())
            path = urllib.parse.unquote(urllib.parse.urlsplit(it["url"]).path)
            slug = re.sub(r"[-_/+.]", " ", path)
            host = urllib.parse.urlsplit(it["url"]).netloc.removeprefix("www.")
            if reason:
                topic = classify(f"{title} {slug} {note}", "")
                words = keywords(title, "") if reason == VIDEO_ONLY else []
            else:
                topic = classify(f"{title} {slug}", f"{text[:20000]} {note}")
                words = keywords(title, text)
            it.update(title=title or f"{host}: {slug.strip() or 'home page'}", site=host, topic=topic,
                      keywords=words, unread=reason, last_shared=dates[0][0][:10] if dates else "", note=note)

    os.makedirs(os.path.join(OUT, "topics"), exist_ok=True)
    all_items = sorted(items.values(), key=lambda x: x["last_shared"], reverse=True)
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
        json.dump([{k: v for k, v in x.items() if k != "note"} for x in all_items], f, ensure_ascii=False, indent=1)

    by_topic = collections.defaultdict(list)
    for x in all_items:
        by_topic[x["topic"]].append(x)
    read_count = sum(not x["unread"] for x in all_items)
    videos = sum(x["unread"] == VIDEO_ONLY for x in all_items)
    lines = ["# Knowledge base", "",
             f"Built from {working} working links, which lead to {len(all_items)} different pages. "
             f"The content of {read_count} pages was read to get titles, keywords and topics. "
             f"For {videos} videos only the title and channel were read, and the other "
             f"{len(all_items) - read_count - videos} pages are listed from their address or title and my note.",
             "", "Topics are assigned automatically by keyword, so some entries may be misfiled. Article text is not copied here.",
             "", "[Page summaries](summaries.md), written page by page (in progress).",
             "", "| Topic | Pages | Common keywords |", "|---|---|---|"]
    for topic, group in sorted(by_topic.items(), key=lambda kv: (kv[0] == "Other", -len(kv[1]))):
        name = re.sub(r"[^a-z]+", "-", topic.lower()).strip("-") + ".md"
        common = collections.Counter(w for x in group for w in x["keywords"]).most_common(6)
        lines.append(f"| [{topic}](topics/{name}) | {len(group)} | {', '.join(w for w, _ in common)} |")
        body = [f"# {topic}", "", f"{len(group)} pages, newest share first. [Back to index](../README.md)", ""]
        year = None
        for x in group:
            y = x["last_shared"][:4] or "Undated"
            if y != year:
                year = y
                body += ["", f"## {y}", ""]
            link = x["url"].replace("(", "%28").replace(")", "%29").replace(" ", "%20").replace("<", "%3C").replace(">", "%3E")
            body.append(f"- [{clean(x['title'], 140)}]({link}) – {x['site']}")
            if x["keywords"]:
                body.append(f"  - Keywords: {', '.join(x['keywords'])}")
            if x["note"]:
                body.append(f"  - My note: {clean(x['note'], 220)}")
        with open(os.path.join(OUT, "topics", name), "w", encoding="utf-8") as f:
            f.write("\n".join(body) + "\n")
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("working", working, "pages", len(all_items), "read", read_count, "videos", videos)
    print(collections.Counter(x["unread"] for x in all_items).most_common())


if __name__ == "__main__":
    main()
