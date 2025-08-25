import asyncio
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import httpx
from ..database import SessionLocal
from ..models import Inventory
from ..config import settings
from ..schemas import PurchaseIn, InventorySetIn
from common.jsonapi import JSONAPI_CONTENT_TYPE, resource, error
from . import utils


router = APIRouter(prefix="/api/v1/inventories", tags=["inventories"])

async def get_session():
    async with SessionLocal() as session:
        yield session

async def ensure_product_exists(product_id: str):
    url = f"{settings.PRODUCTS_BASE_URL}/api/v1/products/{product_id}"
    headers = {"X-API-Key": settings.INTERNAL_API_KEY, "Accept": JSONAPI_CONTENT_TYPE}
    delay = 0.2
    for _ in range(3):
        try:
            async with httpx.AsyncClient(timeout=2.0) as client:
                r = await client.get(url, headers=headers)
            if r.status_code == 200:
                return True
            elif r.status_code == 404:
                raise HTTPException(status_code=404, detail=error(404, "Not Found", "Product not found"))
        except httpx.RequestError:
            pass
        await asyncio.sleep(delay)
        delay *= 2
    raise HTTPException(status_code=503, detail=error(503, "Service Unavailable", "Products service unreachable"))

@router.get("/{product_id}")
async def get_inventory(product_id: str, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    await ensure_product_exists(product_id)
    inv = await session.get(Inventory, product_id)
    qty = inv.quantity if inv else 0
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("inventories", product_id, {"quantity": qty}, links={"self": str(request.base_url)[:-1] + f"/api/v1/inventories/{product_id}"})

@router.patch("/{product_id}")
async def set_inventory(product_id: str, purchase: InventorySetIn, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    await ensure_product_exists(product_id)
    qty = purchase.quantity
    if qty is None or qty < 0:
        raise HTTPException(status_code=400, detail=error(400, "Bad Request", "quantity must be >= 0"))
    inv = await session.get(Inventory, product_id)
    if not inv:
        inv = Inventory(product_id=product_id, quantity=qty)
        session.add(inv)
    else:
        inv.quantity = qty
    await session.commit()
    utils.emit_inventory_event("set", product_id, qty, request.state.request_id)
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("inventories", product_id, {"quantity": inv.quantity}, links={"self": str(request.base_url)[:-1] + f"/api/v1/inventories/{product_id}"})

@router.post("/{product_id}/purchase")
async def purchase(product_id: str, purchase: PurchaseIn, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    await ensure_product_exists(product_id)
    qty = purchase.quantity
    if not qty or qty <= 0:
        raise HTTPException(status_code=400, detail=error(400, "Bad Request", "quantity must be > 0"))
    inv = await session.get(Inventory, product_id)
    if not inv or inv.quantity < qty:
        raise HTTPException(status_code=409, detail=error(409, "Conflict", "Insufficient stock"))
    inv.quantity -= qty
    await session.commit()
    utils.emit_inventory_event("purchase", product_id, inv.quantity, request.state.request_id)
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("inventories", product_id, {"quantity": inv.quantity}, links={"self": str(request.base_url)[:-1] + f"/api/v1/inventories/{product_id}"})
