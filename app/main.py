from fastapi import FastAPI
from app.auth import routes as auth_routes
from app.core.database import Base, engine
from app.auth import models as auth_models
from app.core.config import settings

app = FastAPI(title="E-Commerce API", version="1.0.0")

app.include_router(auth_routes.router)
