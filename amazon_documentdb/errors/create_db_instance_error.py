from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbInstanceError:
    def map(self, status_code: int, content: bytes) -> CreateDbInstanceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_instance_error_mapper: Final[ErrorMapper[CreateDbInstanceErrorBody]] = _CreateDbInstanceError()
