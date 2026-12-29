# Generated from the public OpenAPI contract by scripts/generate.py.

from typing import Any, Literal, Required, TypeAlias, TypedDict

__all__ = [
    "Access",
    "AccessIdentity",
    "Action",
    "AddFolderRequest",
    "AddFolderResponse",
    "AddMachineFolderRequest",
    "AddMachineFolderResponse",
    "AddVersionRequest",
    "AgentConfig",
    "AgentConfigMcpServer",
    "AgentConfigSkillUse",
    "AttachVolumeRequest",
    "Billing",
    "BootVolume",
    "CallFunctionRequest",
    "CancelTurnRequest",
    "CancelTurnResponse",
    "Credential",
    "CronTrigger",
    "Destination",
    "DetachVolumeRequest",
    "DiscordGateway",
    "DownloadMachineFileResponse",
    "Duration",
    "Effect",
    "Empty",
    "EncryptionKey",
    "EnvironmentVariable",
    "Event",
    "ExchangeLoginCodeRequest",
    "ExchangeLoginCodeResponse",
    "File",
    "Function",
    "FunctionState",
    "GenerateFileUriRequest",
    "GenerateFileUriRequestOperation",
    "GenerateFileUriResponse",
    "GenerateTunnelTicketRequest",
    "GenerateTunnelTicketResponse",
    "HmacScheme",
    "HmacSchemeAlgorithm",
    "HmacSchemeEncoding",
    "Identity",
    "InvokeFunctionRequest",
    "ListCredentialsResponse",
    "ListEnvironmentVariablesResponse",
    "ListEventsResponse",
    "ListFilesResponse",
    "ListFunctionsResponse",
    "ListIdentitiesResponse",
    "ListMachineFilesResponse",
    "ListMachinesResponse",
    "ListOrganizationsResponse",
    "ListProcessesResponse",
    "ListProjectsResponse",
    "ListProvidersResponse",
    "ListRecordsResponse",
    "ListRunsResponse",
    "ListSessionsResponse",
    "ListSkillRevisionsResponse",
    "ListSkillsResponse",
    "ListSshKeysResponse",
    "ListTokensResponse",
    "ListTurnsResponse",
    "ListVersionsResponse",
    "ListVolumesResponse",
    "Machine",
    "MachineFile",
    "MachineState",
    "MachineUsagePoint",
    "Me",
    "Message",
    "Money",
    "Mount",
    "MountState",
    "NetworkAttempt",
    "NetworkDestination",
    "NetworkPolicy",
    "NetworkRoute",
    "NetworkRouteSharedInternet",
    "NetworkRule",
    "NetworkRuleAction",
    "NetworkRuleProtocol",
    "NetworkSource",
    "OauthClient",
    "OauthFlow",
    "OauthFlowState",
    "OauthProvider",
    "OauthStatus",
    "OauthStatusState",
    "OnceTrigger",
    "OpenPortalResponse",
    "Operation",
    "OperationError",
    "Organization",
    "Plan",
    "PollTrigger",
    "PortRange",
    "PreviewProjectDeletionResponse",
    "Process",
    "Project",
    "ProjectResourceCount",
    "Provider",
    "ProviderAuthMethod",
    "ProviderCredentialType",
    "ProviderSecretField",
    "ProviderVariable",
    "QueryMachineUsageResponse",
    "QueryOrganizationUsageResponse",
    "QueryProjectUsageResponse",
    "Record",
    "RemoveFileRequest",
    "RemoveFileResponse",
    "RemoveMachineFileRequest",
    "RemoveMachineFileResponse",
    "Route",
    "Run",
    "RunCause",
    "RunLogEntry",
    "RunState",
    "SendMessageRequest",
    "SendMessageResponse",
    "Session",
    "SignOutResponse",
    "Skill",
    "SkillRevision",
    "SkillRevisionView",
    "SshKey",
    "StartCheckoutRequest",
    "StartCheckoutResponse",
    "Statement",
    "Status",
    "StatusError",
    "Timestamp",
    "Token",
    "TunnelKind",
    "Turn",
    "UsageGroup",
    "UsageGroupBy",
    "UseVersionRequest",
    "ValidateNetworkPolicyRequest",
    "ValidateNetworkPolicyResponse",
    "ValidateNetworkPolicyResponseComparison",
    "ValidateNetworkPolicyResponseDecision",
    "Value",
    "Version",
    "VersionState",
    "Volume",
    "VolumeKind",
    "WaitRunRequest",
    "WebhookTrigger",
    "WebhookVerification",
    "WebhookVerificationStandardWebhooks",
    "WebhookVerificationUnverified",
    "WebsocketTrigger",
    "WriteMachineFileRequest",
    "WriteMachineFileResponse",
]


class Access(TypedDict, total=False):
    """An identity's access: the credentials it may use, and how."""

    name: str
    """(IDENTIFIER)"""
    versionId: str
    """The active version's id; empty, with no statements, while no access
    was set.

    Output only.
    """
    version: str
    """The active version's number.

    Output only. A 64-bit integer, as a decimal string.
    """
    statements: "list[Statement]"
    """(OPTIONAL) The statements."""
    etag: str
    """Changes whenever the active access changes. Send it back with
    UpdateAccess to write only over what was read.
    """
    createTime: "Timestamp"
    """Output only."""


class AccessIdentity(TypedDict, total=False):
    """An identity of a project, which an agent's requests act as."""

    name: str
    """(IDENTIFIER)"""
    accessVersionId: str
    """The active access's version id; empty if none was set.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    disableTime: "Timestamp"
    """Set once the identity is disabled.

    Output only.
    """


Action: TypeAlias = Literal["ACTION_UNSPECIFIED", "ACTION_USE"]
"""What a statement is about.

A newer server can send other values.
"""


class AddFolderRequest(TypedDict, total=False):
    path: Required[str]
    """Ends in `/`."""


class AddFolderResponse(TypedDict, total=False):
    pass


class AddMachineFolderRequest(TypedDict, total=False):
    path: Required[str]
    """The absolute path, ending in `/`."""


class AddMachineFolderResponse(TypedDict, total=False):
    pass


class AddVersionRequest(TypedDict, total=False):
    encryptedSecret: Required[str]
    """The secret, as the credential's provider expects it (an API key, or a
    JSON object of the method's secret_fields; 1 byte to 64 KiB), encrypted
    to the public keyset (GetEncryptionKey) with Tink's hybrid encryption:
    HPKE, DHKEM_X25519_HKDF_SHA256 / HKDF_SHA256 / AES_256_GCM, with the
    credential's name (parent) as the context info. The ciphertext begins
    with Tink's prefix, which names the key.

    Base64.
    """


class AgentConfig(TypedDict, total=False):
    """AgentConfig is what a machine's coding agents run with. Each machine has
    its own. It holds no secret: an MCP server's secret is in a credential of
    the project, which Broker adds to the requests.
    """

    name: str
    """(IDENTIFIER)"""
    instructions: str
    """(OPTIONAL) Given to Claude Code as an appended system prompt and to Codex as its
    instructions. At most 64 KiB.
    """
    skills: "list[AgentConfigSkillUse]"
    """(OPTIONAL) At most 50, each skill once."""
    mcpServers: "list[AgentConfigMcpServer]"
    """(OPTIONAL) At most 20."""
    claudeSettings: str
    """(OPTIONAL) A JSON object, passed to Claude Code as `--settings`. At most 64 KiB."""
    codexConfig: str
    """(OPTIONAL) TOML, passed to Codex as its configuration. At most 64 KiB."""
    updateTime: "Timestamp"
    """When it last changed; none for a config that was never set.

    Output only.
    """


class AgentConfigMcpServer(TypedDict, total=False):
    """McpServer is one remote MCP server the agents may call."""

    name: Required[str]
    """How the harnesses name it: 1 to 64 letters, digits, `_` and `-`,
    different from the config's other servers.
    """
    uri: str
    """(OPTIONAL) The HTTP or SSE endpoint, `https://…` or `http://…`. Omitted for stdio."""
    credential: str
    """(OPTIONAL) A credential of the project, `projects/…/credentials/…`, whose
    secret Broker adds to the requests to the server.
    """
    transport: str
    """(OPTIONAL) http (default), legacy sse, or stdio."""
    command: str
    """(OPTIONAL) Executable and arguments on the VM, for stdio only."""
    args: list[str]
    """(OPTIONAL)"""


class AgentConfigSkillUse(TypedDict, total=False):
    """SkillUse is one skill the agents get."""

    skill: Required[str]
    """A skill of the machine's project, `projects/…/skills/…`."""
    revision: str
    """(OPTIONAL) A revision of that skill; without one, each turn uses the skill's
    latest revision at the time the turn starts.
    """


class AttachVolumeRequest(TypedDict, total=False):
    volume: Required[str]
    """A volume of the machine's project: a disk, or the shared volume,
    `projects/…/volumes/shared`.
    """
    path: str
    """(OPTIONAL) An absolute path in the guest, such as `/mnt/data`. Required for a
    disk; the shared volume without one is mounted at `/mnt/files`.
    """
    readOnly: bool
    """(OPTIONAL)"""


