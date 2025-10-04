from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.base import Base

if TYPE_CHECKING:
    from models.subject import Subject
    from models import UserSubjectScore


class User(Base):
    __tablename__ = "user"
    """
    Предмет
    
    Attributes:
        id: Уникальный идентификатор пользователя
        first_name: Имя
        last_name: Фамилия
        vk_id: Уникальный идентификатор телеграма пользователя
        tg_id:Уникальный идентификатор вконтаке пользователя
    """
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str]
    last_name: Mapped[str]
    vk_id: Mapped[str | None] = mapped_column(unique=True, nullable=True)
    tg_id: Mapped[str | None] = mapped_column(unique=True, nullable=True)

    user_subjects: Mapped[list["Subject"]] = relationship(
        secondary="user_subject_score", back_populates="users"
    )
    user_subjects_score: Mapped[list["UserSubjectScore"]] = relationship(
        back_populates="user"
    )
