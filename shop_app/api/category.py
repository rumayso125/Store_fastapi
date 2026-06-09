from shop_app.database.models import Category
from shop_app.database.schema import CategoryCreateSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


category_router = APIRouter(prefix='/category', tags=['Category'])


@category_router.post("/", response_model=CategoryCreateSchema)
async def create_category(category: CategoryCreateSchema, db: Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db


@category_router.get("/", response_model=List[CategoryCreateSchema])
async def list_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()


@category_router.get('/{category_id}', response_model=CategoryCreateSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="мындай  category жок")
    return category


@category_router.put('/{category_id}', response_model=dict)
async def update_category(category_id: int, category:CategoryCreateSchema, db:Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=400, detail="мындай  category жок")

    for category_key, category_value in category.dict().items():
        setattr(category_db, category_key, category_value)

    db.commit()
    db.refresh(category_db)
    return {'message': 'Категории озгорулду'}


@category_router.delete('/{category_id}', response_model=dict)
async def delete_category(category_id: int, category:CategoryCreateSchema, db:Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=400, detail="мындай  category жок")

    db.delete(category_db)
    db.commit()
    return {'message': 'category удалить болду'}
