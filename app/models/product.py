import uuid
from datetime import datetime, timezone

from sqlmodel import Field, SQLModel

class ProductBase(SQLModel):
    name: str
    description: str | None = None
    price: float

class Product(ProductBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime | None = Field(default_factory=lambda: datetime.now(timezone.utc))

class ProductPublic(ProductBase):
    id: uuid.UUID
    created_at: datetime | None = None

class ProductsPublic(SQLModel):
    data: list[ProductsPublic]
    count: int