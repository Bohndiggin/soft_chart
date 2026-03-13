from sqlalchemy import JSON, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.model.database.common_table import BaseTableNameDescription


class BaseStructureTable(BaseTableNameDescription):
    """Holds common elements"""

    __abstract__ = True

    type_id: Mapped[int] = mapped_column(Integer)  # Pls override me!
    expected_input: Mapped[dict] = mapped_column(JSON, nullable=True)
    expected_output: Mapped[dict] = mapped_column(JSON, nullable=True)
    possible_exceptions: Mapped[dict] = mapped_column(JSON, nullable=True)
    project_group_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("projectGroups.id"), nullable=False
    )


class Connection(BaseTableNameDescription):
    """Connections Lines"""

    __tablename__ = "connections"

    end_a: Mapped[str] = mapped_column(Text, nullable=True)
    end_b: Mapped[str] = mapped_column(Text, nullable=True)


class APIEndpoint(BaseStructureTable):
    """Endpoint descriptor"""

    __tablename__ = "apiEndpoints"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("endpointTypes.id"), nullable=True
    )

    route: Mapped[str] = mapped_column(Text, nullable=False)
    protocol_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiProtocols.id"), nullable=False
    )


class Service(BaseStructureTable):
    """Services from macro to micro"""

    __tablename__ = "services"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("serviceTypes.id"), nullable=False
    )


class WebServer(BaseStructureTable):
    """Not physical"""

    __tablename__ = "webServers"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServerTypes.id"), nullable=False
    )


class FrontEnd(BaseStructureTable):
    """GOOEY"""

    __tablename__ = "frontEnds"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEndTypes.id"), nullable=False
    )


class BackEnd(BaseStructureTable):
    """Not gooey"""

    __tablename__ = "backEnds"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEndTypes.id"), nullable=False
    )


class Database(BaseStructureTable):
    """Database"""

    __tablename__ = "databases"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databaseTypes.id"), nullable=False
    )
