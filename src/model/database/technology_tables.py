"""Tech Tables, from hard to software"""

from sqlalchemy import JSON, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.model.database.common_table import BaseTable


class Language(BaseTable):

    __tablename__ = "languages"


class Library(BaseTable):

    __tablename__ = "libraries"

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )


class Framework(BaseTable):

    __tablename__ = "frameworks"

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )


class APIProtocol(BaseTable):

    __tablename__ = "apiProtocols"
