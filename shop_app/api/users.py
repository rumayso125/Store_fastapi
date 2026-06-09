from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import UserProfile
from shop_app.database.schema import UserProfileSchema, UserProfileCreateSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


user_router = APIRouter(prefix='/users', tags=['User'])


@user_router.post("/", response_model=UserProfileCreateSchema)
async def create_user(user: UserProfileCreateSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.get("/", response_model=List[UserProfileSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()



@user_router.get('/{user_id}', response_model=UserProfileSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="мындай id адам жок")

    return user



