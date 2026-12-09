from fastapi import FastAPI

app = FastAPI(title="Issue Triage API")

@app.get("/")
