from fastapi import FastAPI 
from app.core.config import settings
from app.routers import books, auth, authors, categories
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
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

app.include_router(
    authors.router,
    prefix="/authors",
    tags=["Authors"]
)

app.include_router(
    categories.router,
    prefix="/categories",
    tags=["Categories"]
)

