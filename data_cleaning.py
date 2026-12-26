def clean_products(products):
    result = []

    for product in products:
        price = product.get("price")

        if price is None:
            continue

        if isinstance(price, str):
            price = price.replace("₹", "").replace(",", "").strip()

            try:
                price = int(price)
            except ValueError:
                continue

        cleaned_product = product.copy()
        cleaned_product["price"] = price

        result.append(cleaned_product)

    return result