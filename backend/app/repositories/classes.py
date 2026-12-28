from app.repositories.base import BaseRepository
from app.models.users import Class
from sqlalchemy import select

class ClassesRepository(BaseRepository):
    async def get_by_grade_and_letter(self, *, grade: int, letter: str) -> Class | None:
        query = select(Class).where(
            Class.grade == grade,
            Class.letter == letter,
            )
        result = await self.session.execute(query)
        return result.scalar_one_or_none()