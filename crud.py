from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import models
import schemas


# CRUD для продавцов
def get_seller(db: Session, seller_id: int):
    return db.query(models.Seller).filter(models.Seller.id == seller_id).first()


def get_seller_by_name(db: Session, name: str):
    return db.query(models.Seller).filter(models.Seller.name == name).first()


def get_sellers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Seller).offset(skip).limit(limit).all()


def create_seller(db: Session, seller: schemas.SellerCreate):
    db_seller = models.Seller(name=seller.name)
    db.add(db_seller)
    db.commit()
    db.refresh(db_seller)
    return db_seller


# CRUD для продуктов
def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def get_product_by_sku(db: Session, sku: str):
    return db.query(models.Product).filter(models.Product.sku == sku).first()


def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()


def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(
        sku=product.sku,
        name=product.name,
        brand_id=product.brand_id,
        category_id=product.category_id
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


# CRUD для продаж
def get_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Sale).offset(skip).limit(limit).all()


def get_sales_by_seller(db: Session, seller_id: int):
    return db.query(models.Sale).filter(models.Sale.seller_id == seller_id).all()


def get_sales_by_category(db: Session, category_id: int):
    return (db.query(models.Sale)
            .join(models.Product)
            .filter(models.Product.category_id == category_id)
            .all())


def create_sale(db: Session, sale: schemas.SaleCreate):
    db_sale = models.Sale(
        product_id=sale.product_id,
        seller_id=sale.seller_id,
        quantity=sale.quantity,
        price=sale.price
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale


# Статистика
def get_sales_stats(db: Session, category_id: Optional[int] = None):
    query = db.query(
        func.sum(models.Sale.quantity).label("total_sales"),
        func.sum(models.Sale.quantity * models.Sale.price).label("total_revenue"),
        func.avg(models.Sale.price).label("avg_price"),
        func.count(models.Product.id.distinct()).label("products_count")
    ).join(models.Product)

    if category_id:
        query = query.filter(models.Product.category_id == category_id)

    return query.first()