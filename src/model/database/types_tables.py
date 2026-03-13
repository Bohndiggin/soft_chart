from src.model.database.common_table import BaseTableNameDescription


class BaseTypeTable(BaseTableNameDescription):

    __abstract__ = True


class EndpointType(BaseTypeTable):

    __tablename__ = "endpointTypes"


class ServiceType(BaseTypeTable):

    __tablename__ = "serviceTypes"


class FrontEndType(BaseTypeTable):

    __tablename__ = "frontEndTypes"


class BackEndType(BaseTypeTable):

    __tablename__ = "backEndTypes"


class DatabaseType(BaseTypeTable):

    __tablename__ = "databaseTypes"


class APIProtocolType(BaseTypeTable):

    __tablename__ = "apiProtocolTypes"


class WebServerType(BaseTypeTable):

    __tablename__ = "webServerTypes"


class AuthenticationType(BaseTypeTable):

    __tablename__ = "authenticationTypes"


class ExternalServiceType(BaseTypeTable):

    __tablename__ = "externalServiceTypes"


class ExternalHardwareType(BaseTypeTable):

    __tablename__ = "externalHardwareTypes"


class IntegrationType(BaseTypeTable):

    __tablename__ = "integrationTypes"


class HardwareType(BaseTypeTable):

    __tablename__ = "hardwareTypes"
