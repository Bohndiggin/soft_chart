from sqlalchemy import JSON, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.model.database.common_table import BaseTable

class BaseTypeTable(BaseTable):

    __abstract__ = True

    
