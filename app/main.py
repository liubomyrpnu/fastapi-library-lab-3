from fastapi import FastAPI
from app.api.books import router as books_router
from app.database import engine
from app.models.book import Base
import asyncio

app = FastAPI(
    title="Library API - Лабораторна 2",
    description="FastAPI + PostgreSQL + SQLAlchemy + Docker",
    version="2.0.0"
)

app.include_router(books_router, prefix="/books", tags=["books"])

@app.get("/")
async def root():
    return {"message": "Лабораторна 2 - FastAPI + PostgreSQL готова!", "docs": "/docs"}

@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)