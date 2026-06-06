from fastapi import FastAPI
from pydantic import BaseModel

from detector import detect_citation

app = FastAPI(
    title="CitationGuard"
)

class CitationRequest(BaseModel):
    text: str

@app.post("/detect")
def detect(request: CitationRequest):
    return detect_citation(request.text)