class Billing(TypedDict, total=False):
    """What pays for an organization's machines. Each organization has one, with or
    without a plan.
    """

    name: str
    """(IDENTIFIER) `organizations/{organization}/billing`."""
    plan: str
    """The plan's name, such as `$20`. Empty without one: the organization cannot
    create machines.

    Output only.
    """
    availablePlans: "list[Plan]"
    """The plans that can be started. Empty when the organization has one.

    Output only.
    """
    trialIncluded: "Money"
    """The use that the plan's free days have in them. Only set in the free days.

    Output only.
    """
    trialUsed: "Money"
    """What is used of `trial_included` so far, about a minute behind. When it
    reaches it, the organization's machines stop until the plan's months
    start. Only set in the free days.

    Output only.
    """
    included: "Money"
    """The use that the current period has in it: the free days, or the month.
    Only set in a period of the plan.

    Output only.
    """
    used: "Money"
    """What is used of the current period so far, about a minute behind. What
    goes beyond `included` in a month is charged with the next invoice. Only
    set in a period of the plan.

    Output only.
    """
    periodEndTime: "Timestamp"
    """When the current period ends. Only set in a period of the plan.

    Output only.
    """


class BootVolume(TypedDict, total=False):
    """BootVolume is where a machine's boot volume comes from: one of these.

    At most one of `sizeBytes`, `volume` may be set.
    """

    sizeBytes: str
    """A new volume of this size in bytes, made with the machine. At least 8 GiB and at most the control API's limit, 500 GiB
    unless configured; INVALID_ARGUMENT otherwise, with the limit and how
    to ask for more.

    A 64-bit integer, as a decimal string.
    """
    volume: str
    """A volume of the machine's project that no other machine boots from,
    deleted or not (FAILED_PRECONDITION otherwise). Its own `auto_delete`
    says whether it goes with the machine. A volume of another project is
    INVALID_ARGUMENT.
    """
    autoDelete: bool | None
    """(OPTIONAL) The new volume's `auto_delete`: whether it is deleted with the machine.
    False if absent, so the volume is kept. With `volume` it is
    INVALID_ARGUMENT, true or false: that volume has its own, which
    UpdateVolume changes. Not in an answer: read it with GetVolume.

    Input only.
    """


class CallFunctionRequest(TypedDict, total=False):
    body: "Value"
    """(OPTIONAL) What the function's code receives as `event.body`: any JSON value."""


class CancelTurnRequest(TypedDict, total=False):
    turn: Required[str]


class CancelTurnResponse(TypedDict, total=False):
    turn: "Turn"


class Credential(TypedDict, total=False):
    """A credential of a project: a provider, how to authenticate to it, and its
    versions of the secret.
    """

    name: str
    """(IDENTIFIER)"""
    provider: Required[str]
    """(IMMUTABLE) The provider, as ListProviders names it, e.g. `github`. `custom` is any
    HTTPS API: destination then says which. The credential of the project's
    shared volume has `volume`, which is not in that list: it is made with
    the volume.
    """
    version: str
    """The number of the version new requests use; 0 if none.

    Output only. A 64-bit integer, as a decimal string.
    """
    createTime: "Timestamp"
    """Output only."""
    disconnectTime: "Timestamp"
    """Set once the credential is disconnected.

    Output only.
    """
    displayName: str
    """(IMMUTABLE) (OPTIONAL) A name for people, at most 63 characters; set at creation."""
    destination: "Destination"
    """(IMMUTABLE) (OPTIONAL) Where requests go: required when the provider is `custom`, and not
    allowed otherwise.
    """
    auth: Required[str]
    """(IMMUTABLE) How the secret is used: one of the provider's auth_methods, e.g.
    `api_key` or `oauth`. The provider, this, the variables and the
    destination never change, so a secret is never sent elsewhere than where
    its owner meant it to go: create another credential instead.
    CreateCredential refuses what does not suit the provider with
    INVALID_ARGUMENT (UNKNOWN_PROVIDER, UNKNOWN_AUTH, VARIABLE_REQUIRED,
    UNKNOWN_VARIABLE, INVALID_VARIABLE, DESTINATION_REQUIRED,
    DESTINATION_NOT_ALLOWED, INVALID_DESTINATION).
    """
    variables: dict[str, str]
    """(IMMUTABLE) (OPTIONAL) The customer's values that the provider's addresses need, such as a
    subdomain, by key. The provider's auth_methods say which.
    """
    route: "Route"
    """(OPTIONAL) Which way its requests go. May be changed with UpdateCredential, and
    then applies to requests that start afterwards. ROUTE_DIRECT with a
    fixed key hands the key itself to the host: one that leaks there can be
    used until you replace it at the provider. ROUTE_DIRECT is refused with
    ROUTE_NOT_SUPPORTED where Teleonomy cannot send that way yet (a remote
    MCP server, `aws_sigv4`, `chatgpt_login`), and any route with
    ROUTE_NOT_ALLOWED where it is not the caller's to choose (`actor`,
    `signing_secret` and shared volumes).
    """


class CronTrigger(TypedDict, total=False):
    """CronTrigger runs the function at each time of a cron expression."""

    schedule: Required[str]
    """Five fields: minute, hour, day of month, month, day of week."""
    timeZone: Required[str]
    """The IANA time zone the expression is read in, such as `Asia/Tokyo`."""


class Destination(TypedDict, total=False):
    """Where the requests of a credential of the provider `custom` go, and how
    its secret is attached. The machine chooses only the path and query. It is
    never sent to a private, loopback or link-local address.
    """

    baseUri: Required[str]
    """https, without credentials, query or fragment; a host that is a public
    name or address. Requests go to base_uri + the machine's path.
    """
    credentialHeader: str
    """(OPTIONAL) The header that carries the secret, e.g. Authorization or x-api-key.
    Not one that names the host or steers the connection. Required when
    auth is `api_key`; Authorization when auth is `oauth` and it is empty;
    not given when auth is `basic`.
    """
    credentialPrefix: str
    """(OPTIONAL) Put before the secret, e.g. "Bearer ". May be empty."""


class DetachVolumeRequest(TypedDict, total=False):
    path: Required[str]


class DiscordGateway(TypedDict, total=False):
    """DiscordGateway receives the events of a Discord bot from Discord's
    Gateway. The credential holds the bot token and is for the provider
    `discord`. What the bot itself writes or reacts is left out.
    """

    events: Required[list[str]]
    """The events, by Discord's names: MESSAGE_CREATE, MESSAGE_UPDATE,
    MESSAGE_DELETE, MESSAGE_REACTION_ADD and MESSAGE_REACTION_REMOVE.
    """
    messageContent: bool
    """(OPTIONAL) Whether to ask for the privileged Message Content intent, which must be
    enabled for the application in Discord's developer portal. Without it
    Discord leaves `content` empty, except in direct messages and messages
    that mention the bot.
    """


class DownloadMachineFileResponse(TypedDict, total=False):
    file: "MachineFile"
    content: str
    """In base64, as every `bytes` in JSON.

    Base64.
    """


Duration: TypeAlias = str
"""A signed duration in seconds, with up to nine fractional digits and an `s` suffix (for example, `3s` or `-0.001s`)."""

Effect: TypeAlias = Literal["EFFECT_UNSPECIFIED", "EFFECT_ALLOW", "EFFECT_DENY"]
"""What a statement allows or denies.

A newer server can send other values.
"""


class Empty(TypedDict, total=False):
    """An empty JSON object."""


class EncryptionKey(TypedDict, total=False):
    """The public keyset that sent secrets are encrypted to."""

    publicKeyset: str
    """Tink's JSON keyset of the public keys (hybrid, HPKE).

    Output only.
    """
    primaryKeyId: str
    """The id of the key to encrypt with (the keyset's primary). A ciphertext
    names its key in Tink's prefix.

    Output only. A 64-bit integer, as a decimal string.
    """


class EnvironmentVariable(TypedDict, total=False):
    """An environment variable of a project."""

    name: str
    """(IDENTIFIER)"""
    key: Required[str]
    """(IMMUTABLE) The environment variable's name: ^[A-Za-z_][A-Za-z0-9_]*$, 1 to 256
    bytes, unique in the project. Names that would break the machine's
    proxy or its CA (HTTP_PROXY, HTTPS_PROXY, NO_PROXY, ALL_PROXY in either
    case, NODE_EXTRA_CA_CERTS, SSL_CERT_FILE, SSL_CERT_DIR,
    REQUESTS_CA_BUNDLE, BASH_ENV) and those beginning with TELEONOMY_ are
    refused (RESERVED_KEY).
    """
    secret: bool
    """(IMMUTABLE) Whether the value is a secret: never returned once set."""
    value: str
    """(OPTIONAL) The value of a variable that is not secret, up to 48 KiB. Empty on
    output for a secret.
    """
    encryptedValue: str
    """(OPTIONAL) The value of a secret, 1 byte to 48 KiB before encryption, encrypted to
    the encryption key (GET /v1/encryptionKey) as a credential's version's
    encryptedSecret is, with the context info
    "<parent>/environmentVariables:<key>" (the project's name, then the
    key).

    Input only. Base64.
    """
    createTime: "Timestamp"
    """Output only."""
    updateTime: "Timestamp"
    """Output only."""


