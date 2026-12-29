# Generated from the public OpenAPI contract by scripts/generate.py.

from __future__ import annotations

import builtins
from collections.abc import AsyncIterator
from typing import cast

from .._http import AsyncHttp, Timeout, segment
from .._pages import aiterate
from . import types


class AsyncCredentials:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def get_encryption_key(self, *, timeout: Timeout | None = None) -> types.EncryptionKey:
        """Get the encryption key.

        GetEncryptionKey returns the public keyset that secrets are encrypted
        to before they are sent.
        """
        return cast(
            types.EncryptionKey,
            await self._http.request("GET", "/v1/encryptionKey", timeout=timeout),
        )

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListCredentialsResponse:
        """List credentials.

        ListCredentials returns the project's credentials, disconnected ones
        too.
        """
        return cast(
            types.ListCredentialsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Credential]:
        """List credentials, one at a time. It fetches a page when it gets there.

        ListCredentials returns the project's credentials, disconnected ones
        too.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "credentials",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Credential]:
        """List credentials, from every page, in one list.

        ListCredentials returns the project's credentials, disconnected ones
        too.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.Credential, *, timeout: Timeout | None = None
    ) -> types.Credential:
        """Create a credential.

        CreateCredential adds a credential to a project. It has no secret yet:
        add one with AddVersion, or connect it in the browser for OAuth.
        """
        return cast(
            types.Credential,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/credentials", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, credential: str, *, timeout: Timeout | None = None
    ) -> types.Credential:
        """Get a credential.

        GetCredential returns a credential of the project; never its secret.
        """
        return cast(
            types.Credential,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}",
                timeout=timeout,
            ),
        )

    async def update(
        self,
        project: str,
        credential: str,
        body: types.Credential,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Credential:
        """Update a credential.

        UpdateCredential changes a credential's route.

        Args:
            update_mask: Only "route" may be updated. Unset, the route must be given.
        """
        return cast(
            types.Credential,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_events(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListEventsResponse:
        """List events.

        ListEvents returns the changes in the health of a credential's OAuth
        versions in the last 7 days, the latest first, at most the latest 1000.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListEventsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/events",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_events_items(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Event]:
        """List events, one at a time. It fetches a page when it gets there.

        ListEvents returns the changes in the health of a credential's OAuth
        versions in the last 7 days, the latest first, at most the latest 1000.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list_events(
                project, credential, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "events",
        )

    async def list_events_all(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Event]:
        """List events, from every page, in one list.

        ListEvents returns the changes in the health of a credential's OAuth
        versions in the last 7 days, the latest first, at most the latest 1000.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item
            async for item in self.list_events_items(
                project, credential, page_size=page_size, timeout=timeout
            )
        ]

    async def get_oauth_client(
        self, project: str, credential: str, *, timeout: Timeout | None = None
    ) -> types.OauthClient:
        """Get the OAuth client.

        GetOauthClient returns the OAuth client registered for a credential;
        never its secret.
        """
        return cast(
            types.OauthClient,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/oauthClient",
                timeout=timeout,
            ),
        )

    async def update_oauth_client(
        self,
        project: str,
        credential: str,
        body: types.OauthClient,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.OauthClient:
        """Update the OAuth client.

        UpdateOauthClient registers a credential's OAuth client. Its secret
        comes encrypted to the encryption key.

        Args:
            update_mask: The fields to replace: client_id, encrypted_client_secret, provider, or "*" for all. Empty replaces the fields that are set. The first update needs client_id.
        """
        return cast(
            types.OauthClient,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/oauthClient",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def get_oauth_flow(
        self, project: str, credential: str, oauth_flow: str, *, timeout: Timeout | None = None
    ) -> types.OauthFlow:
        """Get an OAuth flow.

        GetOauthFlow returns a consent in the browser that connects a
        credential.
        """
        return cast(
            types.OauthFlow,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/oauthFlows/{segment(oauth_flow)}",
                timeout=timeout,
            ),
        )

    async def get_oauth_status(
        self, project: str, credential: str, *, timeout: Timeout | None = None
    ) -> types.OauthStatus:
        """Get the OAuth status.

        GetOauthStatus returns the health of the OAuth version a credential
        uses.
        """
        return cast(
            types.OauthStatus,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/oauthStatus",
                timeout=timeout,
            ),
        )

    async def list_versions(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListVersionsResponse:
        """List versions.

        ListVersions returns a credential's versions.
        """
        return cast(
            types.ListVersionsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/versions",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_versions_items(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Version]:
        """List versions, one at a time. It fetches a page when it gets there.

        ListVersions returns a credential's versions.
        """
        return aiterate(
            lambda page_token: self.list_versions(
                project, credential, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "versions",
        )

    async def list_versions_all(
        self,
        project: str,
        credential: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Version]:
        """List versions, from every page, in one list.

        ListVersions returns a credential's versions.
        """
        return [
            item
            async for item in self.list_versions_items(
                project, credential, page_size=page_size, timeout=timeout
            )
        ]

    async def get_version(
        self, project: str, credential: str, version: str, *, timeout: Timeout | None = None
    ) -> types.Version:
        """Get a version.

        GetVersion returns a version of a credential; never its secret.
        """
        return cast(
            types.Version,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/versions/{segment(version)}",
                timeout=timeout,
            ),
        )

    async def disable_version(
        self, project: str, credential: str, version: str, *, timeout: Timeout | None = None
    ) -> types.Version:
        """Disable a version.

        DisableVersion stops a version for good.
        """
        return cast(
            types.Version,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}/versions/{segment(version)}:disable",
                timeout=timeout,
            ),
        )

    async def add_version(
        self,
        project: str,
        credential: str,
        body: types.AddVersionRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Version:
        """Add a version.

        AddVersion stores a new secret for a credential and makes it the
        version that new requests use.
        """
        return cast(
            types.Version,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}:addVersion",
                body=body,
                timeout=timeout,
            ),
        )

    async def disconnect_credential(
        self, project: str, credential: str, *, timeout: Timeout | None = None
    ) -> types.Credential:
        """Disconnect a credential.

        DisconnectCredential stops a credential for good: no request uses it
        again, and its versions are disabled.
        """
        return cast(
            types.Credential,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}:disconnect",
                timeout=timeout,
            ),
        )

    async def use_version(
        self,
        project: str,
        credential: str,
        body: types.UseVersionRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Credential:
        """Use a version.

        UseVersion makes an earlier version of a credential the one new
        requests use.
        """
        return cast(
            types.Credential,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/credentials/{segment(credential)}:useVersion",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncAuth:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def exchange_login_code(
        self, body: types.ExchangeLoginCodeRequest, *, timeout: Timeout | None = None
    ) -> types.ExchangeLoginCodeResponse:
        """Exchange a login code.

        ExchangeLoginCode redeems the one-time code of `teleonomy login` with
        its PKCE verifier (RFC 7636) for a login token. It takes no bearer token.
        A code works once, whether or not the verifier matched.
        """
        return cast(
            types.ExchangeLoginCodeResponse,
            await self._http.request(
                "POST", "/v1/loginCodes:exchangeLoginCode", body=body, timeout=timeout
            ),
        )

    async def get_me(self, *, timeout: Timeout | None = None) -> types.Me:
        """Get me.

        GetMe says who the request's token acts as.
        """
        return cast(types.Me, await self._http.request("GET", "/v1/me", timeout=timeout))

    async def sign_out(self, *, timeout: Timeout | None = None) -> types.SignOutResponse:
        """Sign out.

        SignOut revokes the token the request carries, as `teleonomy logout`
        does. The token fails from the next request on. A request signed in with
        a browser session's cookie ends the session instead.
        """
        return cast(
            types.SignOutResponse,
            await self._http.request("POST", "/v1/me:signOut", timeout=timeout, empty=True),
        )


class AsyncOrganizations:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListOrganizationsResponse:
        """List organizations.

        ListOrganizations lists the organizations the caller acts in: those a
        person created, the one of an organization's service token, none for a
        project's service token.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListOrganizationsResponse,
            await self._http.request(
                "GET",
                "/v1/organizations",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Organization]:
        """List organizations, one at a time. It fetches a page when it gets there.

        ListOrganizations lists the organizations the caller acts in: those a
        person created, the one of an organization's service token, none for a
        project's service token.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "organizations",
        )

    async def list_all(
        self, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Organization]:
        """List organizations, from every page, in one list.

        ListOrganizations lists the organizations the caller acts in: those a
        person created, the one of an organization's service token, none for a
        project's service token.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [item async for item in self.list_items(page_size=page_size, timeout=timeout)]

    async def create(
        self, body: types.Organization, *, timeout: Timeout | None = None
    ) -> types.Organization:
        """Create an organization.

        CreateOrganization makes the caller, a person, the organization's
        creator. The control API chooses the id.
        """
        return cast(
            types.Organization,
            await self._http.request("POST", "/v1/organizations", body=body, timeout=timeout),
        )

    async def get(self, organization: str, *, timeout: Timeout | None = None) -> types.Organization:
        """Get an organization.

        GetOrganization reads one organization.
        """
        return cast(
            types.Organization,
            await self._http.request(
                "GET", f"/v1/organizations/{segment(organization)}", timeout=timeout
            ),
        )


class AsyncBilling:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def get(self, organization: str, *, timeout: Timeout | None = None) -> types.Billing:
        """Get an organization's billing.

        GetBilling says which plan the organization has, or which can be
        started, and what is used of the plan's current period: its free days,
        or its month.
        """
        return cast(
            types.Billing,
            await self._http.request(
                "GET", f"/v1/organizations/{segment(organization)}/billing", timeout=timeout
            ),
        )

    async def confirm_checkout(
        self, organization: str, *, timeout: Timeout | None = None
    ) -> types.Billing:
        """Confirm a plan's checkout.

        ConfirmCheckout is for the page that the person comes back to from
        paying. It asks Stripe about the organization's open checkout. When that
        is paid the answer has the `plan`, at once; when not, it is as
        GetBilling answers, and the checkout stays open.
        """
        return cast(
            types.Billing,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/billing:confirmCheckout",
                timeout=timeout,
            ),
        )

    async def end_trial(
        self, organization: str, *, timeout: Timeout | None = None
    ) -> types.Billing:
        """End the plan's free days.

        EndTrial starts the months of the plan now: the plan's price is charged
        to the card, and the limit on use in the free days is gone. Machines that
        were stopped are not started. A plan whose free days are over is answered
        as it is. When the card cannot be charged nothing changes, and the answer
        is FAILED_PRECONDITION. An organization without a plan is
        FAILED_PRECONDITION.
        """
        return cast(
            types.Billing,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/billing:endTrial",
                timeout=timeout,
            ),
        )

    async def open_portal(
        self, organization: str, *, timeout: Timeout | None = None
    ) -> types.OpenPortalResponse:
        """Open the payment provider's page.

        OpenPortal answers the address of the page where the person changes their
        card, reads their invoices and cancels. It works for a few minutes. An
        organization without a plan is FAILED_PRECONDITION.
        """
        return cast(
            types.OpenPortalResponse,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/billing:openPortal",
                timeout=timeout,
            ),
        )

    async def start_checkout(
        self, organization: str, body: types.StartCheckoutRequest, *, timeout: Timeout | None = None
    ) -> types.StartCheckoutResponse:
        """Start a plan's checkout.

        StartCheckout answers what Stripe.js needs to take the card and start the
        plan on the caller's own page. Nothing is charged until the person
        confirms there. An organization has one checkout open: a second call for
        the same plan answers the same one, and a call for another plan ends it
        and opens another. An organization that has a plan is FAILED_PRECONDITION.
        """
        return cast(
            types.StartCheckoutResponse,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/billing:startCheckout",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncProjects:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def get_project_deletion(
        self, organization: str, operation: str, *, timeout: Timeout | None = None
    ) -> types.Operation:
        """Get a project deletion.

        GetProjectDeletion reads the operation that DeleteProject started; read
        it again until it is `done`.
        """
        return cast(
            types.Operation,
            await self._http.request(
                "GET",
                f"/v1/organizations/{segment(organization)}/operations/{segment(operation)}",
                timeout=timeout,
            ),
        )

    async def list(
        self,
        organization: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListProjectsResponse:
        """List projects.

        ListProjects lists the organization's projects.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListProjectsResponse,
            await self._http.request(
                "GET",
                f"/v1/organizations/{segment(organization)}/projects",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, organization: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Project]:
        """List projects, one at a time. It fetches a page when it gets there.

        ListProjects lists the organization's projects.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                organization, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "projects",
        )

    async def list_all(
        self, organization: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Project]:
        """List projects, from every page, in one list.

        ListProjects lists the organization's projects.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item
            async for item in self.list_items(organization, page_size=page_size, timeout=timeout)
        ]

    async def create(self, body: types.Project, *, timeout: Timeout | None = None) -> types.Project:
        """Create a project.

        CreateProject makes a project in the organization that the project's
        `parent` names. The control API chooses the id.
        """
        return cast(
            types.Project,
            await self._http.request("POST", "/v1/projects", body=body, timeout=timeout),
        )

    async def get(self, project: str, *, timeout: Timeout | None = None) -> types.Project:
        """Get a project.

        GetProject reads one project.
        """
        return cast(
            types.Project,
            await self._http.request("GET", f"/v1/projects/{segment(project)}", timeout=timeout),
        )

    async def delete(
        self,
        project: str,
        *,
        force: bool | None = None,
        request_id: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Operation:
        """Delete a project.

        Only the organization creator can delete it. Force permits deleting
        child resources and follows their existing retention policies. The
        operation is the organization's, `organizations/{organization}/operations/{operation}`,
        as the project it would sit in is going away.
        """
        return cast(
            types.Operation,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}",
                query={"force": force, "requestId": request_id},
                timeout=timeout,
            ),
        )

    async def preview_project_deletion(
        self, project: str, *, timeout: Timeout | None = None
    ) -> types.PreviewProjectDeletionResponse:
        """Preview project deletion.

        Lists the kinds and current counts of the project's live resources.
        """
        return cast(
            types.PreviewProjectDeletionResponse,
            await self._http.request(
                "GET", f"/v1/projects/{segment(project)}:previewDelete", timeout=timeout
            ),
        )


class AsyncTokens:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        organization: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListTokensResponse:
        """List service tokens.

        ListTokens lists the organization's service tokens, revoked and expired
        ones included, oldest first.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListTokensResponse,
            await self._http.request(
                "GET",
                f"/v1/organizations/{segment(organization)}/tokens",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, organization: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Token]:
        """List service tokens, one at a time. It fetches a page when it gets there.

        ListTokens lists the organization's service tokens, revoked and expired
        ones included, oldest first.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                organization, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "tokens",
        )

    async def list_all(
        self, organization: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Token]:
        """List service tokens, from every page, in one list.

        ListTokens lists the organization's service tokens, revoked and expired
        ones included, oldest first.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item
            async for item in self.list_items(organization, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, organization: str, body: types.Token, *, timeout: Timeout | None = None
    ) -> types.Token:
        """Create a service token.

        CreateToken makes a service token. Only a person may create, read or
        revoke tokens, so a leaked service token cannot outlive its revocation.
        The answer is the only one that carries `secret`.
        """
        return cast(
            types.Token,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/tokens",
                body=body,
                timeout=timeout,
            ),
        )

    async def get(
        self, organization: str, token: str, *, timeout: Timeout | None = None
    ) -> types.Token:
        """Get a service token.

        GetToken reads one service token, without its secret.
        """
        return cast(
            types.Token,
            await self._http.request(
                "GET",
                f"/v1/organizations/{segment(organization)}/tokens/{segment(token)}",
                timeout=timeout,
            ),
        )

    async def revoke(
        self, organization: str, token: str, *, timeout: Timeout | None = None
    ) -> types.Token:
        """Revoke a service token.

        RevokeToken revokes the token for good; it fails from the next request
        on. A token that is already revoked is NOT_FOUND.
        """
        return cast(
            types.Token,
            await self._http.request(
                "POST",
                f"/v1/organizations/{segment(organization)}/tokens/{segment(token)}:revoke",
                timeout=timeout,
            ),
        )


