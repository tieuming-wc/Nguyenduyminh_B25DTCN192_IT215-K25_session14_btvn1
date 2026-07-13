from sqlalchemy.orm import Session
from model import ProductModel
from fastapi import HTTPException, status

from schemas import CreateProduct, UpdateProduct


def get_list_product_service(db: Session):
    products = db.query(ProductModel).all()
    return products


def get_product_by_id_service(db: Session, id: int):
    find_product = db.query(ProductModel).filter(ProductModel.id == id).first()

    if not find_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Không tìm thấy ID bạn nhập')
    
    return find_product


def create_product_service(db: Session, product: CreateProduct):
    new_product = ProductModel(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


def update_product_by_id(db: Session, id: int, update_product: UpdateProduct):
    find_product = db.query(ProductModel).filter(ProductModel.id == id).first()

    if not find_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Không tìm thấy ID bạn nhập')

    for key, value in update_product.model_dump().items():
        setattr(find_product, key, value)

    db.commit()
    return update_product


def delete_product_by_id_service(db: Session, id: int):
    find_product = db.query(ProductModel).filter(ProductModel.id == id).first()

    if not find_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Không tìm thấy ID bạn nhập')

    db.delete(find_product)
    db.commit()
    return find_product