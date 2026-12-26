import json
import csv
from data_cleaning import clean_products
from query_parser import parse_query
from filters import filter_products, suggest_alternatives
from ai_engine import generate_reply
from validator import validate_reply, validate_message

with open("products.json", "r", encoding="utf-8") as file:
    products = clean_products(json.load(file))

test_cases = [
    (
        "Running shoes under 3000",
        "matches",
        [("Nike Run", 2500), ("Campus Lite", 3000)]
    ),
    (
        "Running shoes under 1000",
        "alternatives",
        [("Nike Run", 2500), ("Campus Lite", 3000)]
    ),
    (
        "Casual shoes under 3000",
        "matches",
        [("Sparx Casual", 1200), ("Bata Classic", 1500),
         ("Puma Urban", 2800)]
    ),
    (
        "T-shirts under 1000",
        "matches",
        [("Roadster Casual", 500), ("Adidas Basic", 800),
         ("Nike Cotton", 1000)]
    ),
    (
        "Backpacks under 2000",
        "matches",
        [("Gear Laptop Bag", 900), ("Skybags Travel", 1800)]
    ),
    (
        "Running shoes under 2000",
        "alternatives",
        [("Nike Run", 2500), ("Campus Lite", 3000)]
    ),
    (
        "Running shoes",
        "matches",
        [("Nike Run", 2500), ("Campus Lite", 3000),
         ("Puma Fast", 4500)]
    ),
    (
        "Casual shoes under ₹2,800",
        "matches",
        [("Sparx Casual", 1200), ("Bata Classic", 1500),
         ("Puma Urban", 2800)]
    ),
    (
        "Backpacks under 500",
        "alternatives",
        [("Gear Laptop Bag", 900), ("Skybags Travel", 1800)]
    ),
    (
        "Laptops under 50000",
        "unsupported",
        []
    )
]

rows = []
passed = 0

for number, (query, expected_status, expected_products) in enumerate(
    test_cases, start=1
):
    product_type, max_price = parse_query(query)

    actual_products = []
    ai_status = "Not required"

    if product_type is None:
        actual_status = "unsupported"

    else:
        result = filter_products(
            products, product_type, max_price
        )

        is_alternative = not bool(result)

        if is_alternative:
            result = suggest_alternatives(
                products, product_type, max_price
            )

        actual_status = (
            "alternatives" if is_alternative else "matches"
        )

        display_products = result

        if result:
            try:
                reply = generate_reply(
                    query, result, is_alternative
                )

                valid = (
                    validate_reply(reply, result, is_alternative)
                    and validate_message(reply, is_alternative)
                )

                if valid:
                    ai_status = "Verified"
                    display_products = reply["products"]
                else:
                    ai_status = "Rejected - fallback used"

            except Exception as error:
                ai_status = (
                    f"Error - {type(error).__name__} - fallback used"
                )

        actual_products = [
            (product["name"], product["price"])
            for product in display_products
        ]

    success = (
        expected_status == actual_status
        and sorted(expected_products) == sorted(actual_products)
    )

    status = "PASS" if success else "FAIL"

    if success:
        passed += 1

    rows.append([
        number,
        query,
        f"{expected_status}: {expected_products}",
        f"{actual_status}: {actual_products}",
        ai_status,
        status
    ])

    print(f"\nTest {number}: {query}")
    print(f"Expected: {expected_status}, {expected_products}")
    print(f"Actual: {actual_status}, {actual_products}")
    print(f"AI status: {ai_status}")
    print(f"Result: {status}")

with open(
    "test_results.csv", "w",
    newline="", encoding="utf-8-sig"
) as file:
    writer = csv.writer(file)

    writer.writerow([
        "Test Number",
        "Question",
        "Expected Result",
        "Actual Result",
        "AI Status",
        "Pass or Fail"
    ])

    writer.writerows(rows)

print("\nTEST SUMMARY")
print(f"Total: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {len(test_cases) - passed}")
print("Results saved to test_results.csv")