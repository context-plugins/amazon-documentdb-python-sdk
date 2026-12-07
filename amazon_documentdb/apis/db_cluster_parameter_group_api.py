from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_db_cluster_parameter_group_error import (
    CreateDbClusterParameterGroupErrorBody,
    create_db_cluster_parameter_group_error_mapper,
)
from ..errors.delete_db_cluster_parameter_group_error import (
    DeleteDbClusterParameterGroupErrorBody,
    delete_db_cluster_parameter_group_error_mapper,
)
from ..errors.describe_db_cluster_parameter_groups_error import (
    DescribeDbClusterParameterGroupsErrorBody,
    describe_db_cluster_parameter_groups_error_mapper,
)
from ..errors.modify_db_cluster_parameter_group_error import (
    ModifyDbClusterParameterGroupErrorBody,
    modify_db_cluster_parameter_group_error_mapper,
)
from ..errors.reset_db_cluster_parameter_group_error import (
    ResetDbClusterParameterGroupErrorBody,
    reset_db_cluster_parameter_group_error_mapper,
)
from ..models.action_create_db_cluster_parameter_group_request import (
    ActionCreateDbClusterParameterGroupRequest,
    ActionCreateDbClusterParameterGroupRequestDict,
)
from ..models.action_delete_db_cluster_parameter_group_request import (
    ActionDeleteDbClusterParameterGroupRequest,
    ActionDeleteDbClusterParameterGroupRequestDict,
)
from ..models.action_describe_db_cluster_parameter_groups_request import (
    ActionDescribeDbClusterParameterGroupsRequest,
    ActionDescribeDbClusterParameterGroupsRequestDict,
)
from ..models.action_modify_db_cluster_parameter_group_request import (
    ActionModifyDbClusterParameterGroupRequest,
    ActionModifyDbClusterParameterGroupRequestDict,
)
from ..models.action_reset_db_cluster_parameter_group_request import (
    ActionResetDbClusterParameterGroupRequest,
    ActionResetDbClusterParameterGroupRequestDict,
)
from ..server.server import Server


class DbClusterParameterGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterParameterGroupApiWithRawResponse(client, server, auth)

    def create_db_cluster_parameter_group(
        self,
        body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cluster parameter group. Parameters in a cluster parameter group apply to all of the instances
        in a cluster. A cluster parameter group is initially created with the default parameters for the database engine
        used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the
        default.docdb3.6 cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster
        parameter group and you want to modify a value in it, you must first create a new parameter group or copy an
        existing parameter group, modify it, and then apply the modified parameter group to your cluster. For the new
        cluster parameter group and associated settings to take effect, you must then reboot the instances in the
        cluster without failover. For more information, see Modifying Amazon DocumentDB Cluster Parameter Groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_parameter_group(body, request_options=request_options))

    def delete_db_cluster_parameter_group(
        self,
        body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated
        with any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster_parameter_group(body, request_options=request_options))

    def describe_db_cluster_parameter_groups(
        self,
        body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is
        specified, the list contains only the description of the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_db_cluster_parameter_groups(body, request_options=request_options)
        )

    def modify_db_cluster_parameter_group(
        self,
        body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot or maintenance window before the change can take effect. After you create a cluster parameter group, you
        should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the
        default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter
        group is used as the default for a new cluster. This step is especially important for parameters that are
        critical when creating the default database for a cluster, such as the character set for the default database
        defined by the character_set_database parameter.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_cluster_parameter_group(body, request_options=request_options))

    def reset_db_cluster_parameter_group(
        self,
        body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters,
        submit a list of the following: ParameterName and ApplyMethod. To reset the entire cluster parameter group,
        specify the DBClusterParameterGroupName and ResetAllParameters parameters. When you reset the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance reboot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_db_cluster_parameter_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterParameterGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterParameterGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterParameterGroupApiWithRawResponse(client, server, auth)

    async def create_db_cluster_parameter_group(
        self,
        body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cluster parameter group. Parameters in a cluster parameter group apply to all of the instances
        in a cluster. A cluster parameter group is initially created with the default parameters for the database engine
        used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the
        default.docdb3.6 cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster
        parameter group and you want to modify a value in it, you must first create a new parameter group or copy an
        existing parameter group, modify it, and then apply the modified parameter group to your cluster. For the new
        cluster parameter group and associated settings to take effect, you must then reboot the instances in the
        cluster without failover. For more information, see Modifying Amazon DocumentDB Cluster Parameter Groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def delete_db_cluster_parameter_group(
        self,
        body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated
        with any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def describe_db_cluster_parameter_groups(
        self,
        body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is
        specified, the list contains only the description of the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_parameter_groups(body, request_options=request_options)
        )

    async def modify_db_cluster_parameter_group(
        self,
        body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot or maintenance window before the change can take effect. After you create a cluster parameter group, you
        should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the
        default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter
        group is used as the default for a new cluster. This step is especially important for parameters that are
        critical when creating the default database for a cluster, such as the character set for the default database
        defined by the character_set_database parameter.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def reset_db_cluster_parameter_group(
        self,
        body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters,
        submit a list of the following: ParameterName and ApplyMethod. To reset the entire cluster parameter group,
        specify the DBClusterParameterGroupName and ResetAllParameters parameters. When you reset the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance reboot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reset_db_cluster_parameter_group(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDbClusterParameterGroupApiWithRawResponse:
        return self._with_raw_response


class DbClusterParameterGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_parameter_group(
        self,
        body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterParameterGroupErrorBody]:
        """Creates a new cluster parameter group. Parameters in a cluster parameter group apply to all of the instances
        in a cluster. A cluster parameter group is initially created with the default parameters for the database engine
        used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the
        default.docdb3.6 cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster
        parameter group and you want to modify a value in it, you must first create a new parameter group or copy an
        existing parameter group, modify it, and then apply the modified parameter group to your cluster. For the new
        cluster parameter group and associated settings to take effect, you must then reboot the instances in the
        cluster without failover. For more information, see Modifying Amazon DocumentDB Cluster Parameter Groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    def delete_db_cluster_parameter_group(
        self,
        body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterParameterGroupErrorBody]:
        """Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated
        with any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_parameter_groups(
        self,
        body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParameterGroupsErrorBody]:
        """Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is
        specified, the list contains only the description of the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_parameter_groups_error_mapper,
            request_options=request_options,
        )

    def modify_db_cluster_parameter_group(
        self,
        body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterParameterGroupErrorBody]:
        """Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot or maintenance window before the change can take effect. After you create a cluster parameter group, you
        should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the
        default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter
        group is used as the default for a new cluster. This step is especially important for parameters that are
        critical when creating the default database for a cluster, such as the character set for the default database
        defined by the character_set_database parameter.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    def reset_db_cluster_parameter_group(
        self,
        body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDbClusterParameterGroupErrorBody]:
        """Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters,
        submit a list of the following: ParameterName and ApplyMethod. To reset the entire cluster parameter group,
        specify the DBClusterParameterGroupName and ResetAllParameters parameters. When you reset the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance reboot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reset_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )


class AsyncDbClusterParameterGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_parameter_group(
        self,
        body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterParameterGroupErrorBody]:
        """Creates a new cluster parameter group. Parameters in a cluster parameter group apply to all of the instances
        in a cluster. A cluster parameter group is initially created with the default parameters for the database engine
        used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the
        default.docdb3.6 cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster
        parameter group and you want to modify a value in it, you must first create a new parameter group or copy an
        existing parameter group, modify it, and then apply the modified parameter group to your cluster. For the new
        cluster parameter group and associated settings to take effect, you must then reboot the instances in the
        cluster without failover. For more information, see Modifying Amazon DocumentDB Cluster Parameter Groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def delete_db_cluster_parameter_group(
        self,
        body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterParameterGroupErrorBody]:
        """Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated
        with any clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_parameter_groups(
        self,
        body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParameterGroupsErrorBody]:
        """Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is
        specified, the list contains only the description of the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_parameter_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_db_cluster_parameter_group(
        self,
        body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterParameterGroupErrorBody]:
        """Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot or maintenance window before the change can take effect. After you create a cluster parameter group, you
        should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the
        default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter
        group is used as the default for a new cluster. This step is especially important for parameters that are
        critical when creating the default database for a cluster, such as the character set for the default database
        defined by the character_set_database parameter.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def reset_db_cluster_parameter_group(
        self,
        body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDbClusterParameterGroupErrorBody]:
        """Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters,
        submit a list of the following: ParameterName and ApplyMethod. To reset the entire cluster parameter group,
        specify the DBClusterParameterGroupName and ResetAllParameters parameters. When you reset the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance reboot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reset_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )
