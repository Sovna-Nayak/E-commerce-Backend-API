from fastapi import FastAPI
from products.router import router as product_router

app = FastAPI(title="E-commerce API")

app.include_router(product_router)

@app.get("/")
def root():
    return {"message": "Welcome to the E-commerce API"}
