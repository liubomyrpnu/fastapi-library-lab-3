from fastapi import APIRouter, Depends, Query, Path, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional

from app.database import get_db
from app.services.book_service import BookService
from app.schemas.book import BookCreate, Book, BookResponse

router = APIRouter(prefix="/books", tags=["books"])

def get_book_service(db: AsyncSession = Depends(get_db)) -> BookService:
    from app.repository.book_repository import BookRepository
    repository = BookRepository(db)
    return BookService(repository)

@router.post("/", response_model=Book, status_code=201)
async def create_book(
    book: BookCreate,
    service: BookService = Depends(get_book_service)
):
    return await service.create_book(book)

@router.get("/", response_model=BookResponse)
async def get_books(
    status: Optional[str] = Query(None, description="Фільтр за статусом"),
    author: Optional[str] = Query(None, description="Фільтр за автором"),
    sort_by: Optional[str] = Query("id", description="Поле для сортування"),
    sort_order: str = Query("asc", description="Напрямок сортування"),
    limit: int = Query(10, ge=1, le=100, description="Кількість елементів"),
    cursor: Optional[str] = Query(None, description="Cursor для наступної сторінки"),
    service: BookService = Depends(get_book_service)
):
    books, next_cursor = await service.get_all_books(
        status=status,
        author=author,
        sort_by=sort_by,
        sort_order=sort_order,
        limit=limit,
        cursor=cursor
    )
    
    return BookResponse(
        items=books,
        next_cursor=next_cursor,
        limit=limit
    )

@router.get("/{book_id}", response_model=Book)
async def get_book_by_id(
    book_id: UUID = Path(...),
    service: BookService = Depends(get_book_service)
):
    book = await service.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.delete("/{book_id}", status_code=204)
async def delete_book(
    book_id: UUID = Path(...),
    service: BookService = Depends(get_book_service)
):
    deleted = await service.delete_book(book_id)
    if not deleted:
        pass
    return None