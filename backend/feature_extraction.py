import re
from urllib.parse import urlparse

SENSITIVE_WORDS = [
    "login", "secure", "account", "update", "verify",
    "bank", "free", "confirm", "password"
]

def extract_features(url):
    features = []

    parsed = urlparse(url)

    # 1. url_length
    features.append(len(url))

    # 2. valid_url
    features.append(1 if parsed.scheme and parsed.netloc else 0)

    # 3. at_symbol
    features.append(1 if "@" in url else 0)

    # 4. sensitive_words_count
    features.append(
        sum(word in url.lower() for word in SENSITIVE_WORDS)
    )

    # 5. path_length
    features.append(len(parsed.path))

    # 6. isHttps
    features.append(1 if parsed.scheme == "https" else 0)

    # 7. nb_dots
    features.append(url.count("."))

    # 8. nb_hyphens
    features.append(url.count("-"))

    # 9. nb_and
    features.append(url.lower().count("and"))

    # 10. nb_or
    features.append(url.lower().count("or"))

    # 11. nb_www
    features.append(url.lower().count("www"))

    # 12. nb_com
    features.append(url.lower().count(".com"))

    # 13. nb_underscore
    features.append(url.count("_"))

    return features