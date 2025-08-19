import aiohttp
import asyncio
from typing import List, Dict, Any
from sqlalchemy.orm import Session
import crud
import models
import schemas
from datetime import datetime


class WBDataLoader:
    def __init__(self):
        self.base_url = "https://card.wb.ru/cards/v1/detail"

    async def fetch_category_data(self, category_id: int, session: aiohttp.ClientSession):
        params = {
            'price_min': 0,
            'price_max': 1060225,
            'up_vy_min': 0,
            'up_vy_max': 108682515,
            'up_vy_pr_min': 0,
            'up_vy_pr_max': 2900,
            'sum_min': 1000,
            'sum_max': 82432725,
            'feedbacks_min': 0,
            'feedbacks_max': 32767,
            'trend': 'false',
            'sort': 'sum_sale',
            'sort_dir': -1,
            'id_cat': category_id
        }

        try:
            async with session.get(self.base_url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    print(f"Error fetching data: {response.status}")
                    return None
        except Exception as e:
            print(f"Request failed: {e}")
            return None

    async def process_category(self, category_id: int, db: Session):
        async with aiohttp.ClientSession() as session:
            data = await self.fetch_category_data(category_id, session)
            if data and 'data' in data and 'products' in data['data']:
                await self.save_products_data(data['data']['products'], category_id, db)

    async def save_products_data(self, products: List[Dict], category_id: int, db: Session):
        for product_data in products:
            try:
                # Сохраняем бренд
                brand_name = product_data.get('brand', 'Unknown')
                brand = crud.get_seller_by_name(db, brand_name)
                if not brand:
                    brand = crud.create_seller(db, schemas.SellerCreate(name=brand_name))

                # Сохраняем продавца
                seller_name = f"seller_{product_data.get('id', 'unknown')}"
                seller = crud.get_seller_by_name(db, seller_name)
                if not seller:
                    seller = crud.create_seller(db, schemas.SellerCreate(name=seller_name))

                # Сохраняем продукт
                sku = str(product_data.get('id'))
                product = crud.get_product_by_sku(db, sku)
                if not product:
                    product = crud.create_product(db, schemas.ProductCreate(
                        sku=sku,
                        name=product_data.get('name', 'Unknown'),
                        brand_id=brand.id,
                        category_id=category_id
                    ))

                # Сохраняем продажу
                sale_data = schemas.SaleCreate(
                    product_id=product.id,
                    seller_id=seller.id,
                    quantity=product_data.get('feedbacks', 0),
                    price=product_data.get('salePriceU', 0) / 100  # Конвертируем из копеек
                )
                crud.create_sale(db, sale_data)

            except Exception as e:
                print(f"Error processing product {product_data.get('id')}: {e}")

        db.commit()


# Синглтон для загрузчика
wb_loader = WBDataLoader()