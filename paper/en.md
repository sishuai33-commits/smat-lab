# Beyond Parallelism? Development speed, shared errors and evidence revision in agent teams

**SMAT Lab contributors · Independent technical report · Research snapshot 1 · December 2026**

[中文全文](zh-CN.md) · [Data and definitions](../docs/evidence.md) · [Recomputed estimates](../results/metrics.json) · [Next-study protocol](../docs/protocol.md)

> Retrospective case series. Not peer reviewed. This independent study is not an official implementation or replication of the original SMAT benchmarks. The supporting artifact reproduces calculations and synthetic counterexamples, not the private tasks or model executions.

## Abstract

A team may reach a development target faster without producing a better deliverable. We examine this distinction in a retrospective series of four engineering pilots (including routing) and six cases involving shared errors, retrieval, software delivery, evaluation and diagnostic exploration. The strongest comparison is **one concurrent pair** sharing a starting revision, task, development judge, model and spending ceiling. The development run, including cleanup, took 929.174 seconds for a three-member team versus 1,737.271 for a single agent, with a 1.03% higher catalog cost estimate. Both scored 100. The team subsequently failed one of three unseen behavioral checks, and neither arm passed the complete embedding-based evaluation. Their 76 recorded quality outcomes agreed, including 14 failures. In a separate multi-model diagnostic exercise, a reviewer identified a measurement error that a parallel draft retained. The final report corrected it. Three timed-out attempts accounted for 54.82% of recorded worker costs. These observations motivate evaluating **time to an independently accepted result**, accounting for failed attempts, and tracking whether new evidence changes downstream decisions. They do not establish a general team advantage, an effect of decentralization, or emergent intelligence.

**Keywords:** self-managing agent teams; evaluation validity; shared error; evidence revision; reproducibility.

## 1. Problem and prior work

The organizing cost of a team is part of solving the task. AutoGen [1] describes configurable conversations across agents. Zhang et al. [2] study self-managing agent teams (SMAT), where members can change both participation and shared context. Their comparison with independent attempts motivates a distinction between *more opportunities to find a solution* and *a solution that depends on interaction*. Cemri et al. [3] examine failure modes spanning system design, coordination and verification. We take verification failures seriously enough to retain them as cases, rather than removing all failed trials from the narrative.

We ask three questions:

1. **RQ1 — Efficiency.** If a team reaches a development stop sooner, does that advantage survive independent acceptance at similar cost?
2. **RQ2 — Complementarity.** Where does a team recover a solo error? Where do the outputs retain exactly the same failure?
3. **RQ3 — Discovery.** When the question itself is uncertain, does evidence from one participant change another participant's claim or action before delivery?

We use *interaction-dependent gain* for a stronger hypothesis than simple parallel speedup. It would require a credible matched non-interacting control and a trace linking shared evidence to a changed decision and an improved independent outcome. We cannot identify that effect in the present data. The project name reflects the research question, not an affiliation with the authors of [2].

## 2. Systems and study design

### 2.1 What was built

A lightweight, coordinator-led procedure used isolated worktrees, a shared board for claims and failures, and judge receipts tied to a revision. A separate peer runtime gave members the ability to recruit, wait, resume, retire, exchange evidence and submit changes subject to common resource limits. Later mechanisms included a stagnation alert, alternative candidates, a non-dominated frontier and a fresh-context falsifier role. These are **available operations**, not evidence that agents used them. An independently orchestrated discovery exercise assigned roles in advance; it was not a run of the same decentralized policy.

The [system history](../docs/systems.md) distinguishes these lines. The public code is a small offline reference implementation of selected ideas: per-branch stagnation, explicit-objective comparison, and a new teaching example of version-aware evidence. The code is not the historical runtime. In particular, the new example cannot be credited for any historical result.

### 2.2 Selection, outcomes and accounting

This is a convenience sample from one development program, not a prospectively sampled benchmark. Cases were chosen because they changed a design decision, exposed a failure, or had comparable receipts. Sources include archived boards, structured summaries, event streams and sealed and revised grading records. The [evidence register](../docs/evidence.md) distinguishes those sources and records incomplete attempts. We use one observation per task and policy where available. Checks within a submission are not independent experimental units. With a single matched block we do not report significance tests or confidence intervals for population effects.

For the paired case let *T* be **run wall time through development cleanup**, and *C* the model catalog estimate. The reported development speed ratio is *T*<sub>solo</sub> / *T*<sub>team</sub>; the cost difference is 100 × (*C*<sub>team</sub> / *C*<sub>solo</sub> − 1). We distinguish these from time to a fully accepted solution, which is unobserved for both arms. Equal ceilings do not imply equal realized spend. We do not charge offline grading or subsequent repairs to either original arm. Raw tokens include cache reads, which have different prices from output tokens.

### 2.3 Primary comparison: integrated engineering (E5)

