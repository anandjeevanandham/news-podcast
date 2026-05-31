EXCLUDED = {
    "sports": [
        "football",
        "soccer",
        "champions league",
        "premier league",
        "cricket",
        "tennis",
        "rugby",
        "formula one",
        "f1",
        "olympics",
        "baseball",
        "basketball"
    ],

    "weather": [
        "weather",
        "storm",
        "rainfall",
        "hurricane",
        "flood",
        "heatwave",
        "snow",
        "typhoon"
    ],

    "entertainment": [
        "movie",
        "film",
        "actor",
        "actress",
        "music",
        "celebrity",
        "tv show",
        "concert"
    ]
}


def should_keep(title, summary):
    text = f"{title} {summary}".lower()

    for keywords in EXCLUDED.values():
        for keyword in keywords:
            if keyword in text:
                return False

    return True