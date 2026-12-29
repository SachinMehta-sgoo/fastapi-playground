# Implementing HTTP Methods & Pydantic DTOs

This lesson puts the concepts from `04-HttpMethods` into practice by implementing full **CRUD** (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) on an in-memory product list using **Pydantic** models for request body validation.

## Prerequisites

- Completed `03-Parameters` and `04-HttpMethods` (Python 3.11+ and [uv](https://docs.astral.sh/uv/))

## Setup & Run

From this directory (`fastapi-playground/05-ImplementMethods`):

```bash
uv sync
uv run fastapi dev main.py
```

Open **`http://127.0.0.1:8000/docs`** in your browser to test every endpoint interactively with Swagger UI.

---

## 3 Ways Data Is Sent to an API

| Source         | Where it lives                       | Common use                       |
| -------------- | ------------------------------------ | -------------------------------- |
| **Parameters** | URL path (`/products/1`) or query (`?category=electronics`) | Identify or filter resources |
| **Body**       | JSON payload inside the HTTP request | Send structured data (`POST`, `PUT`, `PATCH`) |
| **Headers**    | HTTP metadata (`Authorization`, `Content-Type`) | Auth tokens, content format, tracing |

- Data sent *from client to server* in the body is the **request body**.
- Data sent *from server back to client* is the **response body**.

---

## What Are DTOs & Pydantic?

- A **DTO (Data Transfer Object)** defines the exact shape and data types expected for a request or response.
- In FastAPI, DTOs are written with **Pydantic** (`BaseModel`).
- Pydantic validates incoming JSON automatically before your endpoint code even runs:
  - Fields **without** a default value (like `title: str`) are **required**.
  - Fields **with** a default value (like `price: int = 0`) are **optional**.
  - Invalid or missing fields automatically return **`422 Unprocessable Entity`** with a clear error message.

```python
class ProductDTO(BaseModel):
    id: int
    title: str
    category: str
    price: int = 0
    count: int = 0
```

- `product_data.model_dump()` converts a Pydantic object into a plain Python `dict`.
- `product_data.model_dump(exclude_unset=True)` returns **only the fields the client actually sent** — ideal for `PATCH` partial updates so untouched fields aren't overwritten with `None`.

---

## Files in This Lesson

| File          | Purpose                                                      |
| ------------- | ------------------------------------------------------------ |
| [main.py](./main.py) | FastAPI app implementing `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| [dtos.py](./dtos.py) | `ProductDTO` (create/replace) and `ProductPatchDTO` (partial update) |
| [mockdata.py](./mockdata.py) | In-memory list of 6 sample products reused from `03-Parameters` |

---

## Available Endpoints

Notice the RESTful URL convention: **the URL names the resource (`/products`), and the HTTP method describes the action** (so we use `POST /products` instead of `POST /create_product`).

| Method   | Path                   | Status | Description                          |
| -------- | ---------------------- | ------ | ------------------------------------ |
| `GET`    | `/`                    | `200`  | Welcome message                      |
| `GET`    | `/products`            | `200`  | List all products (supports `?category=` and `?max_price=`) |
| `GET`    | `/products/{product_id}` | `200` / `404` | Get a single product by ID  |
| `POST`   | `/products`            | `201` / `409` | Create a new product        |
| `PUT`    | `/products/{product_id}` | `200` / `404` | Replace an existing product |
| `PATCH`  | `/products/{product_id}` | `200` / `404` | Update specific fields only |
| `DELETE` | `/products/{product_id}` | `200` / `404` | Delete a product            |

### Quick `curl` Examples

```bash
# Create (POST)
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{"id": 7, "title": "USB Hub", "category": "accessories", "price": 1200, "count": 18}'

# Full replace (PUT)
curl -X PUT http://127.0.0.1:8000/products/7 \
  -H "Content-Type: application/json" \
  -d '{"id": 7, "title": "USB-C Hub", "category": "accessories", "price": 1500, "count": 12}'

# Partial update (PATCH)
curl -X PATCH http://127.0.0.1:8000/products/7 \
  -H "Content-Type: application/json" \
  -d '{"price": 1400}'

# Delete (DELETE)
curl -X DELETE http://127.0.0.1:8000/products/7
```

---

## Key Takeaways (Quick Revision)

1. Use **Pydantic `BaseModel`** classes (DTOs) to validate request bodies automatically.
2. Convert validated models to dicts with `.model_dump()`, and use `.model_dump(exclude_unset=True)` for `PATCH`.
3. Keep URLs RESTful: use nouns (`/products`, `/products/{id}`) and let HTTP verbs (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) express the action.
4. Return accurate HTTP status codes (`201` on create, `404` when missing, `409` on duplicate ID, `422` auto-generated on invalid input).
5. Because `mockdata.py` lives in memory, restarting the server resets all changes back to the original 6 products.
