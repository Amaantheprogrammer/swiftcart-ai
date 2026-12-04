import httpx
from fastapi import APIRouter, HTTPException, Request
from app.service.product_service import (
    fetch_products,
    fetch_product_by_id
)

product_router = APIRouter(prefix="/products")

@product_router.get(path="")
async def get_products(request: Request, page: int = 0, size: int = 20):
    try:
        products = await fetch_products(
            client=request.app.state.http_client,
            page=page,
            size=size
        )
        return {
            "count": len(products),
            "products": products
        }

    except (httpx.HTTPError, ValueError, KeyError) as e:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch products from Swift Cart backend."
        ) from e

@product_router.get(path="/{id}")
async def get_product_by_id(request: Request, id: int):
    try:
        product = await fetch_product_by_id(
            client=request.app.state.http_client,
            product_id=id
        )
        if product is None:
            raise HTTPException(
                status_code=404,
                detail=f"Product with ID {id} not found"
            )
        return product

    except (httpx.HTTPError, ValueError) as e:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch product from Swift Cart backend."
        ) from e
    
