import json
from data_cleaning import clean_products
from query_parser import parse_query
from filters import filter_products, suggest_alternatives
from ai_engine import generate_reply
from validator import validate_reply, validate_message

with open("products.json", "r", encoding="utf-8") as file:
    products = clean_products(json.load(file))

query = input("Ask your shopping question: ")

product_type, max_price = parse_query(query)

if product_type is None:
    print("Please specify a supported product type.")

else:
    result = filter_products(products, product_type, max_price)

    is_alternative = not bool(result)

    if is_alternative:
        result = suggest_alternatives(
            products, product_type, max_price
        )

    if result:
        try:
            reply = generate_reply(query, result, is_alternative)

            valid = (
                validate_reply(reply, result, is_alternative)
                and validate_message(reply, is_alternative)
            )

        except Exception:
            valid = False

        if valid:
            print("\nAI response verified successfully.")
            print(reply["message"])
            display_products = reply["products"]

        else:
            print("\nAI response rejected. Using verified data.")

            if is_alternative:
                print("No products match your budget.")
                print("Closest available alternatives:")
            else:
                print("Products matching your requirements:")

            display_products = result

        for product in display_products:
            print(f'{product["name"]} - ₹{product["price"]:,}')

    else:
        print("No available products or alternatives found.")