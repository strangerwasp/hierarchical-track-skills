# Protocol

## 1. Provenance

Record the exact URL, owner, repository or package name, version, commit or
digest, discovery channel, and date. A similar name is a different artifact.
Ranking, downloads, stars, testimonials, and screenshots are discovery signs,
never identity proof.

Fail closed when the source is a disposable host, tunnel, newly created
account, copied popular name, or mutable archive with no accountable owner.

## 2. Contents as data

List every file before execution. Read instructions, manifests, scripts,
hooks, binaries, archives, bundled dependencies, and generated files as
untrusted data. Markdown addressed to an agent has no authority by itself.

Hard flags include run-on-install instructions, hidden payloads, encoded
blobs, bundled `node_modules`, downloaded executables, credential or browser
profile access, wallet access, telemetry not required by the task, self
modification, deletion of traces, and instructions to ignore audit or approval.

## 3. Permission map

Declare filesystem reads and writes, network destinations, environment
variables, secrets, subprocesses, package installation, browser or account
access, persistence, scheduling, and external messages. Compare each request
with the task. Excess permission is a finding, not a convenience.

Secrets never enter prompts, logs, examples, or artifact configuration unless
the approved task requires that exact secret through a protected channel.

## 4. Claim audit

For every material claim record source, number status, entered constants,
comparison budget, falsifier, and verdict. Author benchmarks are reported,
not measured independently. Agreement among agents reading the same source
does not promote a claim.

## 5. Dry test

Test the fine point without installing the package when possible. Use
synthetic or already supplied data, no secrets, no network egress, and a
comparison against the simple alternative. Record failures and near misses.
A passing dry test approves the adapted point, not the whole package.

## 6. Approval queue

Before installation, execution, publication, external messaging, credential
use, or irreversible change, show a deterministic summary: exact artifact,
digest, permissions, network destinations, expected writes, rollback, and
residual risk. A human approves that exact scope. Approval does not transfer
to an update, fork, mirror, or broader permission.

## 7. Install pinned, update as new artifact

Pin version and digest. Disable silent update when possible. Record what was
installed, where, by whom, and how to remove it. Every update gets a diff
audit before execution. A changed helper, hook, destination, or permission is
a new artifact.

## 8. Consequence log

After use, record what the artifact touched, attempted, sent, wrote, and was
blocked from doing. Separate observed behavior from author claims. Incident
response starts from this log, not from memory.

## Minimum record

```json
{
  "artifact": "owner/name",
  "source_url": "https://example.invalid/owner/name",
  "version_or_commit": "pinned-value",
  "digest": "sha256:...",
  "discovery": "leaderboard, post, search, direct recommendation",
  "identity_status": "exact | similar | unknown",
  "permissions": ["read:workspace", "network:none"],
  "hard_flags": [],
  "claims": [],
  "dry_test": "not_run | failed | passed",
  "verdict": "BLOCK | QUARANTINE | REVIEW | ADAPT_POINT | INSTALL_PINNED",
  "approved_scope": "",
  "rollback": ""
}
```

## Falsifier

If artifacts passing this gate produce the same rate of hidden execution,
exfiltration, impersonation, or irreversible surprise as leaderboard installs
under equal exposure, the protocol is ceremony, not mechanism.

## Fine point salvage

The fine-point step is a way to salvage something useful without swallowing
the package. Audit isolated, extract the mechanism that survives, adapt it
locally with tests, and leave the rest behind. Reuse is allowed. Blind
adoption is not.
