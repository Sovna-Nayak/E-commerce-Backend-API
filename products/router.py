from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from products.models import Product
from products.redis_client import redis_client
from products.schemas import ProductCreate, ProductOut
import json

router = APIRouter(prefix="/products", tags=["Products"])

# ---------------- LIST PRODUCTS ----------------
@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    cached_products = redis_client.get("products")
    if cached_products:
        return json.loads(cached_products)

    products = db.query(Product).all()
    redis_client.setex(
        "products", 60, json.dumps([dict(id=p.id, name=p.name, price=p.price, stock=p.stock) for p in products])
    )
    return products

# ---------------- CREATE PRODUCT ----------------
@router.post("/", status_code=201, response_model=ProductOut)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())  # Pydantic v2 uses model_dump() instead of dict()
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    # Invalidate cache
    redis_client.delete("products")
    return db_product

# ---------------- UPDATE PRODUCT ----------------
@router.put("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, updated_product: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = updated_product.name
    product.price = updated_product.price
    product.stock = updated_product.stock

    db.commit()
    db.refresh(product)
    redis_client.delete("products")
    return product

# ---------------- DELETE PRODUCT ----------------
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    redis_client.delete("products")
    return {"message": "Product deleted"}
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from products.models import Product
from products.redis_client import redis_client
from products.schemas import ProductCreate, ProductOut
import json

router = APIRouter(prefix="/products", tags=["Products"])

# ---------------- LIST PRODUCTS ----------------
@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    cached_products = redis_client.get("products")
    if cached_products:
        return json.loads(cached_products)

    products = db.query(Product).all()
    redis_client.setex(
        "products", 60, json.dumps([dict(id=p.id, name=p.name, price=p.price, stock=p.stock) for p in products])
    )
    return products

# ---------------- CREATE PRODUCT ----------------
@router.post("/", status_code=201, response_model=ProductOut)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())  # Pydantic v2 uses model_dump() instead of dict()
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    # Invalidate cache
    redis_client.delete("products")
    return db_product

# ---------------- UPDATE PRODUCT ----------------
@router.put("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, updated_product: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = updated_product.name
    product.price = updated_product.price
    product.stock = updated_product.stock

    db.commit()
    db.refresh(product)
    redis_client.delete("products")
    return product

# ---------------- DELETE PRODUCT ----------------
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    redis_client.delete("products")
    return {"message": "Product deleted"}
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from products.models import Product
from products.redis_client import redis_client
from products.schemas import ProductCreate, ProductOut
import json

router = APIRouter(prefix="/products", tags=["Products"])

# ---------------- LIST PRODUCTS ----------------
@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    cached_products = redis_client.get("products")
    if cached_products:
        return json.loads(cached_products)

    products = db.query(Product).all()
    redis_client.setex(
        "products", 60, json.dumps([dict(id=p.id, name=p.name, price=p.price, stock=p.stock) for p in products])
    )
    return products

# ---------------- CREATE PRODUCT ----------------
@router.post("/", status_code=201, response_model=ProductOut)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())  # Pydantic v2 uses model_dump() instead of dict()
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    # Invalidate cache
    redis_client.delete("products")
    return db_product

# ---------------- UPDATE PRODUCT ----------------
@router.put("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, updated_product: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = updated_product.name
    product.price = updated_product.price
    product.stock = updated_product.stock

    db.commit()
    db.refresh(product)
    redis_client.delete("products")
    return product

# ---------------- DELETE PRODUCT ----------------
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    redis_client.delete("products")
    return {"message": "Product deleted"}













# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from db import get_db
# from products.models import Product
# from products.redis_client import redis_client
# from products.schemas import ProductCreate, ProductOut
# import json

# router = APIRouter(prefix="/products", tags=["Products"])

# @router.get("/")
# def list_products(db: Session = Depends(get_db)):
#     cached_products = redis_client.get("products")
#     if cached_products:
#         return json.loads(cached_products)

#     products = db.query(Product).all()
#     products_data = [dict(id=p.id, name=p.name, price=p.price, stock=p.stock) for p in products]

#     redis_client.setex("products", 60, json.dumps(products_data))  # Cache for 1 min
#     return products_data
# # ---------------- CREATE a product ----------------
# @router.post("/", status_code=201 , response_model=ProductOut)
# def create_product(product: Product, db: Session = Depends(get_db)):
#     db.add(product)
#     db.commit()
#     db.refresh(product)
    
#     # Invalidate cache
#     redis_client.delete("products")
    
#     return {"message": "Product created", "product": dict(id=product.id, name=product.name, price=product.price, stock=product.stock)}

# # ---------------- UPDATE a product ----------------
# @router.put("/{product_id}")
# def update_product(product_id: int, updated_product: Product, db: Session = Depends(get_db)):
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
    
#     product.name = updated_product.name
#     product.price = updated_product.price
#     product.stock = updated_product.stock

#     db.commit()
#     db.refresh(product)
    
#     # Invalidate cache
#     redis_client.delete("products")
    
#     return {"message": "Product updated", "product": dict(id=product.id, name=product.name, price=product.price, stock=product.stock)}

# # ---------------- DELETE a product ----------------
# @router.delete("/{product_id}")
# def delete_product(product_id: int, db: Session = Depends(get_db)):
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
    
#     db.delete(product)
#     db.commit()
    
#     # Invalidate cache
#     redis_client.delete("products")
    
#     return {"message": "Product deleted"}