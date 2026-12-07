from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeGlobalClustersRequest(SdkBaseModel):
    action: Literal["DescribeGlobalClusters"] = Field(default="DescribeGlobalClusters", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    """The user-supplied cluster identifier. If this parameter is specified, information from only the specific cluster
    is returned. This parameter isn't case-sensitive."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A filter that specifies one or more global DB clusters to describe. Supported filters: db-cluster-id accepts
    cluster identifiers and cluster Amazon Resource Names (ARNs). The results list will only include information about
    the clusters identified by these ARNs."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that you can retrieve the remaining
    results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeGlobalClusters request. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeGlobalClustersRequestDict(TypedDict):
    action: Literal["DescribeGlobalClusters"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
