import feedparser

url = "https://feeds.bbci.co.uk/news/world/rss.xml"

feed = feedparser.parse(url)

print("Status:", getattr(feed, "status", "unknown"))
print("Feed:", feed.feed.get("title"))
print("Entries:", len(feed.entries))

if feed.entries:
    first = feed.entries[0]

    print("\nFields:")
    print(first.keys())

    print("\nTitle:")
    print(first.get("title"))

    print("\nSummary:")
    print(first.get("summary", "")[:200])