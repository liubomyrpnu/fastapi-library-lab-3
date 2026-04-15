from typing import List, Optional, Tuple
from uuid import UUID
from app.repository.book_repository import BookRepository
from app.schemas.book import BookCreate, Book

class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    async def get_all_books(
        self,
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = "id",
        sort_order: str = "asc",
        limit: int = 10,
        cursor: Optional[str] = None,
    ) -> Tuple[List[Book], Optional[str]]:
        return await self.repository.get_all(
            status=status,
            author=author,
            sort_by=sort_by,
            sort_order=sort_order,
            limit=limit,
            cursor=cursor
        )

    async def get_book_by_id(self, book_id: UUID) -> Optional[Book]:
        return await self.repository.get_by_id(book_id)

    async def create_book(self, book_create: BookCreate) -> Book:
        book_data = book_create.model_dump()
        return await self.repository.create(book_data)

    async def delete_book(self, book_id: UUID) -> bool:
        return await self.repository.delete(book_id)