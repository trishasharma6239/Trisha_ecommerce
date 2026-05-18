from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.services.product_service import (
    create_product,
    get_all_products,
    get_single_product,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
def add_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(db, product)


@router.get(
    "/",
    status_code=status.HTTP_200_OK
)
def list_products(
    db: Session = Depends(get_db)
):
    return get_all_products(db)


@router.get(
    "/{product_id}",
    status_code=status.HTTP_200_OK
)
def product_detail(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_single_product(db, product_id)


@router.put(
    "/{product_id}",
    status_code=status.HTTP_200_OK
)
def edit_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    return update_product(db, product_id, product)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_200_OK
)
def remove_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return delete_product(db, product_id)