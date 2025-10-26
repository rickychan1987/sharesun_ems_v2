from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.review import ReviewCreate, Review, ReviewUpdate
from app.crud.review import (
    create_Review, 
    get_Reviews,
    update_Review,
    delete_Review,
    get_Review_by_id
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Review)
def add_review(review: ReviewCreate, db: Session = Depends(get_db)):
    return create_Review(db, review)

@router.get("/", response_model=list[Review])
def list_reviews(db: Session = Depends(get_db)):
    return get_Reviews(db)

@router.get("/{Review_id}", response_model=Review)
def get_Review(Review_id: int, db: Session = Depends(get_db)):
    db_Review = get_Review_by_id(db, Review_id)
    if not db_Review:
        raise HTTPException(status_code=404, detail="Review not found")
    return db_Review

@router.put("/{Review_id}", response_model=Review)
def update_Review_route(Review_id: int, Review_update: ReviewUpdate, db: Session = Depends(get_db)):
    updated = update_Review(db, Review_id, Review_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated

@router.delete("/{Review_id}", response_model=Review)
def delete_Review_route(Review_id: int, db: Session = Depends(get_db)):
    deleted = delete_Review(db, Review_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Review not found")
    return deleted