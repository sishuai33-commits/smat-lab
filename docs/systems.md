# System lineage: what changed, and which claims it supports

This document separates three implementations and a new teaching artifact. The version numbers below belong to different lines. **The artifact version is not the team runtime version.** See [evidence](evidence.md) for measurement definitions.

## 1. Coordinator-led engineering

The initial design addressed a practical problem: parallel workers could overwrite each other's changes, lose useful partial results or accidentally verify the wrong tree. A coordinator chose independent hypotheses and write boundaries, then integrated reviewed commits into an isolated branch. The source workspace was not the target of an experiment.

| Stage | Design change | Remaining limitation |
|---|---|---|
| P1–P2 prototypes | Persistent workspaces, shared claims and failed attempts | Board entries and terminal receipts did not always have the same evidentiary strength |
| P4 contract hardening | Tie the target, revision and branch to final verification; stop on ambiguous state | Passing contract tests says little about solving an unfamiliar task |
| Lightweight v1.2 | Serialized board updates, ownership, verified facts, explicit handoff | A coordinator still owns decomposition; multiple workers may duplicate the same mistake |
| Lightweight v1.3, after E5 | Triage, calibrated checks, early submission, independent follow-up when feasible and cost reporting | Not evaluated as a treatment in E5; initial triage still favors tasks with a pre-existing judge |

A branch result is not an integrated result. Even if each change passes in isolation, integration can alter package size, timing or behavior. The P3 branch figures are deliberately reported separately.

## 2. Peer experiments

A separate runtime exposed participation and information management to workers. A central service enforced common budgets, workspace boundaries and event recording. **Distributed decisions do not mean absence of centralized enforcement.** The following is an interface description, not an executable deployment recipe.

| Decision surface | Members could… | Evidence needed before crediting a benefit |
|---|---|---|
| Participation | Recruit with fresh or inherited context, wait, wake or retire | A later change to a hypothesis, implementation or verified result, not just a new member |
| Shared state | Post findings, mark counterexamples and supersede claims | A reproducible observation and a versioned dependency in a later decision |
| Integration | Submit a revision and synchronize against the accepted tree | A clean, independent check of the merged revision |
| Alternative search | Preserve candidates, compare explicit objectives, fetch and promote a variant | Survival of the improvement on the integrated tree and a new terminal test |
| Budget | Admit work against one shared allowance | Reconciled realized cost including unsuccessful calls; reservations alone are not charges |

The implementation case E4 tested changes to the peer machinery. The E5 comparison used a later peer policy supporting alternative candidates and fresh-context challenges. Its two recruits nevertheless inherited the opening context. No explicit alternative was proposed. This distinguishes API availability from observed organization.

## 3. Assigned discovery exercise

E6 did not simply reuse the E5 policy. Roles were assigned across model families. Four initial questions branched into retries and smaller inspections. Three second-round roles then assessed and synthesized the evidence concurrently. A subsequent editorial pass inspected the outputs and separate probes. A parallel draft used an invalid measurement even though another participant rejected it. This motivated a design question: can we keep exploration parallel without allowing stale recommendations to survive?

## 4. Offline reference package

The [public module](../smat_lab/core.py) is a small, separately written reference for selected policies, not a hosted service or an export of the historical runner. It never spawns workers, reads credentials, invokes a model or merges code. Its synthetic examples deliberately decouple policy semantics from network and provider behavior.

- **Plateau:** a valid failed observation begins a streak at one. Improvement by at least the configured delta begins a new streak. Alerts fire at positive multiples of the limit. A pass clears one branch. Invalid or cached observations do not count. An alert does not establish that a route is exhausted.
- **Frontier:** every candidate must provide exactly the same set of finite, higher-is-better utilities. One candidate dominates another only if it is at least as good on all axes and strictly better on one. Equal or incomparable trade-offs survive. Unlike legacy fallback logic, this public version rejects partially overlapping schemas. A caller must enforce hard eligibility conditions separately.
- **Evidence board (new proposal):** a draft pins each claim revision. A verdict requires an observation reference and a matching expected revision. A draft is eligible only when every dependency is still at its pinned revision and supported. This is an in-memory illustration, not a concurrency-safe datastore, provenance verifier or autonomous truth judge.
- **Synthetic probes:** interleaved event streams exercise a faulty backlog proxy. Three timestamps test whether the returned evidence supports a count. These examples prove only that such counterexamples exist.

A future public runner would need redistributable tasks, a model-free integration test, explicit resource and execution permissions, clean-room configuration, least-privilege isolation and independent publication review. None of those engineering steps substitutes for the [next causal comparison](protocol.md).
