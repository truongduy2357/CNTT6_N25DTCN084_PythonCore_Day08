from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import BookModel
from schemas import BookCreate, BookResponse
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)

@app.get("/books", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return crud.get_books(db)