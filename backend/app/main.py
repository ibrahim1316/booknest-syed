from fastapi import FastAPI 
from app.core.config import settings
from app.routers import books, auth


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

@app.get("/")
async def root():
    return {"message":"Welcome to BookNest API."}


@app.get("/health")
async def health_check():
    return {"status":"ok"}


app.include_router(
    books.router,
    prefix="/books",
    tags=["Books"]
)

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)