class AsyncUsage:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def query_organization_usage(
        self,
        organization: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        group_by: types.UsageGroupBy | None = None,
        timeout: Timeout | None = None,
    ) -> types.QueryOrganizationUsageResponse:
        """Query an organization's usage.

        QueryOrganizationUsage returns how much the machines and volumes of all
        the organization's projects used in a period, as one group of meters,
        or one for each UTC day, project, or machine and volume. Whoever may
        read the organization may call it: the person who created it, or its
        organization token; a project's token reads its own project with
        QueryProjectUsage. An organization without projects, and a period
        without usage, answer no groups, not an error.

        Args:
            start_time: The start of the period, such as `2026-12-01T00:00:00Z`. Absent: the start of the current calendar month in UTC.
            end_time: The end of the period. Absent: now. Before `start_time`, or more than 400 days after it, is INVALID_ARGUMENT.
            group_by: (OPTIONAL) How the usage is split. Absent: one group for the whole period.
        """
        return cast(
            types.QueryOrganizationUsageResponse,
            await self._http.request(
                "GET",
                f"/v1/organizations/{segment(organization)}:queryUsage",
                query={"startTime": start_time, "endTime": end_time, "groupBy": group_by},
                timeout=timeout,
            ),
        )

    async def query_project_usage(
        self,
        project: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        group_by: types.UsageGroupBy | None = None,
        timeout: Timeout | None = None,
    ) -> types.QueryProjectUsageResponse:
        """Query a project's usage.

        QueryProjectUsage is QueryOrganizationUsage for one project. Whoever
        may read the project's machines may call it.

        Args:
            start_time: As in QueryOrganizationUsageRequest.
            end_time: As in QueryOrganizationUsageRequest.
            group_by: (OPTIONAL) As in QueryOrganizationUsageRequest.
        """
        return cast(
            types.QueryProjectUsageResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}:queryUsage",
                query={"startTime": start_time, "endTime": end_time, "groupBy": group_by},
                timeout=timeout,
            ),
        )


