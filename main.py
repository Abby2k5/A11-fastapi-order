from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

orders = []

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class OrderItem(BaseModel):
    product_name: str
    quantity: int
    price_per_unit: float

class Order(BaseModel):
    customer_name: str
    shipping_address: Address
    items: list[OrderItem]
    discount_percent: float = Field(default=0)

@app.post("/order")
def place_order(order: Order):
    total = sum(i.quantity * i.price_per_unit for i in order.items)

    discount = total * (order.discount_percent / 100)
    total = total - discount

    orders.append(order)

    return {
        "message": "Order placed!",
        "total_price": total,
        "order": order
    }

@app.get("/orders")
def get_orders():
    return orders
