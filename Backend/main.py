from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
import os

# ======================
# LOAD ENV
# ======================
load_dotenv()

# ======================
# FASTAPI APP
# ======================
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is running successfully"}

# ======================
# DATABASE SETUP
# ======================
DATABASE_URL = "sqlite:///./notes.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()

# ======================
# DATABASE MODEL
# ======================
class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)

# ======================
# PYDANTIC SCHEMA
# ======================
class NoteCreate(BaseModel):
    title: str
    content: str

# ======================
# DB DEPENDENCY
# ======================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ======================
# OPENAI SETUP
# ======================
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# ======================
# ADD NOTE
# ======================
@app.post("/add-note")
def add_note(note: NoteCreate, db: Session = Depends(get_db)):

    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return {
        "message": "Note added successfully",
        "note": {
            "id": new_note.id,
            "title": new_note.title,
            "content": new_note.content
        }
    }

# ======================
# GET NOTES
# ======================
@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()

# ======================
# DELETE NOTE
# ======================
@app.delete("/delete-note/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}

# ======================
# AI SUMMARIZATION
# ======================
@app.post("/summarize")
def summarize(content: str):

    if not content:
        raise HTTPException(status_code=400, detail="Content is required")

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": f"Summarize the following note in 3-4 bullet points:\n\n{content}"
            }
        ]
    )

    return {
        "summary": response.choices[0].message.content
    }