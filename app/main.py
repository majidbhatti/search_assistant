from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.clients import router as clients_router
from app.api.v1.parse import router as parse_router
from app.api.v1.health import router as health_router

app = FastAPI(title=settings.APP_NAME)

app.include_router(health_router)
app.include_router(clients_router)
app.include_router(parse_router)
