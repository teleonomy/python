# Teleonomy Python reference

OpenAPI SHA-256: `7267f8695720f4ad0004aa487c6c8f0a9f9cf6706ef623bf53c491b8c451a4d0`

`Teleonomy` and `AsyncTeleonomy` have the same methods. `AsyncTeleonomy` returns awaitables, and async iterators from the methods that iterate. Pass path IDs in order, then the JSON body when shown. The arguments after `*` are keywords, and every method also takes `timeout`. Result types are in `teleonomy.types`. Errors are `TeleonomyError`, or `ValueError` for an argument that is not a resource ID.

| Method | HTTP | Result | Operation ID |
|---|---|---|---|
| `credentials.get_encryption_key()` | `GET /v1/encryptionKey` | `EncryptionKey` | `teleonomy.credentials.v1.CredentialService.GetEncryptionKey` |
| `auth.exchange_login_code(body: ExchangeLoginCodeRequest)` | `POST /v1/loginCodes:exchangeLoginCode` | `ExchangeLoginCodeResponse` | `teleonomy.directory.v1.AuthService.ExchangeLoginCode` |
| `auth.get_me()` | `GET /v1/me` | `Me` | `teleonomy.directory.v1.AuthService.GetMe` |
| `auth.sign_out()` | `POST /v1/me:signOut` | `SignOutResponse` | `teleonomy.directory.v1.AuthService.SignOut` |
| `organizations.list(*, page_size=None, page_token=None)` | `GET /v1/organizations` | `ListOrganizationsResponse` | `teleonomy.directory.v1.OrganizationService.ListOrganizations` |
| `organizations.list_items(*, page_size=None)` | Paginated helper | Iterator of organizations | |
| `organizations.list_all(*, page_size=None)` | Paginated helper | List of all organizations | |
| `organizations.create(body: Organization)` | `POST /v1/organizations` | `Organization` | `teleonomy.directory.v1.OrganizationService.CreateOrganization` |
| `organizations.get(organization)` | `GET /v1/organizations/{organization}` | `Organization` | `teleonomy.directory.v1.OrganizationService.GetOrganization` |
| `billing.get(organization)` | `GET /v1/organizations/{organization}/billing` | `Billing` | `teleonomy.billing.v1.BillingService.GetBilling` |
| `billing.confirm_checkout(organization)` | `POST /v1/organizations/{organization}/billing:confirmCheckout` | `Billing` | `teleonomy.billing.v1.BillingService.ConfirmCheckout` |
| `billing.end_trial(organization)` | `POST /v1/organizations/{organization}/billing:endTrial` | `Billing` | `teleonomy.billing.v1.BillingService.EndTrial` |
| `billing.open_portal(organization)` | `POST /v1/organizations/{organization}/billing:openPortal` | `OpenPortalResponse` | `teleonomy.billing.v1.BillingService.OpenPortal` |
| `billing.start_checkout(organization, body: StartCheckoutRequest)` | `POST /v1/organizations/{organization}/billing:startCheckout` | `StartCheckoutResponse` | `teleonomy.billing.v1.BillingService.StartCheckout` |
| `projects.get_project_deletion(organization, operation)` | `GET /v1/organizations/{organization}/operations/{operation}` | `Operation` | `teleonomy.directory.v1.ProjectService.GetProjectDeletion` |
| `projects.list(organization, *, page_size=None, page_token=None)` | `GET /v1/organizations/{organization}/projects` | `ListProjectsResponse` | `teleonomy.directory.v1.ProjectService.ListProjects` |
| `projects.list_items(organization, *, page_size=None)` | Paginated helper | Iterator of projects | |
| `projects.list_all(organization, *, page_size=None)` | Paginated helper | List of all projects | |
| `tokens.list(organization, *, page_size=None, page_token=None)` | `GET /v1/organizations/{organization}/tokens` | `ListTokensResponse` | `teleonomy.directory.v1.TokenService.ListTokens` |
| `tokens.list_items(organization, *, page_size=None)` | Paginated helper | Iterator of tokens | |
| `tokens.list_all(organization, *, page_size=None)` | Paginated helper | List of all tokens | |
| `tokens.create(organization, body: Token)` | `POST /v1/organizations/{organization}/tokens` | `Token` | `teleonomy.directory.v1.TokenService.CreateToken` |
| `tokens.get(organization, token)` | `GET /v1/organizations/{organization}/tokens/{token}` | `Token` | `teleonomy.directory.v1.TokenService.GetToken` |
| `tokens.revoke(organization, token)` | `POST /v1/organizations/{organization}/tokens/{token}:revoke` | `Token` | `teleonomy.directory.v1.TokenService.RevokeToken` |
| `usage.query_organization_usage(organization, *, start_time=None, end_time=None, group_by=None)` | `GET /v1/organizations/{organization}:queryUsage` | `QueryOrganizationUsageResponse` | `teleonomy.compute.v1.UsageService.QueryOrganizationUsage` |
| `projects.create(body: Project)` | `POST /v1/projects` | `Project` | `teleonomy.directory.v1.ProjectService.CreateProject` |
| `projects.get(project)` | `GET /v1/projects/{project}` | `Project` | `teleonomy.directory.v1.ProjectService.GetProject` |
| `projects.delete(project, *, force=None, request_id=None)` | `DELETE /v1/projects/{project}` | `Operation` | `teleonomy.directory.v1.ProjectService.DeleteProject` |
| `credentials.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/credentials` | `ListCredentialsResponse` | `teleonomy.credentials.v1.CredentialService.ListCredentials` |
| `credentials.list_items(project, *, page_size=None)` | Paginated helper | Iterator of credentials | |
| `credentials.list_all(project, *, page_size=None)` | Paginated helper | List of all credentials | |
| `credentials.create(project, body: Credential)` | `POST /v1/projects/{project}/credentials` | `Credential` | `teleonomy.credentials.v1.CredentialService.CreateCredential` |
| `credentials.get(project, credential)` | `GET /v1/projects/{project}/credentials/{credential}` | `Credential` | `teleonomy.credentials.v1.CredentialService.GetCredential` |
| `credentials.update(project, credential, body: Credential, *, update_mask=None)` | `PATCH /v1/projects/{project}/credentials/{credential}` | `Credential` | `teleonomy.credentials.v1.CredentialService.UpdateCredential` |
| `credentials.list_events(project, credential, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/credentials/{credential}/events` | `ListEventsResponse` | `teleonomy.credentials.v1.CredentialService.ListEvents` |
| `credentials.list_events_items(project, credential, *, page_size=None)` | Paginated helper | Iterator of events | |
| `credentials.list_events_all(project, credential, *, page_size=None)` | Paginated helper | List of all events | |
| `credentials.get_oauth_client(project, credential)` | `GET /v1/projects/{project}/credentials/{credential}/oauthClient` | `OauthClient` | `teleonomy.credentials.v1.CredentialService.GetOauthClient` |
| `credentials.update_oauth_client(project, credential, body: OauthClient, *, update_mask=None)` | `PATCH /v1/projects/{project}/credentials/{credential}/oauthClient` | `OauthClient` | `teleonomy.credentials.v1.CredentialService.UpdateOauthClient` |
| `credentials.get_oauth_flow(project, credential, oauth_flow)` | `GET /v1/projects/{project}/credentials/{credential}/oauthFlows/{oauthFlow}` | `OauthFlow` | `teleonomy.credentials.v1.CredentialService.GetOauthFlow` |
| `credentials.get_oauth_status(project, credential)` | `GET /v1/projects/{project}/credentials/{credential}/oauthStatus` | `OauthStatus` | `teleonomy.credentials.v1.CredentialService.GetOauthStatus` |
| `credentials.list_versions(project, credential, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/credentials/{credential}/versions` | `ListVersionsResponse` | `teleonomy.credentials.v1.CredentialService.ListVersions` |
| `credentials.list_versions_items(project, credential, *, page_size=None)` | Paginated helper | Iterator of versions | |
| `credentials.list_versions_all(project, credential, *, page_size=None)` | Paginated helper | List of all versions | |
| `credentials.get_version(project, credential, version)` | `GET /v1/projects/{project}/credentials/{credential}/versions/{version}` | `Version` | `teleonomy.credentials.v1.CredentialService.GetVersion` |
| `credentials.disable_version(project, credential, version)` | `POST /v1/projects/{project}/credentials/{credential}/versions/{version}:disable` | `Version` | `teleonomy.credentials.v1.CredentialService.DisableVersion` |
| `credentials.add_version(project, credential, body: AddVersionRequest)` | `POST /v1/projects/{project}/credentials/{credential}:addVersion` | `Version` | `teleonomy.credentials.v1.CredentialService.AddVersion` |
| `credentials.disconnect_credential(project, credential)` | `POST /v1/projects/{project}/credentials/{credential}:disconnect` | `Credential` | `teleonomy.credentials.v1.CredentialService.DisconnectCredential` |
| `credentials.use_version(project, credential, body: UseVersionRequest)` | `POST /v1/projects/{project}/credentials/{credential}:useVersion` | `Credential` | `teleonomy.credentials.v1.CredentialService.UseVersion` |
| `environment_variables.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/environmentVariables` | `ListEnvironmentVariablesResponse` | `teleonomy.compute.v1.EnvironmentVariableService.ListEnvironmentVariables` |
| `environment_variables.list_items(project, *, page_size=None)` | Paginated helper | Iterator of environmentVariables | |
| `environment_variables.list_all(project, *, page_size=None)` | Paginated helper | List of all environmentVariables | |
| `environment_variables.create(project, body: EnvironmentVariable)` | `POST /v1/projects/{project}/environmentVariables` | `EnvironmentVariable` | `teleonomy.compute.v1.EnvironmentVariableService.CreateEnvironmentVariable` |
| `environment_variables.get(project, environment_variable)` | `GET /v1/projects/{project}/environmentVariables/{environmentVariable}` | `EnvironmentVariable` | `teleonomy.compute.v1.EnvironmentVariableService.GetEnvironmentVariable` |
| `environment_variables.delete(project, environment_variable)` | `DELETE /v1/projects/{project}/environmentVariables/{environmentVariable}` | `Empty` | `teleonomy.compute.v1.EnvironmentVariableService.DeleteEnvironmentVariable` |
| `environment_variables.update(project, environment_variable, body: EnvironmentVariable, *, update_mask=None)` | `PATCH /v1/projects/{project}/environmentVariables/{environmentVariable}` | `EnvironmentVariable` | `teleonomy.compute.v1.EnvironmentVariableService.UpdateEnvironmentVariable` |
| `functions.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/functions` | `ListFunctionsResponse` | `teleonomy.functions.v1.FunctionsService.ListFunctions` (alpha) |
| `functions.list_items(project, *, page_size=None)` | Paginated helper | Iterator of functions | |
| `functions.list_all(project, *, page_size=None)` | Paginated helper | List of all functions | |
| `functions.create(project, body: Function)` | `POST /v1/projects/{project}/functions` | `Function` | `teleonomy.functions.v1.FunctionsService.CreateFunction` (alpha) |
| `functions.get(project, function)` | `GET /v1/projects/{project}/functions/{function}` | `Function` | `teleonomy.functions.v1.FunctionsService.GetFunction` (alpha) |
| `functions.delete(project, function)` | `DELETE /v1/projects/{project}/functions/{function}` | `Empty` | `teleonomy.functions.v1.FunctionsService.DeleteFunction` (alpha) |
| `functions.update(project, function, body: Function, *, update_mask=None)` | `PATCH /v1/projects/{project}/functions/{function}` | `Function` | `teleonomy.functions.v1.FunctionsService.UpdateFunction` (alpha) |
| `functions.list_runs(project, function, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/functions/{function}/runs` | `ListRunsResponse` | `teleonomy.functions.v1.FunctionsService.ListRuns` (alpha) |
| `functions.list_runs_items(project, function, *, page_size=None)` | Paginated helper | Iterator of runs | |
| `functions.list_runs_all(project, function, *, page_size=None)` | Paginated helper | List of all runs | |
| `functions.get_run(project, function, run)` | `GET /v1/projects/{project}/functions/{function}/runs/{run}` | `Run` | `teleonomy.functions.v1.FunctionsService.GetRun` (alpha) |
| `functions.wait_run(project, function, run, body: WaitRunRequest)` | `POST /v1/projects/{project}/functions/{function}/runs/{run}:wait` | `Run` | `teleonomy.functions.v1.FunctionsService.WaitRun` (alpha) |
| `functions.call(project, function, body: CallFunctionRequest)` | `POST /v1/projects/{project}/functions/{function}:call` | `Run` | `teleonomy.functions.v1.FunctionsService.CallFunction` (alpha) |
| `functions.invoke(project, function, body: InvokeFunctionRequest)` | `POST /v1/projects/{project}/functions/{function}:invoke` | `Run` | `teleonomy.functions.v1.FunctionsService.InvokeFunction` (alpha) |
| `identities.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/identities` | `ListIdentitiesResponse` | `teleonomy.directory.v1.ProjectIdentityService.ListIdentities` |
| `identities.list_items(project, *, page_size=None)` | Paginated helper | Iterator of identities | |
| `identities.list_all(project, *, page_size=None)` | Paginated helper | List of all identities | |
| `identities.create(project, body: AccessIdentity)` | `POST /v1/projects/{project}/identities` | `AccessIdentity` | `teleonomy.identities.v1.IdentityService.CreateIdentity` |
| `identities.get(project, identity)` | `GET /v1/projects/{project}/identities/{identity}` | `Identity` | `teleonomy.directory.v1.ProjectIdentityService.GetIdentity` |
| `identities.delete(project, identity)` | `DELETE /v1/projects/{project}/identities/{identity}` | `Empty` | `teleonomy.directory.v1.ProjectIdentityService.DeleteIdentity` |
| `identities.get_access(project, identity)` | `GET /v1/projects/{project}/identities/{identity}/access` | `Access` | `teleonomy.identities.v1.IdentityService.GetAccess` |
| `identities.update_access(project, identity, body: Access, *, update_mask=None)` | `PATCH /v1/projects/{project}/identities/{identity}/access` | `Access` | `teleonomy.identities.v1.IdentityService.UpdateAccess` |
| `identities.disable_identity(project, identity)` | `POST /v1/projects/{project}/identities/{identity}:disable` | `AccessIdentity` | `teleonomy.identities.v1.IdentityService.DisableIdentity` |
| `machines.list(project, *, page_size=None, page_token=None, show_deleted=None)` | `GET /v1/projects/{project}/machines` | `ListMachinesResponse` | `teleonomy.compute.v1.MachineService.ListMachines` |
| `machines.list_items(project, *, page_size=None, show_deleted=None)` | Paginated helper | Iterator of machines | |
| `machines.list_all(project, *, page_size=None, show_deleted=None)` | Paginated helper | List of all machines | |
| `machines.create(project, body: Machine)` | `POST /v1/projects/{project}/machines` | `Machine` | `teleonomy.compute.v1.MachineService.CreateMachine` |
| `machines.get(project, machine)` | `GET /v1/projects/{project}/machines/{machine}` | `Machine` | `teleonomy.compute.v1.MachineService.GetMachine` |
| `machines.delete(project, machine)` | `DELETE /v1/projects/{project}/machines/{machine}` | `Machine` | `teleonomy.compute.v1.MachineService.DeleteMachine` |
| `machines.update(project, machine, body: Machine, *, update_mask=None)` | `PATCH /v1/projects/{project}/machines/{machine}` | `Machine` | `teleonomy.compute.v1.MachineService.UpdateMachine` |
| `agent_config.get(project, machine)` | `GET /v1/projects/{project}/machines/{machine}/agentConfig` | `AgentConfig` | `teleonomy.agents.v1.AgentConfigService.GetAgentConfig` (alpha) |
| `agent_config.update(project, machine, body: AgentConfig, *, update_mask=None)` | `PATCH /v1/projects/{project}/machines/{machine}/agentConfig` | `AgentConfig` | `teleonomy.agents.v1.AgentConfigService.UpdateAgentConfig` (alpha) |
| `machines.list_machine_files(project, machine, *, folder=None, page_size=None, page_token=None)` | `GET /v1/projects/{project}/machines/{machine}/files` | `ListMachineFilesResponse` | `teleonomy.compute.v1.MachineService.ListMachineFiles` |
| `machines.list_machine_files_items(project, machine, *, folder=None, page_size=None)` | Paginated helper | Iterator of machineFiles | |
| `machines.list_machine_files_all(project, machine, *, folder=None, page_size=None)` | Paginated helper | List of all machineFiles | |
| `machines.list_processes(project, machine)` | `GET /v1/projects/{project}/machines/{machine}/processes` | `ListProcessesResponse` | `teleonomy.compute.v1.MachineService.ListProcesses` |
| `sessions.list(project, machine, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/machines/{machine}/sessions` | `ListSessionsResponse` | `teleonomy.sessions.v1.SessionService.ListSessions` |
| `sessions.list_items(project, machine, *, page_size=None)` | Paginated helper | Iterator of sessions | |
| `sessions.list_all(project, machine, *, page_size=None)` | Paginated helper | List of all sessions | |
| `sessions.get(project, machine, session)` | `GET /v1/projects/{project}/machines/{machine}/sessions/{session}` | `Session` | `teleonomy.sessions.v1.SessionService.GetSession` |
| `sessions.update(project, machine, session, body: Session, *, update_mask=None)` | `PATCH /v1/projects/{project}/machines/{machine}/sessions/{session}` | `Session` | `teleonomy.sessions.v1.SessionService.UpdateSession` |
| `sessions.list_records(project, machine, session, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/machines/{machine}/sessions/{session}/records` | `ListRecordsResponse` | `teleonomy.sessions.v1.SessionService.ListRecords` |
| `sessions.list_records_items(project, machine, session, *, page_size=None)` | Paginated helper | Iterator of records | |
| `sessions.list_records_all(project, machine, session, *, page_size=None)` | Paginated helper | List of all records | |
| `sessions.get_record(project, machine, session, record)` | `GET /v1/projects/{project}/machines/{machine}/sessions/{session}/records/{record}` | `Record` | `teleonomy.sessions.v1.SessionService.GetRecord` |
| `sessions.list_turns(project, machine, session, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/machines/{machine}/sessions/{session}/turns` | `ListTurnsResponse` | `teleonomy.sessions.v1.SessionService.ListTurns` |
| `sessions.list_turns_items(project, machine, session, *, page_size=None)` | Paginated helper | Iterator of turns | |
| `sessions.list_turns_all(project, machine, session, *, page_size=None)` | Paginated helper | List of all turns | |
| `sessions.get_turn(project, machine, session, turn)` | `GET /v1/projects/{project}/machines/{machine}/sessions/{session}/turns/{turn}` | `Turn` | `teleonomy.sessions.v1.SessionService.GetTurn` |
| `sessions.cancel_turn(project, machine, session, body: CancelTurnRequest)` | `POST /v1/projects/{project}/machines/{machine}/sessions/{session}:cancelTurn` | `CancelTurnResponse` | `teleonomy.sessions.v1.SessionService.CancelTurn` |
| `sessions.take_session(project, machine, session)` | `POST /v1/projects/{project}/machines/{machine}/sessions/{session}:take` | `Session` | `teleonomy.sessions.v1.SessionService.TakeSession` |
| `sessions.send_message(project, machine, body: SendMessageRequest)` | `POST /v1/projects/{project}/machines/{machine}/sessions:sendMessage` | `SendMessageResponse` | `teleonomy.sessions.v1.SessionService.SendMessage` |
| `machines.add_machine_folder(project, machine, body: AddMachineFolderRequest)` | `POST /v1/projects/{project}/machines/{machine}:addFolder` | `AddMachineFolderResponse` | `teleonomy.compute.v1.MachineService.AddMachineFolder` |
| `machines.attach_volume(project, machine, body: AttachVolumeRequest)` | `POST /v1/projects/{project}/machines/{machine}:attachVolume` | `Machine` | `teleonomy.compute.v1.MachineService.AttachVolume` |
| `machines.detach_volume(project, machine, body: DetachVolumeRequest)` | `POST /v1/projects/{project}/machines/{machine}:detachVolume` | `Machine` | `teleonomy.compute.v1.MachineService.DetachVolume` |
| `machines.download_machine_file(project, machine, *, path)` | `GET /v1/projects/{project}/machines/{machine}:downloadFile` | `DownloadMachineFileResponse` | `teleonomy.compute.v1.MachineService.DownloadMachineFile` |
| `machines.expunge(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:expunge` | `Empty` | `teleonomy.compute.v1.MachineService.ExpungeMachine` |
| `machines.generate_tunnel_ticket(project, machine, body: GenerateTunnelTicketRequest)` | `POST /v1/projects/{project}/machines/{machine}:generateTunnelTicket` | `GenerateTunnelTicketResponse` | `teleonomy.compute.v1.MachineService.GenerateTunnelTicket` |
| `machines.query_machine_usage(project, machine, *, window=None)` | `GET /v1/projects/{project}/machines/{machine}:queryUsage` | `QueryMachineUsageResponse` | `teleonomy.compute.v1.MachineService.QueryMachineUsage` |
| `machines.remove_machine_file(project, machine, body: RemoveMachineFileRequest)` | `POST /v1/projects/{project}/machines/{machine}:removeFile` | `RemoveMachineFileResponse` | `teleonomy.compute.v1.MachineService.RemoveMachineFile` |
| `machines.start(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:start` | `Machine` | `teleonomy.compute.v1.MachineService.StartMachine` |
| `machines.stop(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:stop` | `Machine` | `teleonomy.compute.v1.MachineService.StopMachine` |
| `machines.suspend(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:suspend` | `Machine` | `teleonomy.compute.v1.MachineService.SuspendMachine` |
| `machines.undelete(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:undelete` | `Machine` | `teleonomy.compute.v1.MachineService.UndeleteMachine` |
| `machines.wake(project, machine)` | `POST /v1/projects/{project}/machines/{machine}:wake` | `Machine` | `teleonomy.compute.v1.MachineService.WakeMachine` |
| `machines.write_machine_file(project, machine, body: WriteMachineFileRequest)` | `POST /v1/projects/{project}/machines/{machine}:writeFile` | `WriteMachineFileResponse` | `teleonomy.compute.v1.MachineService.WriteMachineFile` |
| `network_policy.get(project)` | `GET /v1/projects/{project}/networkPolicy` | `NetworkPolicy` | `teleonomy.network.v1.NetworkPolicyService.GetNetworkPolicy` |
| `network_policy.update(project, body: NetworkPolicy, *, update_mask=None)` | `PATCH /v1/projects/{project}/networkPolicy` | `NetworkPolicy` | `teleonomy.network.v1.NetworkPolicyService.UpdateNetworkPolicy` |
| `network_policy.validate_network_policy(project, body: ValidateNetworkPolicyRequest)` | `POST /v1/projects/{project}/networkPolicy:validate` | `ValidateNetworkPolicyResponse` | `teleonomy.network.v1.NetworkPolicyService.ValidateNetworkPolicy` |
| `skills.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/skills` | `ListSkillsResponse` | `teleonomy.agents.v1.SkillService.ListSkills` (alpha) |
| `skills.list_items(project, *, page_size=None)` | Paginated helper | Iterator of skills | |
| `skills.list_all(project, *, page_size=None)` | Paginated helper | List of all skills | |
| `skills.create(project, body: Skill, *, skill_id=None)` | `POST /v1/projects/{project}/skills` | `Skill` | `teleonomy.agents.v1.SkillService.CreateSkill` (alpha) |
| `skills.get(project, skill)` | `GET /v1/projects/{project}/skills/{skill}` | `Skill` | `teleonomy.agents.v1.SkillService.GetSkill` (alpha) |
| `skills.delete(project, skill)` | `DELETE /v1/projects/{project}/skills/{skill}` | `Empty` | `teleonomy.agents.v1.SkillService.DeleteSkill` (alpha) |
| `skills.update(project, skill, body: Skill, *, update_mask=None)` | `PATCH /v1/projects/{project}/skills/{skill}` | `Skill` | `teleonomy.agents.v1.SkillService.UpdateSkill` (alpha) |
| `skills.list_skill_revisions(project, skill, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/skills/{skill}/revisions` | `ListSkillRevisionsResponse` | `teleonomy.agents.v1.SkillService.ListSkillRevisions` (alpha) |
| `skills.list_skill_revisions_items(project, skill, *, page_size=None)` | Paginated helper | Iterator of skillRevisions | |
| `skills.list_skill_revisions_all(project, skill, *, page_size=None)` | Paginated helper | List of all skillRevisions | |
| `skills.get_skill_revision(project, skill, revision, *, view=None)` | `GET /v1/projects/{project}/skills/{skill}/revisions/{revision}` | `SkillRevision` | `teleonomy.agents.v1.SkillService.GetSkillRevision` (alpha) |
| `ssh_keys.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/sshKeys` | `ListSshKeysResponse` | `teleonomy.compute.v1.SshKeyService.ListSshKeys` |
| `ssh_keys.list_items(project, *, page_size=None)` | Paginated helper | Iterator of sshKeys | |
| `ssh_keys.list_all(project, *, page_size=None)` | Paginated helper | List of all sshKeys | |
| `ssh_keys.create(project, body: SshKey)` | `POST /v1/projects/{project}/sshKeys` | `SshKey` | `teleonomy.compute.v1.SshKeyService.CreateSshKey` |
| `ssh_keys.get(project, ssh_key)` | `GET /v1/projects/{project}/sshKeys/{sshKey}` | `SshKey` | `teleonomy.compute.v1.SshKeyService.GetSshKey` |
| `ssh_keys.delete(project, ssh_key)` | `DELETE /v1/projects/{project}/sshKeys/{sshKey}` | `Empty` | `teleonomy.compute.v1.SshKeyService.DeleteSshKey` |
| `volumes.list(project, *, page_size=None, page_token=None)` | `GET /v1/projects/{project}/volumes` | `ListVolumesResponse` | `teleonomy.compute.v1.VolumeService.ListVolumes` |
| `volumes.list_items(project, *, page_size=None)` | Paginated helper | Iterator of volumes | |
| `volumes.list_all(project, *, page_size=None)` | Paginated helper | List of all volumes | |
| `volumes.create(project, body: Volume)` | `POST /v1/projects/{project}/volumes` | `Volume` | `teleonomy.compute.v1.VolumeService.CreateVolume` |
| `volumes.get(project, volume)` | `GET /v1/projects/{project}/volumes/{volume}` | `Volume` | `teleonomy.compute.v1.VolumeService.GetVolume` |
| `volumes.delete(project, volume)` | `DELETE /v1/projects/{project}/volumes/{volume}` | `Empty` | `teleonomy.compute.v1.VolumeService.DeleteVolume` |
| `volumes.update(project, volume, body: Volume, *, update_mask=None)` | `PATCH /v1/projects/{project}/volumes/{volume}` | `Volume` | `teleonomy.compute.v1.VolumeService.UpdateVolume` |
| `volumes.list_files(project, volume, *, folder=None, page_size=None, page_token=None)` | `GET /v1/projects/{project}/volumes/{volume}/files` | `ListFilesResponse` | `teleonomy.compute.v1.VolumeService.ListFiles` |
| `volumes.list_files_items(project, volume, *, folder=None, page_size=None)` | Paginated helper | Iterator of files | |
| `volumes.list_files_all(project, volume, *, folder=None, page_size=None)` | Paginated helper | List of all files | |
| `volumes.add_folder(project, volume, body: AddFolderRequest)` | `POST /v1/projects/{project}/volumes/{volume}:addFolder` | `AddFolderResponse` | `teleonomy.compute.v1.VolumeService.AddFolder` |
| `volumes.generate_file_uri(project, volume, body: GenerateFileUriRequest)` | `POST /v1/projects/{project}/volumes/{volume}:generateFileUri` | `GenerateFileUriResponse` | `teleonomy.compute.v1.VolumeService.GenerateFileUri` |
| `volumes.remove_file(project, volume, body: RemoveFileRequest)` | `POST /v1/projects/{project}/volumes/{volume}:removeFile` | `RemoveFileResponse` | `teleonomy.compute.v1.VolumeService.RemoveFile` |
| `projects.preview_project_deletion(project)` | `GET /v1/projects/{project}:previewDelete` | `PreviewProjectDeletionResponse` | `teleonomy.directory.v1.ProjectService.PreviewProjectDeletion` |
| `usage.query_project_usage(project, *, start_time=None, end_time=None, group_by=None)` | `GET /v1/projects/{project}:queryUsage` | `QueryProjectUsageResponse` | `teleonomy.compute.v1.UsageService.QueryProjectUsage` |
| `providers.list(*, page_size=None, page_token=None, filter=None)` | `GET /v1/providers` | `ListProvidersResponse` | `teleonomy.credentials.v1.ProviderService.ListProviders` |
| `providers.list_items(*, page_size=None, filter=None)` | Paginated helper | Iterator of providers | |
| `providers.list_all(*, page_size=None, filter=None)` | Paginated helper | List of all providers | |
