# HTTP Methods & CRUD Operations

Every web API is a conversation between two sides:

- **Client** — browser, mobile app, frontend (`fetch`/`axios`), Postman, or `curl`.
- **Server** — your FastAPI application (often talking to a **database**).

```text
Client  --- Request (Method + URL + optional Body) --->  Server
Client  <-- Response (Status Code + JSON Body) -------  Server
```

The **HTTP method** tells the server *what action* the client wants to perform. Together, these methods map directly to **CRUD** (**C**reate, **R**ead, **U**pdate, **D**elete).

---

## Quick Reference Table

| HTTP Method | CRUD   | Purpose                              | Request Body? | Safe? | Idempotent? | Typical Success Status |
| ----------- | ------ | ------------------------------------ | ------------- | ----- | ----------- | ---------------------- |
| `GET`       | Read   | Fetch one or more resources          | No            | Yes   | Yes         | `200 OK`               |
| `POST`      | Create | Create a new resource                | Yes           | No    | No          | `201 Created`          |
| `PUT`       | Update | Replace an entire existing resource  | Yes           | No    | Yes         | `200 OK`               |
| `PATCH`     | Update | Partially update specific fields     | Yes           | No    | Usually\*   | `200 OK`               |
| `DELETE`    | Delete | Remove an existing resource          | Usually no    | No    | Yes         | `200 OK` / `204 No Content` |

- **Safe:** Does not modify server data (`GET` only reads).
- **Idempotent:** Sending the exact same request multiple times produces the same final state on the server.
  - Calling `DELETE /products/1` twice still leaves product `1` deleted.
  - Calling `POST /products` twice usually creates **two** separate products (not idempotent).

*\*`PATCH` is idempotent when setting a field to a fixed value (e.g., `{"price": 500}`), and non-idempotent for relative changes (e.g., "increment count by 1").*

---

## The Methods in Detail

### 1. `GET` — Read Data

Used when the client wants to **fetch** data without changing anything on the server.

```text
Client  --- GET /products/1 --->  Server  --->  Database
Client  <-- 200 OK + JSON ------  Server  <---  Database
```

- **FastAPI decorator:** `@app.get("/products")` / `@app.get("/products/{product_id}")`
- Pass extra identifiers via **path parameters** (`/products/1`) and filters via **query parameters** (`/products?category=electronics`).

---

### 2. `POST` — Create Data

Used when the client sends new data (in the **request body**, usually JSON) for the server to save.

```text
Client  --- POST /products + JSON Body --->  Server  --->  Database (insert)
Client  <-- 201 Created + Created Item ---  Server  <---  Database
```

- **FastAPI decorator:** `@app.post("/products")`
- The server typically validates the data (with Pydantic in FastAPI), assigns a new ID, stores it, and returns the created record.

---

### 3. `PUT` — Full Update (Replace)

Used when the client wants to **replace** an existing record with a new full copy.

```text
Client  --- PUT /products/1 + Full JSON Body --->  Server  --->  Database (replace)
Client  <-- 200 OK + Updated Item --------------  Server  <---  Database
```

- **FastAPI decorator:** `@app.put("/products/{product_id}")`
- Requires the resource ID (usually in the path) and the complete updated object in the body.

---

### 4. `PATCH` — Partial Update

Used when the client only wants to change **one or a few fields** instead of sending the whole object.

```text
Client  --- PATCH /products/1 + {"price": 12000} --->  Server  --->  Database (update)
Client  <-- 200 OK + Updated Item ------------------  Server  <---  Database
```

- **FastAPI decorator:** `@app.patch("/products/{product_id}")`

> **`PUT` vs `PATCH`:**
> Use `PUT` when replacing the *entire* resource (all fields sent).
> Use `PATCH` when updating *only the fields that changed*.

---

### 5. `DELETE` — Delete Data

Used when the client wants to **remove** an existing record.

```text
Client  --- DELETE /products/1 --->  Server  --->  Database (delete)
Client  <-- 200 OK / 204 No Content  Server  <---  Database
```

- **FastAPI decorator:** `@app.delete("/products/{product_id}")`
- If the ID does not exist, return `404 Not Found`.

---

## Testing HTTP Methods

Typing a URL into a browser address bar **only sends `GET` requests**.

To send `POST`, `PUT`, `PATCH`, or `DELETE`, use any of these tools:

- **FastAPI Swagger UI** — built in at `http://127.0.0.1:8000/docs` (easiest while learning).
- **`curl`** — quick terminal testing (e.g., `curl -X POST http://127.0.0.1:8000/products -H "Content-Type: application/json" -d '{"title":"Mouse"}'`).
- **API clients** — Postman, Insomnia, Bruno, or Thunder Client.
- **Application code** — JavaScript `fetch`/`axios`, Python `httpx`/`requests`, etc.

---

## Key Takeaways (Quick Revision)

1. `GET` reads, `POST` creates, `PUT` replaces, `PATCH` partially updates, `DELETE` removes.
2. Only `GET` is directly triggered from a browser's address bar; other methods require Swagger UI, `curl`, an API client, or code.
3. Return meaningful HTTP status codes (`200`, `201`, `204`, `404`, `422`) instead of returning `200 OK` for everything.
4. Know **safe** vs **idempotent** — `GET` is safe; `GET`, `PUT`, and `DELETE` are idempotent; `POST` is neither.
5. In the next lesson, you'll implement these HTTP methods in FastAPI with Pydantic models.
