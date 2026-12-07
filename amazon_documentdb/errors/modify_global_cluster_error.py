from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyGlobalClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyGlobalClusterError:
    def map(self, status_code: int, content: bytes) -> ModifyGlobalClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_global_cluster_error_mapper: Final[ErrorMapper[ModifyGlobalClusterErrorBody]] = _ModifyGlobalClusterError()