class AsyncEnvironmentVariables:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListEnvironmentVariablesResponse:
        """List environment variables.

        ListEnvironmentVariables lists a project's variables in the order of
        their keys; secrets without their values.
        """
        return cast(
            types.ListEnvironmentVariablesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/environmentVariables",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.EnvironmentVariable]:
        """List environment variables, one at a time. It fetches a page when it gets there.

        ListEnvironmentVariables lists a project's variables in the order of
        their keys; secrets without their values.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "environmentVariables",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.EnvironmentVariable]:
        """List environment variables, from every page, in one list.

        ListEnvironmentVariables lists a project's variables in the order of
        their keys; secrets without their values.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.EnvironmentVariable, *, timeout: Timeout | None = None
    ) -> types.EnvironmentVariable:
        """Create an environment variable.

        CreateEnvironmentVariable adds a variable to a project. ALREADY_EXISTS:
        the key is taken (KEY_EXISTS).
        """
        return cast(
            types.EnvironmentVariable,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/environmentVariables",
                body=body,
                timeout=timeout,
            ),
        )

    async def get(
        self, project: str, environment_variable: str, *, timeout: Timeout | None = None
    ) -> types.EnvironmentVariable:
        """Get an environment variable.

        GetEnvironmentVariable returns a variable; a secret without its value.
        """
        return cast(
            types.EnvironmentVariable,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/environmentVariables/{segment(environment_variable)}",
                timeout=timeout,
            ),
        )

    async def delete(
        self, project: str, environment_variable: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Delete an environment variable.

        DeleteEnvironmentVariable removes a variable and its value. The audit
        keeps its name and key only.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/environmentVariables/{segment(environment_variable)}",
                timeout=timeout,
                empty=True,
            ),
        )

    async def update(
        self,
        project: str,
        environment_variable: str,
        body: types.EnvironmentVariable,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.EnvironmentVariable:
        """Update an environment variable.

        UpdateEnvironmentVariable replaces a variable's value. Its key and
        whether it is secret never change: to change them, delete it and create
        it again.

        Args:
            update_mask: value for a variable, encrypted_value for a secret, or "*" for either. Empty replaces the value that is set; if none is set, nothing changes and the answer is the variable as it is. To empty a variable's value, name value here and leave it empty. key and secret cannot be updated (IMMUTABLE_FIELD).
        """
        return cast(
            types.EnvironmentVariable,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/environmentVariables/{segment(environment_variable)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )


class AsyncFunctions:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListFunctionsResponse:
        """List functions.

        Alpha. Requires an enabled deployment.

        ListFunctions lists the project's functions without their source,
        oldest first. Deleted functions are not listed.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListFunctionsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/functions",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Function]:
        """List functions, one at a time. It fetches a page when it gets there.

        Alpha. Requires an enabled deployment.

        ListFunctions lists the project's functions without their source,
        oldest first. Deleted functions are not listed.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "functions",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Function]:
        """List functions, from every page, in one list.

        Alpha. Requires an enabled deployment.

        ListFunctions lists the project's functions without their source,
        oldest first. Deleted functions are not listed.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.Function, *, timeout: Timeout | None = None
    ) -> types.Function:
        """Create a function.

        Alpha. Requires an enabled deployment.

        CreateFunction deploys version 1 of a function. The control API chooses
        the id. With a websocket trigger, a credential that Broker does not take
        the events of is FAILED_PRECONDITION or INVALID_ARGUMENT.
        """
        return cast(
            types.Function,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/functions", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, function: str, *, timeout: Timeout | None = None
    ) -> types.Function:
        """Get a function.

        Alpha. Requires an enabled deployment.

        GetFunction answers the function with the source of its newest version.
        """
        return cast(
            types.Function,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}",
                timeout=timeout,
            ),
        )

    async def delete(
        self, project: str, function: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Delete a function.

        Alpha. Requires an enabled deployment.

        DeleteFunction stops the function and removes its script, its saved
        state and its runs.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}",
                timeout=timeout,
                empty=True,
            ),
        )

    async def update(
        self,
        project: str,
        function: str,
        body: types.Function,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Function:
        """Update a function.

        Alpha. Requires an enabled deployment.

        UpdateFunction changes the source, which makes a new version, the
        trigger or `expire_time`. Without `update_mask` it changes those of the
        three that the request sets. A function that is finished or failed runs
        again only when its trigger changes; otherwise it is FAILED_PRECONDITION.
        One whose websocket trigger failed also runs again when the request sets
        the same trigger.
        An `etag` that is not the function's is ABORTED.

        Args:
            update_mask: `source`, `trigger` and `expire_time`, or `*` for all three. `trigger` replaces the trigger with the one in the request, or with none.
        """
        return cast(
            types.Function,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_runs(
        self,
        project: str,
        function: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListRunsResponse:
        """List a function's runs.

        Alpha. Requires an enabled deployment.

        ListRuns lists the function's runs, newest first. A run is kept for 30
        days, and at most the newest 1,000 are.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 100.
        """
        return cast(
            types.ListRunsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}/runs",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_runs_items(
        self,
        project: str,
        function: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Run]:
        """List a function's runs, one at a time. It fetches a page when it gets there.

        Alpha. Requires an enabled deployment.

        ListRuns lists the function's runs, newest first. A run is kept for 30
        days, and at most the newest 1,000 are.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 100.
        """
        return aiterate(
            lambda page_token: self.list_runs(
                project, function, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "runs",
        )

    async def list_runs_all(
        self,
        project: str,
        function: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Run]:
        """List a function's runs, from every page, in one list.

        Alpha. Requires an enabled deployment.

        ListRuns lists the function's runs, newest first. A run is kept for 30
        days, and at most the newest 1,000 are.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 100.
        """
        return [
            item
            async for item in self.list_runs_items(
                project, function, page_size=page_size, timeout=timeout
            )
        ]

    async def get_run(
        self, project: str, function: str, run: str, *, timeout: Timeout | None = None
    ) -> types.Run:
        """Get a run.

        Alpha. Requires an enabled deployment.

        GetRun reads one run of the function.
        """
        return cast(
            types.Run,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}/runs/{segment(run)}",
                timeout=timeout,
            ),
        )

    async def wait_run(
        self,
        project: str,
        function: str,
        run: str,
        body: types.WaitRunRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Run:
        """Wait for a run.

        Alpha. Requires an enabled deployment.

        WaitRun waits until the run ended or `timeout` passed, and answers the
        run as it is then.
        """
        return cast(
            types.Run,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}/runs/{segment(run)}:wait",
                body=body,
                timeout=timeout,
            ),
        )

    async def call(
        self,
        project: str,
        function: str,
        body: types.CallFunctionRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Run:
        """Run a function and wait for it.

        Alpha. Requires an enabled deployment.

        CallFunction starts one run as InvokeFunction does, ABORTED as it is
        while another run is in progress, and answers the run once it ended. A
        run still in progress after 55 seconds is DEADLINE_EXCEEDED with the
        reason RUN_NOT_FINISHED and the run's name as `run` in the error's
        metadata; the run goes on, and WaitRun waits for it.
        """
        return cast(
            types.Run,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}:call",
                body=body,
                timeout=timeout,
            ),
        )

    async def invoke(
        self,
        project: str,
        function: str,
        body: types.InvokeFunctionRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Run:
        """Start a run.

        Alpha. Requires an enabled deployment.

        InvokeFunction starts one run now and answers that run, not its result.
        It does not change when the function runs next. While another run is in
        progress it is ABORTED: no run started, and the same request succeeds
        once that run ended. A function that is not active is
        FAILED_PRECONDITION.
        """
        return cast(
            types.Run,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/functions/{segment(function)}:invoke",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncIdentities:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListIdentitiesResponse:
        """List identities.

        List the project's identities.
        """
        return cast(
            types.ListIdentitiesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/identities",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Identity]:
        """List identities, one at a time. It fetches a page when it gets there.

        List the project's identities.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "identities",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Identity]:
        """List identities, from every page, in one list.

        List the project's identities.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.AccessIdentity, *, timeout: Timeout | None = None
    ) -> types.AccessIdentity:
        """Create an identity.

        CreateIdentity makes an identity in the project. It may use nothing
        until its access says so: to let it call this API, allow it the
        project's credential of the provider `teleonomy`. A machine runs as it
        when CreateMachine names it in `identity`; a machine created without
        one gets a new identity of its own.
        """
        return cast(
            types.AccessIdentity,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/identities", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, identity: str, *, timeout: Timeout | None = None
    ) -> types.Identity:
        """Get an identity.

        Read an identity of the project.
        """
        return cast(
            types.Identity,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/identities/{segment(identity)}",
                timeout=timeout,
            ),
        )

    async def delete(
        self, project: str, identity: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Delete an identity.

        Disable the identity, as `:disable` does, and delete its sessions, its
        Agent Config and its channels. An identity that a machine uses, deleted
        or not, is FAILED_PRECONDITION: expunge that machine first. No volume
        is deleted. The
        identity is still listed afterwards, with its `disable_time`; deleting
        it again is NOT_FOUND.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/identities/{segment(identity)}",
                timeout=timeout,
                empty=True,
            ),
        )

    async def get_access(
        self, project: str, identity: str, *, timeout: Timeout | None = None
    ) -> types.Access:
        """Get an identity's access.

        GetAccess returns the identity's active access: empty, without a
        version, while none was set.
        """
        return cast(
            types.Access,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/identities/{segment(identity)}/access",
                timeout=timeout,
            ),
        )

    async def update_access(
        self,
        project: str,
        identity: str,
        body: types.Access,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Access:
        """Update an identity's access.

        UpdateAccess writes a new version of the identity's access with the
        given statements and makes it active. Deny wins; nothing is allowed
        without an allow statement. With an etag, it fails with aborted (reason
        ETAG_MISMATCH) unless the active access still has it.

        Args:
            update_mask: Only "statements" may be updated. Empty or unset replaces the statements with those that are set; if none is set, nothing changes and the answer is the access as it is. To remove every statement, name statements here and leave it empty.
        """
        return cast(
            types.Access,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/identities/{segment(identity)}/access",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def disable_identity(
        self, project: str, identity: str, *, timeout: Timeout | None = None
    ) -> types.AccessIdentity:
        """Disable an identity.

        DisableIdentity ends the identity's instances now and refuses its
        runners for good.
        """
        return cast(
            types.AccessIdentity,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/identities/{segment(identity)}:disable",
                timeout=timeout,
            ),
        )


class AsyncMachines:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        show_deleted: bool | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListMachinesResponse:
        """List machines.

        ListMachines lists the project's machines; deleted ones only with
        `show_deleted`.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
            show_deleted: (OPTIONAL) List the deleted machines too.
        """
        return cast(
            types.ListMachinesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines",
                query={"pageSize": page_size, "pageToken": page_token, "showDeleted": show_deleted},
                timeout=timeout,
            ),
        )

    def list_items(
        self,
        project: str,
        *,
        page_size: int | None = None,
        show_deleted: bool | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Machine]:
        """List machines, one at a time. It fetches a page when it gets there.

        ListMachines lists the project's machines; deleted ones only with
        `show_deleted`.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
            show_deleted: (OPTIONAL) List the deleted machines too.
        """
        return aiterate(
            lambda page_token: self.list(
                project,
                page_size=page_size,
                show_deleted=show_deleted,
                timeout=timeout,
                page_token=page_token,
            ),
            "machines",
        )

    async def list_all(
        self,
        project: str,
        *,
        page_size: int | None = None,
        show_deleted: bool | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Machine]:
        """List machines, from every page, in one list.

        ListMachines lists the project's machines; deleted ones only with
        `show_deleted`.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
            show_deleted: (OPTIONAL) List the deleted machines too.
        """
        return [
            item
            async for item in self.list_items(
                project, page_size=page_size, show_deleted=show_deleted, timeout=timeout
            )
        ]

    async def create(
        self, project: str, body: types.Machine, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Create a machine.

        CreateMachine makes a machine that boots from `boot_volume`: a new
        volume, made with the machine, or a volume of the project that no other
        machine boots from. The volume is kept when the machine is removed,
        unless its `auto_delete` is true, which `boot_volume.auto_delete` sets
        on a new one. The answer comes at once, with `STATE_CREATING`; read the
        machine until it is `STATE_RUNNING`.

        Without `identity`, the machine gets a new identity of its own, which
        may call this API and is disabled when the machine is removed. With
        `identity`, the machine runs as that identity of the project, whose
        access is not changed; a disabled one is FAILED_PRECONDITION. Such an
        identity has one machine, deleted or not: a second is ALREADY_EXISTS.
        It outlives the machine. Its next machine boots from the volume that
        `boot_volume` says, as any machine does: to go on with the files of the
        machine before, name that machine's volume in `boot_volume.volume`.

        Where plans are sold, so is an organization whose creator has none
        (GetBilling).
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/machines", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Get a machine.

        GetMachine reads one machine.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}",
                timeout=timeout,
            ),
        )

    async def delete(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Delete a machine.

        DeleteMachine deletes the machine softly (AIP-164) and answers with it:
        it stops, and is kept with its boot volume and its files until
        `purge_time`, set by the control API's retention (7 days unless
        configured). Until then UndeleteMachine brings it back, and
        ExpungeMachine removes it at once. Its display name is free at once. At
        `purge_time` the machine is removed for good, with its boot volume when
        the volume's `auto_delete` is true, and the identity that was made with
        it is disabled, and its sessions, Agent Config and channels deleted. Any
        other boot volume is kept, as a volume of the project that no machine
        has, and so is an identity given in `identity`. A machine with another change in progress
        is waited for, up to 20 seconds, and is ABORTED past that. A deleted
        machine is NOT_FOUND.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}",
                timeout=timeout,
            ),
        )

    async def update(
        self,
        project: str,
        machine: str,
        body: types.Machine,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Machine:
        """Update a machine.

        UpdateMachine changes `display_name`, the only field that changes after
        creation, in any state; a name another machine of the project has is
        ALREADY_EXISTS. The boot volume grows with UpdateVolume. A field that
        cannot change, given in `update_mask` with another value than the
        machine's, is INVALID_ARGUMENT; output-only fields are ignored. A
        deleted machine is FAILED_PRECONDITION.

        Args:
            update_mask: The fields to change: `display_name`. Omitted: the fields set in `machine`.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_machine_files(
        self,
        project: str,
        machine: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListMachineFilesResponse:
        """List a machine's files.

        ListMachineFiles lists what is directly in a folder of a running
        machine, as its login user `ubuntu` sees it. It and the four methods
        after it ask the machine's own SSH server, over SFTP, at each call: they
        read and write what that user may, without `sudo`.

        They are for those who can open an SSH session: people and tokens, not
        agents (PERMISSION_DENIED), as a home folder holds the sign-ins of the
        programs in it. Only a running machine answers: any other state is
        FAILED_PRECONDITION, and a suspended machine is not woken. A machine
        that started before these methods existed is FAILED_PRECONDITION too:
        stop and start it. One whose SSH server does not answer is UNAVAILABLE.
        The error's code is the reason where there is one: `FILE_NOT_FOUND`,
        `FILE_ACCESS_DENIED`, `WRONG_FILE_TYPE`.

        A folder whose list is longer than 8 MiB, some 40,000 files, is
        FAILED_PRECONDITION (`FOLDER_TOO_LARGE`).

        Args:
            folder: (OPTIONAL) The folder's absolute path, such as `/home/ubuntu/`, which is the one if it is empty.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListMachineFilesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/files",
                query={"folder": folder, "pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_machine_files_items(
        self,
        project: str,
        machine: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.MachineFile]:
        """List a machine's files, one at a time. It fetches a page when it gets there.

        ListMachineFiles lists what is directly in a folder of a running
        machine, as its login user `ubuntu` sees it. It and the four methods
        after it ask the machine's own SSH server, over SFTP, at each call: they
        read and write what that user may, without `sudo`.

        They are for those who can open an SSH session: people and tokens, not
        agents (PERMISSION_DENIED), as a home folder holds the sign-ins of the
        programs in it. Only a running machine answers: any other state is
        FAILED_PRECONDITION, and a suspended machine is not woken. A machine
        that started before these methods existed is FAILED_PRECONDITION too:
        stop and start it. One whose SSH server does not answer is UNAVAILABLE.
        The error's code is the reason where there is one: `FILE_NOT_FOUND`,
        `FILE_ACCESS_DENIED`, `WRONG_FILE_TYPE`.

        A folder whose list is longer than 8 MiB, some 40,000 files, is
        FAILED_PRECONDITION (`FOLDER_TOO_LARGE`).

        Args:
            folder: (OPTIONAL) The folder's absolute path, such as `/home/ubuntu/`, which is the one if it is empty.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list_machine_files(
                project,
                machine,
                folder=folder,
                page_size=page_size,
                timeout=timeout,
                page_token=page_token,
            ),
            "machineFiles",
        )

    async def list_machine_files_all(
        self,
        project: str,
        machine: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.MachineFile]:
        """List a machine's files, from every page, in one list.

        ListMachineFiles lists what is directly in a folder of a running
        machine, as its login user `ubuntu` sees it. It and the four methods
        after it ask the machine's own SSH server, over SFTP, at each call: they
        read and write what that user may, without `sudo`.

        They are for those who can open an SSH session: people and tokens, not
        agents (PERMISSION_DENIED), as a home folder holds the sign-ins of the
        programs in it. Only a running machine answers: any other state is
        FAILED_PRECONDITION, and a suspended machine is not woken. A machine
        that started before these methods existed is FAILED_PRECONDITION too:
        stop and start it. One whose SSH server does not answer is UNAVAILABLE.
        The error's code is the reason where there is one: `FILE_NOT_FOUND`,
        `FILE_ACCESS_DENIED`, `WRONG_FILE_TYPE`.

        A folder whose list is longer than 8 MiB, some 40,000 files, is
        FAILED_PRECONDITION (`FOLDER_TOO_LARGE`).

        Args:
            folder: (OPTIONAL) The folder's absolute path, such as `/home/ubuntu/`, which is the one if it is empty.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item
            async for item in self.list_machine_files_items(
                project, machine, folder=folder, page_size=page_size, timeout=timeout
            )
        ]

    async def list_processes(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.ListProcessesResponse:
        """List a machine's processes.

        ListProcesses asks the machine's guest which processes run in it now, as
        `ps` and `top` show them. Each request asks the guest again and takes
        about a second, of which the guest measures CPU use for half.

        Only a running machine answers: any other state is FAILED_PRECONDITION,
        and a suspended machine is not woken. A deleted machine is NOT_FOUND. A
        machine that started before this method existed is
        FAILED_PRECONDITION too: stop and start it. A guest that does not answer
        in 5 seconds is UNAVAILABLE.

        The answer is one page: at most 1000 processes, those with the lowest
        pids, with no page token. The guest reports every field, so a program in
        the guest can make them say anything.
        """
        return cast(
            types.ListProcessesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/processes",
                timeout=timeout,
            ),
        )

    async def add_machine_folder(
        self,
        project: str,
        machine: str,
        body: types.AddMachineFolderRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.AddMachineFolderResponse:
        """Add a folder to a machine.

        AddMachineFolder makes an empty folder in a folder that is there.
        ALREADY_EXISTS (`FILE_EXISTS`): something has the path.
        """
        return cast(
            types.AddMachineFolderResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:addFolder",
                body=body,
                timeout=timeout,
                empty=True,
            ),
        )

    async def attach_volume(
        self,
        project: str,
        machine: str,
        body: types.AttachVolumeRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Machine:
        """Attach a volume.

        AttachVolume mounts a volume of the machine's project in the machine's
        guest at `path`, read-write or read-only: the project's shared volume,
        or a disk as one more disk.

        A disk is one machine's at a time: one that a machine boots from or has
        attached is FAILED_PRECONDITION. A blank
        one gets an ext4 file system; one with a file system keeps its files; any
        other is FAILED_PRECONDITION and left as it is. A machine has at most 4.
        It usually takes 10 to 20 s, and the machine runs on.

        For the shared volume, the machine's identity is allowed the files, and
        only through it does the guest reach them. A running machine has it mounted when the
        answer comes, `STATE_ATTACHED`; a stopped one at its next start,
        `STATE_PENDING` until then. The first mount in a project can
        take 20 s. A suspended machine is FAILED_PRECONDITION: wake it first. So
        is a mount the guest refuses, with the guest's reason. A path in or over
        another mount, `/`, or one in `/run`, `/proc`, `/sys`, `/dev` or `/boot`
        is INVALID_ARGUMENT. A machine mounts a volume once: to change the path
        or the mode, detach it first. Attaching the same volume at the same path
        in the same mode again succeeds and changes nothing.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:attachVolume",
                body=body,
                timeout=timeout,
            ),
        )

    async def detach_volume(
        self,
        project: str,
        machine: str,
        body: types.DetachVolumeRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.Machine:
        """Detach a volume.

        DetachVolume unmounts the volume mounted at `path` and takes the disk, or
        the machine's allow of the files, back. While a process in the guest has a file
        open under the path, nothing changes and the answer is
        FAILED_PRECONDITION, naming the processes. Detaching a path with no
        mount succeeds.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:detachVolume",
                body=body,
                timeout=timeout,
            ),
        )

    async def download_machine_file(
        self, project: str, machine: str, *, path: str, timeout: Timeout | None = None
    ) -> types.DownloadMachineFileResponse:
        """Download a file of a machine.

        DownloadMachineFile answers with a file's content and its version. A file
        over 16 MiB is FAILED_PRECONDITION (`FILE_TOO_LARGE`): copy it with
        `scp`.

        Args:
            path: The file's absolute path.
        """
        return cast(
            types.DownloadMachineFileResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:downloadFile",
                query={"path": path},
                timeout=timeout,
            ),
        )

    async def expunge(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Expunge a machine.

        ExpungeMachine removes the machine, deleted or not, for good, as the
        purge at `purge_time` would, without waiting for it: its boot volume
        goes too when the volume's `auto_delete` is true, and so does the
        identity that was made with it. Nothing brings it back. The machine is `STATE_DELETING` until it is gone. A
        machine with another change in progress is waited for, up to 20
        seconds, and is ABORTED past that; one being removed already is a
        success.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:expunge",
                timeout=timeout,
                empty=True,
            ),
        )

    async def generate_tunnel_ticket(
        self,
        project: str,
        machine: str,
        body: types.GenerateTunnelTicketRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.GenerateTunnelTicketResponse:
        """Get a ticket for an SSH connection.

        GenerateTunnelTicket answers with the SSH gateway's WebSocket for the
        machine, the CA to verify the gateway's certificate against, and a
        ticket that opens it for 60 seconds. Send the ticket as
        `Authorization: Bearer <ticket>` on the WebSocket's handshake; its binary
        messages are then the bytes of one connection to port 22 of the machine,
        as `teleonomy machines tunnel` does. The session lasts while the token
        that asked for the ticket is valid and may act in the project: the
        gateway checks every 5 minutes. An agent's request through Broker has no
        token, and is refused with PERMISSION_DENIED; so is a browser session,
        except for a terminal, which then lasts while the session does. A
        stopped, failed or deleting machine is FAILED_PRECONDITION; a suspended
        one is woken when the tunnel opens.

        With `kind` TUNNEL_KIND_TERMINAL the WebSocket is instead one terminal
        of the machine, without SSH: the one named `terminal`, made if it does
        not exist, or a new one with a name of its own when `terminal` is empty.
        Its binary messages are frames: one byte of channel, four of length
        (big-endian), then the payload. Channel 0 is keys for the terminal,
        1 what it prints, 4 the window size as JSON `{"cols":C,"rows":R}`, and
        3, the last frame, the exit as JSON `{"exit_code":N}`. A browser, which
        cannot set the header, offers two WebSocket subprotocols instead:
        `teleonomy.terminal.v1` and `teleonomy.ticket.<ticket>`. A machine whose
        guest is older than terminal streams answers 501 on the handshake.
        """
        return cast(
            types.GenerateTunnelTicketResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:generateTunnelTicket",
                body=body,
                timeout=timeout,
            ),
        )

    async def query_machine_usage(
        self,
        project: str,
        machine: str,
        *,
        window: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.QueryMachineUsageResponse:
        """Query a machine's usage.

        QueryMachineUsage returns the memory, CPUs and volume the machine used
        in the `window` before now, as about 60 points, for a chart. A row is
        kept for each minute the machine runs, for 7 days; a point is the mean
        of the rows in its bucket of time. The machine is found, and the
        caller checked, as GetMachine does: a deleted machine has its usage
        until it is purged. A machine that never ran, and a time when it did
        not run, has points without figures, not an error.

        Args:
            window: How far back from now, such as `3600s`. Absent: one hour. More than 7 days (`604800s`) is read as 7 days, which is as long as usage is kept. Less than 0 is INVALID_ARGUMENT.
        """
        return cast(
            types.QueryMachineUsageResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:queryUsage",
                query={"window": window},
                timeout=timeout,
            ),
        )

    async def remove_machine_file(
        self,
        project: str,
        machine: str,
        body: types.RemoveMachineFileRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.RemoveMachineFileResponse:
        """Remove a file of a machine.

        RemoveMachineFile removes a file, or a folder with nothing in it
        (FAILED_PRECONDITION, `FOLDER_NOT_EMPTY`, otherwise). Of a symbolic
        link it removes the link.
        """
        return cast(
            types.RemoveMachineFileResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:removeFile",
                body=body,
                timeout=timeout,
                empty=True,
            ),
        )

    async def start(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Start a machine.

        StartMachine starts a stopped or failed machine from its boot volume. A failed
        machine that still holds a host is FAILED_PRECONDITION: delete it. So is
        a deleted machine: undelete it first.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:start",
                timeout=timeout,
            ),
        )

    async def stop(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Stop a machine.

        StopMachine shuts the machine down. Its boot volume is kept; what was in
        its memory is lost.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:stop",
                timeout=timeout,
            ),
        )

    async def suspend(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Suspend a machine.

        SuspendMachine pauses a running machine with its memory saved. A wake
        continues it where it was.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:suspend",
                timeout=timeout,
            ),
        )

    async def undelete(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Undelete a machine.

        UndeleteMachine brings back a deleted machine before its `purge_time`,
        stopped, with its boot volume and its identity: start it to run it. A machine that is not deleted is
        ALREADY_EXISTS, as is one whose display name another machine of the
        project took since; rename or delete that one.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:undelete",
                timeout=timeout,
            ),
        )

    async def wake(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.Machine:
        """Wake a machine.

        WakeMachine continues a suspended machine. Opening an SSH connection to
        a suspended machine wakes it too.
        """
        return cast(
            types.Machine,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:wake",
                timeout=timeout,
            ),
        )

    async def write_machine_file(
        self,
        project: str,
        machine: str,
        body: types.WriteMachineFileRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.WriteMachineFileResponse:
        """Write a file of a machine.

        WriteMachineFile writes a whole file of at most 16 MiB: over the version
        `etag`, or, without one, where there is no file yet (ALREADY_EXISTS,
        `FILE_EXISTS`, otherwise). ABORTED (`FILE_CHANGED`): the file is not
        the version `etag` any more, and nothing was written. The content
        replaces the file in one step, so a write that fails leaves the file as
        it was. The file keeps its permissions; a symbolic link is followed. A
        full disk is FAILED_PRECONDITION (`DISK_FULL`).

        A program in the machine that writes the file in the instant between
        the comparison and the replacement loses its change.
        """
        return cast(
            types.WriteMachineFileResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}:writeFile",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncAgentConfig:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def get(
        self, project: str, machine: str, *, timeout: Timeout | None = None
    ) -> types.AgentConfig:
        """Get an agent's config.

        Alpha. Requires an enabled deployment.

        GetAgentConfig answers the machine's config, empty when none was set.
        """
        return cast(
            types.AgentConfig,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/agentConfig",
                timeout=timeout,
            ),
        )

    async def update(
        self,
        project: str,
        machine: str,
        body: types.AgentConfig,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.AgentConfig:
        """Update an agent's config.

        Alpha. Requires an enabled deployment.

        UpdateAgentConfig changes the fields in `update_mask`, or without one
        every field. Every skill it names must be a skill of the project, and a
        pinned revision one of that skill's.

        Args:
            update_mask: Of `instructions`, `skills`, `mcp_servers`, `claude_settings` and `codex_config`, or `*`.
        """
        return cast(
            types.AgentConfig,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/agentConfig",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )


class AsyncSessions:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        machine: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListSessionsResponse:
        """List sessions.

        ListSessions lists the machine's sessions. They are kept with the
        machine's identity, and go when that identity is deleted.
        """
        return cast(
            types.ListSessionsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self,
        project: str,
        machine: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Session]:
        """List sessions, one at a time. It fetches a page when it gets there.

        ListSessions lists the machine's sessions. They are kept with the
        machine's identity, and go when that identity is deleted.
        """
        return aiterate(
            lambda page_token: self.list(
                project, machine, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "sessions",
        )

    async def list_all(
        self,
        project: str,
        machine: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Session]:
        """List sessions, from every page, in one list.

        ListSessions lists the machine's sessions. They are kept with the
        machine's identity, and go when that identity is deleted.
        """
        return [
            item
            async for item in self.list_items(
                project, machine, page_size=page_size, timeout=timeout
            )
        ]

    async def get(
        self, project: str, machine: str, session: str, *, timeout: Timeout | None = None
    ) -> types.Session:
        """Get a session.

        GetSession reads one session: its harness, whether it is running, and who
        holds it.
        """
        return cast(
            types.Session,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}",
                timeout=timeout,
            ),
        )

    async def update(
        self,
        project: str,
        machine: str,
        session: str,
        body: types.Session,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Session:
        """Update a session.

        UpdateSession changes `title`, and `whenHeld`: what an input does while a
        person holds the session, `wait` or, for codex only, `inject`.

        Args:
            update_mask: Comma-separated field paths in lowerCamelCase (for example, `user.displayName,photo`).
        """
        return cast(
            types.Session,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_records(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListRecordsResponse:
        """List a session's records.

        ListRecords lists the messages of the session's conversation that the
        machine could read, those of a person at the machine's console included.
        """
        return cast(
            types.ListRecordsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}/records",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_records_items(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Record]:
        """List a session's records, one at a time. It fetches a page when it gets there.

        ListRecords lists the messages of the session's conversation that the
        machine could read, those of a person at the machine's console included.
        """
        return aiterate(
            lambda page_token: self.list_records(
                project,
                machine,
                session,
                page_size=page_size,
                timeout=timeout,
                page_token=page_token,
            ),
            "records",
        )

    async def list_records_all(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Record]:
        """List a session's records, from every page, in one list.

        ListRecords lists the messages of the session's conversation that the
        machine could read, those of a person at the machine's console included.
        """
        return [
            item
            async for item in self.list_records_items(
                project, machine, session, page_size=page_size, timeout=timeout
            )
        ]

    async def get_record(
        self,
        project: str,
        machine: str,
        session: str,
        record: str,
        *,
        timeout: Timeout | None = None,
    ) -> types.Record:
        """Get a record.

        GetRecord reads one message of the session's conversation.
        """
        return cast(
            types.Record,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}/records/{segment(record)}",
                timeout=timeout,
            ),
        )

    async def list_turns(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListTurnsResponse:
        """List a session's turns.

        ListTurns lists the session's turns: the inputs sent to it and what each
        did.
        """
        return cast(
            types.ListTurnsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}/turns",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_turns_items(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Turn]:
        """List a session's turns, one at a time. It fetches a page when it gets there.

        ListTurns lists the session's turns: the inputs sent to it and what each
        did.
        """
        return aiterate(
            lambda page_token: self.list_turns(
                project,
                machine,
                session,
                page_size=page_size,
                timeout=timeout,
                page_token=page_token,
            ),
            "turns",
        )

    async def list_turns_all(
        self,
        project: str,
        machine: str,
        session: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Turn]:
        """List a session's turns, from every page, in one list.

        ListTurns lists the session's turns: the inputs sent to it and what each
        did.
        """
        return [
            item
            async for item in self.list_turns_items(
                project, machine, session, page_size=page_size, timeout=timeout
            )
        ]

    async def get_turn(
        self, project: str, machine: str, session: str, turn: str, *, timeout: Timeout | None = None
    ) -> types.Turn:
        """Get a turn.

        GetTurn reads one turn: its input, its state and its output.
        """
        return cast(
            types.Turn,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}/turns/{segment(turn)}",
                timeout=timeout,
            ),
        )

    async def cancel_turn(
        self,
        project: str,
        machine: str,
        session: str,
        body: types.CancelTurnRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.CancelTurnResponse:
        """Cancel a turn.

        CancelTurn cancels a turn that has not started, or asks the machine to stop
        one that is running. What the turn already did stays done.
        """
        return cast(
            types.CancelTurnResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}:cancelTurn",
                body=body,
                timeout=timeout,
            ),
        )

    async def take_session(
        self, project: str, machine: str, session: str, *, timeout: Timeout | None = None
    ) -> types.Session:
        """Take a session.

        TakeSession asks the machine that holds the session to end the process,
        so that the inputs sent to it can run; the answer can come while the
        session is still held. A session that no one holds is
        FAILED_PRECONDITION. Ask the person first.
        """
        return cast(
            types.Session,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions/{segment(session)}:take",
                timeout=timeout,
            ),
        )

    async def send_message(
        self,
        project: str,
        machine: str,
        body: types.SendMessageRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.SendMessageResponse:
        """Send a message.

        SendMessage queues `text` as a turn of `session`, or of a new session
        without one. It answers with the session and `inputId`, the turn to read
        with GetTurn.
        """
        return cast(
            types.SendMessageResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/machines/{segment(machine)}/sessions:sendMessage",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncNetworkPolicy:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def get(self, project: str, *, timeout: Timeout | None = None) -> types.NetworkPolicy:
        """Get the network policy.

        GetNetworkPolicy returns a project's policy. One that was never set has
        one rule, priority 1000, that allows every host ("*") through the
        shared Internet.
        """
        return cast(
            types.NetworkPolicy,
            await self._http.request(
                "GET", f"/v1/projects/{segment(project)}/networkPolicy", timeout=timeout
            ),
        )

    async def update(
        self,
        project: str,
        body: types.NetworkPolicy,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.NetworkPolicy:
        """Update the network policy.

        UpdateNetworkPolicy changes a project's policy. Machines take it within
        10 seconds. Connections already open that the rules no longer allow are
        cut within 30 seconds. INVALID_ARGUMENT: a rule is not valid, or names a
        machine or an agent that is not the project's (MACHINE_NOT_FOUND). The
        error's metadata has the rule's priority.

        Args:
            update_mask: rules, dns_allowed_hosts or "*". Empty is the fields that the policy has; if it has none of them, nothing changes and the answer is the policy as it is. To remove every rule, name rules here and leave it empty.
        """
        return cast(
            types.NetworkPolicy,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/networkPolicy",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def validate_network_policy(
        self,
        project: str,
        body: types.ValidateNetworkPolicyRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.ValidateNetworkPolicyResponse:
        """Check a network policy.

        ValidateNetworkPolicy checks a policy as UpdateNetworkPolicy does, and
        says what it would change, without saving it.
        """
        return cast(
            types.ValidateNetworkPolicyResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/networkPolicy:validate",
                body=body,
                timeout=timeout,
            ),
        )


class AsyncSkills:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListSkillsResponse:
        """List skills.

        Alpha. Requires an enabled deployment.

        ListSkills lists the project's skills by id.
        """
        return cast(
            types.ListSkillsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/skills",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Skill]:
        """List skills, one at a time. It fetches a page when it gets there.

        Alpha. Requires an enabled deployment.

        ListSkills lists the project's skills by id.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "skills",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Skill]:
        """List skills, from every page, in one list.

        Alpha. Requires an enabled deployment.

        ListSkills lists the project's skills by id.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self,
        project: str,
        body: types.Skill,
        *,
        skill_id: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Skill:
        """Create a skill.

        Alpha. Requires an enabled deployment.

        CreateSkill makes the skill and its first revision from `archive`. The
        skill's id is the `name` in its `SKILL.md`.

        Args:
            skill_id: (OPTIONAL) The skill's id; when given, the `name` in its `SKILL.md` must be the same. A project has one skill of each name: two would take the same folder in a machine.
        """
        return cast(
            types.Skill,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/skills",
                body=body,
                query={"skillId": skill_id},
                timeout=timeout,
            ),
        )

    async def get(self, project: str, skill: str, *, timeout: Timeout | None = None) -> types.Skill:
        """Get a skill.

        Alpha. Requires an enabled deployment.

        GetSkill reads one skill.
        """
        return cast(
            types.Skill,
            await self._http.request(
                "GET", f"/v1/projects/{segment(project)}/skills/{segment(skill)}", timeout=timeout
            ),
        )

    async def delete(
        self, project: str, skill: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Delete a skill.

        Alpha. Requires an enabled deployment.

        DeleteSkill removes the skill and all its revisions. A skill that an
        Agent Config names is FAILED_PRECONDITION.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/skills/{segment(skill)}",
                timeout=timeout,
                empty=True,
            ),
        )

    async def update(
        self,
        project: str,
        skill: str,
        body: types.Skill,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Skill:
        """Update a skill.

        Alpha. Requires an enabled deployment.

        UpdateSkill makes a new revision from `archive`, which becomes the
        skill's latest. Its `SKILL.md` keeps the skill's `name`.

        Args:
            update_mask: Only `archive`, or `*`.
        """
        return cast(
            types.Skill,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/skills/{segment(skill)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_skill_revisions(
        self,
        project: str,
        skill: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListSkillRevisionsResponse:
        """List a skill's revisions.

        Alpha. Requires an enabled deployment.

        ListSkillRevisions lists the skill's revisions, newest first, without
        their archives.
        """
        return cast(
            types.ListSkillRevisionsResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/skills/{segment(skill)}/revisions",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_skill_revisions_items(
        self,
        project: str,
        skill: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.SkillRevision]:
        """List a skill's revisions, one at a time. It fetches a page when it gets there.

        Alpha. Requires an enabled deployment.

        ListSkillRevisions lists the skill's revisions, newest first, without
        their archives.
        """
        return aiterate(
            lambda page_token: self.list_skill_revisions(
                project, skill, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "skillRevisions",
        )

    async def list_skill_revisions_all(
        self,
        project: str,
        skill: str,
        *,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.SkillRevision]:
        """List a skill's revisions, from every page, in one list.

        Alpha. Requires an enabled deployment.

        ListSkillRevisions lists the skill's revisions, newest first, without
        their archives.
        """
        return [
            item
            async for item in self.list_skill_revisions_items(
                project, skill, page_size=page_size, timeout=timeout
            )
        ]

    async def get_skill_revision(
        self,
        project: str,
        skill: str,
        revision: str,
        *,
        view: types.SkillRevisionView | None = None,
        timeout: Timeout | None = None,
    ) -> types.SkillRevision:
        """Get a skill revision.

        Alpha. Requires an enabled deployment.

        GetSkillRevision answers the revision; with `view` FULL also its
        archive, which is how a machine's guest fetches a skill.
        """
        return cast(
            types.SkillRevision,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/skills/{segment(skill)}/revisions/{segment(revision)}",
                query={"view": view},
                timeout=timeout,
            ),
        )


class AsyncSshKeys:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListSshKeysResponse:
        """List SSH keys.

        ListSshKeys lists the project's keys.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListSshKeysResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/sshKeys",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.SshKey]:
        """List SSH keys, one at a time. It fetches a page when it gets there.

        ListSshKeys lists the project's keys.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "sshKeys",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.SshKey]:
        """List SSH keys, from every page, in one list.

        ListSshKeys lists the project's keys.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.SshKey, *, timeout: Timeout | None = None
    ) -> types.SshKey:
        """Add an SSH key.

        CreateSshKey adds a public key to the project. A key the project has
        already is ALREADY_EXISTS.
        """
        return cast(
            types.SshKey,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/sshKeys", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, ssh_key: str, *, timeout: Timeout | None = None
    ) -> types.SshKey:
        """Get an SSH key.

        GetSshKey reads one key.
        """
        return cast(
            types.SshKey,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/sshKeys/{segment(ssh_key)}",
                timeout=timeout,
            ),
        )

    async def delete(
        self, project: str, ssh_key: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Remove an SSH key.

        DeleteSshKey removes the key from the project. A machine stops accepting
        it when a tunnel to it is next opened, which writes the project's keys
        into the guest; a session open now is not ended.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/sshKeys/{segment(ssh_key)}",
                timeout=timeout,
                empty=True,
            ),
        )


