"""The plethora of connective tables live here"""

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.model.database.common_table import BaseTable
from src.model.database.structure_tables import (
    APIEndpoint,
    BackEnd,
    Connection,
    Database,
    FrontEnd,
    Service,
    WebServer,
)
from src.model.database.technology_tables import (
    Authentication,
    ExternalHardware,
    ExternalService,
    Framework,
    Hardware,
    Integration,
    Language,
    Library,
)

# --- Abstract base connective tables ---


class BaseLanguageConnectiveTable(BaseTable):
    __abstract__ = True

    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("languages.id"), nullable=False
    )
    language: Mapped[Language] = relationship()


class BaseLibrariesConnectiveTable(BaseTable):
    __abstract__ = True

    library_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("libraries.id"), nullable=False
    )
    library: Mapped[Library] = relationship()


class BaseFrameworkConnectiveTable(BaseTable):
    __abstract__ = True

    framework_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frameworks.id"), nullable=False
    )
    framework: Mapped[Framework] = relationship()


# --- Front End ---


class FrontEndLanguages(BaseLanguageConnectiveTable):
    """What languages does the front end use"""

    __tablename__ = "frontEndToLanguages"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )
    front_end: Mapped[FrontEnd] = relationship()


class FrontEndLibraries(BaseLibrariesConnectiveTable):
    """What libraries does the front end use"""

    __tablename__ = "frontEndToLibraries"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )
    front_end: Mapped[FrontEnd] = relationship()


class FrontEndFrameworks(BaseFrameworkConnectiveTable):
    """What frameworks does the front end use"""

    __tablename__ = "frontEndToFrameworks"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )
    front_end: Mapped[FrontEnd] = relationship()


# --- Back End ---


class BackEndLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "backEndToLanguages"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    back_end: Mapped[BackEnd] = relationship()


class BackEndLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "backEndToLibraries"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    back_end: Mapped[BackEnd] = relationship()


class BackEndFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "backEndToFrameworks"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    back_end: Mapped[BackEnd] = relationship()


# --- Service ---


class ServiceLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "serviceToLanguages"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    service: Mapped[Service] = relationship()


class ServiceLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "serviceToLibraries"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    service: Mapped[Service] = relationship()


class ServiceFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "serviceToFrameworks"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    service: Mapped[Service] = relationship()


# --- WebServer ---


class WebServerLanguage(BaseLanguageConnectiveTable):

    __tablename__ = "webServerToLanguages"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )
    web_server: Mapped[WebServer] = relationship()


class WebServerLibrary(BaseLibrariesConnectiveTable):

    __tablename__ = "webServerToLibraries"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )
    web_server: Mapped[WebServer] = relationship()


class WebServerFramework(BaseFrameworkConnectiveTable):

    __tablename__ = "webServerToFrameworks"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )
    web_server: Mapped[WebServer] = relationship()


class WebServerAPIEndpoints(BaseTable):

    __tablename__ = "webServerToAPIEndpoints"

    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )
    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )


# --- Database ---


class DatabaseLanguages(BaseLanguageConnectiveTable):

    __tablename__ = "databaseToLanguages"

    database_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databases.id"), nullable=False
    )
    database: Mapped[Database] = relationship()


class DatabaseLibraries(BaseLibrariesConnectiveTable):

    __tablename__ = "databaseToLibraries"

    database_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databases.id"), nullable=False
    )
    database: Mapped[Database] = relationship()


class DatabaseFrameworks(BaseFrameworkConnectiveTable):

    __tablename__ = "databaseToFrameworks"

    database_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databases.id"), nullable=False
    )
    database: Mapped[Database] = relationship()


# --- API Endpoint connections ---


class APIEndpointWebServer(BaseTable):

    __tablename__ = "apiEndpointToWebServers"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )
    web_server_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("webServers.id"), nullable=False
    )
    api_endpoint: Mapped[APIEndpoint] = relationship()


