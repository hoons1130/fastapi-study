from pydantic import BaseModel

class SummaryRequest(BaseModel):
    title: str
    content: str
    max_sentences: int

class SummaryResponse(BaseModel):
    id: int 
    title : str
    summary: str
    model : str