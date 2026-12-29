from pydantic import BaseModel


# DTO (Data Transfer Object) used for POST (create) and PUT (full replace).
# Fields without a default value are required; missing them returns 422.
class ProductDTO(BaseModel):
    id: int
    title: str
    category: str
    price: int = 0
    count: int = 0


# Optional-field DTO used for PATCH (partial update).
# Only the fields sent by the client are updated.
class ProductPatchDTO(BaseModel):
    title: str | None = None
    category: str | None = None
    price: int | None = None
    count: int | None = None
