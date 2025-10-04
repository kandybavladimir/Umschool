from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from models import Subject, User

from models.base import Base


class UserSubjectScore(Base):
    __tablename__ = "user_subject_score"
    """
    Баллы за предмет за егэ
    
    Attributes:
        id: Уникальный идентификатор баллов по предмету за егэ
        subject_id: Уникальный идентификатор предмета
        user_id: Уникальный идентификатор пользователя
        score: Колличество баллов за егэ
    """
    subject_id: Mapped[int] = mapped_column(ForeignKey("subject.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), primary_key=True)
    score: Mapped[int]

    user: Mapped[list["User"]] = relationship(back_populates="user_subjects_score")
    user_subject: Mapped["Subject"] = relationship(back_populates="user_score")
