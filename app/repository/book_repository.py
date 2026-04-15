from typing import List, Optional
from uuid import UUID
import base64
from sqlalchemy import select, desc, asc
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.book import Book, BookStatus

class BookRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(
        self,
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = "id",
        sort_order: str = "asc",
        limit: int = 10,
        cursor: Optional[str] = None,
    ) -> tuple[List[Book], Optional[str]]:
        
        query = select(Book)

        if status:
            query = query.where(Book.status == BookStatus(status))
        if author:
            query = query.where(Book.author.ilike(f"%{author}%"))

        if cursor:
            try:
                decoded = base64.b64decode(cursor).decode('utf-8')
                cursor_id = UUID(decoded)
  
                if sort_order == "asc":
                    query = query.where(Book.id > cursor_id)
                else:
                    query = query.where(Book.id < cursor_id)
            except:
                pass  

        if sort_by == "title":
            order_col = Book.title
        elif sort_by == "year":
            order_col = Book.year
        else:
            order_col = Book.id

        if sort_order == "desc":
            query = query.order_by(desc(order_col), desc(Book.id))
        else:
            query = query.order_by(asc(order_col), asc(Book.id))

        query = query.limit(limit + 1) 

        result = await self.db.execute(query)
        books = result.scalars().all()

        next_cursor = None
        if len(books) > limit:
            next_book = books[-1]
            next_cursor = base64.b64encode(str(next_book.id).encode('utf-8')).decode('utf-8')
            books = books[:-1]  

        return books, next_cursor

    async def get_by_id(self, book_id: UUID) -> Optional[Book]:
        query = select(Book).where(Book.id == book_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def create(self, book_data: dict) -> Book:
        book = Book(**book_data)
        self.db.add(book)
        await self.db.commit()
        await self.db.refresh(book)
        return book

    async def delete(self, book_id: UUID) -> bool:
        book = await self.get_by_id(book_id)
        if book:
            await self.db.delete(book)
            await self.db.commit()
            return True
        return False