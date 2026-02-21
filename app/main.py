from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/streamers/", response_model=schemas.StreamerResponse)
def create_streamer(streamer: schemas.StreamerCreate, db: Session = Depends(get_db)):
    db_streamer = models.Streamer(**streamer.model_dump())
    db.add(db_streamer)
    db.commit()
    db.refresh(db_streamer)
    return db_streamer

@app.get("/streamers/", response_model=list[schemas.StreamerResponse])
def get_streamers(db: Session = Depends(get_db)):
    return db.query(models.Streamer).all()

@app.get("/streamers/{streamer_id}", response_model=schemas.StreamerResponse)
def get_streamer(streamer_id: int, db: Session = Depends(get_db)):
    streamer = db.query(models.Streamer).filter(models.Streamer.id == streamer_id).first()
    if streamer is None:
        raise HTTPException(status_code=404, detail="Streamer not found")
    return streamer

@app.put("/streamers/{streamer_id}", response_model=schemas.StreamerResponse)
def update_streamer(streamer_id: int, streamer: schemas.StreamerCreate, db: Session = Depends(get_db)):
    db_streamer = db.query(models.Streamer).filter(models.Streamer.id == streamer_id).first()
    if db_streamer is None:
        raise HTTPException(status_code=404, detail="Streamer not found")
    for key, value in streamer.model_dump().items():
        setattr(db_streamer, key, value)
    db.commit()
    db.refresh(db_streamer)
    return db_streamer

@app.delete("/streamers/{streamer_id}")
def delete_streamer(streamer_id: int, db: Session = Depends(get_db)):
    db_streamer = db.query(models.Streamer).filter(models.Streamer.id == streamer_id).first()
    if db_streamer is None:
        raise HTTPException(status_code=404, detail="Streamer not found")
    db.delete(db_streamer)
    db.commit()
    return {"message": "Streamer deleted successfully"}