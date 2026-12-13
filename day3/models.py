from pydantic import BaseModel, Field, ValidationError


class PurchaseOrderItem(BaseModel):
    name: str
    qty: int = Field(gt=0, description="Quantity must be greater than zero")
    unit_price: float = Field(gt=0, description="Unit price must be greater than zero")
    urgent: bool = False


raw_llm_output = {
    "name": "Arabica Coffee Beans (1kg)",
    "qty": "3",
    "unit_price": "14.50",
}


item = PurchaseOrderItem.model_validate(raw_llm_output)
print("Validated Item Json:")
print(item.model_dump_json(indent=2))


print("\n Testing invalid data: ")
try:
    PurchaseOrderItem(name="Paper Cups", qty=0, unit_price=5.0)
except ValidationError as e:
    print("Caught expected validation error:", e.errors()[0]["msg"])
