import httpx
from app.schema.product_schema import CreateProductRequest, UpdateProductRequest
from app.util.env_util import PRODUCT_URL

async def fetch_products(client: httpx.AsyncClient, page: int = 0, size: int = 20) -> list[dict]:
    response = await client.get(
        url=PRODUCT_URL,
        params={"page": page, "size": size},
    )
    response.raise_for_status()
    return response.json()["content"]

async def fetch_product_by_id(client: httpx.AsyncClient, product_id: int) -> dict | None:
    response = await client.get(url=f"{PRODUCT_URL}/{product_id}")
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()

async def fetch_all_products(client: httpx.AsyncClient, size: int = 20) -> list[dict]:
    all_products: list[dict] = []
    page = 0
    while True:
        response = await client.get(
            url=PRODUCT_URL,
            params={"page": page, "size": size},
        )
        response.raise_for_status()
        data = response.json()
        all_products.extend(data["content"])

        if page + 1 >= data["totalPages"]:
            break
        page += 1

    return all_products

async def fetch_products_by_ids(client: httpx.AsyncClient, product_ids: list[int]) -> list[dict]:
    if not product_ids:
        return []
    response = await client.post(
        url=f"{PRODUCT_URL}/batch",
        json={"productIds": product_ids},
    )
    response.raise_for_status()
    return response.json()

async def create_product(client: httpx.AsyncClient, request: CreateProductRequest, access_token: str) -> dict:
    response = await client.post(
        url=PRODUCT_URL,
        json=request.model_dump(by_alias=True, exclude_none=True),
        headers={"Authorization": f"Bearer {access_token}"},
    )
    response.raise_for_status()
    return response.json()

async def update_product(client: httpx.AsyncClient, request: UpdateProductRequest, product_id: int , access_token: str):
    response = await client.patch(
        url=f"{PRODUCT_URL}/{product_id}",
        json=request.model_dump(by_alias=True, exclude_none=True),
        headers={"Authorization": f"Bearer {access_token}"}
    )
    response.raise_for_status()
    return response.json()