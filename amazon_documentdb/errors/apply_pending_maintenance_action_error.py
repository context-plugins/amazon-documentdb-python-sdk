from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ApplyPendingMaintenanceActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ApplyPendingMaintenanceActionError:
    def map(self, status_code: int, content: bytes) -> ApplyPendingMaintenanceActionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


apply_pending_maintenance_action_error_mapper: Final[
    ErrorMapper[ApplyPendingMaintenanceActionErrorBody]
] = _ApplyPendingMaintenanceActionError()
