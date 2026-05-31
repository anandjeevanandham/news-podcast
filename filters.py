EXCLUDED = [
    "sport",
    "football",
    "soccer",
    "baseball",
    "tennis",
    "weather",
    "storm",
    "rainfall",
    "celebrity",
    "movie",
    "film",
    "music",
    "entertainment"
]

def should_keep(title, description):
    text = f"{title} {description}".lower()

    for word in EXCLUDED:
        if word in text:
            return False

    return True