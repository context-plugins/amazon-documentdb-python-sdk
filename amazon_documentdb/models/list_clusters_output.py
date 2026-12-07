from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_in_list import ClusterInList, ClusterInListDict


class ListClustersOutput(SdkBaseModel):
    clusters: Optional[list[ClusterInList]] = UNSET
    """A list of Amazon DocumentDB elastic clusters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token provided by a previous request. If this parameter is specified, the response includes only
    records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the
    nextToken will not be returned."""


class ListClustersOutputDict(TypedDict):
    clusters: NotRequired[list[ClusterInListDict]]
    next_token: NotRequired[str]
