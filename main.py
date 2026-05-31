import json
import feedparser

from feeds import FEEDS
from filters import should_keep
from scorer import score_article


articles = []

for source, url in FEEDS.items():

    print(f"Fetching {source}...")

    feed = feedparser.parse(url)

    print(f"Found {len(feed.entries)} articles")

    for entry in feed.entries:

        title = entry.get("title", "")
        summary = entry.get("summary", "")

        if not should_keep(title, summary):
            continue

        published = (
            entry.get("published")
            or entry.get("updated")
            or ""
        )

        score, tags = score_article(title, summary)

        article = {
            "source": source,
            "title": title,
            "summary": summary,
            "link": entry.get("link", ""),
            "published": published,
            "score": score,
            "tags": tags
        }

        articles.append(article)


articles.sort(
    key=lambda x: x["score"],
    reverse=True
)

with open(
    "data/news.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        articles,
        f,
        indent=2,
        ensure_ascii=False
    )


with open(
    "data/briefing.md",
    "w",
    encoding="utf-8"
) as f:

    f.write("# Daily Briefing\n\n")

    for idx, article in enumerate(
        articles[:10],
        start=1
    ):

        f.write(
            f"## {idx}. {article['title']}\n\n"
        )

        f.write(
            f"Score: {article['score']}\n\n"
        )

        if article["tags"]:
            f.write(
                f"Tags: {', '.join(article['tags'])}\n\n"
            )

        f.write(
            f"Published: {article['published']}\n\n"
        )

        f.write(
            f"Source: {article['source']}\n\n"
        )

        f.write(
            f"Link: {article['link']}\n\n"
        )

        f.write("---\n\n")


print("\nTop Ranked Stories\n")

for article in articles[:10]:

    print(
        f"[{article['score']:02d}] "
        f"{article['title']}"
    )

print(
    f"\nSaved {len(articles)} filtered articles"
)