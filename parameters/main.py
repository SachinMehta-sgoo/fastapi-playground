from fastapi import FastAPI, Request
from mockdata import products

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