from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePendingMaintenanceActionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePendingMaintenanceActionsError:
    def map(self, status_code: int, content: bytes) -> DescribePendingMaintenanceActionsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_pending_maintenance_actions_error_mapper: Final[
    ErrorMapper[DescribePendingMaintenanceActionsErrorBody]
] = _DescribePendingMaintenanceActionsError()