A software system required six interdependent changes: lifecycle consistency, scoped signals, attributable feedback, interface behavior, retrieval and storage, and compatibility. We compared one agent with a team able to recruit up to four members, three active at once. Both used the reported GPT-6.3 Astra model at high reasoning effort, the same seed, fixtures and task, a 90-minute work limit and five million equivalent input units per arm. Starts were concurrent on the same machine. Resource contention is possible. A smaller preliminary block failed to yield a valid comparison; we keep its scores separate.

The development judge assigned up to 100 points over 18 scenarios, with component floors, an overall threshold of 88 and additional hard constraints. A passing result stopped development. The development workload used a surrogate embedding model. After both submissions were frozen, each received three additional behavioral tests and an offline CPU evaluation with a real BGE embedding model on synthetic data. The latter required 13 conditions including retrieval quality, rank preservation, integrity, storage savings after restart and latency. These tests were not fed back to the competing arms. Detailed vector ordering and thresholds are in the register. There was no completed independent-synthesis or heterogeneous comparator in this block.

## 3. Results

![Development wall times and costs for E5; completed versus timed-out worker costs for E6](../results/evidence.svg)

*Figure 1. The panels are different cases. The time bars end at development, not at terminal acceptance. The lower bar includes workers with no final report.*

### 3.1 Two clocks, three different answers to “did it work?”

| E5 outcome | Solo | Team |
|---|---:|---:|
| Members / peak active | 1 / 1 | 3 / 3 |
| Accepted merges / conflicts | 3 / 0 | 7 / 0 |
| Development score | 100 | 100 |
| Work interval (s) | 1,699.388 | 893.978 |
| Run wall, including cleanup (s) | 1,737.271 | 929.174 |
| Catalog estimate (USD) | 11.2021 | 11.3172 |
| Raw tokens, including cache | 18,838,845 | 15,851,333 |
| Unseen behavioral checks | 3/3 | 2/3 |
| Tighter original size limits met | Yes | No |
| Post-restart storage reduction | 28.85% | 22.16% |
| Ordinary document evidence found | 4/16 | 4/16 |
| Irrelevant-input rejection | 2/4 | 2/4 |
| BGE conditions met; all required | 8/13 | 8/13 |

*Costs are independently rounded for display; the deltas below use the full projected values.*

**Development:** the team saved 808.097 seconds (46.52%; 1.87× speed ratio) for an additional estimated USD 0.1152. Despite fewer raw tokens, it used more non-cached input and output. **Behavioral holdout:** only solo passed. In the team solution, a time-gap filter determined the count of eligible events, but the supporting evidence could still include unselected events. The [synthetic probe](../smat_lab/probes.py) illustrates why two eligible events do not justify citing all three. **Terminal evaluation:** neither passed. The faster development run cannot be described as faster delivery of an accepted system.

### 3.2 Error overlap and the missing counterfactual

E5 compared 76 rank-or-flag positions, not generated text. The public projection stores one vector per arm. They are identical. The local extraction also verified agreement within each arm before compaction, after compaction and after restart; those three source snapshots are not public. The 14 failed positions were the same twelve ordinary passages and two irrelevant inputs. This is a statement about the observed vector, not all retrieval behavior. A shared seed, an uninformative proxy, similar implementations, shared model limitations or the test design could all account for this agreement.

The two recruits inherited context and were assigned builder roles. Seven merges were accepted without recorded conflict; no alternative entered the explicit candidate tournament. Thus organizational freedom was available, but the observed topology resembled division of implementation work. It would be incorrect to infer that allowing self-management caused either the speed or the blind spot.

After the comparison, repairs on the **solo lineage** raised the BGE gate count to 11/13 and then 13/13, with 34.68% durable savings. These changes followed inspection of terminal evidence. They demonstrate that the target could be met by a later version, not that either original arm had passed or that additional collaboration would have caused the improvement.

An earlier shared-error study (E1) illustrates the difference between complementarity and selection. Solo, static and adaptive variants scored 50, 50 and 48 out of 60. All three missed seven items. A selector with ground-truth knowledge could recover at most 53/60 from those answers. Relative to solo the adaptive variant fixed one and lost three. Largest-to-smallest net token spend was 2.30×; estimated monetary spend differed by 2.35×. The budget and difficulty criteria failed. These are descriptive error counts, not an equal-budget test.

### 3.3 Negative results and broken instruments

| Case | Observation | Valid interpretation |
|---|---|---|
| E2 · retrieval | Seed 37.48; indexing-only control 56.23; subsequent team run 88.33 | An engineering gain against a seed. Two earlier four-policy blocks never moved the integrated score above the seed. No matched solo advantage was established. |
| E3 · reporting contract | A single agent reached 95.5 at 897.306 s. It was stopped at 2,617.932 s without acceptance. | This is the best observed check, not an accepted final score. An underspecified contract is a possible explanation, not a test of whether recruiting another agent would help. |
| E4 · runtime implementation | Both arms scored 83. After test-fixture repair, the **same candidates** scored 100. Costs: USD 3.0382 vs 11.0971. | A 17-point difference without a product change. The team cost 3.65× in this interrupted pair. Offline regrading does not recreate live stopping times. |

