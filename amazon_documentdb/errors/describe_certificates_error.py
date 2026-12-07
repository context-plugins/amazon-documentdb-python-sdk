from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCertificatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCertificatesError:
    def map(self, status_code: int, content: bytes) -> DescribeCertificatesErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_certificates_error_mapper: Final[ErrorMapper[DescribeCertificatesErrorBody]] = _DescribeCertificatesError()
