import json
import streamlit as st
from pathlib import Path
from data_cleaning import clean_products
from query_parser import parse_query
from filters import filter_products, suggest_alternatives
from ai_engine import generate_reply
from validator import validate_reply, validate_message

st.set_page_config(
    page_title="AI Shopping Assistant",
    page_icon="🛍️",
    layout="centered"
)

@st.cache_data
def load_products():
    path = Path(__file__).parent / "products.json"

    with open(path, "r", encoding="utf-8") as file:
        return clean_products(json.load(file))


products = load_products()

st.title("🛍️ AI Shopping Assistant")
st.caption("Smart recommendations. Verified prices.")

with st.sidebar:
    st.header("About")
    st.write("AI-powered product discovery assistant.")

    st.subheader("Available categories")

    st.write("• Running shoes")
    st.write("• Casual shoes")
    st.write("• T-shirts")
    st.write("• Backpacks")

    st.subheader("Technology")
    st.write("Python")
    st.write("Ollama - Llama 3.2")
    st.write("Streamlit")
    st.write("Deterministic validation")

st.divider()

with st.form("shopping_form"):
    query = st.text_input(
        "What are you looking for?",
        placeholder="Running shoes under 3000"
    )

    search = st.form_submit_button(
        "Find Products",
        use_container_width=True,
        type="primary"
    )

if search:

    if not query.strip():
        st.warning("Please enter a shopping question.")

    else:
        product_type, max_price = parse_query(query)

        if product_type is None:
            st.warning("Please enter a supported product type.")

        else:
            col1, col2 = st.columns(2)

            col1.metric(
                "Product type",
                product_type.title()
            )

            col2.metric(
                "Maximum budget",
                f"₹{max_price:,}"
                if max_price is not None
                else "No limit"
            )

            result = filter_products(
                products, product_type, max_price
            )

            is_alternative = not bool(result)

            if is_alternative:
                result = suggest_alternatives(
                    products, product_type, max_price
                )

            if result:

                with st.spinner("Generating and verifying AI response..."):

                    try:
                        reply = generate_reply(
                            query, result, is_alternative
                        )

                        valid = (
                            validate_reply(
                                reply, result, is_alternative
                            )
                            and validate_message(
                                reply, is_alternative
                            )
                        )

                    except Exception:
                        valid = False

                if valid:
                    st.success("AI response verified successfully.")
                    st.write(reply["message"])
                    display_products = reply["products"]

                else:
                    st.warning(
                        "AI response rejected or unavailable. "
                        "Showing verified catalog data."
                    )

                    display_products = result

                if is_alternative:
                    st.info(
                        "No products match your budget. "
                        "Showing closest available alternatives."
                    )

                else:
                    st.subheader("Matching Products")

                for product in display_products:

                    with st.container(border=True):

                        if is_alternative:
                            st.markdown(":red[**ABOVE BUDGET**]")

                        left, right = st.columns([3, 1])

                        with left:
                            st.subheader(product["name"])
                            st.caption(product_type.title())
                            st.markdown(":green[● In stock]")

                        with right:
                            st.metric(
                                "Price",
                                f'₹{product["price"]:,}'
                            )

                        if is_alternative:
                            difference = product["price"] - max_price

                            st.markdown(
                                f":red[₹{difference:,} above your budget]"
                            )

            else:
                st.warning(
                    "No available products or alternatives found."
                )

st.divider()
st.caption("Powered by Python, Ollama and Streamlit")