from fastapi import FastAPI
from app.auth import routes as auth_routes
from app.core.database import Base, engine
from app.auth import models as auth_models
from app.products.models import Product
from app.products import routes as product_routes
from app.core.config import settings
from app.products import public_routes as public_products
from app.cart import routes as cart_routes
from app.cart.models import CartItem
from app.orders import checkout_routes
from app.orders.models import Order, OrderItem

app = FastAPI(title="E-Commerce API", version="1.0.0")

app.include_router(auth_routes.router)
app.include_router(product_routes.router)
app.include_router(public_products.router)
app.include_router(cart_routes.router)
app.include_router(checkout_routes.router)
