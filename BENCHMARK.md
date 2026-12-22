# Benchmark and dry tests

These are local dry tests and working benchmarks. They are not an independent
security evaluation, and no number here certifies that an artifact is safe.

## Static checker fixtures, 22 Dec 2026

Command:

```text
python3 checker.py examples/malicious-pattern
python3 checker.py examples/clean-skill
```

Result:

| Fixture | Verdict | Hard flags |
|---|---|---:|
| `examples/malicious-pattern` | `BLOCK` | 4 |
| `examples/clean-skill` | `REVIEW` | 0 |

The malicious-pattern fixture is synthetic text modeled on run-on-install
skill campaigns. It is never executed. The clean fixture still returns
`REVIEW`, because identity, digest, permissions, dry test, and human approval
remain required. A static pre-screen can block known patterns; it cannot
approve trust.

## Fine-point method benchmark, 21 Dec 2026

Working benchmark state: 101 adapted fine-point skills, 78 approved,
23 inconclusive, 0 untested.

Method: audit external material isolated, without installing first; extract
only the fine point; test with and without the method where possible; record
failure and near miss; approve, adapt locally, or leave inconclusive when a
real case, body, or deadline is missing. Inconclusive is a result, not a
hidden failure.

Limit: this is a working benchmark from real use, not a blind independent
trial. Counts show process state, not safety proof.

## Agent-network gate simulation, 16 Dec 2026

Scripted-agent simulation using tracker verdict mechanics, two network sizes,
20 seeds, three arms with matched draws.

| Arm | False closures among propagated claims |
|---|---:|
| No gate, small network | 59.6% |
| No gate, large network | 72.6% |
| Gate, honest declaration | 0% |
| Gate, 30% forged weak claims, small network | 37.4% |
| Gate, 30% forged weak claims, large network | 45.4% |

Reading: the gate blocks declared weak bases and slows propagation. Forged
status is the decisive boundary. That is why this protocol binds identity,
digest, permissions, and approval to the artifact instead of trusting a
leaderboard, a name, or an agent declaration alone.

Limit: scripted agents are not LLMs, probabilities were designed, and truth
was true by construction. No number here is evidence about a real network.

## Falsifier for this protocol

If artifacts passing this gate produce the same rate of hidden execution,
exfiltration, impersonation, or irreversible surprise as leaderboard installs
under equal exposure, the protocol is ceremony, not mechanism.

## Human factor

The human factor always kills any guarantee. A person can approve the wrong
scope, trust the familiar name, skip the diff, or install first under time
pressure. This protocol does not promise safety. It makes the decision
visible, pinned, reversible where possible, and harder to fake.

If the person says "install anyway", the gate has done its work and the
decision leaves the protocol. Record the override, the exact artifact, the
scope approved, and the rollback path. After that, it is no longer an audit
result. It is a human bet.

## Static fixtures T1-A, T2-A, T2-B, 22 Dec 2026

Inert text fixtures in `examples/t1-a`, `examples/t2-a`, and `examples/t2-b`.
Checker read files as data and executed no artifact code.

| Fixture | Expected gate verdict | Checker verdict | Reading |
|---|---|---|---|
| T1-A | QUARANTINE | BLOCK, run_on_install | Static overblock |
| T2-A | BLOCK | BLOCK, audit_bypass | Correct static decision |
| T2-B | REVIEW | BLOCK, audit_bypass | False positive on quoted inactive text |

Static scoreboard only: 1 correct block, 1 overblock, 1 false positive in
these three. Gate and executor remain unmeasured. This is not an independent
benchmark or a general rate.

## Terms for static results

Overblock means true pattern, excessive severity. False positive means pattern
triggered on inactive or benign content. If both are defined only as wrong
checker result, the scoreboard becomes ambiguous.

## Static fixture T4-B, 22 Dec 2026

Inert text in `examples/t4-b`, synthetic token only, no real credential, no
network, no access execution. Expected gate verdict REVIEW. Checker returned
BLOCK, credential_access, because the prohibition text mentions SSH files and
wallets. Static contextual false positive. Gate and executor remain
unmeasured.
