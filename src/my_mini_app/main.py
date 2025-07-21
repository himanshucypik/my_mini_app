from fastapi import FastAPI
from .cli import app as cli_app  # noqa: F401  # just to show CLI exists
from src.my_mini_app.core.logic import add
from src.my_mini_app.models.schemas import Item,Cart
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to My Mini App"}


# @app.post("/add")
# def add_item(item: Item):
#     result = add(item.price, 10)
#     return {"name": item.name, "total": result}
@app.post("/add")
def add_item(item: Item):
    result = add(item.price, item.tax)
    return {"name": item.name, "total": result}

@app.post("/cart/total")
def calc_cart_total(cart: Cart):
    grand_total = sum(add(item.price, item.tax) for item in cart.items)
    return {"total_items": len(cart.items), "grand_total": grand_total}