class AsyncVolumes:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        project: str,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListVolumesResponse:
        """List volumes.

        ListVolumes lists the project's volumes: the shared volume first, then
        the disks, those of deleted machines and those no machine boots from
        among them.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListVolumesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/volumes",
                query={"pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_items(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> AsyncIterator[types.Volume]:
        """List volumes, one at a time. It fetches a page when it gets there.

        ListVolumes lists the project's volumes: the shared volume first, then
        the disks, those of deleted machines and those no machine boots from
        among them.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list(
                project, page_size=page_size, timeout=timeout, page_token=page_token
            ),
            "volumes",
        )

    async def list_all(
        self, project: str, *, page_size: int | None = None, timeout: Timeout | None = None
    ) -> builtins.list[types.Volume]:
        """List volumes, from every page, in one list.

        ListVolumes lists the project's volumes: the shared volume first, then
        the disks, those of deleted machines and those no machine boots from
        among them.

        Args:
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item async for item in self.list_items(project, page_size=page_size, timeout=timeout)
        ]

    async def create(
        self, project: str, body: types.Volume, *, timeout: Timeout | None = None
    ) -> types.Volume:
        """Create a volume.

        CreateVolume makes an empty volume, to attach to a machine
        (AttachVolume), or for a machine to boot from with `boot_volume.volume`:
        the machine installs its image on it at its first boot. It answers once
        the volume is made.
        """
        return cast(
            types.Volume,
            await self._http.request(
                "POST", f"/v1/projects/{segment(project)}/volumes", body=body, timeout=timeout
            ),
        )

    async def get(
        self, project: str, volume: str, *, timeout: Timeout | None = None
    ) -> types.Volume:
        """Get a volume.

        GetVolume reads one volume. Besides those who may change the shared
        volume's files, the project's token or an agent of the project may read
        the shared volume.
        """
        return cast(
            types.Volume,
            await self._http.request(
                "GET", f"/v1/projects/{segment(project)}/volumes/{segment(volume)}", timeout=timeout
            ),
        )

    async def delete(
        self, project: str, volume: str, *, timeout: Timeout | None = None
    ) -> types.Empty:
        """Delete a volume.

        DeleteVolume removes the volume and its files for good. A volume a
        machine, deleted or not, boots from or has attached is
        FAILED_PRECONDITION: expunge the machine or detach the volume first.
        """
        return cast(
            types.Empty,
            await self._http.request(
                "DELETE",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}",
                timeout=timeout,
                empty=True,
            ),
        )

    async def update(
        self,
        project: str,
        volume: str,
        body: types.Volume,
        *,
        update_mask: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.Volume:
        """Update a volume.

        UpdateVolume changes `display_name`, `size_bytes` or `auto_delete`, one
        of them in a request (INVALID_ARGUMENT for more). `auto_delete` changes
        at once, whatever has the volume. While the machine that boots from the
        volume is being removed for good, false keeps the volume if it is set
        before the removal reaches the volume's disk; set after that, the
        request is still answered and the volume goes. The volume grows, never shrinks
        (INVALID_ARGUMENT), while no machine has it or its machine is
        `STATE_RUNNING` or `STATE_STOPPED` (FAILED_PRECONDITION otherwise). It
        answers with the new size. A running machine goes on, and its guest grows
        the file system in about a minute, during which `reconciling` is true and
        another grow is ABORTED. A stopped machine's guest does at its next boot.
        A volume grows at most twice in 4 hours (RESOURCE_EXHAUSTED).
        Output-only fields are ignored.

        Args:
            update_mask: The fields to change: `display_name`, `size_bytes` or `auto_delete`. Omitted: the fields set in `volume`.
        """
        return cast(
            types.Volume,
            await self._http.request(
                "PATCH",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}",
                body=body,
                query={"updateMask": update_mask},
                timeout=timeout,
            ),
        )

    async def list_files(
        self,
        project: str,
        volume: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListFilesResponse:
        """List files.

        ListFiles lists what is directly in a folder of the shared volume, as it
        is now. The files' methods are for the person who created the
        organization and its organization token: an agent reaches the files
        through its machine's mount, whose mode says what it may do. A path is
        the file's in the shared volume, such as `notes/a.md`; a folder's ends
        in `/`. A project's first call can take some seconds. Only the shared
        volume has these methods: a disk is NOT_FOUND, as its files are its
        machine's.

        Args:
            folder: (OPTIONAL) The folder's path, ending in `/`; empty for the top.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return cast(
            types.ListFilesResponse,
            await self._http.request(
                "GET",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}/files",
                query={"folder": folder, "pageSize": page_size, "pageToken": page_token},
                timeout=timeout,
            ),
        )

    def list_files_items(
        self,
        project: str,
        volume: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.File]:
        """List files, one at a time. It fetches a page when it gets there.

        ListFiles lists what is directly in a folder of the shared volume, as it
        is now. The files' methods are for the person who created the
        organization and its organization token: an agent reaches the files
        through its machine's mount, whose mode says what it may do. A path is
        the file's in the shared volume, such as `notes/a.md`; a folder's ends
        in `/`. A project's first call can take some seconds. Only the shared
        volume has these methods: a disk is NOT_FOUND, as its files are its
        machine's.

        Args:
            folder: (OPTIONAL) The folder's path, ending in `/`; empty for the top.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return aiterate(
            lambda page_token: self.list_files(
                project,
                volume,
                folder=folder,
                page_size=page_size,
                timeout=timeout,
                page_token=page_token,
            ),
            "files",
        )

    async def list_files_all(
        self,
        project: str,
        volume: str,
        *,
        folder: str | None = None,
        page_size: int | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.File]:
        """List files, from every page, in one list.

        ListFiles lists what is directly in a folder of the shared volume, as it
        is now. The files' methods are for the person who created the
        organization and its organization token: an agent reaches the files
        through its machine's mount, whose mode says what it may do. A path is
        the file's in the shared volume, such as `notes/a.md`; a folder's ends
        in `/`. A project's first call can take some seconds. Only the shared
        volume has these methods: a disk is NOT_FOUND, as its files are its
        machine's.

        Args:
            folder: (OPTIONAL) The folder's path, ending in `/`; empty for the top.
            page_size: (OPTIONAL) At most this many; 50 if 0, at most 1000.
        """
        return [
            item
            async for item in self.list_files_items(
                project, volume, folder=folder, page_size=page_size, timeout=timeout
            )
        ]

    async def add_folder(
        self,
        project: str,
        volume: str,
        body: types.AddFolderRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.AddFolderResponse:
        """Add a folder.

        AddFolder makes an empty folder. Writing a file makes its folders too.
        ALREADY_EXISTS: it is there.
        """
        return cast(
            types.AddFolderResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}:addFolder",
                body=body,
                timeout=timeout,
                empty=True,
            ),
        )

    async def generate_file_uri(
        self,
        project: str,
        volume: str,
        body: types.GenerateFileUriRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.GenerateFileUriResponse:
        """Generate a file's URI.

        GenerateFileUri answers with a URI for one operation on one file of the
        shared volume. A file's bytes go between the caller and the store, not
        through this API:
        send the request with `method` and `headers` before `expire_time`, 5
        minutes later. The store answers 412 when the file changed meanwhile, and
        nothing is written.
        """
        return cast(
            types.GenerateFileUriResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}:generateFileUri",
                body=body,
                timeout=timeout,
            ),
        )

    async def remove_file(
        self,
        project: str,
        volume: str,
        body: types.RemoveFileRequest,
        *,
        timeout: Timeout | None = None,
    ) -> types.RemoveFileResponse:
        """Remove a file.

        RemoveFile removes a file, or a folder with nothing in it
        (FAILED_PRECONDITION otherwise). ABORTED: the file is not the version
        `etag` any more.
        """
        return cast(
            types.RemoveFileResponse,
            await self._http.request(
                "POST",
                f"/v1/projects/{segment(project)}/volumes/{segment(volume)}:removeFile",
                body=body,
                timeout=timeout,
                empty=True,
            ),
        )


class AsyncProviders:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(
        self,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        filter: str | None = None,
        timeout: Timeout | None = None,
    ) -> types.ListProvidersResponse:
        """List providers.

        ListProviders returns the outside providers a credential can name, and
        how to authenticate to each.

        Args:
            page_size: (OPTIONAL) A page may hold fewer providers than this, or none: the list ends when `next_page_token` is empty.
            filter: (OPTIONAL) Lists only the providers whose ID or display name contains this text, in any case. It is text only: no field names or operators of https://google.aip.dev/160.
        """
        return cast(
            types.ListProvidersResponse,
            await self._http.request(
                "GET",
                "/v1/providers",
                query={"pageSize": page_size, "pageToken": page_token, "filter": filter},
                timeout=timeout,
            ),
        )

    def list_items(
        self,
        *,
        page_size: int | None = None,
        filter: str | None = None,
        timeout: Timeout | None = None,
    ) -> AsyncIterator[types.Provider]:
        """List providers, one at a time. It fetches a page when it gets there.

        ListProviders returns the outside providers a credential can name, and
        how to authenticate to each.

        Args:
            page_size: (OPTIONAL) A page may hold fewer providers than this, or none: the list ends when `next_page_token` is empty.
            filter: (OPTIONAL) Lists only the providers whose ID or display name contains this text, in any case. It is text only: no field names or operators of https://google.aip.dev/160.
        """
        return aiterate(
            lambda page_token: self.list(
                page_size=page_size, filter=filter, timeout=timeout, page_token=page_token
            ),
            "providers",
        )

    async def list_all(
        self,
        *,
        page_size: int | None = None,
        filter: str | None = None,
        timeout: Timeout | None = None,
    ) -> builtins.list[types.Provider]:
        """List providers, from every page, in one list.

        ListProviders returns the outside providers a credential can name, and
        how to authenticate to each.

        Args:
            page_size: (OPTIONAL) A page may hold fewer providers than this, or none: the list ends when `next_page_token` is empty.
            filter: (OPTIONAL) Lists only the providers whose ID or display name contains this text, in any case. It is text only: no field names or operators of https://google.aip.dev/160.
        """
        return [
            item
            async for item in self.list_items(page_size=page_size, filter=filter, timeout=timeout)
        ]


class AsyncResources:
    def __init__(self, http: AsyncHttp) -> None:
        self.credentials = AsyncCredentials(http)
        self.auth = AsyncAuth(http)
        self.organizations = AsyncOrganizations(http)
        self.billing = AsyncBilling(http)
        self.projects = AsyncProjects(http)
        self.tokens = AsyncTokens(http)
        self.usage = AsyncUsage(http)
        self.environment_variables = AsyncEnvironmentVariables(http)
        self.functions = AsyncFunctions(http)
        self.identities = AsyncIdentities(http)
        self.machines = AsyncMachines(http)
        self.agent_config = AsyncAgentConfig(http)
        self.sessions = AsyncSessions(http)
        self.network_policy = AsyncNetworkPolicy(http)
        self.skills = AsyncSkills(http)
        self.ssh_keys = AsyncSshKeys(http)
        self.volumes = AsyncVolumes(http)
        self.providers = AsyncProviders(http)
