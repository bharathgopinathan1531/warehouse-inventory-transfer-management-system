from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Product, Transfer, Warehouse
from app.schemas import TransferCreate


VALID_TRANSFER_STATUSES = {
    "Pending",
    "Approved",
    "Completed",
    "Cancelled"
}


def create_transfer_service(
    transfer_data: TransferCreate,
    db: Session
):
    # Rule 1:
    # Source and destination cannot be the same
    if (
        transfer_data.from_warehouse
        == transfer_data.to_warehouse
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "Source and destination warehouses "
                "cannot be the same"
            )
        )

    # Check source warehouse
    source_warehouse = db.query(Warehouse).filter(
        Warehouse.id == transfer_data.from_warehouse
    ).first()

    if source_warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Source warehouse not found"
        )

    # Check destination warehouse
    destination_warehouse = db.query(Warehouse).filter(
        Warehouse.id == transfer_data.to_warehouse
    ).first()

    if destination_warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Destination warehouse not found"
        )

    # Check product
    product = db.query(Product).filter(
        Product.id == transfer_data.product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    # Rule 2:
    # Quantity cannot exceed available stock
    if product.stock_quantity < transfer_data.quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient stock for transfer"
        )

    new_transfer = Transfer(
        from_warehouse=transfer_data.from_warehouse,
        to_warehouse=transfer_data.to_warehouse,
        product_id=transfer_data.product_id,
        quantity=transfer_data.quantity,
        transfer_date=(
            transfer_data.transfer_date
            or datetime.utcnow()
        ),
        status="Pending"
    )

    db.add(new_transfer)
    db.commit()
    db.refresh(new_transfer)

    return new_transfer


def update_transfer_status_service(
    transfer: Transfer,
    new_status: str,
    db: Session
):
    if new_status not in VALID_TRANSFER_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid transfer status"
        )

    # Completed and Cancelled are final states
    if transfer.status in {
        "Completed",
        "Cancelled"
    }:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"{transfer.status} transfer "
                "cannot be modified"
            )
        )

    # Pending can move to Approved or Cancelled
    if transfer.status == "Pending":
        if new_status not in {
            "Approved",
            "Cancelled"
        }:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    "Pending transfer can only be "
                    "Approved or Cancelled"
                )
            )

    # Approved can move to Completed or Cancelled
    elif transfer.status == "Approved":
        if new_status not in {
            "Completed",
            "Cancelled"
        }:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    "Approved transfer can only be "
                    "Completed or Cancelled"
                )
            )

    # Only Completed affects inventory
    if new_status == "Completed":
        product = db.query(Product).filter(
            Product.id == transfer.product_id
        ).first()

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        # Check stock again at completion time
        if product.stock_quantity < transfer.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient stock for transfer"
            )

        product.stock_quantity -= transfer.quantity

    # Cancelled does not change stock
    transfer.status = new_status

    db.commit()
    db.refresh(transfer)

    return transfer