# AI Shopping Assistant

An AI-powered shopping assistant that recommends products based on customer requirements, budget and stock availability.

## Features

- Natural language shopping queries
- Product category and budget extraction
- Product price cleaning
- In-stock product filtering
- Closest alternative recommendations
- Local AI response generation using Llama 3.2
- Product name and price validation
- Safe fallback for invalid AI responses
- Interactive Streamlit interface

## Technology Stack

- Python
- Ollama
- Llama 3.2
- Streamlit
- JSON
- Regular Expressions

## Dataset

The synthetic dataset contains 20 products across four categories:

- Running shoes
- Casual shoes
- T-shirts
- Backpacks

The dataset includes two products with missing prices, one text-formatted price and two out-of-stock products.

## Installation

Install Python and Ollama.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Download the AI model:

```bash
ollama pull llama3.2
```

Ensure Ollama is running.

## Run the Application

For the web interface:

```bash
python -m streamlit run app.py
```

For the command-line interface:

```bash
python main.py
```

## Run Tests

```bash
python test_assistant.py
python test_validator.py
```

## Example Queries

- Running shoes under 3000
- Casual shoes under 2800
- Backpacks under 500
- T-shirts under 1000

## System Workflow

1. Receive the customer question.
2. Extract product category and maximum budget.
3. Filter cleaned catalog data.
4. Find alternatives if no products match.
5. Generate a structured AI response.
6. Validate product names, prices and response status.
7. Display the validated response or verified catalog fallback.

## Test Results

- Total customer questions: 10
- Application tests passed: 10
- Application tests failed: 0
- AI responses verified: 6
- AI responses rejected: 3
- AI not required: 1
- Validator unit tests passed: 6/6

The three rejected AI responses were safely replaced with verified catalog data.

Detailed results are available in test_results.csv.

## Limitations

- Supports four predefined product categories.
- Missing-price products are excluded.
- Budget limits are inclusive.
- AI responses are restricted to approved messages and verified product information.
- AI generation requires a running local Ollama service.
- Alternative recommendations are selected from the same category.

## Security

The application uses a local AI model and does not require an external API key.

## Author

Yendluri Vijay Vardhan
