def validate_reply(reply, products, is_alternative=False):
    expected_status = "alternatives" if is_alternative else "matches"

    if not isinstance(reply, dict):
        return False

    if reply.get("status") != expected_status:
        return False

    ai_products = reply.get("products")

    if not isinstance(ai_products, list):
        return False

    if len(ai_products) != len(products):
        return False

    expected = {
        product["name"]: product["price"]
        for product in products
    }

    seen = set()

    for product in ai_products:
        if not isinstance(product, dict):
            return False

        name = product.get("name")
        price = product.get("price")

        if not isinstance(name, str):
            return False

        if type(price) is not int:
            return False

        if name not in expected:
            return False

        if price != expected[name]:
            return False

        if name in seen:
            return False

        seen.add(name)

    return seen == set(expected)

def validate_message(reply, is_alternative=False):
    from ai_engine import MATCH_MESSAGES, ALTERNATIVE_MESSAGES

    allowed = ALTERNATIVE_MESSAGES if is_alternative else MATCH_MESSAGES

    return reply.get("message") in allowed