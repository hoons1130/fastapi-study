from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def get():
    return "server check"

@app.get("/summaries")
def get_summary():
    return "summary"

@app.get("/summaries/{id}")
def get 