class APIEndpointService(BaseTable):

    __tablename__ = "apiEndpointToServices"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )
    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    api_endpoint: Mapped[APIEndpoint] = relationship()


class APIEndpointBackEnd(BaseTable):

    __tablename__ = "apiEndpointToBackEnds"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )
    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    api_endpoint: Mapped[APIEndpoint] = relationship()


class APIEndpointConnection(BaseTable):

    __tablename__ = "apiEndpointToConnection"

    api_endpoint_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("apiEndpoints.id"), nullable=False
    )
    connection_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("connections.id"), nullable=False
    )
    api_endpoint: Mapped[APIEndpoint] = relationship()
    connection: Mapped[Connection] = relationship()


# --- Authentication connections ---


class BackEndAuthentication(BaseTable):

    __tablename__ = "backEndToAuthentications"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    authentication_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("authentications.id"), nullable=False
    )
    authentication: Mapped[Authentication] = relationship()


class ServiceAuthentication(BaseTable):

    __tablename__ = "serviceToAuthentications"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    authentication_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("authentications.id"), nullable=False
    )
    authentication: Mapped[Authentication] = relationship()


class FrontEndAuthentication(BaseTable):

    __tablename__ = "frontEndToAuthentications"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )
    authentication_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("authentications.id"), nullable=False
    )
    authentication: Mapped[Authentication] = relationship()


# --- Integration connections ---


class BackEndIntegration(BaseTable):

    __tablename__ = "backEndToIntegrations"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    integration_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("integrations.id"), nullable=False
    )
    integration: Mapped[Integration] = relationship()


class ServiceIntegration(BaseTable):

    __tablename__ = "serviceToIntegrations"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    integration_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("integrations.id"), nullable=False
    )
    integration: Mapped[Integration] = relationship()


class FrontEndIntegration(BaseTable):

    __tablename__ = "frontEndToIntegrations"

    front_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("frontEnds.id"), nullable=False
    )
    integration_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("integrations.id"), nullable=False
    )
    integration: Mapped[Integration] = relationship()


# --- External Service connections ---


class BackEndExternalService(BaseTable):

    __tablename__ = "backEndToExternalServices"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    external_service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalServices.id"), nullable=False
    )
    external_service: Mapped[ExternalService] = relationship()


class ServiceExternalService(BaseTable):

    __tablename__ = "serviceToExternalServices"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    external_service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalServices.id"), nullable=False
    )
    external_service: Mapped[ExternalService] = relationship()


# --- External Hardware connections ---


class BackEndExternalHardware(BaseTable):

    __tablename__ = "backEndToExternalHardwares"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    external_hardware_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalHardwares.id"), nullable=False
    )
    external_hardware: Mapped[ExternalHardware] = relationship()


class ServiceExternalHardware(BaseTable):

    __tablename__ = "serviceToExternalHardwares"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    external_hardware_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("externalHardwares.id"), nullable=False
    )
    external_hardware: Mapped[ExternalHardware] = relationship()


# --- Hardware connections ---


class BackEndHardware(BaseTable):

    __tablename__ = "backEndToHardware"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    hardware_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("hardware.id"), nullable=False
    )
    hardware: Mapped[Hardware] = relationship()


class ServiceHardware(BaseTable):

    __tablename__ = "serviceToHardware"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    hardware_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("hardware.id"), nullable=False
    )
    hardware: Mapped[Hardware] = relationship()


# --- Database connections to structure tables ---


class BackEndDatabase(BaseTable):

    __tablename__ = "backEndToDatabases"

    back_end_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("backEnds.id"), nullable=False
    )
    database_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databases.id"), nullable=False
    )
    database: Mapped[Database] = relationship()


class ServiceDatabase(BaseTable):

    __tablename__ = "serviceToDatabases"

    service_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("services.id"), nullable=False
    )
    database_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("databases.id"), nullable=False
    )
    database: Mapped[Database] = relationship()
