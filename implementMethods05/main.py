from fastapi import FastAPI, Request
from mockdata import products
from dtos import ProductDTO

app = FastAPI()

@app.get("/")
def home():
    return "Sachin Mehta welcomes you to the world of FastAPI"

## Remember we cannot have multiple get paths with the same name.
@app.get("/products")
def contact():
    return products


## Path Parameters

@app.get("/product/{product_id}")
def get_product(product_id: int):

    for ourProduct in products:
        if ourProduct.get("id") == product_id:
            return ourProduct
        
    return {
        "id": "Not Found"
    }



## Query Parameters

# @app.get("/greet")
# def greetings(name: str, age: int):
#     return{
#         "greet": f"Hello! {name}. Hows you. Your age is: {age}"
#     }


@app.get("/greet")
def greetings(request: Request):

    query_params = dict(request._query_params)
    print(query_params)

    return{
        "greet": f"Hello! {query_params.get('name')}. Hows you. Your age is: {query_params.get('age')}"
    }



## Post request

@app.post("/create_product")
def create_product(product_data: ProductDTO):
    product_data = product_data.model_dump()
    # print(product_data)
    products.append(product_data)
    return{
        "status": "Product Created Successfully",
        "data": products
    }


## Put Request

@app.put("/update_product/{product_id}")
def update_product(product_data: ProductDTO, product_id: int):

    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            products[index] = product_data.model_dump()
            return {
                "status": "Product Updated Successfully",
                "product": product_data
            }

    return {
            "error": "Product ID Not Found"
    }


## Delete Request

@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):

    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            deleted_product = products.pop(index)
            return {
                "status": "Product Deleted Successfully",
                "product": deleted_product
            }

    return {
            "error": "Product ID Not Found"
    }