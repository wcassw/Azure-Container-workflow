from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from uuid import uuid4

app = FastAPI(title="Azure-Container-workflow", version="0.1.0")

notes: Dict[str, Dict] = {}

class Note(BaseModel):
    title: str
    body: str

@app.get("/")
async def root():
    return {
        "message": "Azure-Container-workflow API is running!",
        "endpoints": ["/healthz", "/readyz", "/notes", "/docs"]
    }


@app.get("/healthz")
async def health():
    return {"status": "ok"}

@app.get("/readyz")
async def ready():
    # Add readiness checks here (db, cache, whatever). For demo, healthy.
    return {"ready": True}

@app.post("/notes", status_code=201)
async def create_note(note: Note):
    nid = str(uuid4())
    notes[nid] = {"id": nid, "title": note.title, "body": note.body}
    return notes[nid]

@app.get("/notes")
async def list_notes():
    return list(notes.values())

@app.get("/notes/{note_id}")
async def get_note(note_id: str):
    n = notes.get(note_id)
    if not n:
        raise HTTPException(status_code=404, detail="Note not found")
    return n
