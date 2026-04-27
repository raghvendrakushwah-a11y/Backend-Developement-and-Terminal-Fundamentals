from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import database.model as models, database.schemas as schemas
from database.connection import engine, get_db
import redis 
import json

r = redis.Redis(host='localhost', port=8000, db=0)
app = FastAPI()
models.Base.metadata.create_all(bind=engine) 

@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db : Session = Depends(get_db)):
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    r.setex(f'user:{db_user.id}', 3600, f"{db_user.name}:{db_user.email}")
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=schemas.UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    cache_key = f"user:{user_id}"
    cached = r.get(cache_key)

    # if in cache memory.
    if cached:
        print('Cache hited.')
        return json.load(cached)
    
    # if not then.
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        return {"status_code": 404, "detail": "User not found"}
    
    r.setex(cache_key,3600,f"{user.name}:{user.email}")
    return user

@app.put("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    cache_key = f'user:{user_id}'
    if not db_user:
        return {"status_code": 404, "detail": "User not found"}
    db_user.name = user.name
    db_user.email = user.email
    db.commit()
    r.setex(cache_key,3600,f"{user.name}:{user.email}")
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return {"status_code": 404, "detail": "User not found"}
    db.delete(db_user)
    db.commit()
    r.delete(f'user:{user_id}')
    print('user deleted from cache.')
    return {"message": "User deleted successfully"}