class Event(TypedDict, total=False):
    """A change in the health of a credential's OAuth version."""

    type: str
    """What changed: `oauth.refresh_refused` (the provider refused the refresh),
    `oauth.refresh_failed` (a refresh failed for a reason retrying may
    change), `oauth.reauthorization_required` (the version cannot work again
    without a new consent) or `oauth.recovered`. More types may be added:
    accept one you do not know.

    Output only.
    """
    reason: str
    """A short code for why: `invalid_grant` or `invalid_client` (refused),
    `provider_unavailable` (failed), `expired` or `unavailable`
    (reauthorization required), `refreshed` or `reauthorized` (recovered).
    More reasons may be added: accept one you do not know.

    Output only.
    """
    version: str
    """The version it is about,
    `projects/{project}/credentials/{credential}/versions/{version}`.

    Output only.
    """
    occurTime: "Timestamp"
    """When the health changed.

    Output only.
    """


class ExchangeLoginCodeRequest(TypedDict, total=False):
    code: Required[str]
    codeVerifier: Required[str]
    """The verifier whose S256 challenge the login page was opened with."""


class ExchangeLoginCodeResponse(TypedDict, total=False):
    secret: str
    """The login token, `tel_ut_…`. Shown only here."""
    expireTime: "Timestamp"


class File(TypedDict, total=False):
    """A file or a folder of the shared volume."""

    path: str
    """The path in the shared volume. A folder's ends in `/`, and it has none of
    the other fields.

    Output only.
    """
    sizeBytes: str
    """Output only. A 64-bit integer, as a decimal string."""
    updateTime: "Timestamp"
    """Output only."""
    etag: str
    """The file's version, which every write changes.

    Output only.
    """


class Function(TypedDict, total=False):
    """At most one of `cron`, `once`, `poll`, `webhook`, `websocket` may be set."""

    name: str
    """(IDENTIFIER) The id is `fn_` and 26 random characters."""
    identity: str
    """(IMMUTABLE) The identity the function runs as, `projects/…/identities/…`, of the
    function's project. Required at creation.
    """
    cron: "CronTrigger"
    once: "OnceTrigger"
    poll: "PollTrigger"
    webhook: "WebhookTrigger"
    websocket: "WebsocketTrigger"
    ephemeral: bool
    """(IMMUTABLE) (OPTIONAL) An ephemeral function is deleted when it is finished or failed."""
    state: "FunctionState"
    """Output only."""
    version: str
    """The number of the newest version, from 1.

    Output only. A 64-bit integer, as a decimal string.
    """
    creator: str
    """Who created it: a person's id (`usr_…`), a service token
    (`organizations/…/tokens/…`) or an agent's identity
    (`projects/…/identities/…`).

    Output only.
    """
    expireTime: "Timestamp"
    """(OPTIONAL) When a poll function finishes at the latest: required for it, and at
    most 30 days from now.
    """
    ttl: "Duration"
    """(OPTIONAL) How long from now until the function expires, in place of `expire_time`.

    Input only.
    """
    nextRunTime: "Timestamp"
    """The next time of a cron function's expression, or a once function's
    `run_time`, while the function is active. A poll function has none.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    updateTime: "Timestamp"
    """Output only."""
    etag: str
    """(OPTIONAL) Changes whenever the function does. UpdateFunction refuses another one."""
    source: str
    """(OPTIONAL) One JavaScript module, at most 256 KiB. Required at creation; not in
    the answers of ListFunctions.
    """
    failureMessage: str
    """What the developer has to change, when Discord refused the bot of a
    function that is STATE_FAILED.

    Output only.
    """
    credentials: dict[str, str]
    """(OPTIONAL) Names the function's code uses for credentials of its project,
    `projects/…/credentials/…`: `ctx.credential(name)` is the credential the
    name maps to, so the code does not hold the ids of one project. A name
    is 1 to 64 of a-z, 0-9, `_` and `-`, starting with a letter; at most 32.
    """


FunctionState: TypeAlias = Literal[
    "STATE_UNSPECIFIED", "STATE_DEPLOYING", "STATE_ACTIVE", "STATE_FINISHED", "STATE_FAILED"
]
"""A newer server can send other values."""


class GenerateFileUriRequest(TypedDict, total=False):
    path: Required[str]
    operation: Required["GenerateFileUriRequestOperation"]
    etag: str
    """(OPTIONAL) For OPERATION_WRITE only."""


GenerateFileUriRequestOperation: TypeAlias = Literal[
    "OPERATION_UNSPECIFIED", "OPERATION_READ", "OPERATION_DOWNLOAD", "OPERATION_WRITE"
]
"""A newer server can send other values."""


class GenerateFileUriResponse(TypedDict, total=False):
    uri: str
    method: str
    headers: dict[str, str]
    """To be sent as they are: the signature covers them."""
    expireTime: "Timestamp"
    """When the transfer must have started by."""
    file: "File"
    """The file as it is now; none for OPERATION_WRITE."""


class GenerateTunnelTicketRequest(TypedDict, total=False):
    kind: "TunnelKind"
    """(OPTIONAL) What the tunnel opens."""
    terminal: str
    """(OPTIONAL) With TUNNEL_KIND_TERMINAL, the terminal's name: a letter or a digit,
    then up to 62 letters, digits and "-". Empty opens a new terminal.
    """


class GenerateTunnelTicketResponse(TypedDict, total=False):
    uri: str
    """The SSH gateway's WebSocket for the machine: `wss://…/tunnel/v1/{name}`,
    or `wss://…/terminal/v1/{name}` for a terminal.
    """
    ticket: str
    """Opens `uri` until `expire_time`. Send it as the bearer token."""
    expireTime: "Timestamp"
    caCertificates: str
    """The CA certificates, PEM, that the gateway's TLS certificate chains to.
    Trust exactly these for `uri`, not the system's roots: the gateway's
    certificate is from a private CA, and this answer, over the control
    API's own TLS, is where its trust comes from. Empty: the system's roots.
    """


class HmacScheme(TypedDict, total=False):
    """HmacScheme is a sender that writes the MAC of the body in one header."""

    algorithm: Required["HmacSchemeAlgorithm"]
    header: Required[str]
    """The header the MAC is in."""
    encoding: Required["HmacSchemeEncoding"]
    prefix: str
    """(OPTIONAL) What the header has before the MAC, such as `sha256=`."""
    idHeader: str
    """(OPTIONAL) The header the delivery's id is in. Without it there is none."""


HmacSchemeAlgorithm: TypeAlias = Literal[
    "ALGORITHM_UNSPECIFIED", "ALGORITHM_SHA256", "ALGORITHM_SHA1"
]
"""A newer server can send other values."""

HmacSchemeEncoding: TypeAlias = Literal["ENCODING_UNSPECIFIED", "ENCODING_HEX", "ENCODING_BASE64"]
"""A newer server can send other values."""


class Identity(TypedDict, total=False):
    name: str
    """(IDENTIFIER)"""
    project: str
    """Output only."""
    createTime: "Timestamp"
    """Output only."""
    disableTime: "Timestamp"
    """When the identity was disabled; unset while it is enabled.

    Output only.
    """


class InvokeFunctionRequest(TypedDict, total=False):
    body: "Value"
    """(OPTIONAL) What the function's code receives as `event.body`: any JSON value."""


class ListCredentialsResponse(TypedDict, total=False):
    credentials: "list[Credential]"
    nextPageToken: str


class ListEnvironmentVariablesResponse(TypedDict, total=False):
    environmentVariables: "list[EnvironmentVariable]"
    nextPageToken: str


class ListEventsResponse(TypedDict, total=False):
    events: "list[Event]"
    """The latest first."""
    nextPageToken: str


class ListFilesResponse(TypedDict, total=False):
    files: "list[File]"
    nextPageToken: str


class ListFunctionsResponse(TypedDict, total=False):
    functions: "list[Function]"
    """Ordered by creation time."""
    nextPageToken: str


class ListIdentitiesResponse(TypedDict, total=False):
    identities: "list[Identity]"
    nextPageToken: str


class ListMachineFilesResponse(TypedDict, total=False):
    machineFiles: "list[MachineFile]"
    """Ordered by name. Each page is of the folder as it is then."""
    nextPageToken: str


class ListMachinesResponse(TypedDict, total=False):
    machines: "list[Machine]"
    """Ordered by display name."""
    nextPageToken: str


class ListOrganizationsResponse(TypedDict, total=False):
    organizations: "list[Organization]"
    """Ordered by display name."""
    nextPageToken: str


class ListProcessesResponse(TypedDict, total=False):
    processes: "list[Process]"
    """Ordered by pid."""


class ListProjectsResponse(TypedDict, total=False):
    projects: "list[Project]"
    """Ordered by display name."""
    nextPageToken: str


class ListProvidersResponse(TypedDict, total=False):
    providers: "list[Provider]"
    nextPageToken: str


class ListRecordsResponse(TypedDict, total=False):
    records: "list[Record]"
    nextPageToken: str


class ListRunsResponse(TypedDict, total=False):
    runs: "list[Run]"
    nextPageToken: str


class ListSessionsResponse(TypedDict, total=False):
    sessions: "list[Session]"
    nextPageToken: str


class ListSkillRevisionsResponse(TypedDict, total=False):
    skillRevisions: "list[SkillRevision]"
    nextPageToken: str


class ListSkillsResponse(TypedDict, total=False):
    skills: "list[Skill]"
    nextPageToken: str


