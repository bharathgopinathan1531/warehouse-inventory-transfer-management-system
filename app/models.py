from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from app.database import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False)
    
class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(
        String(150),
        nullable=False
    )
    location = Column(
        String(200),
        nullable=False
    )
    manager_name = Column(
        String(100),
        nullable=False
    )
    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )    
    
class Product(Base):
    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String(150),
        nullable=False
    )

    sku = Column(
        String(100),
        unique=True,
        index=True,
        nullable=False
    )

    stock_quantity = Column(
        Integer,
        default=0,
        nullable=False
    )

    unit_price = Column(
        Float,
        nullable=False
    )    
    
class Transfer(Base):
    __tablename__ = "transfers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    from_warehouse = Column(
        Integer,
        nullable=False
    )

    to_warehouse = Column(
        Integer,
        nullable=False
    )

    product_id = Column(
        Integer,
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )

    transfer_date = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    status = Column(
        String(50),
        default="Pending",
        nullable=False
    )    