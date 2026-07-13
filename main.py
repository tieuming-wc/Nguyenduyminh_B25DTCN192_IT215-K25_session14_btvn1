from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from schemas import CreateProduct, UpdateProduct
from database import Base, engine, get_db
from service import (
    get_list_product_service,
    get_product_by_id_service,
    create_product_service,
    update_product_by_id,
    delete_product_by_id_service
)


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = get_list_product_service(db)
    return products


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = get_product_by_id_service(db, product_id)
    return product


@app.post("/products")
def create_product(product: CreateProduct, db: Session = Depends(get_db)):
    new_product = create_product_service(db, product)
    return new_product


@app.put("/products/{product_id}")
def update_product_by_id_db(
    update_product: UpdateProduct, product_id: int, db: Session = Depends(get_db)
):
    product = update_product_by_id(db, product_id, update_product)
    return product


@app.delete("/products/{product_id}")
def delete_product_by_id( product_id: int, db: Session = Depends(get_db)):
    product = delete_product_by_id_service(db, product_id)
    return product