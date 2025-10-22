from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from orders import models
from auth.router import get_current_user


router = APIRouter(prefix="/orders")

@router.post("/cart")
def add_to_cart(product_id: int, quantity: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
    if not cart:
        cart = models.Cart(user_id=user.id)
    db.add(cart)
    db.commit()
    db.refresh(cart)
    item = models.CartItem(cart_id=cart.id, product_id=product_id, quantity=quantity)
    db.add(item)
    db.commit()
    return {"msg": "Item added"}


@router.get("/cart")
def get_cart(user=Depends(get_current_user), db: Session = Depends(get_db)):
  cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
  return cart


@router.post("/order")
def create_order(user=Depends(get_current_user), db: Session = Depends(get_db)):
    cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
    if not cart or not getattr(cart, "items", None):
        raise HTTPException(status_code=400, detail="Cart empty")
    order = models.Order(user_id=user.id)
    db.add(order)
    db.commit()
    db.refresh(order)
    return {"msg": "Order created", "order_id": order.id}


@router.get("/orders")
def list_orders(user=Depends(get_current_user), db: Session = Depends(get_db)):
    orders = db.query(models.Order).filter(models.Order.user_id == user.id).all()
    return orders

# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from orders import models
# from products.db import SessionLocal, engine
# from auth.router import get_current_user

# models.Base.metadata.create_all(bind=engine)
# router = APIRouter()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.post("/cart")
# def add_to_cart(product_id: int, quantity: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
#     cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
#     if not cart:
#         cart = models.Cart(user_id=user.id)
#         db.add(cart)
#         db.commit()
#         db.refresh(cart)
#     item = models.CartItem(cart_id=cart.id, product_id=product_id, quantity=quantity)
#     db.add(item)
#     db.commit()
#     return {"msg": "Item added"}

# @router.get("/cart")
# def get_cart(user=Depends(get_current_user), db: Session = Depends(get_db)):
#     cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
#     return cart

# @router.post("/order")
# def create_order(user=Depends(get_current_user), db: Session = Depends(get_db)):
#     cart = db.query(models.Cart).filter(models.Cart.user_id == user.id).first()
#     if not cart or not cart.items:
#         raise HTTPException(400, "Cart empty")
#     order = models.Order(user_id=user.id)
#     db.add(order)
#     db.commit()
#     return {"msg": "Order created", "order_id": order.id}

# @router.get("/orders")
# def list_orders(user=Depends(get_current_user), db: Session = Depends(get_db)):
#     orders = db.query(models.Order).filter(models.Order.user_id == user.id).all()
#     return orders
