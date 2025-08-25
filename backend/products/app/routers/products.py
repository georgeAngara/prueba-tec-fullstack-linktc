from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import SessionLocal
from ..models import Product
from ..schemas import ProductIn, ProductUpdate
from common.jsonapi import JSONAPI_CONTENT_TYPE, resource, collection, error

router = APIRouter(prefix="/api/v1/products", tags=["products"])

async def get_session():
    async with SessionLocal() as session:
        yield session

@router.post("", status_code=201)
async def create_product(payload: ProductIn, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    prod = Product(name=payload.name, description=payload.description, price=payload.price, active=payload.active)
    session.add(prod)
    await session.commit()
    await session.refresh(prod)
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("products", str(prod.id), {
        "name": prod.name,
        "description": prod.description,
        "price": float(prod.price),
        "active": prod.active
    }, links={"self": str(request.base_url)[:-1] + f"/api/v1/products/{prod.id}"})

@router.get("/{product_id}")
async def get_product(product_id: str, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    prod = await session.get(Product, product_id)
    if not prod:
        raise HTTPException(status_code=404, detail=error(404, "Not Found", "Product not found"))
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("products", str(prod.id), {
        "name": prod.name,
        "description": prod.description,
        "price": float(prod.price),
        "active": prod.active
    }, links={"self": str(request.base_url)[:-1] + f"/api/v1/products/{prod.id}"})

@router.patch("/{product_id}")
async def update_product(product_id: str, payload: ProductUpdate, request: Request, response: Response, session: AsyncSession = Depends(get_session)):
    prod = await session.get(Product, product_id)
    if not prod:
        raise HTTPException(status_code=404, detail=error(404, "Not Found", "Product not found"))
    for k, v in payload.dict(exclude_unset=True).items():
        setattr(prod, k, v)
    await session.commit()
    await session.refresh(prod)
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return resource("products", str(prod.id), {
        "name": prod.name,
        "description": prod.description,
        "price": float(prod.price),
        "active": prod.active
    }, links={"self": str(request.base_url)[:-1] + f"/api/v1/products/{prod.id}"})

@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: str, session: AsyncSession = Depends(get_session)):
    prod = await session.get(Product, product_id)
    if not prod:
        raise HTTPException(status_code=404, detail=error(404, "Not Found", "Product not found"))
    await session.delete(prod)
    await session.commit()
    return Response(status_code=204)

@router.get("")
async def list_products(page_number: int = 1, page_size: int = 10, request: Request = None, response: Response = None, session: AsyncSession = Depends(get_session)):
    if page_number < 1: page_number = 1
    if page_size < 1 or page_size > 100: page_size = 10
    total = (await session.execute(select(func.count()).select_from(Product))).scalar_one()
    stmt = select(Product).offset((page_number - 1) * page_size).limit(page_size)
    rows = (await session.execute(stmt)).scalars().all()
    items = [{
        "id": str(r.id),
        "name": r.name,
        "description": r.description,
        "price": float(r.price),
        "active": r.active
    } for r in rows]
    base_url = str(request.base_url)[:-1] + "/api/v1/products"
    response.headers["Content-Type"] = JSONAPI_CONTENT_TYPE
    return collection("products", items, page_number, page_size, total, base_url)
