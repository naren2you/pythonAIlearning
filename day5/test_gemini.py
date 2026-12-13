import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()


class ExtractedOrder(BaseModel):
    supplier: str
    item_name: str
    qty: int
    unit_price: float
    delivery_date: str = ""


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

raw_email = (
    "Hi team, this is Suresh from Nilgiri Roasters. "
    "Confirming your order for 10 packs of Filter Coffee Blend at 480 each. "
    "We will deliver on Friday, Dec 18."
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"Extract the purchase order details from this email:\n\n{raw_email}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ExtractedOrder,
    ),
)

if not response.text:
    raise ValueError("Gemini returned an empty response")

order = ExtractedOrder.model_validate_json(response.text)
print(order.model_dump_json(indent=2))
