"""The plethora of connective tables live here"""

from sqlalchemy import JSON, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.model.database.common_table import BaseTable
from src.model.database.technology_tables import Framework, Language, Library


class BaseLanguageConnectiveTable(BaseTable):
    """Holds common elements"""

    __abstract__ = True

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )

    language: Mapped[Language] = relationship(back_populates="languages")


class BaseLibrariesConnectiveTable(BaseTable):
    """Holds common elements"""

    __abstract__ = True

    library_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("libraries.id"), nullable=False
    )

    library: Mapped[Library] = relationship(back_populates="libraries")


class BaseFrameworkConnectiveTable(BaseTable):
    """Holds common elements"""

    __abstract__ = True

    framework_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frameworks.id"), nullable=False
    )

    framework: Mapped[Framework] = relationship(back_populates="frameworks")


# Front End


class FrontEndLanguages(BaseLanguageConnectiveTable):
    """What languages does the front end use"""

    __tablename__ = "frontEndToLanguages"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )


class FrontEndLibraries(BaseLibrariesConnectiveTable):
    """What libraries does the front end use"""

    __tablename__ = "frontEndToLibraries"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )


class FrontEndFrameworks(BaseFrameworkConnectiveTable):
    """What frameworks does the front end use"""

    __tablename__ = "frontEndToFrameworks"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )


# Back End


class BackEndLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "backEndToLanguages"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )


class BackEndLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "backEndToLibraries"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )


class BackEndFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "backEndToFrameworks"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )


# Service


class ServiceLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "serviceToLanguages"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )


class ServiceLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "serviceToLibraries"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )


class ServiceFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "serviceToFrameworks"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )


# Server


class ServerLanguage(BaseLanguageConnectiveTable):

    __tablename__ = "serverToLanguages"


class ServerLibrary(BaseLibrariesConnectiveTable):

    __tablename__ = "serverToLibraries"


class ServerFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "serverToFrameworks"


# API EndPoint


class APIEndpointServer(BaseTable):

    __tablename__ = "apiEndpointToServers"


class APIEndpointService(BaseTable):
    __tablename__ = "apiEndpointToServices"


class APIEndpointBackEnd(BaseTable):
    __tablename__ = "apiEndpointToBackEnds"