class ListSshKeysResponse(TypedDict, total=False):
    sshKeys: "list[SshKey]"
    """Oldest first."""
    nextPageToken: str


class ListTokensResponse(TypedDict, total=False):
    tokens: "list[Token]"
    nextPageToken: str


class ListTurnsResponse(TypedDict, total=False):
    turns: "list[Turn]"
    nextPageToken: str


class ListVersionsResponse(TypedDict, total=False):
    versions: "list[Version]"
    nextPageToken: str


class ListVolumesResponse(TypedDict, total=False):
    volumes: "list[Volume]"
    """The shared volume first, then the disks, oldest first."""
    nextPageToken: str


class Machine(TypedDict, total=False):
    """Machine is one virtual machine: Ubuntu, booted from a volume of its
    project.
    """

    name: str
    """(IDENTIFIER) `projects/{project}/machines/{machine}`,
    where `{machine}` is `mch_…`.
    """
    displayName: str
    """(OPTIONAL) The name a person gives it, unique in the project: 3 to 40 lowercase
    letters, digits and hyphens, starting with a letter and not ending with
    a hyphen. One is chosen if it is empty on creation. UpdateMachine
    changes it.
    """
    state: "MachineState"
    """Output only."""
    cpus: int
    """(IMMUTABLE) (OPTIONAL) The number of virtual CPUs, 1 to 8; 2 if 0. INVALID_ARGUMENT otherwise."""
    memoryLimitBytes: str
    """(IMMUTABLE) (OPTIONAL) The most memory the machine can use, in bytes; 8 GiB if 0. The machine
    holds what its guest uses, up to this. At least 512 MiB, the memory a
    machine boots with, and at most 48 GiB; INVALID_ARGUMENT otherwise.

    A 64-bit integer, as a decimal string.
    """
    image: str
    """(IMMUTABLE) (OPTIONAL) The image of the first boot; `ubuntu-24.04` if empty."""
    createTime: "Timestamp"
    """Output only."""
    sshUser: str
    """The user to sign in as over SSH, with a key of the project. The
    connection goes through the SSH gateway, as `teleonomy machines ssh`
    does: see GenerateTunnelTicket.

    Output only.
    """
    guestVersion: str
    """The version of the platform programs the machine's guest runs: the guest
    relay, the guest hook and the `teleonomy` CLI. A guest runs those of its
    last boot until it boots again; a suspend and a wake keep them. Empty:
    unknown, as for a machine last booted before this was recorded.

    Output only.
    """
    staleGuestVersion: bool
    """`guest_version` is not that of the current release, or is empty. A stop
    and a start give the guest the current programs.

    Output only.
    """
    deleteTime: "Timestamp"
    """When DeleteMachine deleted it; empty for a machine that is not deleted.

    Output only.
    """
    purgeTime: "Timestamp"
    """When a deleted machine is removed for good, with its boot volume if the
    volume's `auto_delete` is true; empty for a machine that is not deleted.

    Output only.
    """
    memoryUsedBytes: str | None
    """The memory the machine's guest uses now, in bytes: its total memory
    less what it says is available without swapping, so file cache it can
    give back is not counted. It is what the guest uses, not what its host
    sets aside for it, which is `memory_reserved_bytes`. Read from the
    running guest every 2 s. Absent, not 0, when the machine is not running
    (stopped, suspended, starting) and when no figure arrived in the last
    10 s. The guest reports it, so a program in the guest can make it say
    anything.

    Output only. A 64-bit integer, as a decimal string.
    """
    cpusUsed: float | Literal["NaN", "Infinity", "-Infinity"] | None
    """The CPUs the machine uses now: 0.9 is 90 % of one CPU, and the most is
    about `cpus`. It is the CPU time the machine took on its host over
    the last 2 s, per second: the guest's vCPUs and the work its host does
    for its disk and network, so it can pass `cpus` a little. The host
    measures it; the guest cannot change it.
    Absent, not 0, when the machine is not running (stopped, suspended,
    starting), for the first seconds after a start, a wake or a move, and
    when no figure arrived in the last 10 s.

    Output only.
    """
    memoryReservedBytes: str | None
    """The memory the machine's host sets aside for it, in bytes, as of the
    last reading, every 2 s: what the guest says it needs plus headroom to
    grow into, up to `memory_limit_bytes`, so a program in the guest can
    raise it. Above `memory_used_bytes`, it is memory held that nothing
    uses; for an idle machine it is the least its host sets aside. It can
    be below `memory_used_bytes`: a guest that grows faster than a reading,
    or on a host with no memory to spare, holds the rest on a loan from its
    host until the host has room. After the guest gives memory back it
    stays at the old figure for about a reading.
    `UsageGroup.memory_granted_mib_seconds` adds it up over time. Absent,
    not 0, when the machine is not running (stopped, suspended, starting)
    and when no figure arrived in the last 10 s; it can be there when
    `memory_used_bytes` is not.

    Output only. A 64-bit integer, as a decimal string.
    """
    identity: str
    """(IMMUTABLE) (OPTIONAL) The identity the machine runs as, in the same project. On creation,
    an identity of the project; left out, the machine gets a new one. The
    machine's sessions and guest tools need the identity's access to allow
    the project's Teleonomy credential; a machine made without `identity`
    has it.
    """
    mounts: "list[Mount]"
    """The volumes mounted in the machine's guest, by path.

    Output only.
    """
    bootVolume: "BootVolume"
    """(IMMUTABLE) (OPTIONAL) The volume the machine boots from, which holds its files. On creation,
    a new volume of `boot_volume.size_bytes`, or `boot_volume.volume`; a new
    volume of 10 GiB if absent. In the answer, always `boot_volume.volume`:
    read the size and what is used with GetVolume.
    """


class MachineFile(TypedDict, total=False):
    """A file or a folder in a machine, as the machine says."""

    path: str
    """The absolute path. A folder's, and that of a link to one, ends in `/`.

    Output only.
    """
    sizeBytes: str
    """None for a folder.

    Output only. A 64-bit integer, as a decimal string.
    """
    updateTime: "Timestamp"
    """Output only."""
    etag: str
    """The version of the content. Only DownloadMachineFile and WriteMachineFile
    give it: a list does not read the files.

    Output only.
    """


MachineState: TypeAlias = Literal[
    "STATE_UNSPECIFIED",
    "STATE_CREATING",
    "STATE_RUNNING",
    "STATE_SUSPENDED",
    "STATE_STOPPED",
    "STATE_FAILED",
    "STATE_DELETING",
    "STATE_STOPPING",
]
"""A newer server can send other values."""


class MachineUsagePoint(TypedDict, total=False):
    """MachineUsagePoint is what a machine used in one bucket of time: the mean
    of each figure over the minutes of the bucket in which the machine ran. A
    figure is absent, not 0, when the bucket has none: the machine was not
    running (stopped, suspended, starting), or the figure was not known.
    """

    startTime: "Timestamp"
    """When the bucket starts. It ends `step` later."""
    memoryUsedBytes: str | None
    """The memory the guest used, in bytes, as `Machine.memory_used_bytes`.

    A 64-bit integer, as a decimal string.
    """
    cpusUsed: float | Literal["NaN", "Infinity", "-Infinity"] | None
    """The CPUs the machine used, as `Machine.cpus_used`: 0.9 is 90 % of one."""
    volumeUsedBytes: str | None
    """How much of the boot volume was used, in bytes, as
    `Volume.used_bytes`. Recorded only while the machine runs.

    A 64-bit integer, as a decimal string.
    """


class Me(TypedDict, total=False):
    """Me is who a token acts as. There is one, named `me`: the token of
    the request that reads it.
    """

    name: str
    """(IDENTIFIER) Always `me`."""
    user: str
    """The person's id, `usr_…`; empty for a service token.

    Output only.
    """
    email: str
    """The person's email address, if the sign-in gave one.

    Output only.
    """
    token: str
    """The service token; empty for a person.

    Output only.
    """
    organization: str
    """The organization a service token acts in; empty for a person.

    Output only.
    """
    project: str
    """The one project a service token is limited to, if it is.

    Output only.
    """


class Message(TypedDict, total=False):
    role: str
    """Output only."""
    text: str
    """Output only."""


class Money(TypedDict, total=False):
    """Represents an amount of money with its currency type."""

    currencyCode: str
    """The three-letter currency code defined in ISO 4217."""
    units: str
    """The whole units of the amount.
    For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar.

    A 64-bit integer, as a decimal string.
    """
    nanos: int
    """Number of nano (10^-9) units of the amount.
    The value must be between -999,999,999 and +999,999,999 inclusive.
    If `units` is positive, `nanos` must be positive or zero.
    If `units` is zero, `nanos` can be positive, zero, or negative.
    If `units` is negative, `nanos` must be negative or zero.
    For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000.
    """


class Mount(TypedDict, total=False):
    """Mount is a volume mounted in a machine's guest."""

    volume: str
    """The volume: the project's shared volume, or a disk that the machine has
    as one more disk.

    Output only.
    """
    path: str
    """An absolute path in the guest.

    Output only.
    """
    readOnly: bool
    """Output only."""
    state: "MountState"
    """Output only."""
    error: str
    """Why the last mount failed, as the guest said; empty unless FAILED.

    Output only.
    """


