from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import product_routes
from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.db.database import init_db

settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title=settings.app_name, debug=settings.debug, version="0.1.0", lifespan=lifespan)

register_exception_handlers(app)
app.include_router(product_routes.router, prefix=settings.api_prefix)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello from Agentic Clothing Store"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
