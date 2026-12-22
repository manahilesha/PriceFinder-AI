# PriceFinder AI

## Project Overview
PriceFinder AI is a simple AI-powered application built using Python and Google's Gemini API. It allows users to ask about product prices and uses a Python function to retrieve the information from a local JSON file.

## Technologies Used
- Python
- Google Gemini API
- Google GenAI Python SDK
- JSON

## Features
- AI-powered product price lookup.
- Python function for searching product prices.
- Local JSON file for product data.
- User-friendly input and output.

## How It Works (Tool-Use Loop)

1. The user enters a product-related question.
2. The question is sent to the Gemini AI model.
3. The AI identifies when it needs the product price lookup tool.
4. Gemini calls the Python function `get_product_price()`.
5. The function searches the `products.json` file.
6. The function returns the product price.
7. The AI provides the result to the user.

## Project Structure

- `main.py` – Main Python application and AI tool.
- `products.json` – Stores product names and prices.
- `README.md` – Project documentation.

## How to Run

1. Install Python.
2. Install the required library:

   `pip install google-genai`

3. Set your Gemini API key as an environment variable named `GEMINI_API_KEY`.
4. Run:

   `py main.py`

## Example

**Input:** laptop

**Output:** The price of laptop is Rs. 150000.

## Author
Manahil Esha