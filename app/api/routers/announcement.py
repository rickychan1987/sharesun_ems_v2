from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.announcement import AnnouncementCreate, Announcement, AnnouncementUpdate
from app.crud.announcement import (
    create_announcement, 
    get_announcements, 
    get_announcement_by_id, 
    update_announcement, 
    delete_announcement
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Announcement)
def add_announcement(ann: AnnouncementCreate, db: Session = Depends(get_db)):
    return create_announcement(db, ann)

@router.get("/", response_model=list[Announcement])
def list_announcements(db: Session = Depends(get_db)):
    return get_announcements(db)

@router.get("/{announcement_id}", response_model=Announcement)
def get_resource(resource_id: int, db: Session = Depends(get_db)):
    db_resource = get_announcement_by_id(db, resource_id)
    if not db_resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return db_resource

@router.put("/{announcement_id}", response_model=Announcement)
def update_announcement_route(resource_id: int, resource_update: AnnouncementUpdate, db: Session = Depends(get_db)):
    updated = update_announcement(db, resource_id, resource_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Resource not found")
    return updated

@router.delete("/{announcement_id}", response_model=Announcement)
def delete_announcement_route(resource_id: int, db: Session = Depends(get_db)):
    deleted = delete_announcement(db, resource_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Resource not found")
    return deleted
