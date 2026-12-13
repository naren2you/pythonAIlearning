import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=api_key)
app = FastAPI(title="AI Order Extractor API")


class EmailExtractRequest(BaseModel):
    email_text: str = Field(min_length=10, description="Raw supplier email text")


class ExtractedOrder(BaseModel):
    supplier: str
    item_name: str
    qty: int
    unit_price: float = 0.0
    stated_total: float = 0.0
    delivery_date: str = ""


class ExtractedOrderResponse(BaseModel):
    supplier: str
    item_name: str
    qty: int
    unit_price: float
    delivery_date: str
    total_amount: float


@app.post(
    "/extracted-order",
    response_model=ExtractedOrderResponse,
    status_code=status.HTTP_200_OK,
)
async def extracted_order(payload: EmailExtractRequest) -> ExtractedOrderResponse:
    prompt = (
        "Extract the purchase order details from the following supplier email. "
        "Do NOT calculate or divide prices yourself:\n"
        "- Set unit_price ONLY if a per-item price is explicitly stated (otherwise 0).\n"
        "- Set stated_total ONLY if a total bill amount is explicitly stated (otherwise 0).\n"
        "- If no delivery date is mentioned, return an empty string for delivery_date.\n\n"
        f"{payload.email_text}"
    )

    try:
        response = await client.aio.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ExtractedOrder,
            ),
        )
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Gemini API error: {exc}",
        ) from exc

    if not response.text:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Gemini returned an empty response",
        )

    try:
        extracted = ExtractedOrder.model_validate_json(response.text)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Invalid Gemini response: {exc}",
        ) from exc

    if extracted.qty <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Extracted quantity must be greater than 0",
        )

    # Let Python compute the missing figure so stated totals keep exact precision
    if extracted.stated_total > 0 and extracted.unit_price == 0:
        total_amount = round(extracted.stated_total, 2)
        unit_price = round(total_amount / extracted.qty, 2)
    elif extracted.unit_price > 0 and extracted.stated_total == 0:
        unit_price = round(extracted.unit_price, 2)
        total_amount = round(extracted.qty * unit_price, 2)
    else:
        unit_price = round(extracted.unit_price, 2)
        total_amount = round(extracted.stated_total, 2)

    return ExtractedOrderResponse(
        supplier=extracted.supplier,
        item_name=extracted.item_name,
        qty=extracted.qty,
        unit_price=unit_price,
        delivery_date=extracted.delivery_date,
        total_amount=total_amount,
    )
