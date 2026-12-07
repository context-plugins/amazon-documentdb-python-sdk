from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDbInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDbInstanceError:
    def map(self, status_code: int, content: bytes) -> DeleteDbInstanceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_db_instance_error_mapper: Final[ErrorMapper[DeleteDbInstanceErrorBody]] = _DeleteDbInstanceError()
