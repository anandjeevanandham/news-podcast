KEYWORDS = {
    "technology": {
        "score": 3,
        "words": [
            "ai",
            "artificial intelligence",
            "technology",
            "software",
            "semiconductor",
            "chip",
            "cyber",
            "robot",
            "data center",
            "cloud"
        ]
    },

    "politics": {
        "score": 3,
        "words": [
            "government",
            "minister",
            "president",
            "election",
            "parliament",
            "policy",
            "lawmakers",
            "regulation"
        ]
    },

    "geopolitics": {
        "score": 4,
        "words": [
            "china",
            "russia",
            "ukraine",
            "taiwan",
            "nato",
            "military",
            "sanction",
            "missile",
            "defense",
            "security"
        ]
    },

    "economy": {
        "score": 2,
        "words": [
            "economy",
            "trade",
            "inflation",
            "gdp",
            "bank",
            "tariff",
            "interest rate",
            "market"
        ]
    }
}


def score_article(title, summary):
    text = f"{title} {summary}".lower()

    score = 0
    tags = []

    for category, config in KEYWORDS.items():

        matched = False

        for word in config["words"]:
            if word in text:
                score += config["score"]
                matched = True

        if matched:
            tags.append(category)

    return score, tags