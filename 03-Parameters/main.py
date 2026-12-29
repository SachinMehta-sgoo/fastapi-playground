from fastapi import FastAPI, HTTPException, Request

from mock_data import products

app = FastAPI(
    title="FastAPI Path & Query Parameters",
    description="Beginner-friendly examples of path parameters and query parameters.",
    version="0.1.0",
)


@app.get("/")
def home():
    return {"message": "Welcome! Try /products, /products/1, or /greet?name=Sachin&age=20"}


# ---------------------------------------------------------------------------
# Query Parameters (optional filters)
# GET /products
# GET /products?category=electronics
# GET /products?category=accessories&max_price=4000
# ---------------------------------------------------------------------------

@app.get("/products")
def get_products(category: str | None = None, max_price: int | None = None):
    results = []

    for product in products:
        if category is not None and product["category"].lower() != category.lower():
            continue

        if max_price is not None and product["price"] > max_price:
            continue

        results.append(product)

    return results


# ---------------------------------------------------------------------------
# Path Parameter (identifies a specific resource)
# GET /products/1
# ---------------------------------------------------------------------------
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


# ---------------------------------------------------------------------------
# Query Parameters (required vs optional with default value)
# GET /greet?name=Sachin
# GET /greet?name=Sachin&age=25
# ---------------------------------------------------------------------------
@app.get("/greet")
def greet(name: str, age: int | None = None):
    if age is not None:
        return {"message": f"Hello, {name}! You are {age} years old."}
    return {"message": f"Hello, {name}!"}


# Note: When you don't know the query parameter names ahead of time,
# you can read them dynamically using the public `request.query_params`
# attribute (avoid the private `_query_params`):

# @app.get("/greet")
# def greetings(request: Request):

#     query_params = dict(request._query_params)
#     print(query_params)

#     return{
#         "greet": f"Hello! {query_params.get('name')}. Hows you. Your age is: {query_params.get('age')}"
#     }
