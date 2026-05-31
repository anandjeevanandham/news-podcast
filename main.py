import feedparser
import json

from feeds import FEEDS
from filters import should_keep
from scorer import score_article

articles = []

for source, url in FEEDS.items():

    feed = feedparser.parse(url)

    for entry in feed.entries:

        title = entry.get("title", "")
        description = entry.get("summary", "")

        if not should_keep(title, description):
            continue

        score, tags = score_article(title, description)

        article = {
            "source": source,
            "title": title,
            "description": description,
            "link": entry.get("link", ""),
            "published": entry.get("published", ""),
            "score": score,
            "tags": tags
        }

        articles.append(article)

articles.sort(
    key=lambda x: x["score"],
    reverse=True
)

with open("data/news.json", "w", encoding="utf-8") as f:
    json.dump(
        articles,
        f,
        indent=2,
        ensure_ascii=False
    )