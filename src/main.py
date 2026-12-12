from fastapi import FastAPI
from routes.items import router as items_router


app = FastAPI()

@app.get("/")
def root():
    return{"message": "hello world"}

app.include_router(items_router)