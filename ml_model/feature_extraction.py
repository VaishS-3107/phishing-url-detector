import re
from urllib.parse import urlparse

def extract_features(url):
    features = []

    # Length of URL
    features.append(len(url))

    # Count dots
    features.append(url.count('.'))

    # Count hyphens
    features.append(url.count('-'))

    # Count @ symbol
    features.append(url.count('@'))

    # Count ?
    features.append(url.count('?'))

    # Count %
    features.append(url.count('%'))

    # Count digits
    features.append(sum(char.isdigit() for char in url))

    # Has HTTPS
    features.append(1 if url.startswith("https") else 0)

    # Has IP address
    ip_pattern = r"\d+\.\d+\.\d+\.\d+"
    features.append(1 if re.search(ip_pattern, url) else 0)

    return features
