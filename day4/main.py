from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="AI Procurement API")


class PurchaseOrderCreate(BaseModel):
    supplier: str = Field(min_length=2, description="Supplier Name")
    item_name: str
    qty: int = Field(gt=0, description="Quantity must be greater then 0")
    unit_price: float = Field(ge=0)


class PurchaseOrderResponse(PurchaseOrderCreate):
    id: int
    total_amount: float


orders_db: list[PurchaseOrderResponse] = []


@app.post(
    "/orders",
    response_model=PurchaseOrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(order: PurchaseOrderCreate) -> PurchaseOrderResponse:
    new_order = PurchaseOrderResponse(
        id=len(orders_db) + 1,
        supplier=order.supplier,
        item_name=order.item_name,
        qty=order.qty,
        unit_price=order.unit_price,
        total_amount=round(order.qty * order.unit_price, 2),
    )
    orders_db.append(new_order)
    return new_order


@app.get("/orders", response_model=list[PurchaseOrderResponse])
async def list_orders() -> list[PurchaseOrderResponse]:
    return orders_db


@app.get("/orders/{order_id}", response_model=PurchaseOrderResponse)
async def get_order(order_id: int) -> PurchaseOrderResponse:
    for order in orders_db:
        if order.id == order_id:
            return order
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Purchase order #{order_id} not found",
    )
