from fastapi import FastAPI
from app.core.database import Base, engine
from app.core.config import settings

app = FastAPI(title="E-Commerce API", version="1.0.0")
