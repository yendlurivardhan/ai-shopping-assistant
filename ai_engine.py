import ollama
import json

MATCH_MESSAGES = [
    "I found products that match your requirements.",
    "Here are some available products for you.",
    "These products match your search."
]

ALTERNATIVE_MESSAGES = [
    "No products match your budget. Here are the closest alternatives.",
    "I found some alternatives above your budget."
]


def generate_reply(query, products, is_alternative=False):
    status = "alternatives" if is_alternative else "matches"

    messages = ALTERNATIVE_MESSAGES if is_alternative else MATCH_MESSAGES

    product_data = [
        {
            "name": product["name"],
            "price": product["price"]
        }
        for product in products
    ]

    expected = {
        "status": status,
        "message": messages[0],
        "products": product_data
    }

    prompt = f"""
You are a helpful shopping assistant.

Customer question: {query}

Verified response:
{json.dumps(expected, ensure_ascii=False)}

Allowed messages:
{json.dumps(messages)}

Choose one allowed message.
Copy the status and every product name and price exactly.
Return all products.
Do not invent or remove products.
Return only valid JSON.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json",
        options={"temperature": 0}
    )

    return json.loads(response["message"]["content"])