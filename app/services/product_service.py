from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.product_model import Product
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.utils.logger import logger


def create_product(db: Session, product: ProductCreate):
    try:
        new_product = Product(
            store_id=product.store_id,
            category_id=product.category_id,
            name=product.name,
            description=product.description,
            price=product.price,
            stock=product.stock,
            image_url=product.image_url,
            is_active=True
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        logger.info(f"Product created: {new_product.name}")

        return {
            "success": True,
            "message": "Product created successfully",
            "data": new_product
        }

    except Exception:
        db.rollback()
        logger.exception("Product creation failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Product creation failed"
        )


def get_all_products(db: Session):
    products = db.query(Product).filter(
        Product.is_active == True
    ).all()

    return {
        "success": True,
        "message": "Products fetched successfully",
        "data": products
    }


def get_single_product(db: Session, product_id: int):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "success": True,
        "message": "Product fetched successfully",
        "data": product
    }


def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    try:
        update_data = product_data.dict(exclude_unset=True)

        for key, value in update_data.items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)

        logger.info(f"Product updated: {product.name}")

        return {
            "success": True,
            "message": "Product updated successfully",
            "data": product
        }

    except Exception:
        db.rollback()
        logger.exception("Product update failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Product update failed"
        )


def delete_product(db: Session, product_id: int):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    try:
        product.is_active = False

        db.commit()

        logger.info(f"Product deleted: {product.name}")

        return {
            "success": True,
            "message": "Product deleted successfully"
        }

    except Exception:
        db.rollback()
        logger.exception("Product delete failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Product delete failed"
        )