from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.base import Base

if TYPE_CHECKING:
    from models import User
    from models import UserSubjectScore


class Subject(Base):
    __tablename__ = "subject"
    """
    Предмет
    
    Attributes:
        id: Уникальный идентификатор предмета
        name: Название предмета
    """
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    users: Mapped[list["User"]] = relationship(
        secondary="user_subject_score", back_populates="user_subjects"
    )
    user_score: Mapped[list["UserSubjectScore"]] = relationship(
        back_populates="user_subject"
    )
