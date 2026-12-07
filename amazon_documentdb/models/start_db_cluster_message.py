from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartDbClusterMessage(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The identifier of the cluster to restart. Example: docdb-2019-05-28-15-24-52"""


class StartDbClusterMessageDict(TypedDict):
    db_cluster_identifier: str
