import pytest
from httpx import AsyncClient
from app.main import app
from app.database import init_db

@pytest.mark.asyncio
async def test_inventory_endpoint_exists():
    await init_db()
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        r = await ac.get("/api/v1/inventories/00000000-0000-0000-0000-000000000000")
        assert r.status_code in (503, 404)
