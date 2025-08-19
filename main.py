from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
import crud
import services
from database import SessionLocal, engine, get_db
from fastapi.middleware.cors import CORSMiddleware
import asyncio

# Создаем таблицы
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="WB Sales API", version="1.0.0")

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "WB Sales API"}


@app.get("/sellers/", response_model=List[schemas.Seller])
async def get_sellers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sellers = crud.get_sellers(db, skip=skip, limit=limit)
    return sellers


@app.get("/sellers/{seller_id}", response_model=schemas.Seller)
async def get_seller(seller_id: int, db: Session = Depends(get_db)):
    seller = crud.get_seller(db, seller_id=seller_id)
    if seller is None:
        raise HTTPException(status_code=404, detail="Seller not found")
    return seller


@app.get("/sellers/{seller_id}/sales")
async def get_seller_sales(seller_id: int, db: Session = Depends(get_db)):
    sales = crud.get_sales_by_seller(db, seller_id=seller_id)
    return sales


@app.get("/products/", response_model=List[schemas.Product])
async def get_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    products = crud.get_products(db, skip=skip, limit=limit)
    return products


@app.get("/category/{category_id}")
async def get_category_sales(category_id: int, db: Session = Depends(get_db)):
    sales = crud.get_sales_by_category(db, category_id=category_id)
    stats = crud.get_sales_stats(db, category_id=category_id)

    return {
        "category_id": category_id,
        "sales_count": len(sales),
        "stats": {
            "total_sales": stats.total_sales or 0,
            "total_revenue": stats.total_revenue or 0,
            "avg_price": stats.avg_price or 0,
            "products_count": stats.products_count or 0
        },
        "sales": sales
    }


@app.post("/update/category/{category_id}")
async def update_category_data(
        category_id: int,
        background_tasks: BackgroundTasks,
        db: Session = Depends(get_db)
):
    background_tasks.add_task(services.wb_loader.process_category, category_id, db)
    return {"message": f"Data update for category {category_id} started in background"}


@app.get("/stats/")
async def get_stats(category_id: int = None, db: Session = Depends(get_db)):
    stats = crud.get_sales_stats(db, category_id)
    return {
        "total_sales": stats.total_sales or 0,
        "total_revenue": stats.total_revenue or 0,
        "avg_price": stats.avg_price or 0,
        "products_count": stats.products_count or 0
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)