MountState: TypeAlias = Literal[
    "STATE_UNSPECIFIED", "STATE_PENDING", "STATE_ATTACHED", "STATE_FAILED"
]
"""Whether the guest has the volume mounted.

A newer server can send other values.
"""


class NetworkAttempt(TypedDict, total=False):
    """A connection of a machine, to decide without making it."""

    source: "NetworkSource"
    """(OPTIONAL) Who makes it. Without a machine it is a function, or a machine that no
    rule names; without an agent, one that no rule names.
    """
    host: str
    """(OPTIONAL) The host it names. Its address is not looked up: a rule with cidrs may
    still refuse the address it has.
    """
    address: str
    """(OPTIONAL) Its IPv4 address, for a connection that names no host. Not with host."""
    port: Required[int]


class NetworkDestination(TypedDict, total=False):
    """Where a connection goes: hosts or cidrs, not both."""

    hosts: list[str]
    """(OPTIONAL) Up to 1000 patterns: `*` for every host, a host name
    (`api.github.com`), or `*.` and a domain for its subdomains
    (`*.githubusercontent.com`, not the domain itself). They match the name
    in the TLS SNI or the HTTP Host. A connection that names no host (no
    SNI, including Encrypted Client Hello) matches no hosts.
    """
    cidrs: list[str]
    """(OPTIONAL) Up to 1000 IPv4 ranges ("192.0.2.5/32"). They match the address, also of
    a connection that names no host, such as PostgreSQL's. A rule with cidrs
    must come before every rule with hosts that can match the same source and
    port: it is decided before a byte of the connection is read.
    """


class NetworkPolicy(TypedDict, total=False):
    """The hosts a project's machines may connect to: a singleton of the project."""

    name: str
    """(IDENTIFIER)"""
    updateTime: "Timestamp"
    """Unset while the policy was never set.

    Output only.
    """
    rules: "list[NetworkRule]"
    """(OPTIONAL) Up to 1000. The rule with the lowest priority that matches a connection
    decides it; one that no rule matches is refused. The rules limit the
    machines' own connections and the requests that are sent for them with
    a connection, but never allow one that the agent's access does not. The
    shared volumes are outside the rules.
    """
    dnsAllowedHosts: list[str]
    """(OPTIONAL) Names that the machines may look up although no rule allows a
    connection to them, as patterns like NetworkDestination.hosts. The names
    that the rules allow need not be here.
    """
    etag: str
    """(OPTIONAL) The etag of the policy that was read (AIP-154). An update with one that
    is no longer current is refused (ETAG_MISMATCH); without one it applies
    to whatever is there.
    """


class NetworkRoute(TypedDict, total=False):
    """The way an allowed connection leaves."""

    sharedInternet: "NetworkRouteSharedInternet"


class NetworkRouteSharedInternet(TypedDict, total=False):
    """The Internet, from the addresses that all organizations share."""


class NetworkRule(TypedDict, total=False):
    """A rule of a NetworkPolicy. It matches a connection that matches its
    source, its destination and its ports.
    """

    priority: Required[int]
    """Unique in the policy, 1 to 1000000; the lowest is first."""
    source: "NetworkSource"
    """(OPTIONAL) Which of the project's connections; unset is all of them."""
    destination: Required["NetworkDestination"]
    ports: "list[PortRange]"
    """(OPTIONAL) Up to 32 ranges; none is every port."""
    protocol: "NetworkRuleProtocol"
    """(OPTIONAL)"""
    action: Required["NetworkRuleAction"]
    via: "NetworkRoute"
    """(OPTIONAL) The way out: required with ACTION_ALLOW, refused with ACTION_DENY."""


NetworkRuleAction: TypeAlias = Literal["ACTION_UNSPECIFIED", "ACTION_ALLOW", "ACTION_DENY"]
"""What a rule does with a connection that it matches.

A newer server can send other values.
"""

NetworkRuleProtocol: TypeAlias = Literal["PROTOCOL_UNSPECIFIED", "PROTOCOL_TCP"]
"""A newer server can send other values."""


class NetworkSource(TypedDict, total=False):
    """Where a connection comes from. With both fields set, both must match."""

    machine: str
    """(OPTIONAL) projects/{project}/machines/{machine}."""
    identity: str
    """(OPTIONAL) The agent: projects/{project}/identities/{identity}."""


class OauthClient(TypedDict, total=False):
    """The OAuth client a user or developer registered with an outside app for a
    credential (RFC 6749 section 2), so that flows need not carry it. A
    singleton of the credential (AIP-156).
    """

    name: str
    """(IDENTIFIER)"""
    clientId: Required[str]
    """The client ID the outside app issued (1 to 512 bytes)."""
    encryptedClientSecret: str
    """(OPTIONAL) The client secret (1 to 4 KiB), encrypted as AddVersion's secret is,
    with this resource's name as the context info. Empty for a public client
    (token_endpoint_auth_method none).

    Input only. Base64.
    """
    provider: "OauthProvider"
    """(OPTIONAL) The outside app's authorization server."""
    redirectUri: str
    """The redirect URI to register with the outside app.

    Output only.
    """
    hasClientSecret: bool
    """Whether a client secret is registered; the secret is never returned.

    Output only.
    """
    updateTime: "Timestamp"
    """Output only."""


class OauthFlow(TypedDict, total=False):
    """A consent in the browser that gives a credential its OAuth version."""

    name: str
    """(IDENTIFIER)"""
    clientId: Required[str]
    """The OAuth client registered with the provider.

    Input only.
    """
    clientSecret: str
    """(OPTIONAL) Empty for a public client (token_endpoint_auth_method "none").

    Input only.
    """
    authorizeUri: str
    """Where to send the user (set on creation only).

    Output only.
    """
    state: "OauthFlowState"
    """Output only."""
    version: str
    """The version stored, once SUCCEEDED.

    Output only.
    """
    failureReason: str
    """Why the flow FAILED: consent_refused, code_refused, client_refused,
    provider_unavailable, not_stored, credential_unusable, user_mismatch,
    expired or interrupted.

    Output only.
    """
    provider: "OauthProvider"
    """(OPTIONAL) The authorization server to get the credential from. Unset fields are
    taken from the issuer's metadata, then from the credential's provider.

    Input only.
    """


OauthFlowState: TypeAlias = Literal[
    "STATE_UNSPECIFIED", "STATE_PENDING", "STATE_SUCCEEDED", "STATE_FAILED"
]
"""The state of a flow.

A newer server can send other values.
"""


class OauthProvider(TypedDict, total=False):
    """How Teleonomy talks to an OAuth 2.0 authorization server. The names are
    RFC 8414's. Every URL is https, without credentials or fragment.
    """

    issuer: str
    """(OPTIONAL) The authorization server's issuer identifier (RFC 8414 §2). Its metadata
    is read from /.well-known/oauth-authorization-server (RFC 8414 §3), or
    else /.well-known/openid-configuration (OpenID Connect Discovery 1.0),
    and metadata naming another issuer is refused.
    """
    authorizationEndpoint: str
    """(OPTIONAL) The consent screen. It may have a query, which is kept."""
    tokenEndpoint: str
    """(OPTIONAL) Where codes and refresh tokens are traded for tokens."""
    revocationEndpoint: str
    """(OPTIONAL) Where a refresh token no longer needed is revoked (RFC 7009)."""
    scopes: list[str]
    """(OPTIONAL) The scopes asked for on the consent screen."""
    tokenEndpointAuthMethod: str
    """(OPTIONAL) How the client authenticates to the token and revocation endpoints:
    client_secret_basic, client_secret_post or none (RFC 7591 §2). Unset:
    the provider's; else from the issuer's metadata, client_secret_basic if
    listed, else client_secret_post if listed; else client_secret_basic
    (RFC 6749 §2.3.1, RFC 8414 §2).
    """
    authorizationParams: dict[str, str]
    """(OPTIONAL) More parameters of the authorization request, such as access_type or
    prompt. Those Teleonomy sets itself (response_type, client_id,
    redirect_uri, scope, state, code_challenge, code_challenge_method,
    resource) cannot be given.
    """


class OauthStatus(TypedDict, total=False):
    """The health of the OAuth version a credential uses: a singleton of the
    credential (AIP-156), read only. Nothing in it is secret.
    """

    name: str
    """(IDENTIFIER)"""
    version: str
    """The version the credential uses,
    `projects/{project}/credentials/{credential}/versions/{version}`.

    Output only.
    """
    state: "OauthStatusState"
    """Output only."""
    refreshTime: "Timestamp"
    """When an access token was last got: the consent or the last successful
    refresh.

    Output only.
    """
    failureTime: "Timestamp"
    """When it failed: the refusal or the access token's expiry, from which it
    stays failed, or, for unavailable, the first of the failed refreshes;
    while PROVIDER_UNAVAILABLE, the last failed refresh. Unset while
    HEALTHY.

    Output only.
    """
    failureReason: str
    """A short code: invalid_grant, invalid_client, unavailable, expired or
    provider_unavailable. Empty while HEALTHY.

    Output only.
    """
    accessTokenExpireTime: "Timestamp"
    """When the access token held expires; unset if none is held, or if the
    provider did not say (a version without a refresh token: used until
    revoked).

    Output only.
    """


