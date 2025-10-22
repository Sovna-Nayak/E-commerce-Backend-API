from fastapi import FastAPI
from db import Base, engine

# Routers
from auth.router import router as auth_router
from products.router import router as product_router
from orders.router import router as order_router

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(title="E-commerce API")

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(product_router, prefix="/products", tags=["Products"])
app.include_router(order_router, prefix="/orders", tags=["Orders"])

# Root route
@app.get("/")
def root():
    return {"message": "Welcome to the E-commerce API"}






















# from fastapi import FastAPI
# from auth.router import router as auth_router
# from products.db import Base, engine
# # Create DB tables
# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# app.include_router(auth_router, prefix="/auth", tags=["Auth"])
# from orders.router import router as order_router

# app = FastAPI(title="E-commerce API")

# app.include_router(auth_router, prefix="/auth", tags=["Auth"])
# app.include_router(order_router, prefix="/shop", tags=["Shop"])
