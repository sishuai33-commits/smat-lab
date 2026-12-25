# Next study: does interaction change the outcome?

**Prospective design draft, not a registered protocol and not a report of results.** None of the following rules turns the historical cases into randomized evidence. Publish a dated, immutable protocol and a change log before opening any new holdout. No paid or live runs are started by this repository.

## 1. Separate targets

| Workload | Primary question | Comparator | What would count against the team? |
|---|---|---|---|
| Routine | At equivalent acceptance quality, can cost **and** time decrease? | An appropriately priced single model or deterministic tool | Quality loss, or a coordination premium without a time saving |
| Engineering | Does interaction improve terminal acceptance at a fixed resource envelope? | Strong solo and independent search + synthesis | Only earlier development passes, or no improvement over independent work |
| Discovery | Does review produce an independently confirmed change to a decision? | Independent reports with the same total budget and access, then synthesis | More claims but no new validated changes, or propagation of refuted facts |

Do not pool workloads or convert the three questions to one score. The first proposed study is **engineering**. The other two are separate plans requiring their own primary endpoint, margins and stopping rule.

## 2. Engineering comparison

**Population.** Newly contributed, rights-cleared, offline tasks with a clean scaffold, reproducible dependency versions, at least two plausible approaches and a terminal acceptance oracle. Exclude all historical cases, public probes and variants derived from revealed tests. Select tasks without viewing any arm's results. A disjoint feasibility pilot may set cost limits and estimate discordance; it does not enter the study. Register task-source strata and the inclusion denominator.

**Matched policies.** Use identical model version, reasoning setting, tool permissions, starting state, development feedback, monetary ceiling, deadline and maximum concurrent slots. Do not force a solo policy to spend its unused budget. Freeze the team-size limit for multi-worker arms. Report both realized spend and the cap.

- **A · Solo:** one process, full budget for work and self-review. No model delegation.
- **B · Independent + synthesis:** three isolated workers divide 70% of the budget equally and cannot see one another. A fresh integrator sees all three frozen submissions and may spend the remaining 30% plus unspent exploration allowance. Integration is part of the cost. Report independently selected and synthesized results separately; the prespecified integrated output is the submission. A missing submission fails.
- **C · Peer:** same maximum number of workers including any integrator, same maximum parallel slots and total constraints as B. Members choose recruitment, information exchange and integration. No moderator may edit the solution.

**Primary contrast:** C minus B in terminal pass probability. C minus A is secondary. This contrast estimates the effect of the *policy bundle*, not the effect of any single primitive. A further ablation with identical roles and budget allocation, changing only permission to exchange interim evidence, is required to isolate communication.

**Execution.** Run complete randomized policy orders within each task and repeat block, on isolated or sequential hardware. Pre-generate and publish the ordering seed and schedule before unblinding. Keep identical cache policy; isolate conversation state. Count worker, supervisor and integration model usage, including aborted calls. Reserve the same verifier allowance for every arm. Stop on a nominated submission or the common deadline, not on an arm-specific operator judgment. Evaluate the one nominated revision per arm exactly once, after all submissions in a block are locked. Do not compare a best-of-many with an unselected single attempt without accounting for the selection budget.

**Instrument calibration.** Before any worker starts, check a known failing seed, a minimally passing positive control, and a deliberately broken variant that still scores well on the visible rubric. Bind revision, task, fixtures, harness, environment and policy versions. Require a clean workspace before and after evaluation. The developer-facing checks must not reveal holdout cases. Use a new untouched test family for any follow-up after test disclosure.

## 3. Analysis and stopping

For task *i*, average the binary pass indicators over its prespecified repeats within each policy. The primary estimate is the unweighted mean over tasks of the paired differences C − B. Report absolute percentage points, paired outcome counts, costs, wall times and a task-cluster bootstrap interval. Resample tasks with their full paired blocks; never resample assertions as tasks. Where the number of independent tasks is too small to support inference, label results descriptive. No claim of equivalence from a non-significant difference.

Before data collection, specify a smallest worthwhile effect, expected within-task dependence, type-I error, target power and an explicit number of independent tasks and repeats. Justify the size with a simulation using disjoint pilot parameters; freeze bootstrap settings and the analysis code. Explicitly separate a small **feasibility pilot** (e.g., 3–5 tasks to check mechanism activation, failure modes and budget calibration without inferential claims) from a **confirmatory benchmark** funded for task-cluster inference. Do not stop when a preferred result first appears. No confirmatory sample size has yet been selected.

Count missing submissions, budget exhaustion, application errors and timeouts as failures for the assignment-based primary analysis. If a shared infrastructure error invalidates a block, preserve all attempts, report the assignment-based result, flag it and rerun the **entire** block separately under one corrected protocol. Never replace a poor result silently. Reconcile calls to model usage; mark unknown amounts as missing rather than zero. A pricing or usage failure rules out an equal-cost claim. For a deadline analysis, report the fraction accepted by the deadline; do not quote only successful times or treat a timeout as a successful completion at the deadline.

## 4. A separate discovery experiment

Hold the model pool, task, role prompts, tool access and budgets fixed. Compare parallel synthesis with a dependency-aware condition: a draft referencing a claim must identify its evidence revision, and any disputed or changed claim must be resolved before the draft is eligible. Do not build the target diagnosis into the prompts. Include hidden counterexamples to **the measurements**, not only to proposed engineering changes.

Freeze a pre-discussion hypothesis list and proposed actions per participant. After review, blind evaluators to arm and model and require a trace for each claimed change:

1. Prior diagnosis, decision and supporting measurement.
2. Distinct counterevidence with an independently reproducible check.
3. Specific decision changed or abandoned, and by whom.
4. Terminal observable improvement or confirmed avoidance of an incorrect intervention.

Count supported changes, unsupported claims, stale dependencies, total attempts and time to a validated decision. Predefine a rubric, duplicate-merging policy and blinded disagreement procedure. A decision already proposed independently is **selection**, not a newly created idea. A new explanation without verified impact remains a hypothesis. The release's offline board demo illustrates the proposed rule; it supplies no effect estimate.

## 5. Who gets to define the problem?

A separate proposed comparison varies **decision rights**, not worker count. Give both conditions the same outcome, non-negotiable constraints, verified facts and spending ceiling. Neither team gets hidden acceptance cases. In the assigned condition a coordinator fixes the diagnosis and work plan. In the self-organizing condition the team may propose competing diagnoses, change membership and allocate effort to new tests. Charge the coordinator's work to its condition. This comparison estimates the effect of the combined organization policy, not of any single permission.

Before work begins, freeze an independent terminal outcome criterion and record the initial assumptions. In this comparison, the self-organizing team's authority to "redefine the problem" covers **reframing the diagnosis, sub-problems and intermediate diagnostic tests**, not altering or lowering the frozen terminal acceptance threshold. Log a change as consequential only when the before/after decisions, evidence, actual reallocation or abandoned work, and independent outcome are all available. A report that merely contains two proposals, a critique and an executable script is evidence of document completion, not of independent thinking or improvement. If both conditions select the same approach, report convergence rather than forcing a novelty claim.

## 6. Research maintenance

For each new study: open a design discussion → approve rights and exposure limits → freeze protocol and study ID → run → reconcile every attempt → archive originals outside the public repository → export reviewed aggregates → independent recomputation → human release review. Preserve earlier releases. Publish corrections as explicit errata with old and new denominators. Never merge model transcripts, user datasets, hidden test solutions or research participant identities. Retire a rule when the matched evidence no longer supports its benefit; keep the historical record and rationale.