OauthStatusState: TypeAlias = Literal[
    "STATE_UNSPECIFIED",
    "STATE_HEALTHY",
    "STATE_REAUTHORIZATION_REQUIRED",
    "STATE_PROVIDER_UNAVAILABLE",
]
"""Whether the version works.

A newer server can send other values.
"""


class OnceTrigger(TypedDict, total=False):
    """OnceTrigger runs the function at one time in the future."""

    runTime: Required["Timestamp"]


class OpenPortalResponse(TypedDict, total=False):
    uri: str


class Operation(TypedDict, total=False):
    name: str
    metadata: dict[str, Any]
    done: bool
    error: "OperationError"
    response: dict[str, Any]


class OperationError(TypedDict, total=False):
    code: int
    message: str


class Organization(TypedDict, total=False):
    name: str
    """(IDENTIFIER) The id is `org_` and 26 random characters."""
    displayName: Required[str]
    """(IMMUTABLE) The name people type, unique among all organizations: 3 to 40 lowercase
    letters, digits and hyphens, starting with a letter and not ending with
    a hyphen.
    """
    creator: str
    """The id of the person who created it, `usr_…`.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""


class Plan(TypedDict, total=False):
    """A plan that is sold, by the month."""

    displayName: str
    """Its name, such as `$20`.

    Output only.
    """
    description: str
    """What it gives, in a sentence.

    Output only.
    """
    trialDays: int
    """The free days before the first charge; 0 for none.

    Output only.
    """


class PollTrigger(TypedDict, total=False):
    """PollTrigger runs the function again and again until a run returns `done`
    or `expire_time` passes.
    """

    interval: Required["Duration"]
    """The time from the end of one run to the start of the next: at least 60
    seconds.
    """


class PortRange(TypedDict, total=False):
    """The ports start to end, both included."""

    start: Required[int]
    end: Required[int]


class PreviewProjectDeletionResponse(TypedDict, total=False):
    resources: "list[ProjectResourceCount]"


class Process(TypedDict, total=False):
    """Process is one process in a machine's guest, as the guest reported it."""

    pid: int
    user: str
    """The name of the user it runs as, or the user's number when the guest
    has no name for it.
    """
    cpuUsage: float | Literal["NaN", "Infinity", "-Infinity"]
    """The CPUs it used over the half second the guest measured: 1 is one
    whole CPU, and a process with several threads can pass 1.
    """
    memoryBytes: str
    """The memory it holds now (its resident set), in bytes.

    A 64-bit integer, as a decimal string.
    """
    cpuDuration: "Duration"
    """The CPU time it has used since it started."""
    command: str
    """Its command line, at most 1024 bytes; `[name]` for a process without
    one, such as a kernel thread. Characters that do not print are `?`.
    """


class Project(TypedDict, total=False):
    name: str
    """(IDENTIFIER) The id is `prj_` and 26 random characters, unique among all
    organizations.
    """
    displayName: Required[str]
    """(IMMUTABLE) The name people type, unique in the organization; the same rule as an
    organization's.
    """
    createTime: "Timestamp"
    """Output only."""
    deleting: bool
    """True while a deletion request is checking or cleaning up the project.

    Output only.
    """
    deletionOperation: str
    """The operation to read while the project is deleting.

    Output only.
    """
    parent: Required[str]
    """(IMMUTABLE) The organization that holds the project, `organizations/{organization}`."""


class ProjectResourceCount(TypedDict, total=False):
    kind: str
    """What is counted, such as `machines`, `volumes`, `identities` or
    `credentials`. `serviceTokens` are the project's live tokens.

    Output only.
    """
    count: int
    """Output only."""


class Provider(TypedDict, total=False):
    """An outside provider that a credential may name, and what a credential of
    it needs.
    """

    name: str
    """(IDENTIFIER) The provider's id, as Credential.provider names it (e.g. `github`)."""
    displayName: str
    """The name to show people.

    Output only.
    """
    authMethods: "list[ProviderAuthMethod]"
    """Output only."""
    apis: list[str]
    """The provider's other addresses that take the same secret.

    Output only.
    """
    webhookVerification: bool
    """Whether a function's webhook trigger can name it as the sender.

    Output only.
    """
    websocket: str
    """The protocol of the provider's websocket that a function's trigger can
    receive events from, e.g. `discord`; empty for none.

    Output only.
    """


class ProviderAuthMethod(TypedDict, total=False):
    """One way to authenticate to the provider."""

    auth: str
    """As Credential.auth names it, e.g. `api_key`.

    Output only.
    """
    credentialType: "ProviderCredentialType"
    """Output only."""
    secretLabel: str
    """What the provider calls a secret that is one value.

    Output only.
    """
    secretFields: "list[ProviderSecretField]"
    """Set for a secret of several values: the secret is then a JSON object
    of them by key.

    Output only.
    """
    variables: "list[ProviderVariable]"
    """Output only."""
    destinationRequired: bool
    """Credential.destination is required (the provider `custom`).

    Output only.
    """


ProviderCredentialType: TypeAlias = Literal[
    "CREDENTIAL_TYPE_UNSPECIFIED",
    "CREDENTIAL_TYPE_SECRET",
    "CREDENTIAL_TYPE_OAUTH",
    "CREDENTIAL_TYPE_NONE",
]
"""How a credential gets its secret.

A newer server can send other values.
"""


class ProviderSecretField(TypedDict, total=False):
    """One value of a secret that has several."""

    key: str
    """Output only."""
    label: str
    """What the provider calls it.

    Output only.
    """


class ProviderVariable(TypedDict, total=False):
    """A value of the customer's that the provider's addresses need."""

    key: str
    """Its key in Credential.variables.

    Output only.
    """
    label: str
    """Output only."""
    pattern: str
    """The regular expression (RE2) that the whole value must match.

    Output only.
    """
    example: str
    """Output only."""
    required: bool
    """Without one that is not required, one of `apis` cannot be reached.

    Output only.
    """


class QueryMachineUsageResponse(TypedDict, total=False):
    points: "list[MachineUsagePoint]"
    """One point for each bucket of `step`, oldest first, from the bucket that
    holds now less `window` to the one that holds now: 60 or 61 points for
    a window of an hour, a day or 7 days. The last bucket has not ended, so
    its figures still change.
    """
    step: "Duration"
    """The length of each point's bucket: a 60th of `window`, rounded up to
    whole minutes. `60s` for an hour, `1440s` for a day, `10080s` for 7
    days. A bucket starts at a multiple of `step` since the Unix epoch, not
    at now, so a bucket has the same `start_time` in every answer.
    """


class QueryOrganizationUsageResponse(TypedDict, total=False):
    groups: "list[UsageGroup]"
    """A day, project, machine or volume that used nothing has no group."""
    startTime: "Timestamp"
    """The period that was read. Usage is kept by the hour: an hour counts
    when it starts at or after `start_time` and before `end_time`. The hour
    that has not ended is about a minute behind.
    """
    endTime: "Timestamp"
    """The end of the period that was read."""


class QueryProjectUsageResponse(TypedDict, total=False):
    groups: "list[UsageGroup]"
    """As in QueryOrganizationUsageResponse."""
    startTime: "Timestamp"
    """As in QueryOrganizationUsageResponse."""
    endTime: "Timestamp"
    """As in QueryOrganizationUsageResponse."""


class Record(TypedDict, total=False):
    name: str
    """(IDENTIFIER)"""
    role: str
    """Output only."""
    text: str
    """Output only."""


class RemoveFileRequest(TypedDict, total=False):
    path: Required[str]
    etag: str
    """(OPTIONAL) Required for a file; a folder has none."""


class RemoveFileResponse(TypedDict, total=False):
    pass


class RemoveMachineFileRequest(TypedDict, total=False):
    path: Required[str]
    """The absolute path; a folder's ends in `/`."""
    etag: str
    """(OPTIONAL) Of a file: remove it only while it is this version."""


class RemoveMachineFileResponse(TypedDict, total=False):
    pass


Route: TypeAlias = Literal["ROUTE_UNSPECIFIED", "ROUTE_DIRECT", "ROUTE_BROKER"]
"""The way a credential's requests go.

A newer server can send other values.
"""


class Run(TypedDict, total=False):
    """Run is one call of a function's code. Runs are kept with the function."""

    name: str
    """(IDENTIFIER) The id is `run_` and 26 random characters."""
    cause: "RunCause"
    """Output only."""
    version: str
    """The version of the function that ran.

    Output only. A 64-bit integer, as a decimal string.
    """
    state: "RunState"
    """Output only."""
    startTime: "Timestamp"
    """Output only."""
    endTime: "Timestamp"
    """Not set while the run is in progress, like the fields after it.

    Output only.
    """
    done: bool
    """Whether the code returned `done`.

    Output only.
    """
    result: "Value"
    """What the code returned as `result`: at most 64 KiB.

    Output only.
    """
    error: str
    """The message and stack of what a failed run threw.

    Output only.
    """
    log: "list[RunLogEntry]"
    """Cut at 64 KiB.

    Output only.
    """


RunCause: TypeAlias = Literal[
    "CAUSE_UNSPECIFIED", "CAUSE_SCHEDULE", "CAUSE_INVOKE", "CAUSE_WEBHOOK", "CAUSE_WEBSOCKET"
]
"""A newer server can send other values."""


