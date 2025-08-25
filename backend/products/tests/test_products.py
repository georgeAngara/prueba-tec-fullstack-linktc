import pytest
from httpx import AsyncClient
from app.main import app
from app.database import init_db

@pytest.mark.asyncio
async def test_create_and_get_product():
    await init_db()
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        payload = {"name": "Gorra", "description": "Gorra negra", "price": 19.99, "active": True}
        r = await ac.post("/api/v1/products", json=payload)
        assert r.status_code == 201
        pid = r.json()["data"]["id"]
        r2 = await ac.get(f"/api/v1/products/{pid}")
        assert r2.status_code == 200
        assert r2.json()["data"]["attributes"]["name"] == "Gorra"
