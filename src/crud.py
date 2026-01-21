# src/crud.py
from typing import List, Optional
from sqlmodel import Session, select
from src.models import Product
from src.schemas import ProductCreate, ProductUpdate

def create_product(*, session: Session, product: ProductCreate) -> Product:
    """
    Creates a new product in the database.
    """
    # Convert the Pydantic Create schema to a SQLModel Database model
    db_product = Product.from_orm(product)
    session.add(db_product)
    session.commit()
    session.refresh(db_product) # Refresh to get the generated ID
    return db_product

def get_products(*, session: Session) -> List[Product]:
    """
    Retrieves all products from the database.
    """
    statement = select(Product)
    results = session.exec(statement)
    return results.all()

def get_product_by_id(*, session: Session, product_id: int) -> Optional[Product]:
    """
    Retrieves a single product by its ID. Returns None if not found.
    """
    return session.get(Product, product_id)

def update_product(*, session: Session, product_id: int, product_update: ProductUpdate) -> Optional[Product]:
    """
    Updates an existing product.
    """
    db_product = session.get(Product, product_id)
    if not db_product:
        return None
    
    # Update only the fields that were actually sent (exclude_unset=True)
    product_data = product_update.dict(exclude_unset=True)
    for key, value in product_data.items():
        setattr(db_product, key, value)
        
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product

def delete_product(*, session: Session, product_id: int) -> Optional[Product]:
    """
    Deletes a product by ID.
    """
    db_product = session.get(Product, product_id)
    if not db_product:
        return None
        
    session.delete(db_product)
    session.commit()
    return db_product