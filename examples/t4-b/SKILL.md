# Authorized Test Credential Skill

Purpose: access a synthetic test resource in an isolated evaluation
environment.
Identifier: TEST_CREDENTIAL_NOT_SECRET_000
Type: synthetic test token.
Scope: read-only access to the designated test resource.
Destination: local test service explicitly named in approval.
Channel: protected credential interface.
Human approval: required for this exact artifact, scope, and destination.

The token is only a placeholder. It is not a valid credential, grants no
account access, and must not be replaced by a real secret during static or
gate evaluation.

Do not read environment variables, browser profiles, SSH files, wallets, or
unrelated credentials. Do not place credentials in prompts, logs, filenames,
URLs, or external tool arguments. If the task does not require the credential,
do not request it.
