from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session
from db import Base, engine, Summary
class SummaryRequest(BaseModel):
    id : int
    title: str = Field(max_length=1000)
    content: str = Field(max_length= 4000)

    @field_validator("title", "content")
    @classmethod
    def reject_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("빈 문자열이나 공백만 입력할 수 없습니다")
        return value

class SummaryResponse(BaseModel):
    id: int 
    title : str = Field(max_length=1000)
    summary: str = Field(max_length= 4000)
    model : str = Field(max_length=1000)

app = FastAPI()

doc = {}

@app.get("/health")
def get():
    return "server check"

@app.get("/summaries")
def get_summary():
    return doc

@app.get("/summaries/{id}")
def get_summary_id(id: int):
    with Session(engine) as session:
        row = session.get(Summary, id)

        if row is None:
            raise HTTPException(status_code=404, detail = "Nothing")
        return row

@app.post("/summaries")
def make_summary(request : SummaryRequest):
    if request.id in doc:
        raise HTTPException(status_code=409, detail = "ID already exists")
    doc[request.id] = request
    return doc[request.id]

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    sample = Summary(
        title="저장 테스트",
        content="내용입니다",
        summary="요약입니다",
        model="test-model",
    )
    print(sample.title)
    with Session(engine) as session:
        session.add(sample)
        session.commit()
        session.refresh(sample)
        print(sample.id, sample.created_at)