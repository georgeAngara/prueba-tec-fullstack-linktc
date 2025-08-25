from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from common.logging import configure_logging, RequestIDMiddleware
from .database import init_db
from .routers.inventory import router as inventory_router

logger = configure_logging()
app = FastAPI(title="Inventory Service", version="1.0.0")

app.add_middleware(RequestIDMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    await init_db()
    logger.info("Inventory service started")

app.include_router(inventory_router)
