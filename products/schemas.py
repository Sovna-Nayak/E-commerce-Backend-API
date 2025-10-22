from pydantic import BaseModel, Field

# ---------------- Product Create Schema ----------------
class ProductCreate(BaseModel):
    name: str = Field(..., example="Laptop")
    price: float = Field(..., example=499.99)
    stock: int = Field(..., example=10)

# ---------------- Product Update Schema ----------------
class ProductUpdate(BaseModel):
    name: str = Field(..., example="Laptop")
    price: float = Field(..., example=499.99)
    stock: int = Field(..., example=10)

# ---------------- Product Output Schema ----------------
class ProductOut(BaseModel):
    id: int
    name: str
    price: float
    stock: int

    class Config:
        orm_mode = True




# products/schemas.py
# from pydantic import BaseModel

# class ProductCreate(BaseModel):
#     name: str
#     price: float
#     stock: int   # add this field

# # Base schema shared by create & read
# class ProductBase(BaseModel):
#     name: str
#     price: float
#     description: str | None = None

# # Schema for creating a product
# class ProductCreate(ProductBase):
#     pass

# # Schema for returning a product
# class ProductOut(ProductBase):
#     id: int

#     class Config:
#         orm_mode = True
