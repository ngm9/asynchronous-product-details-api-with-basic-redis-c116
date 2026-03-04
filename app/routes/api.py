from fastapi import APIRouter, HTTPException
from app.schemas.schemas import Product, ProductUpdate
from app.cache.cache_helper import get_cached_product, set_cached_product, invalidate_cached_product
from app.database.db import get_product_by_id, update_product_by_id
import json

router = APIRouter()


@router.get("/product/{product_id}", response_model=Product)
async def get_product(product_id: int):
    raw = await get_cached_product(product_id)
    if raw:
        return json.loads(raw)
    product = get_product_by_id(product_id)
    if product:
        await set_cached_product(product_id, json.dumps(product))
        return product
    raise HTTPException(status_code=404, detail="Product not found")


@router.put("/product/{product_id}", response_model=Product)
async def update_product(product_id: int, payload: ProductUpdate):
    updated = update_product_by_id(product_id, payload)
    if updated:
        await invalidate_cached_product(product_id)
        return updated
    raise HTTPException(status_code=404, detail="Product not found")
