from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGlobalClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGlobalClusterError:
    def map(self, status_code: int, content: bytes) -> DeleteGlobalClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_global_cluster_error_mapper: Final[ErrorMapper[DeleteGlobalClusterErrorBody]] = _DeleteGlobalClusterError()
