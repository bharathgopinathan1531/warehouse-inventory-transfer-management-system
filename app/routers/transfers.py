from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Query
)
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.dependencies import require_roles, get_current_user
from app.models import Transfer, User
from app.schemas import (
    TransferCreate,
    TransferResponse,
    TransferUpdate
)
from app.services.transfer_service import (
    create_transfer_service,
    update_transfer_status_service
)


router = APIRouter(
    prefix="/transfers",
    tags=["Transfers"]
)


# POST /transfers
@router.post(
    "",
    response_model=TransferResponse,
    status_code=status.HTTP_201_CREATED
)
def create_transfer(
    transfer_data: TransferCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Warehouse Manager"
        )
    )
):
    return create_transfer_service(
        transfer_data,
        db
    )


# GET /transfers
@router.get("")
def get_transfers(
    status: Optional[str] = Query(
        None,
        description="Filter transfers by status"
    ),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    query = db.query(Transfer)

    if status:
        query = query.filter(Transfer.status == status)

    total = query.count()

    transfers = (
        query
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "transfers": transfers
    }


# GET /transfers/{transfer_id}
@router.get(
    "/{transfer_id}",
    response_model=TransferResponse
)
def get_transfer(
    transfer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Warehouse Manager"
        )
    )
):
    transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if transfer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transfer not found"
        )

    return transfer


# PUT /transfers/{transfer_id}
@router.put(
    "/{transfer_id}",
    response_model=TransferResponse
)
def update_transfer(
    transfer_id: int,
    transfer_data: TransferUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "Admin",
            "Warehouse Manager"
        )
    )
):
    transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if transfer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transfer not found"
        )

    return update_transfer_status_service(
        transfer,
        transfer_data.status,
        db
    )