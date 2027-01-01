from fastapi import FastAPI, HTTPException

from dtos import ProductDTO, ProductPatchDTO
from mockdata import products

app = FastAPI(
    title="FastAPI CRUD Methods & Pydantic DTOs",
    description="Implementing GET, POST, PUT, PATCH, and DELETE with Pydantic validation.",
    version="0.1.0",
)


@app.get("/")
def home():
    return {
        "message": "Welcome! Open /docs to try GET, POST, PUT, PATCH, and DELETE on /products."
    }


# ---------------------------------------------------------------------------
# GET — Read all products (with optional query parameter filters)
# ---------------------------------------------------------------------------
@app.get("/products")
def get_products(category: str | None = None, max_price: int | None = None):
    results = []

    for product in products:
        if category is not None and product["category"].lower() != category.lower():
            continue

        if max_price is not None and product["price"].lower() > max_price.lower():
            continue

        results.append(product)

    return results


# ---------------------------------------------------------------------------
# GET — Read a single product by ID
# ---------------------------------------------------------------------------
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


# ---------------------------------------------------------------------------
# POST — Create a new product
# ---------------------------------------------------------------------------
@app.post("/products", status_code=201)
def create_product(product_data: ProductDTO):
    for product in products:
        if product["id"] == product_data.id:
            raise HTTPException(status_code=409, detail="Product ID already exists")

    new_product = product_data.model_dump()
    products.append(new_product)
    return {
        "status": "Product created successfully",
        "product": new_product,
    }


# ---------------------------------------------------------------------------
# PUT — Full update (replace an existing product)
# ---------------------------------------------------------------------------
@app.put("/products/{product_id}")
def update_product(product_id: int, product_data: ProductDTO):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            updated_product = product_data.model_dump()
            updated_product["id"] = product_id
            products[index] = updated_product
            return {
                "status": "Product updated successfully",
                "product": updated_product,
            }

    raise HTTPException(status_code=404, detail="Product not found")


# ---------------------------------------------------------------------------
# PATCH — Partial update (only update fields sent in the request body)
# ---------------------------------------------------------------------------
@app.patch("/products/{product_id}")
def patch_product(product_id: int, product_data: ProductPatchDTO):
    updates = product_data.model_dump(exclude_unset=True)

    for index, product in enumerate(products):
        if product["id"] == product_id:
            products[index].update(updates)
            return {
                "status": "Product partially updated successfully",
                "product": products[index],
            }

    raise HTTPException(status_code=404, detail="Product not found")


# ---------------------------------------------------------------------------
# DELETE — Remove a product
# ---------------------------------------------------------------------------
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted_product = products.pop(index)
            return {
                "status": "Product deleted successfully",
                "product": deleted_product,
            }

    raise HTTPException(status_code=404, detail="Product not found")
