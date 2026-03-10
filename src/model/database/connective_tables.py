"""The plethora of connective tables live here"""

from sqlalchemy import JSON, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.model.database.common_table import BaseTable, BaseTableNameDescription
from src.model.database.structure_tables import (
    APIEndpoint,
    BackEnd,
    FrontEnd,
    Service,
    WebServer,
)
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

    front_end: Mapped[FrontEnd] = relationship(back_populates="frontEnds")


class FrontEndLibraries(BaseLibrariesConnectiveTable):
    """What libraries does the front end use"""

    __tablename__ = "frontEndToLibraries"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )

    front_end: Mapped[FrontEnd] = relationship(back_populates="frontEnds")


class FrontEndFrameworks(BaseFrameworkConnectiveTable):
    """What frameworks does the front end use"""

    __tablename__ = "frontEndToFrameworks"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )

    front_end: Mapped[FrontEnd] = relationship(back_populates="frontEnds")


# Back End


class BackEndLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "backEndToLanguages"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )

    back_end: Mapped[BackEnd] = relationship(back_populates="backEnds")


class BackEndLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "backEndToLibraries"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )

    back_end: Mapped[BackEnd] = relationship(back_populates="backEnds")


class BackEndFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "backEndToFrameworks"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )

    back_end: Mapped[BackEnd] = relationship(back_populates="backEnds")


# Service


class ServiceLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "serviceToLanguages"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )

    service: Mapped[Service] = relationship(back_populates="services")


class ServiceLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "serviceToLibraries"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )

    service: Mapped[Service] = relationship(back_populates="services")


class ServiceFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "serviceToFrameworks"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )

    service: Mapped[Service] = relationship(back_populates="services")


# WebServer


class WebServerLanguage(BaseLanguageConnectiveTable):

    __tablename__ = "webServerToLanguages"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )

    web_server: Mapped[WebServer] = relationship(back_populates="webServers")


class WebServerLibrary(BaseLibrariesConnectiveTable):

    __tablename__ = "webServerToLibraries"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )

    web_server: Mapped[WebServer] = relationship(back_populates="webServers")


class WebServerFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "webServerToFrameworks"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )

    web_server: Mapped[WebServer] = relationship(back_populates="webServers")


# API EndPoint


class APIEndpointWebServer(BaseTableNameDescription):

    __tablename__ = "apiEndpointToWebServers"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )

    api_endpoint: Mapped[APIEndpoint] = relationship("apiEndpoints")


class APIEndpointService(BaseTableNameDescription):

    __tablename__ = "apiEndpointToServices"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )

    api_endpoint: Mapped[APIEndpoint] = relationship("apiEndpoints")


class APIEndpointBackEnd(BaseTableNameDescription):

    __tablename__ = "apiEndpointToBackEnds"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )

    api_endpoint: Mapped[APIEndpoint] = relationship("apiEndpoints")


class APIEndpointConnection(BaseTableNameDescription):

    __tablename__ = "apiEndpointToConnection"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )

    api_endpoint: Mapped[APIEndpoint] = relationship("apiEndpoints")
