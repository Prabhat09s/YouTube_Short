from langdetect import detect

PAK_CITIES = [
    "Rawalpindi", "Karachi", "Lahore",
    "Gwadar", "Sialkot", "Islamabad", "Kashmir"
]

def calculate_geo_score(title, description, channel_country=None):
    """
    Calculate geo score based on text and creator country.
    """
    score = 0
    text = f"{title} {description}"

    # Text mentions Pakistan
    if "Pakistan" in text:
        score += 0.2

    # Text mentions Pakistani cities
    if any(city in text for city in PAK_CITIES):
        score += 0.2

    # Text mentions ISI/ISPR
    if "ISI" in text or "ISPR" in text:
        score += 0.1

    # Text in Urdu
    try:
        if detect(text) == "ur":
            score += 0.1
    except:
        pass

    # Creator country is Pakistan
    if channel_country == "PK":
        score += 0.4  # strongest signal

    return score
