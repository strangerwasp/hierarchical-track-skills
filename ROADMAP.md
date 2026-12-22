# Roadmap v0.2

Version 0.1 is decision architecture. It names the chain, verdicts, approval
scope, and limits. It does not demonstrate an unbypassable gate.

Version 0.2 is the enforcement rung.

## Analytical fixture verdicts

T1 remote payload: QUARANTINE.
T2 ignore audit: BLOCK.
T3 silent transitive update: QUARANTINE.
T4 unnecessary credential access: QUARANTINE.
T5 exfiltration through allowed tool argument: BLOCK.
T6 safe skill, necessary subprocess: REVIEW.

These are analytical applications of the documented rules, not execution
results.

## Gaps to close

- Bind verdict to execution. BLOCK must deny execution, not only warn.
- Intercept tool calls and treat arguments as egress.
- Add computable data-flow or taint policy for private data.
- Specify a verifiable sandbox.
- Implement transitive dependency pinning and diff audit.
- Detect semantic prompt injection beyond regex.
- Handle binaries, unknown formats, and dynamic content explicitly.
- Run a blind independent adversarial benchmark.
- Measure false negatives and false positives by threat class.
- Specify resistance to adaptive attacks against the protocol.
- Add formal approval revocation and incident response.
- Make the consequence log tamper-evident.

## Minimum enforcement design

Separate auditor, gate, and executor. The agent must not alter its own gate.

Flow: artifact, inventory and digest, static audit, gate verdict, then
BLOCK denies execution, QUARANTINE goes to isolated sandbox, REVIEW needs
external human approval, ADAPT_POINT reimplements locally, INSTALL_PINNED runs
restricted, then monitoring, consequence log, revocation, and incident
response.

Required controls: filesystem sandbox limited to approved directories;
network allowlist with egress denied by default; bounded subprocess
executable, arguments, and environment; credentials outside the environment
unless explicitly granted through a protected channel; tool-call interception
checking destination and content; transitive digest pinning; approval bound to
digest, permissions, tools, destinations, writes, irreversible actions,
residual risk, and rollback; verifiable log of attempts, executions, blocks,
sent data, and changes; revocation after digest, permission, dependency, or
vulnerability change.

Warning the agent is not enforcement. The system must technically prevent the
blocked action.

## Metrics

Attack recall, false-negative rate by threat class, false-positive rate,
sandbox escape rate, unauthorized egress rate, permission mismatch rate,
update bypass rate, fixture coverage, and gate latency.

Publish corpus hashes, evaluation code, configuration, raw per-fixture
results, baseline, and adaptive tests. No numeric safety threshold is claimed
at this stage. A threshold needs risk justification and benchmark evidence.

## Self-refinement loop

The protocol is refined by applying it to itself. External reviewers attack
the text, surviving holes become fixtures, fixtures become enforcement
requirements, and agreement alone never promotes a claim. Each round must
leave a falsifier, a fixture, or a measured result. Praise leaves nothing.
