from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, engine
from app import models, schemas

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/users", status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already exists")

    new_user = models.User(
        name=user.name,
        email=user.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()


@app.post("/transaction-test")
def transaction_test(db: Session = Depends(get_db)):
    try:
        user1 = models.User(name="TransactionUser1", email="t1@test.com")
        db.add(user1)

        user2 = models.User(name="TransactionUser2", email="t1@test.com")
        db.add(user2)

        db.commit()
        return {"message": "Transaction committed"}
    except Exception as e:
        db.rollback()
        return {"error": "Transaction rolled back", "detail": str(e)}


@app.get("/health")
def health_check():
    return {"status": "ok"}
