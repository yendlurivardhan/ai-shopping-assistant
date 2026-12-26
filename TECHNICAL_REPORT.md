# AI Shopping Assistant – Technical Report

**Author:** Yendluri Vijay Vardhan

### What Failed

During development, the AI initially returned an incorrect response status and an empty product list even when matching products were available. The dataset also contained missing prices and a price stored as text instead of a number.

During final testing, three out of nine AI-generated responses failed validation. All three involved alternative product recommendations.

### How I Fixed It

I implemented a data-cleaning function to exclude products with missing prices and convert text-formatted prices into integers. I improved the AI prompt by providing the expected response structure, verified product information and clear instructions.

I implemented a validation mechanism that checks product names, prices, response status, duplicate products, missing products and approved response messages. If validation fails, the application rejects the AI response and displays verified catalog data instead.

### Where I Used AI

I used the Llama 3.2 model through Ollama to generate structured shopping responses and select suitable conversational messages. Product filtering, budget calculations, alternative selection and response validation are handled by Python to ensure accuracy.

### Final Results

The application passed all 10 customer-question tests and all six validator unit tests. Of the nine AI-generated responses, six passed validation and three were rejected. The fallback mechanism successfully handled all three rejected responses.

The exact cause of the remaining AI validation failures requires further investigation. However, no invalid AI-generated product information was displayed in these tests.
