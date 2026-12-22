
import json
from google import genai
import os

# Load product data
with open("products.json", "r") as file:
    products = json.load(file)

# Our tool: find product price
def get_product_price(product_name: str) -> str:
    """Find the price of a product."""

    product_name = product_name.lower()

    if product_name in products:
        return f"The price of {product_name} is Rs. {products[product_name]}"

    return "Sorry, product not found."


# Connect to Gemini
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

# Ask the AI
question = input("What product price do you want to know? ")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question,
    config=genai.types.GenerateContentConfig(
        tools=[get_product_price]
    )
)

print("\nAI:", response.text)
