import enum
import typing
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class BaseTable(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, name="id"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, default=None
    )

    def as_dict(self) -> dict[str, typing.Any]:
        """
        Converts the instance into a dictionary with JSON-serializable values.
        Handles datetime conversion to ISO format strings and Enum conversion to values.
        """
        result = {}
        for column in self.__table__.columns:
            value = getattr(self, column.name)

            column_name = str(column.name)

            if value is None:
                result[column_name] = None
            elif isinstance(value, datetime):
                result[column_name] = value.isoformat()
            elif isinstance(value, enum.Enum):
                result[column_name] = value.value
            elif isinstance(value, (str, int, float, bool)):
                result[column_name] = value
            else:
                result[column_name] = str(value) if value is not None else None
        return result


class BaseTableNameDescription(BaseTable):
    __abstract__ = True

    name: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)


class Project(BaseTableNameDescription):

    __tablename__ = "projects"


class ProjectGroup(BaseTableNameDescription):

    __tablename__ = "projectGroups"


class Environment(BaseTableNameDescription):

    __tablename__ = "environments"


class ProjectEnvironment(BaseTable):

    __tablename__ = "projectToEnvironments"

    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("projects.id"), nullable=True
    )
    environment_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("environments.id"), nullable=True
    )
    project_group_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("projectGroups.id"), nullable=True
    )

    project: Mapped[Project] = relationship()
    environment: Mapped[Environment] = relationship()
