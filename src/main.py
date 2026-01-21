# src/main.py
from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session
from src.database import create_db_and_tables, get_session
from src.schemas import ProductCreate, ProductResponse, ProductUpdate
from src import crud

# Initialize the API
app = FastAPI(title="Product Catalog API")

# Create tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Product Catalog API"}

# --- ENDPOINTS ---

@app.post("/products/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_new_product(product: ProductCreate, session: Session = Depends(get_session)):
    return crud.create_product(session=session, product=product)

@app.get("/products/", response_model=List[ProductResponse])
def read_products(session: Session = Depends(get_session)):
    return crud.get_products(session=session)

@app.get("/products/{product_id}", response_model=ProductResponse)
def read_product(product_id: int, session: Session = Depends(get_session)):
    db_product = crud.get_product_by_id(session=session, product_id=product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product

@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, session: Session = Depends(get_session)):
    db_product = crud.update_product(session=session, product_id=product_id, product_update=product)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product

@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, session: Session = Depends(get_session)):
    db_product = crud.delete_product(session=session, product_id=product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return None