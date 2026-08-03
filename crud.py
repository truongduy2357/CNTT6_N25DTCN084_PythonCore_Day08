from sqlalchemy.orm import Session
from models import BookModel

def create_book(db: Session, book):
    new_book = BookModel(
        code=book.code,
        title=book.title,
        price=book.price,
        pages=book.pages
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def get_books(db: Session):
    return db.query(BookModel).all()