In E4 the fixture had created test files outside the tracked revision, triggering the very clean-tree guard it was supposed to test. Recording both judge versions prevents crediting an agent for a scoring change. In E2, 37.48 was the starting program's score, not a valid estimate of solo ability.

### 3.4 Discovery and the cost of missing reports (E6)

A separately coordinated exercise asked several model families to diagnose a system whose next engineering target was unclear. Initial roles investigated operational indicators, architecture, implementation and alternative designs. A broad inspection and a retry timed out; splitting scope produced one further timeout and one report. A second round assigned adjudication, targeted verification and synthesis concurrently. We reconstructed costs by enumerating every retained attempt receipt, not by counting written reports.

| Worker scope | Attempts | Raw tokens | Tool calls | Catalog USD |
|---|---:|---:|---:|---:|
| Reports returned | 7 | 1,700,880 | 168 | 4.052316 |
| Timed out | 3 | 2,184,510 | 75 | 4.916049 |
| **Recorded total** | **10** | **3,885,390** | **243** | **8.968365** |

The original nine-entry table omitted an unsuccessful retry costing an estimated USD 0.0594. A single broad inspection accounted for approximately 54.13% of the entire recorded estimate; the three timeouts were not equally expensive. The seven completed reports alone account for just 45.18% of the recorded worker estimate. The reconstructed sum is not a provider invoice or the total project cost. A missing terminal usage record may still understate an interrupted call.

One disputed backlog metric subtracted a per-stream watermark from a global event ID. With interleaved streams, gaps include unrelated events. In the private review record, worker 8 rejected the estimate. Worker 10’s parallel draft reused it. The later final report used a row-count probe instead. These document-level observations are not recoverable from the public worker-cost table. In the public counterexample, two pending events generate a gap sum of four. This is an example of **an observation changing the diagnosis**, and of an independent draft becoming stale. It does not identify a causal advantage from multiple model families. Further, seven static code-pattern matches and one existence check in the local probe are not eight reproduced behavioral defects.

## 4. Discussion

Three quantities should not be traded without notice: latency to a negotiable milestone, quality on a frozen external test, and the cost of all attempted work. E5 looked favorable on the first, mixed on the second, and close on the third. E6 shows why counting only successful workers can substantially change the apparent economics. In both cases, the accounting convention changes the interpretation before any new algorithm is introduced.

A possible design response is to distinguish evidence collection from adjudication. Exploration may proceed in parallel. A final recommendation that cites a disputed measurement should name its revision and be rechecked when that revision changes. This need not serialize all reasoning. The released board demo implements just this dependency rule in memory; its effectiveness in an agent team remains untested.

For routine tasks a team must earn its overhead against a competent solo or deterministic baseline. For engineering tasks a team must satisfy the full acceptance contract. For exploratory tasks the outcome may instead be a previously unposed, testable question that changes the engineering plan. These are different optimization targets. None is measured by the number of messages exchanged.

## 5. Threats to validity and limitations

- **Selection and dependence.** Cases follow one evolving development program. Tasks, protocols, budgets and stopping rules changed. Reported arms are not randomly sampled; unsuccessful setup and calibration costs are incomplete. No pooled effect is estimated.
- **Internal validity.** Concurrency, cache pricing, environment load and order can alter timing. The comparison does not isolate coordination from extra workers. Discovery roles confound model, scope, effort and instructions.
- **Measurement.** A surrogate can miss a production-relevant failure; a judge can be wrong. Gate counts are dependent. Passing a synthetic workload is not evidence of field reliability. The repair series reused revealed evaluations.
- **Reproducibility and privacy.** Private code, prompts, raw activity and model sessions are withheld. The public projection enables arithmetic checks but not source authentication or end-to-end replication. Exact arm-level usage in E5 supports price reconciliation. E6 limits token and tool counts to groups and rounds individual estimates. Even aggregate costs and unusual measurements may still link public claims to other accounts of the research. No claim of irreversible anonymization is made.
- **Researcher involvement.** Experiment designers also intervened in stopping and debugging. AI assistants helped prepare the code and manuscripts. Human review, licensing and independent replication remain separate steps.

## 6. Conclusion

In the one comparable integration task, the team’s development run including cleanup was shorter at similar estimated cost, but did not pass the full terminal evaluation. In a separate exploration, independent criticism corrected an invalid proxy but did not automatically propagate to a parallel draft. We therefore treat faster implementation, complementary errors and evidence-driven revision as **separate hypotheses**. The next comparison should test a peer team against both a strong solo agent and equally funded independent exploration with final synthesis, using new tasks and a frozen adjudication policy. See the [prospective design](../docs/protocol.md).

## References

1. Qingyun Wu et al. [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155). arXiv:2308.08155, 2023.
2. Xinglang Zhang, Hang Li, Donglin Bai, Yiqiu Guo, Xueting Han and Jing Bai. [Self-Managing Agent Teams Achieve Collective Intelligence](https://arxiv.org/abs/2612.34628). arXiv:2612.34628, 2026.
3. Mert Cemri et al. [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657). arXiv:2503.13657, 2025.
