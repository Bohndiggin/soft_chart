from datetime import datetime
import enum

from sqlalchemy import DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class BaseTable(DeclarativeBase):
    __abstract__ = True

    # Sync tracking fields
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, default=None
    )

    def as_dict(self):
        """
        Converts the instance into a dictionary with JSON-serializable values.
        Handles datetime conversion to ISO format strings and Enum conversion to values.
        """
        result = {}
        for column in self.__table__.columns:
            value = getattr(self, column.name)

            # Handle None values
            if value is None:
                result[column.name] = None
            # Convert datetime objects to ISO format strings
            elif isinstance(value, datetime):
                result[column.name] = value.isoformat()
            # Convert Enum objects to their string values
            elif isinstance(value, enum.Enum):
                result[column.name] = value.value
            # Handle basic JSON-serializable types
            elif isinstance(value, (str, int, float, bool)):
                result[column.name] = value
            # For any other types, attempt string conversion
            else:
                # This catches any edge cases - log warning in production
                result[column.name] = str(value) if value is not None else None
        return result
