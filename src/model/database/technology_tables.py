"""Tech Tables, from hard to software"""

from sqlalchemy import JSON, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.model.database.common_table import BaseTableNameDescription


class BaseTechnologyTable(BaseTableNameDescription):
    __abstract__ = True

    documentation_url: Mapped[str] = mapped_column(Text, nullable=True)


class Language(BaseTechnologyTable):

    __tablename__ = "languages"


class Library(BaseTechnologyTable):

    __tablename__ = "libraries"

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )


class Framework(BaseTechnologyTable):

    __tablename__ = "frameworks"

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )


class APIProtocol(BaseTechnologyTable):

    __tablename__ = "apiProtocols"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiProtocolTypes"), nullable=False
    )


class ExternalService(BaseTechnologyTable):

    __tablename__ = "externalServices"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalServiceTypes.id"), nullable=True
    )


class ExternalHardware(BaseTechnologyTable):

    __tablename__ = "externalHardwares"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalHardwareTypes.id"), nullable=True
    )


class Integration(BaseTechnologyTable):

    __tablename__ = "integrations"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalIntegrationTypes.id"), nullable=True
    )


class Authentication(BaseTechnologyTable):

    __tablename__ = "authentications"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalAuthenticationTypes.id"), nullable=True
    )


class Hardware(BaseTechnologyTable):

    __tablename__ = "hardware"

    type_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("hardwareTypes.id"), nullable=True
    )
