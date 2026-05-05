from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import BadRequestError, NotFoundError
from app.models.product import Product, ProductVariant
from app.repositories.product_repository import ProductRepository
from app.services.embedding_service import EmbeddingService


class ProductService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repository = ProductRepository(db)
        self.embedding_service = EmbeddingService()

    def create_product(self, data: dict) -> Product:
        variant_payloads = data.pop("variants", [])
        product = Product(**data)

        for variant_data in variant_payloads:
            product.variants.append(ProductVariant(**variant_data))

        try:
            self.repository.create(product)
            self.generate_and_store_embedding(product)
            self.db.commit()
            self.db.refresh(product)
            return product
        except IntegrityError as exc:
            self.db.rollback()
            raise BadRequestError("A product variant with that SKU already exists.") from exc

    def get_product(self, product_id: str) -> Product:
        product = self.repository.get(product_id)
        if not product:
            raise NotFoundError("Product not found")
        return product

    def update_product(self, product_id: str, data: dict) -> Product:
        product = self.get_product(product_id)

        for key, value in data.items():
            if value is not None:
                setattr(product, key, value)

        self.generate_and_store_embedding(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete_product(self, product_id: str) -> None:
        product = self.get_product(product_id)
        self.repository.delete(product)
        self.db.commit()

    def generate_and_store_embedding(self, product: Product) -> None:
        text = " ".join(
            part
            for part in [product.name, product.description, product.category, product.brand]
            if part
        )
        embedding = self.embedding_service.embed_text(text)
        if embedding:
            product.embedding = embedding
