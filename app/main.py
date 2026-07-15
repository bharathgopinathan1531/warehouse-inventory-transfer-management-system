from fastapi import FastAPI

from app.database import Base, engine
from app.routers import auth, warehouse, products, transfers, reports

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Warehouse Inventory Transfer Management System",
    description=(
        "FastAPI backend for warehouse inventory "
        "and stock transfer management."
    ),
    version="1.0.0"
)

app.include_router(auth.router)

app.include_router(warehouse.router)

app.include_router(products.router)

app.include_router(transfers.router)

app.include_router(reports.router)


@app.get("/")
def root():
    return {
        "message": (
            "Warehouse Inventory Transfer "
            "Management System API is running"
        )
    }