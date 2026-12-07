from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbClustersRequest(SdkBaseModel):
    action: Literal["DescribeDBClusters"] = Field(default="DescribeDBClusters", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """The user-provided cluster identifier. If this parameter is specified, information from only the specific cluster
    is returned. This parameter isn't case sensitive. Constraints: If provided, must match an existing
    DBClusterIdentifier."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A filter that specifies one or more clusters to describe. Supported filters: db-cluster-id - Accepts cluster
    identifiers and cluster Amazon Resource Names (ARNs). The results list only includes information about the clusters
    identified by these ARNs."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeDbClustersRequestDict(TypedDict):
    action: Literal["DescribeDBClusters"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
