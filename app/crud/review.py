from sqlalchemy.orm import Session
from app.models.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate

def create_Review(db: Session, review: ReviewCreate):
    db_review = Review(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_Reviews(db: Session, skip=0, limit=100):
    return db.query(Review).offset(skip).limit(limit).all()

def get_Review_by_id(db: Session, Review_id: int):
    return db.query(Review).filter(Review.id == Review_id).first()

def update_Review(db: Session, Review_id: int, Review_update: ReviewUpdate):
    db_Review = db.query(Review).filter(Review.id == Review_id).first()
    if db_Review:
        for key, value in Review_update.dict(exclude_unset=True).items():
            setattr(db_Review, key, value)
        db.commit()
        db.refresh(db_Review)
    return db_Review

def delete_Review(db: Session, Review_id: int):
    db_Review = db.query(Review).filter(Review.id == Review_id).first()
    if db_Review:
        db.delete(db_Review)
        db.commit()
    return db_Review