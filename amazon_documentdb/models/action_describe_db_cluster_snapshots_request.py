from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbClusterSnapshotsRequest(SdkBaseModel):
    action: Literal["DescribeDBClusterSnapshots"] = Field(default="DescribeDBClusterSnapshots", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """The ID of the cluster to retrieve the list of cluster snapshots for. This parameter can't be used with the
    DBClusterSnapshotIdentifier parameter. This parameter is not case sensitive. Constraints: If provided, must match
    the identifier of an existing DBCluster."""

    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    """A specific cluster snapshot identifier to describe. This parameter can't be used with the DBClusterIdentifier
    parameter. This value is stored as a lowercase string. Constraints: If provided, must match the identifier of an
    existing DBClusterSnapshot. If this identifier is for an automated snapshot, the SnapshotType parameter must also be
    specified."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    """The type of cluster snapshots to be returned. You can specify one of the following values: automated - Return all
    cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account. manual -
    Return all cluster snapshots that you have manually created for your Amazon Web Services account. shared - Return
    all manual cluster snapshots that have been shared to your Amazon Web Services account. public - Return all cluster
    snapshots that have been marked as public. If you don't specify a SnapshotType value, then both automated and manual
    cluster snapshots are ret"""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    include_shared: Optional[bool] = Field(default=UNSET, alias="IncludeShared")
    """Set to true to include shared manual cluster snapshots from other Amazon Web Services accounts that this Amazon
    Web Services account has been given permission to copy or restore, and otherwise false. The default is false."""

    include_public: Optional[bool] = Field(default=UNSET, alias="IncludePublic")
    """Set to true to include manual cluster snapshots that are public and can be copied or restored by any Amazon Web
    Services account, and otherwise false. The default is false."""


class ActionDescribeDbClusterSnapshotsRequestDict(TypedDict):
    action: Literal["DescribeDBClusterSnapshots"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: NotRequired[str]
    db_cluster_snapshot_identifier: NotRequired[str]
    snapshot_type: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    include_shared: NotRequired[bool]
    include_public: NotRequired[bool]
