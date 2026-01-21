# tests/unit/test_api.py
from fastapi import status

def test_root_endpoint(client):
    """Test the root endpoint returns correct message"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Product Catalog API"}

def test_create_product(client):
    """Test creating a new product"""
    product_data = {
        "name": "Test Laptop",
        "description": "A powerful testing machine",
        "price": 999.99,
        "stock": 10
    }
    response = client.post("/products/", json=product_data)
    
    # Check if the API returns 201 Created
    assert response.status_code == status.HTTP_201_CREATED
    
    # Check if the returned data matches what we sent
    data = response.json()
    assert data["name"] == product_data["name"]
    assert data["price"] == product_data["price"]
    assert "id" in data