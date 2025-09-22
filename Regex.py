import re

data = {
    "Email addresses": [
        "user@example.com",
        "firstname.lastname@company.co.uk"
    ],
    "URLs": [
        "https://www.example.com",
        "http://subdomain.example.org/pageLinks"
    ],
    "Phone Numbers": [
        "(123) 456-7890",
        "123-456-7890",
        "123.456.7890"
    ],
    "Credit card numbers": [
        "1234 5678 9012 3456",
        "1234-5678-9012-3456"
    ],
    "Time": [
        "14:30",
        "2:30 PM",
        "11:59 pm",
        "23:45"
    ],
    "HTML tags": [
        "<p>",
        '<div class="example">',
        '<img src="image.jpg" alt="description">'
    ],
    "Hashtags": [
        "#example",
        "#ThisIsAHashtag"
    ],
    "Currency amounts": [
        "$19.99",
        "$1,234.56"
    ]
}

# Define regex patterns
regex = {
    "Email addresses": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "URLs": r"\bhttps?:\/\/[^\s/$.?#].[^\s]*\b",
    "Phone Numbers": r"(\(\d{3}\)\s?\d{3}[-.]\d{4})|(\d{3}[-.]\d{3}[-.]\d{4})",
    "Credit card numbers": r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b",
    "Time": r"\b(0?[1-9]|1[0-2]):[0-5][0-9]\s?(AM|PM|am|pm)?\b|\b([01]?[0-9]|2[0-3]):[0-5][0-9]\b",
    "HTML tags": r"<[^>]+>",
    "Hashtags": r"#[A-Za-z0-9_]+",
    "Currency amounts": r"\$\d{1,3}(,\d{3})*(\.\d{2})?"
}

# Apply regex to dataset
for key, items in data.items():
    print(f"\nMatches for {key}:")
    for item in items:
        match = re.findall(regex[key], item)
        # Flatten tuple results from groups
        if match:
            if isinstance(match[0], tuple):
                print([m for m in match[0] if m])
            else:
                print(match)