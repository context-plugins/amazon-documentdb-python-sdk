from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeEvent(str, Enum):
    """Specifies the source type for this event."""

    DB_INSTANCE = "db-instance"
    DB_PARAMETER_GROUP = "db-parameter-group"
    DB_SECURITY_GROUP = "db-security-group"
    DB_SNAPSHOT = "db-snapshot"
    DB_CLUSTER = "db-cluster"
    DB_CLUSTER_SNAPSHOT = "db-cluster-snapshot"

    __str__ = str.__str__


SourceTypeEventOrStr: TypeAlias = Annotated[SourceTypeEvent | str, open_enum_validator(SourceTypeEvent)]