class RunLogEntry(TypedDict, total=False):
    """One line the code wrote with `console`."""

    writeTime: "Timestamp"
    """Output only."""
    level: str
    """`log`, `warn` or `error`.

    Output only.
    """
    message: str
    """Output only."""


RunState: TypeAlias = Literal[
    "STATE_UNSPECIFIED", "STATE_RUNNING", "STATE_SUCCEEDED", "STATE_FAILED", "STATE_TIMED_OUT"
]
"""A newer server can send other values."""


class SendMessageRequest(TypedDict, total=False):
    text: Required[str]
    session: str
    """(OPTIONAL)"""
    harness: str
    """(OPTIONAL)"""
    requestId: str
    """(OPTIONAL)"""


class SendMessageResponse(TypedDict, total=False):
    session: "Session"
    inputId: str


class Session(TypedDict, total=False):
    name: str
    """(IDENTIFIER)"""
    activity: str
    """Output only."""
    holder: str
    """Output only."""
    harness: str
    """Output only."""
    gone: bool
    """Output only."""
    whenHeld: str
    """(OPTIONAL)"""
    title: str
    """(OPTIONAL)"""
    pendingCount: int
    """Output only."""
    cwd: str
    """Output only."""
    origin: str
    """Output only."""
    thread: str
    """Output only."""


class SignOutResponse(TypedDict, total=False):
    pass


class Skill(TypedDict, total=False):
    name: str
    """(IDENTIFIER) The id is the skill's `name` in its `SKILL.md`: 1 to 64 lowercase
    letters, digits and hyphens, the name of the folder the guest puts it
    in.
    """
    description: str
    """The `description` in the latest revision's `SKILL.md`.

    Output only.
    """
    revision: str
    """The latest revision, which a config without a pinned revision uses.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    updateTime: "Timestamp"
    """Output only."""
    archive: str
    """(OPTIONAL) The skill's folder as a zip, at most 20 MiB: `SKILL.md` at its root,
    with `name` and `description` in its front matter, and any other files.
    No symbolic links, no path out of the folder, at most 1,000 files and
    20 MiB unpacked. Required to create and to update; never answered.

    Input only. Base64.
    """


class SkillRevision(TypedDict, total=False):
    """SkillRevision is one version of a skill's folder. It never changes."""

    name: str
    """(IDENTIFIER) The id is `rev_` and 26 random characters."""
    description: str
    """Output only."""
    sha256: str
    """The SHA-256 of `archive`, in lowercase hex.

    Output only.
    """
    sizeBytes: str
    """Output only. A 64-bit integer, as a decimal string."""
    creator: str
    """Who made it: a person's id (`usr_…`) or a service token
    (`organizations/…/tokens/…`). A revision made before agents were refused
    may name an agent's identity (`projects/…/identities/…`).

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    archive: str
    """The zip, only with `view` FULL.

    Output only. Base64.
    """


SkillRevisionView: TypeAlias = Literal[
    "SKILL_REVISION_VIEW_UNSPECIFIED", "SKILL_REVISION_VIEW_BASIC", "SKILL_REVISION_VIEW_FULL"
]
"""SkillRevisionView is how much of a revision GetSkillRevision answers.

A newer server can send other values.
"""


class SshKey(TypedDict, total=False):
    """SshKey is an SSH public key that the project's machines accept."""

    name: str
    """(IDENTIFIER)"""
    displayName: str
    """(IMMUTABLE) (OPTIONAL) A label for people, such as the computer the key is on; at most 100
    characters. When empty, it is the comment of `public_key` (the text after
    the key, such as `me@laptop`), or `key` when there is none.
    """
    publicKey: Required[str]
    """(IMMUTABLE) One public key as in an `authorized_keys` file, such as
    `ssh-ed25519 AAAA…`. Options and the comment are dropped.
    """
    createTime: "Timestamp"
    """Output only."""


class StartCheckoutRequest(TypedDict, total=False):
    plan: Required[str]
    """The `display_name` of one of the available plans."""


class StartCheckoutResponse(TypedDict, total=False):
    clientSecret: str
    """The client secret of a Stripe Checkout Session in `elements` mode, good
    for one payment within a day. The same for every call until it is paid,
    it ends, or another plan is asked for.
    """
    publishableKey: str
    """The key with which Stripe.js is loaded. It is public."""


class Statement(TypedDict, total=False):
    """A statement of an identity's access."""

    credential: Required[str]
    """A credential of the identity's project,
    `projects/{project}/credentials/{credential}`.
    """
    action: Required["Action"]
    """What it is about."""
    effect: Required["Effect"]
    """Whether it allows or denies."""
    methods: list[str]
    """(OPTIONAL) HTTP methods in upper case, such as "GET"; at most 16, of 32 characters.
    GET does not include HEAD. A request with a header such as
    X-HTTP-Method-Override, which asks the provider to take it for another
    method, matches no ALLOW with methods and every DENY with methods.
    """
    paths: list[str]
    """(OPTIONAL) Prefixes of the path, without the query; at most 64, of 1024 bytes. Each
    starts with "/" and is written decoded, without "..", "//", "%", "?" or
    "#". A prefix ends at a segment: "/repos/acme" matches "/repos/acme" and
    "/repos/acme/x" but not "/repos/acme2", and "/repos/acme/" matches only
    what is below it. Case matters: where a provider ignores it, as GitHub
    does in names, a DENY can be passed by writing the path in other case,
    so allow the paths that are meant instead. The path of an MCP server is
    "/". A path at another of the provider's addresses begins with its name,
    as in "git:/acme/repo"; one without a name is at the provider's own
    address only.
    """
    tools: list[str]
    """(OPTIONAL) Names of MCP tools; at most 128, of 128 bytes. Every tool a request
    calls (tools/call, one or a batch) must be allowed. An ALLOW with tools
    also allows the other MCP methods, such as initialize and tools/list,
    whose answer then has only the tools the identity may call. For a
    provider that is not an MCP server, a statement with tools matches
    nothing.
    """


class Status(TypedDict, total=False):
    error: Required["StatusError"]


class StatusError(TypedDict, total=False):
    code: Required[str]
    """The RPC code's name, such as `not_found`, or a more specific reason."""
    message: Required[str]
    metadata: dict[str, str]
    """What the reason in `code` names, when it names something, such as `run` with `RUN_NOT_FINISHED`."""


Timestamp: TypeAlias = str
"""A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC."""


class Token(TypedDict, total=False):
    """Token is a service token."""

    name: str
    """(IDENTIFIER) The id is `tok_` and 26 random characters."""
    displayName: Required[str]
    """(IMMUTABLE) What the token is for: 1 to 100 characters, without tabs or line breaks."""
    project: str
    """(IMMUTABLE) (OPTIONAL) The one project of the organization the token is limited to. Empty for
    a token that acts in the whole organization.
    """
    creator: str
    """The id of the person who created it, `usr_…`.

    Output only.
    """
    expireTime: "Timestamp"
    """(IMMUTABLE) (OPTIONAL) When the token stops working: at most 365 days after creation. 90 days
    after it if neither this nor `ttl` is given.
    """
    revokeTime: "Timestamp"
    """Set once the token is revoked.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    secret: str
    """The bearer token, `tel_st_…`. Only in the answer of CreateToken.

    Output only.
    """
    ttl: "Duration"
    """(OPTIONAL) How long the token works from its creation, in place of `expire_time`.

    Input only.
    """


TunnelKind: TypeAlias = Literal[
    "TUNNEL_KIND_UNSPECIFIED", "TUNNEL_KIND_SSH", "TUNNEL_KIND_TERMINAL"
]
"""TunnelKind is what a tunnel opens.

