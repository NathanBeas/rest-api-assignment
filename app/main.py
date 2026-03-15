from fastapi import FastAPI
from app.routes import users, items

app = FastAPI(
    title="Small Production-Style REST API",
    version="1.0.0",
    description="A small REST API with 10 endpoints total."
)

app.include_router(users.router)
app.include_router(items.router)


@app.get("/")
def root():
    return {"message": "API is running"}