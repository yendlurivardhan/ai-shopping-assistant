import re

def parse_query(query):
    query = query.lower().strip()

    categories = {
        "running shoes": ["running shoes", "running shoe"],
        "casual shoes": ["casual shoes", "casual shoe"],
        "t-shirt": ["t-shirt", "t-shirts", "tshirt", "tshirts"],
        "backpack": ["backpack", "backpacks"]
    }

    product_type = None
    max_price = None

    for category, keywords in categories.items():
        if any(keyword in query for keyword in keywords):
            product_type = category
            break

    match = re.search(
        r"(?:under|below|within|up to|budget(?: of)?|less than)\s*₹?\s*(\d[\d,]*)",
        query
    )

    if match:
        max_price = int(match.group(1).replace(",", ""))

    return product_type, max_price