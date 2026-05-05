from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.product import Product


class ProductRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, product: Product) -> Product:
        self.db.add(product)
        self.db.flush()
        return product

    def get(self, product_id: str) -> Product | None:
        stmt = select(Product).options(selectinload(Product.variants)).where(Product.id == product_id)
        return self.db.scalar(stmt)

    def delete(self, product: Product) -> None:
        self.db.delete(product)
        self.db.flush()