A newer server can send other values.
"""


class Turn(TypedDict, total=False):
    name: str
    """(IDENTIFIER)"""
    status: str
    """Output only."""
    prompt: str
    """Output only."""
    output: str
    """Output only."""
    truncated: bool
    """Output only."""
    attempts: int
    """Output only."""
    interrupted: list[str]
    """Output only."""
    transcript: "list[Message]"
    """Output only."""
    agentConfigDigest: str
    """The digest of the identity's Agent Config that the turn's last attempt
    ran with; empty when the identity had none.

    Output only.
    """
    skillRevisions: list[str]
    """The skill revisions that attempt ran with,
    `projects/…/skills/…/revisions/…`.

    Output only.
    """


class UsageGroup(TypedDict, total=False):
    """UsageGroup is how much was used, by meter. A meter with nothing used is
    absent or 0.
    """

    dayStartTime: "Timestamp"
    """The start of the UTC day; only with `USAGE_GROUP_BY_DAY`."""
    project: str
    """The project; only with `USAGE_GROUP_BY_PROJECT` and
    `USAGE_GROUP_BY_RESOURCE`.
    """
    resource: str
    """The id of the machine (`mch_…`), or of the volume (`vol_…`, or `shared`
    for the project's shared volume); only with `USAGE_GROUP_BY_RESOURCE`.
    """
    machine: str
    """The machine, or for a volume the machine that has it; only with
    `USAGE_GROUP_BY_RESOURCE`, and only while that machine exists, deleted
    or not. Absent once it is purged.
    """
    displayName: str
    """`Machine.display_name` of `machine`."""
    machineRunningSeconds: str
    """How long machines ran, in seconds, counted by the minute.

    A 64-bit integer, as a decimal string.
    """
    memoryNeededMibSeconds: str
    """The memory the machines' guests used, in MiB·s (mebibytes × seconds).

    A 64-bit integer, as a decimal string.
    """
    memoryGrantedMibSeconds: str
    """The memory the hosts held for the machines, in MiB·s: what the guests
    used plus headroom.

    A 64-bit integer, as a decimal string.
    """
    cpuMilliseconds: str
    """The CPU time of the machines, in milliseconds.

    A 64-bit integer, as a decimal string.
    """
    machineSuspendedSeconds: str
    """How long machines were suspended, in seconds, counted by the hour.

    A 64-bit integer, as a decimal string.
    """
    volumeMibHours: str
    """The provisioned size of the volumes, in MiB·h (mebibytes × hours),
    counted by the hour. Not how much of them was filled.

    A 64-bit integer, as a decimal string.
    """
    sharedVolumeMibHours: str
    """The size of the files in the shared volume, in MiB·h, added up every 6
    hours and counted by the hour. The organization's usage has it in a group
    without a project; a project's usage leaves it out.

    A 64-bit integer, as a decimal string.
    """


UsageGroupBy: TypeAlias = Literal[
    "USAGE_GROUP_BY_UNSPECIFIED",
    "USAGE_GROUP_BY_DAY",
    "USAGE_GROUP_BY_PROJECT",
    "USAGE_GROUP_BY_RESOURCE",
]
"""UsageGroupBy is how a usage query splits each meter's sum.

A newer server can send other values.
"""


class UseVersionRequest(TypedDict, total=False):
    version: Required[str]
    """The number of the version to use.

    A 64-bit integer, as a decimal string.
    """


class ValidateNetworkPolicyRequest(TypedDict, total=False):
    networkPolicy: "NetworkPolicy"
    """(OPTIONAL) The policy to check, whole. Unset is the project's current one."""
    attempts: "list[NetworkAttempt]"
    """(OPTIONAL) Up to 100 connections to decide by both policies."""


class ValidateNetworkPolicyResponse(TypedDict, total=False):
    networkPolicy: "NetworkPolicy"
    """The checked policy as it would be saved."""
    comparisons: "list[ValidateNetworkPolicyResponseComparison]"
    """One for each attempt, in their order."""
    refusedCredentialHosts: list[str]
    """Hosts (host:port) of the project's credentials that the checked policy
    allows no agent: the requests sent there for them would be refused.
    """


class ValidateNetworkPolicyResponseComparison(TypedDict, total=False):
    """An attempt, by the policy now and by the one checked."""

    current: "ValidateNetworkPolicyResponseDecision"
    proposed: "ValidateNetworkPolicyResponseDecision"


class ValidateNetworkPolicyResponseDecision(TypedDict, total=False):
    """What a policy does with an attempt."""

    allowed: bool
    priority: int
    """The priority of the rule that decided; 0 if none did."""
    route: "NetworkRoute"
    """The way out, if it is allowed."""


Value: TypeAlias = float | str | bool | list[Any] | dict[str, Any] | None
"""Any JSON value: `null`, number, string, boolean, array, or object."""


class Version(TypedDict, total=False):
    """A version of a credential's secret."""

    name: str
    """(IDENTIFIER) The last segment is the version number."""
    createTime: "Timestamp"
    """Output only."""
    disableTime: "Timestamp"
    """Set once the version is disabled.

    Output only.
    """
    state: "VersionState"
    """Output only."""


VersionState: TypeAlias = Literal[
    "STATE_UNSPECIFIED", "STATE_PENDING", "STATE_CURRENT", "STATE_ENABLED", "STATE_DISABLED"
]
"""The state of a version.

A newer server can send other values.
"""


class Volume(TypedDict, total=False):
    """Volume is a network disk of a project that a machine boots from, with the
    machine's files.
    """

    name: str
    """(IDENTIFIER) `projects/{project}/volumes/{volume}`, where `{volume}` is `vol_…` for
    a disk and `shared` for the shared volume.
    """
    kind: "VolumeKind"
    """Output only."""
    displayName: str
    """(OPTIONAL) A label for people: empty, or 3 to 40 lowercase letters, digits and
    hyphens, starting with a letter and not ending with a hyphen. Two
    volumes may have the same. A volume made with a machine has none.
    """
    sizeBytes: str
    """(OPTIONAL) The size in bytes. 10 GiB if 0 on creation. At least 8 GiB and at most
    the control API's limit, 500 GiB unless configured; INVALID_ARGUMENT
    otherwise, with the limit and how to ask for more. It changes only by
    UpdateVolume, which only grows it.

    A 64-bit integer, as a decimal string.
    """
    usedBytes: str | None
    """How much of the volume takes no more files, in bytes: its size less what
    the guest's root file system still has for an unprivileged process. It
    reaches `size_bytes` when the guest's writes fail; the machine still
    runs, and SSH, a stop and a grow still work. Asked of the running guest
    of `machine` once a minute; a stopped machine keeps its last figure.
    Absent, not 0, until the guest has answered, and while no machine boots
    from the volume. The guest reports it, so a program in the guest can
    make it say anything.

    Output only. A 64-bit integer, as a decimal string.
    """
    machine: str
    """The machine that boots from the volume or has it attached, deleted or
    not. Empty: none.

    Output only.
    """
    identity: str
    """The identity of the machine the volume was made with, when that
    identity outlives its machines: one given to CreateMachine in
    `identity`. It says where the volume comes from and decides nothing: any
    machine of the project boots from the volume or attaches it. Empty for
    any other volume.

    Output only.
    """
    createTime: "Timestamp"
    """Output only."""
    reconciling: bool
    """The volume grows: `size_bytes` is the new size, and the guest of the
    running `machine` has it once this is false again, after about a minute.
    A machine suspended meanwhile gets it after it wakes.

    Output only.
    """
    autoDelete: bool | None
    """(OPTIONAL) Whether the volume is deleted, with its files, when the machine that
    boots from it is removed for good: by ExpungeMachine, or at the
    `purge_time` of a deleted machine. False unless it was set, so a volume
    is kept: it then stays in the project with no machine, and another
    machine can boot from it or attach it. Set on a new volume by
    CreateMachine's `boot_volume.auto_delete` or by CreateVolume, and
    changed by UpdateVolume. A machine that only has the volume attached
    never deletes it. Always set in an answer for a volume of
    `KIND_DISK`. An update that leaves it out keeps it as it is.
    """


VolumeKind: TypeAlias = Literal["KIND_UNSPECIFIED", "KIND_DISK", "KIND_SHARED"]
"""What a volume is.

A newer server can send other values.
"""


class WaitRunRequest(TypedDict, total=False):
    timeout: "Duration"
    """(OPTIONAL) How long to wait at most: 50 seconds when absent, and no more than 50
    seconds.
    """


class WebhookTrigger(TypedDict, total=False):
    """WebhookTrigger runs the function once per request to its address whose
    signature the Broker verified.
    """

    verification: Required["WebhookVerification"]
    uri: str
    """The function's address, `https://<control API>/hooks/{function}`, to
    give to the sender. Any method; a body of at most 1 MiB.

    Output only.
    """


class WebhookVerification(TypedDict, total=False):
    """WebhookVerification says how a webhook's sender signs its requests, and
    with which secret.

    At most one of `provider`, `hmac`, `standardWebhooks`, `unverified` may be set.
    """

    credential: str
    """(OPTIONAL) The credential that holds the signing secret,
    `projects/…/credentials/…`, of the function's project and for the
    provider `webhook`. Required except with `unverified`.
    """
    provider: str
    """As this provider does, e.g. `stripe`: one that ListProviders lists
    with webhookVerification.
    """
    hmac: "HmacScheme"
    """One header holds the MAC of the body."""
    standardWebhooks: "WebhookVerificationStandardWebhooks"
    unverified: "WebhookVerificationUnverified"


class WebhookVerificationStandardWebhooks(TypedDict, total=False):
    """StandardWebhooks is a sender that follows
    https://github.com/standard-webhooks/standard-webhooks. The delivery's id
    is `webhook-id`.
    """


class WebhookVerificationUnverified(TypedDict, total=False):
    """How the sender signs, and where the delivery's id is. A request whose
    delivery id was seen in the last 24 hours gets the answer of the first
    and does not run again.
    Unverified is a sender that nothing checks: the function checks the
    request itself with `ctx.verify`. There is no delivery id.
    """


class WebsocketTrigger(TypedDict, total=False):
    """WebsocketTrigger runs the function once per event that arrives over a
    websocket the Broker opens to a service and keeps open. Services that need
    one each have their own protocol on it, so only those named here can be
    used.
    """

    credential: Required[str]
    """The credential the websocket is opened with,
    `projects/…/credentials/…`, of the function's project. The
    function's identity must have access to it.
    """
    discord: "DiscordGateway"


class WriteMachineFileRequest(TypedDict, total=False):
    path: Required[str]
    """The file's absolute path. Its folder must be there."""
    content: str
    """(OPTIONAL) In base64, as every `bytes` in JSON; empty for an empty file.

    Base64.
    """
    etag: str
    """(OPTIONAL) The version to write over."""


class WriteMachineFileResponse(TypedDict, total=False):
    file: "MachineFile"
