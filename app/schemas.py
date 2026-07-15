from pydantic import BaseModel, EmailStr, Field
from typing import Literal
from datetime import datetime


class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)
    role: Literal["Admin", "Warehouse Manager"]


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    model_config = {
        "from_attributes": True
    }


class Token(BaseModel):
    access_token: str
    token_type: str
    
class WarehouseCreate(BaseModel):
    warehouse_name: str = Field(
        min_length=2,
        max_length=150
    )
    location: str = Field(
        min_length=2,
        max_length=200
    )
    manager_name: str = Field(
        min_length=2,
        max_length=100
    )
    is_active: bool = True


class WarehouseUpdate(BaseModel):
    warehouse_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )
    location: str | None = Field(
        default=None,
        min_length=2,
        max_length=200
    )
    manager_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )
    is_active: bool | None = None


class WarehouseResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    manager_name: str
    is_active: bool

    model_config = {
        "from_attributes": True
    }   
    
class ProductCreate(BaseModel):
    product_name: str = Field(
        min_length=2,
        max_length=150
    )

    sku: str = Field(
        min_length=2,
        max_length=100
    )

    stock_quantity: int = Field(
        ge=0
    )

    unit_price: float = Field(
        gt=0
    )


class ProductUpdate(BaseModel):
    product_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    sku: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    stock_quantity: int | None = Field(
        default=None,
        ge=0
    )

    unit_price: float | None = Field(
        default=None,
        gt=0
    )


class ProductResponse(BaseModel):
    id: int
    product_name: str
    sku: str
    stock_quantity: int
    unit_price: float

    model_config = {
        "from_attributes": True
    }    
    
class TransferCreate(BaseModel):
    from_warehouse: int
    to_warehouse: int
    product_id: int

    quantity: int = Field(
        gt=0
    )

    transfer_date: datetime | None = None


class TransferUpdate(BaseModel):
    status: str


class TransferResponse(BaseModel):
    id: int
    from_warehouse: int
    to_warehouse: int
    product_id: int
    quantity: int
    transfer_date: datetime
    status: str

    model_config = {
        "from_attributes": True
    }     