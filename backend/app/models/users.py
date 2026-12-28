from app.core.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, UniqueConstraint, CheckConstraint

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str]
    is_active: Mapped[bool] = mapped_column(default=True)
    is_superuser: Mapped[bool] = mapped_column(default=False)
    class_id: Mapped[int | None] = mapped_column(ForeignKey("classes.id", ondelete="ON DELETE"))

    class_: Mapped["Class | None"] = relationship(back_populates="users")

class Class(Base):
    __tablename__ = "classes"
    __table_args__ = (
        UniqueConstraint("grade", "letter"),
        CheckConstraint("grade BETWEEN 1 AND 5", name="ck_classes_grade_range"),
        )

    id: Mapped[int] = mapped_column(primary_key=True)
    grade: Mapped[int] 
    letter: Mapped[str]

    users: Mapped[list["User"]] = relationship(back_populates="class_", passive_deletes=True)