from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Query
)
from sqlalchemy.orm import Session
from typing import Optional
from sqlalchemy import or_

from app.database import get_db
from app.dependencies import require_roles, get_current_user
from app.models import Product, User
from app.schemas import (
    ProductCreate,
    ProductResponse,
    ProductUpdate
)


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# POST /products
# Admin and Warehouse Manager
@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Warehouse Manager"
        )
    )
):
    existing_product = db.query(Product).filter(
        Product.sku == product_data.sku
    ).first()

    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="SKU already exists"
        )

    new_product = Product(
        product_name=product_data.product_name,
        sku=product_data.sku,
        stock_quantity=product_data.stock_quantity,
        unit_price=product_data.unit_price
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# GET /products
# Admin and Warehouse Manager
@router.get("")
def get_products(
    search: Optional[str] = Query(
        None,
        description="Search products by name or SKU"
    ),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    query = db.query(Product)

    if search:
        query = query.filter(
            or_(
                Product.product_name.ilike(f"%{search}%"),
                Product.sku.ilike(f"%{search}%")
            )
        )

    total = query.count()
    products = (
        query
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "products": products
    }


# PUT /products/{product_id}
# Admin and Warehouse Manager
@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Warehouse Manager"
        )
    )
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    update_data = product_data.model_dump(
        exclude_unset=True
    )

    # Check SKU uniqueness when SKU is updated
    if "sku" in update_data:
        existing_product = db.query(Product).filter(
            Product.sku == update_data["sku"],
            Product.id != product_id
        ).first()

        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="SKU already exists"
            )

    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product