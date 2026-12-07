from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateGlobalClusterRequest(SdkBaseModel):
    action: Literal["CreateGlobalCluster"] = Field(default="CreateGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The cluster identifier of the new global cluster."""

    source_db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="SourceDBClusterIdentifier")
    """The Amazon Resource Name (ARN) to use as the primary cluster of the global cluster. This parameter is
    optional."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the database engine to be used for this cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version of the global cluster."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """The deletion protection setting for the new global cluster. The global cluster can't be deleted when deletion
    protection is enabled."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name for your database of up to 64 alpha-numeric characters. If you do not provide a name, Amazon DocumentDB
    will not create a database in the global cluster you are creating."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """The storage encryption setting for the new global cluster."""


class ActionCreateGlobalClusterRequestDict(TypedDict):
    action: Literal["CreateGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    source_db_cluster_identifier: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    deletion_protection: NotRequired[bool]
    database_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
