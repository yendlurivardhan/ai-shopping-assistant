from validator import validate_reply

products = [
    {"name": "Nike Run", "price": 2500},
    {"name": "Campus Lite", "price": 3000}
]

test_cases = [
    (
        "Correct response",
        {
            "status": "matches",
            "products": [
                {"name": "Nike Run", "price": 2500},
                {"name": "Campus Lite", "price": 3000}
            ]
        },
        True
    ),
    (
        "Incorrect price",
        {
            "status": "matches",
            "products": [
                {"name": "Nike Run", "price": 1500},
                {"name": "Campus Lite", "price": 3000}
            ]
        },
        False
    ),
    (
        "Invented product",
        {
            "status": "matches",
            "products": [
                {"name": "Nike Ultra", "price": 2500},
                {"name": "Campus Lite", "price": 3000}
            ]
        },
        False
    ),
    (
        "Missing product",
        {
            "status": "matches",
            "products": [
                {"name": "Nike Run", "price": 2500}
            ]
        },
        False
    ),
    (
        "Duplicate product",
        {
            "status": "matches",
            "products": [
                {"name": "Nike Run", "price": 2500},
                {"name": "Nike Run", "price": 2500}
            ]
        },
        False
    ),
    (
        "Incorrect status",
        {
            "status": "alternatives",
            "products": [
                {"name": "Nike Run", "price": 2500},
                {"name": "Campus Lite", "price": 3000}
            ]
        },
        False
    )
]

passed = 0

for name, reply, expected in test_cases:
    actual = validate_reply(reply, products)

    if actual == expected:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"

    print(f"{name}: {status}")

print(f"\nTotal passed: {passed}/{len(test_cases)}")