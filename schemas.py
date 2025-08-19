from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class SaleBase(BaseModel):
    product_id: int
    seller_id: int
    quantity: int
    price: float


class SaleCreate(SaleBase):
    pass


class Sale(SaleBase):
    id: int
    sale_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class ProductBase(BaseModel):
    sku: str
    name: str
    brand_id: int
    category_id: int


class ProductCreate(ProductBase):
    pass


class Product(ProductBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class SellerBase(BaseModel):
    name: str


class SellerCreate(SellerBase):
    pass


class Seller(SellerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class BrandBase(BaseModel):
    name: str


class BrandCreate(BrandBase):
    pass


class Brand(BrandBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CategoryBase(BaseModel):
    name: str
    wb_category_id: int


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class SalesStats(BaseModel):
    total_sales: int
    total_revenue: float
    avg_price: float
    products_count: int