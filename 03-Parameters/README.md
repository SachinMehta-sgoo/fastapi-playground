# Path & Query Parameters in FastAPI

This lesson explains how a client (browser, frontend app, mobile app, or `curl`) sends data to a FastAPI backend inside the URL using **path parameters** and **query parameters**.

## Prerequisites

- Completed `01-Installation` and `02-FirstServer` (Python 3.11+ and [uv](https://docs.astral.sh/uv/))

## Setup & Run

From this directory (`fastapi-playground/03-Parameters`):

```bash
uv sync
uv run fastapi dev main.py
```

The server starts at `http://127.0.0.1:8000` and interactive docs are available at `http://127.0.0.1:8000/docs`.

---

## Quick Anatomy of a URL

```text
http://127.0.0.1:8000/products/2?include_stock=true&currency=INR
                     \_________/ \_____________________________/
                      Path         Query String (?key=value&...)
                      (2 = path parameter)
```

---

## 1. Path Parameters

**Purpose:** Identify a **specific resource** (for example: one product, one user, one order).

- Written inside curly braces `{...}` in the route path.
- Always **required** — without it, the URL matches a different route (or returns `404`).
- FastAPI converts and validates the value based on its type hint (e.g., `product_id: int`). Passing `/products/abc` automatically returns `422 Unprocessable Entity`.

```python
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")
```

Example request:

```bash
GET /products/1
```

If no product matches ID `99`, returning `HTTPException(status_code=404, ...)` sends a proper HTTP `404 Not Found` status instead of `200 OK` with an error message inside the body.

---

## 2. Query Parameters

**Purpose:** **Filter, search, sort, paginate, or customize** results.

- Written after `?` as `key=value` pairs, separated by `&`.
- Any function parameter that is **not** in the route path is automatically treated as a query parameter by FastAPI.
- **Required vs Optional:**
  - `name: str` → **required** (no default value).
  - `age: int | None = None` → **optional** (has a default value).
  - `location: str = "India"` → **optional** with a default value.

```python
@app.get("/greet")
def greet(name: str, age: int | None = None):
    if age is not None:
        return {"message": f"Hello, {name}! You are {age} years old."}
    return {"message": f"Hello, {name}!"}
```

Example requests:

```bash
GET /greet?name=Sachin
GET /greet?name=Sachin&age=25
```

### Reading Dynamic / Unknown Query Parameters

Most of the time, declare typed query parameters directly in your function signature so FastAPI validates and documents them automatically.

If you truly don't know the parameter names ahead of time, inject `Request` and read the public **`request.query_params`** attribute (avoid the private `request._query_params`):

```python
from fastapi import Request

@app.get("/debug-query")
def debug_query(request: Request):
    return dict(request.query_params)
```

---

## Path vs Query Parameters (Side-by-Side)

| Feature            | Path Parameter                   | Query Parameter                       |
| ------------------ | -------------------------------- | ------------------------------------- |
| Location in URL    | Inside path (`/products/1`)      | After `?` (`/products?category=electronics`) |
| Main purpose       | Identify one specific resource   | Filter, sort, search, paginate        |
| Required?          | Always required                  | Optional (unless no default is given) |
| Multiple values?   | Fixed in route template          | Flexible (`?a=1&b=2&c=3`)             |
| Typical example    | `GET /users/42`                  | `GET /users?role=admin&limit=10`      |

You can also **combine both** in one endpoint when needed:

```python
# GET /users/42/orders?status=shipped
@app.get("/users/{user_id}/orders")
def get_user_orders(user_id: int, status: str | None = None):
    ...
```

---

## Available Endpoints in This Lesson

Mock products are stored in [mock_data.py](./mock_data.py) (6 sample products across `electronics`, `accessories`, and `furniture`).

| Method | Endpoint                                       | What it demonstrates               |
| ------ | ---------------------------------------------- | ---------------------------------- |
| `GET`  | `/`                                            | Welcome message with sample links  |
| `GET`  | `/products`                                    | List all products                  |
| `GET`  | `/products?category=electronics`               | Optional query filter              |
| `GET`  | `/products?category=accessories&max_price=4000`| Multiple optional query filters    |
| `GET`  | `/products/1`                                  | Path parameter lookup              |
| `GET`  | `/products/99`                                 | Proper `404 Not Found` response    |
| `GET`  | `/greet?name=Sachin&age=25`                    | Required + optional query params   |

Try them with `curl`:

```bash
curl http://127.0.0.1:8000/products
curl "http://127.0.0.1:8000/products?category=electronics"
curl "http://127.0.0.1:8000/products?category=accessories&max_price=4000"
curl http://127.0.0.1:8000/products/2
curl http://127.0.0.1:8000/products/99
curl "http://127.0.0.1:8000/greet?name=Sachin&age=25"
```

---

## Key Takeaways (Quick Revision)

1. Use **path parameters** to answer *"which specific item?"* (`/products/1`).
2. Use **query parameters** to answer *"how should I filter/customize the result?"* (`/products?category=electronics&max_price=20000`).
3. Function parameters matching `{name}` in the path are path params; all other scalar parameters are query params.
4. Type hints give you **free parsing, validation (`422` errors), and Swagger docs (`/docs`)**.
5. Raise `HTTPException(status_code=404, detail="...")` when a requested resource does not exist.
6. If you ever need raw dynamic query params, use `request.query_params` (public API), not `request._query_params`.
