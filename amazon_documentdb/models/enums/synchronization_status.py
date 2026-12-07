from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SynchronizationStatus(str, Enum):
    """The status of synchronization of each Amazon DocumentDB cluster in the global cluster."""

    CONNECTED = "connected"
    PENDING_RESYNC = "pending-resync"

    __str__ = str.__str__


SynchronizationStatusOrStr: TypeAlias = Annotated[
    SynchronizationStatus | str, open_enum_validator(SynchronizationStatus)
]
