from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProductVariantCreate(BaseModel):
    sku: str = Field(min_length=1, max_length=120)
    color: str | None = Field(default=None, max_length=80)
    size: str | None = Field(default=None, max_length=40)
    price: Decimal = Field(gt=0)
    is_active: bool = True


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    description: str | None = None
    category: str = Field(min_length=1, max_length=120)
    brand: str | None = Field(default=None, max_length=120)
    base_price: Decimal | None = Field(default=None, gt=0)
    image_urls: list[str] = Field(default_factory=list)
    variants: list[ProductVariantCreate] = Field(min_length=1)


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    description: str | None = None
    category: str | None = Field(default=None, min_length=1, max_length=120)
    brand: str | None = Field(default=None, max_length=120)
    base_price: Decimal | None = Field(default=None, gt=0)
    image_urls: list[str] | None = None


class ProductVariantRead(BaseModel):
    id: str
    product_id: str
    sku: str
    color: str | None
    size: str | None
    price: Decimal
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class ProductRead(BaseModel):
    id: str
    name: str
    description: str | None
    category: str
    brand: str | None
    base_price: Decimal | None
    image_urls: list[str]
    created_at: datetime
    updated_at: datetime
    variants: list[ProductVariantRead]

    model_config = ConfigDict(from_attributes=True)
