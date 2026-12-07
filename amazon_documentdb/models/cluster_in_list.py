from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusterInList(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The name of the elastic cluster."""

    cluster_arn: str = Field(alias="clusterArn")
    """The ARN identifier of the elastic cluster."""

    status: str
    """The status of the elastic cluster."""


class ClusterInListDict(TypedDict):
    cluster_name: str
    cluster_arn: str
    status: str
