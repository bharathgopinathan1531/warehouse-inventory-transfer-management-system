from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Warehouse, Product

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/warehouses/{warehouse_id}/inventory")
def get_warehouse_inventory(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    # Check whether warehouse exists
    warehouse = (
        db.query(Warehouse)
        .filter(Warehouse.id == warehouse_id)
        .first()
    )

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    # Get products for inventory report
    products = db.query(Product).all()

    return {
        "warehouse_id": warehouse.id,
        "warehouse_name": warehouse.warehouse_name,
        "location": warehouse.location,
        "inventory": [
            {
                "product_id": product.id,
                "product_name": product.product_name,
                "sku": product.sku,
                "stock_quantity": product.stock_quantity,
                "unit_price": product.unit_price
            }
            for product in products
        ]
    }