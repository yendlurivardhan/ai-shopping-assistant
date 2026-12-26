def filter_products(products, product_type, max_price):
    result = []

    for product in products:
        if product["type"] != product_type:
            continue

        if not product["stock"]:
            continue

        if max_price is not None:
            if product["price"] > max_price:
                continue

        result.append(product)

    return sorted(result, key=lambda product: product["price"])


def suggest_alternatives(products, product_type, max_price):
    if max_price is None:
        return []

    available = filter_products(products, product_type, None)

    alternatives = sorted(
        available,
        key=lambda product: abs(product["price"] - max_price)
    )

    return alternatives[:2]