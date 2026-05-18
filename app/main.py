from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config.database import Base, engine

# Import models
import app.models.user_model
import app.models.otp_model
from app.models.otp_model import OTPRequest
from app.models.product_model import Product

# Import routes
from app.routes.auth_routes import router as auth_router
from app.routes.product_routes import router as product_router

# Import exception handlers
from app.exceptions.exception_handler import (
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler
)

# Create FastAPI app
app = FastAPI(
    title="Ecommerce API",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Exception handlers
app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

# Include routers
app.include_router(auth_router)

app.include_router(product_router)

# Home route
@app.get("/")
def home():

    return {
        "success": True,
        "message": "Ecommerce API Running Successfully"
    }