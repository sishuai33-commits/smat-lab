# Organizing Intelligence: Mechanisms and Early Evidence on Self-Managing Agent Teams

**SMAT Lab contributors · Independent technical report · Research snapshot 1 · December 2026**

[中文全文](zh-CN.md) · [Data and definitions](../docs/evidence.md) · [Recomputed estimates](../results/metrics.json) · [Next-study protocol](../docs/protocol.md)

> Retrospective case series. Not peer reviewed. This independent study is not an official implementation or replication of the original SMAT benchmarks. The supporting artifact reproduces calculations and synthetic counterexamples, not the private tasks or model executions.

## Abstract

Who organizes the intellectual work of an agent team? We distinguish assigning tasks, revising shared beliefs, and deciding which problem or acceptance criterion to pursue across four engineering pilots and six retrospective cases. A peer runtime allowed members to recruit and submit competing candidates; yet in an integrated engineering task, both recruits inherited the opening context and entered no competing proposals. In our single strongest **concurrent pair (E5)**—sharing starting revision, task, development judge, model, and budget ceiling—the three-member team finished the development run including cleanup in 929.174 seconds versus 1,737.271 for a solo agent, at a 1.03% higher catalog cost estimate. Both scored 100 on the development rubric, but the team underperformed solo on an unseen behavioral holdout (2/3 vs 3/3), tighter original size limits, and post-restart storage reduction. Under the full embedding-based terminal evaluation, both arms passed only 8/13 gates, failing the exact same five gates. Their 76-position quality vectors matched identically (including 14 failures), yet offline verification confirms that both the starting revision and the pre-trial calibration reference produced that exact same 76-position vector—meaning the surrogate development judge left inherited baseline blind spots untouched. In a separate multi-model diagnostic exercise (E6), a reviewer refuted a flawed backlog metric, yet a parallel draft retained it until final editing, and three timed-out attempts consumed 54.82% of recorded worker cost. These cases highlight three recurring pitfalls: **authority collapse under proxy judges, evaluation and accounting illusions, and evidence race conditions during parallel synthesis**. The data do not establish a general team advantage, an effect of decentralization, or emergent intelligence.

**Keywords:** collective intelligence; self-managing agent teams; decision rights; evaluation validity; shared blind spots; evidence revision; reproducibility.

## 1. Problem and prior work

As intelligence becomes a scalable resource, how we organize it may become as consequential as how powerful each individual model is. A person can specify an intended outcome and non-negotiable constraints without knowing which bottleneck to attack first. If a coordinator fixes the diagnosis, architecture, and tests before recruiting workers, those workers may execute efficiently while never questioning the framing.

Research on human collective intelligence indicates that group performance is not reducible to maximum individual ability, depending heavily on interaction structure [4]. In multi-agent LLM systems, AutoGen [1] introduced configurable multi-agent conversations, and Du et al. [5] proposed multi-agent debate to improve reasoning and factuality. Subsequent controlled evaluations, however, have scrutinized whether interaction itself drives reported gains: Li et al. [6] showed that scaling independent sampling with voting yields substantial improvements without complex dialogue, and Choi et al. [7] demonstrated that majority voting accounts for most gains attributed to debate, modeling standard debate trajectories as a martingale without inherent upward drift toward truth. Zhang et al. [2] introduced self-managing agent teams (SMAT), where members dynamically alter both participation and shared context; their comparisons against independent trials reinforce a central boundary between *more opportunities to sample a solution* and *a solution that depends on interaction*. Meanwhile, Cemri et al. [3] catalogued multi-agent failure modes spanning specification, misalignment, and verification, while Manheim and Garrabrant [8] categorized variants of Goodhart's Law explaining how intense optimization breaks proxy metrics. Accordingly, we retain broken fixtures, surrogate judges, and failed trials as primary evidence rather than pruning them out.

To examine whether team organization changes inquiry itself, we separate three layers of decision rights: **available authority** (a member may challenge a premise), **exercised authority** (a member produces verifiable counterevidence), and **consequential authority** (the evidence alters team beliefs, drafts, or resource allocation). These are retrospective analytical distinctions, not a validated scale; one layer does not imply the next.

Within this framing we investigate three observable questions:

1. **RQ1 — Efficiency versus acceptance.** At comparable cost, does an earlier development pass translate into faster independently accepted delivery?
2. **RQ2 — Blind spots and complementarity.** Where does a team correct a solo mistake, and when do identical errors reflect inherited baseline flaws masked by a surrogate judge rather than independent shared reasoning failure?
3. **RQ3 — Discovery and revision propagation.** When the problem itself is uncertain, does counterevidence from one participant reach parallel drafts and alter decisions before delivery?

We treat *interaction-dependent gain* as a stronger hypothesis than parallel speedup. Identifying it requires a credible matched non-interacting control and an end-to-end trace linking shared evidence to changed decisions and improved independent outcomes. Present retrospective data do not meet that bar. The project name SMAT Lab reflects the research subject and implies no affiliation with the authors of [2].

## 2. Systems and study design

### 2.1 From engineering pilots to a peer runtime

Four engineering pilots (P1–P4; details in the [evidence register](../docs/evidence.md)) shaped the experimental infrastructure prior to the main cases. P1 demonstrated cross-branch complementarity on a routing fixture (primary positives 2/4 → 4/4, expanded positives 3/6 → 6/6, false positives 1/9 → 0/9). P2 exposed multi-objective tension: four-reader P95 latency dropped from 54.499 ms to 34.16–40.45 ms, while package size reached 309,351 B against a 307,200 B threshold. P3 showed that per-branch compressed-size deltas (−2,597, −1,800, −1,674 B) cannot simply be summed as a merged build measurement, with only one branch fitting under the limit alone. P4 hardened verification contracts (base checks 10/22 → 22/22, extra checks 4/10 → 10/10), driving a transition from free-text boards to isolated worktrees, role-scoped writes, revision-bound verification receipts, and guarded handoff. None of P1–P4 had a matched solo control; they are reported strictly as system lineage, not treatment comparisons.

A separate peer runtime later exposed recruitment, waiting, waking, retirement, evidence exchange, and PR integration to members under shared resource ceilings. Later additions included per-branch stagnation alerts, competing candidate preservation, explicit non-dominated frontiers, and a fresh-context falsifier stance. **Available operations must not be confused with exercised behavior**: providing tournament or falsification APIs does not establish that a team used them. The final exploratory exercise (E6) used pre-assigned roles across two rounds rather than the decentralized peer policy.

The public package (`smat_lab/`) offers a small offline teaching reference for branch-local stagnation, explicit-axis frontiers, a revision-aware evidence board, and synthetic counterexamples. It is not the historical live runner, and newly introduced examples carry no credit for historical runs.

### 2.2 Selection, outcomes and accounting

This is a convenience sample from one evolving development program, not a prospectively sampled benchmark. Cases were selected because they altered design choices, exposed instrument or coordination failures, or left comparable receipts. Primary records include archived boards, structured summaries, event streams, and original plus revised judge outputs. The [evidence register](../docs/evidence.md) documents evidence levels, denominators, and interruptions. A task-by-policy run is the unit of analysis; correlated checks within one submission are not independent trials. With only one primary matched pair, we report no significance tests or population confidence intervals.

Let *T* be **run wall time through development cleanup**, and *C* the model catalog estimate. The development speed ratio is *T*<sub>solo</sub> / *T*<sub>team</sub>; relative cost change is 100 × (*C*<sub>team</sub> / *C*<sub>solo</sub> − 1). Both differ from time to a fully accepted deliverable, which was never observed for either original arm in E5. Equal ceilings do not imply equal realized spend. Offline regrading and post-disclosure repairs are accounted separately from original arm outcomes. Raw tokens include cache reads priced differently from output and non-cached input.

### 2.3 Primary comparison: integrated engineering (E5)

E5 required six interdependent changes on one codebase: lifecycle consistency, scoped signals, attributable feedback, cross-interface behavior, retrieval and storage, and compatibility. Solo ran one agent; the team could recruit up to four total members with three concurrently active. Both used the reported GPT-6.3 Astra model at high reasoning effort, identical starting revision, task, fixtures, and development judge, with a 90-minute work limit and 5,000,000 equivalent input units per arm. Starts ran concurrently on one machine, so resource contention cannot be excluded. An earlier 600k-unit pilot (E5a) failed due to an authentication interruption and budget admission cutoff and is retained separately under excluded blocks.

The development judge scored 18 scenarios across six weighted dimensions up to 100 points, requiring ≥ 88 overall, dimension floors, and all hard constraints; the first valid pass stopped development (`stop_on_pass`). Development runs used a surrogate embedding model. After both submissions were frozen, each underwent three unseen behavioral checks and an offline CPU terminal evaluation with a real BGE embedding model on synthetic data. Terminal acceptance required all 13 conditions—including retrieval quality, rank preservation, integrity, immutability, ≥ 30% post-restart storage savings, and single-reader search latency ≤ 45 ms—without feedback to either arm. No matched independent-plus-synthesis or heterogeneous-model arm completed in this block.

## 3. Results

![Development wall times and costs for E5; completed versus timed-out worker costs for E6](../results/evidence.svg)

*Figure 1. The panels depict separate cases. Upper bars end at development stop, not terminal acceptance. The lower bar includes timed-out workers that returned no report.*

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

*Costs are rounded independently for display; deltas below use full projected values.*

**First clock (development stop):** the team saved 808.097 seconds (46.52% reduction; 1.87× speed ratio) for an estimated extra USD 0.1152 (+1.03%). Although raw tokens were 15.86% lower, the team cost slightly more because running three parallel sessions lowered cache-read share (97.27% vs 98.42% for solo) while increasing non-cached input by 49.49% (380,486 vs 254,520) and output by 20.37% (52,652 vs 43,742).

**Second gate (unseen checks and original constraints):** the team trailed solo on three post-development criteria—unseen behavioral checks (2/3 vs 3/3), tighter original size limits (No vs Yes), and post-restart storage reduction (22.16% vs 28.85%). Its holdout failure stemmed from a boundary bug: a time-gap filter determined the count of eligible events, yet the returned supporting evidence could still include unselected events. In the [synthetic probe](../smat_lab/probes.py), timestamps at 0, 3,599, and 3,600 seconds with a 3,600-second minimum gap prove two eligible events, not that all three belong in the witness set.

**Third gate (real-BGE terminal evaluation):** neither arm passed; both met 8/13 conditions and failed the **exact same five gates** (quality, rank preservation, post-restart storage savings < 30%, timed recall, and single-reader search latency). Faster development stop cannot be reported as faster delivery of an accepted system.

### 3.2 Why did two implementations retain the same 14 failures? Baseline inheritance and authority collapse

The public E5 projection records a 76-element rank-or-flag vector per arm under real BGE (not full generated text). Both vectors are identical at every position, including the same 14 failures (12 ordinary document passages and 2 irrelevant inputs). Local extraction also verified identical results before compaction, after compaction, and after restart within each arm (those snapshots remain private).

**Critical baseline attribution:** local calibration verification confirms that not only did solo and team match across all 76 positions, **both the starting revision and the pre-trial 100-point calibration reference produced the exact same 76-element real-BGE vector** (likewise 4/16 ordinary passages and 2/4 irrelevant-input rejections). Consequently, the 14 shared failures cannot simply be read as two independent solutions inventing the same cognitive mistake; the more direct explanation is that **the surrogate development judge gave zero negative signal on those 14 items, leaving an inherited baseline blind spot untouched across solo, team, and reference alike**.

Process logs further reveal **authority collapse** inside the team arm. Although the peer runtime permitted fresh-context falsifiers and competing candidates, both recruits inherited the initial context as builders (`builders_inherited=2`), seven merges proceeded without recorded conflict, and explicit proposals and promotions were both zero. Under a dense rubric with `stop_on_pass`, the decentralized team spontaneously narrowed into a delegated implementation tree rather than questioning the surrogate judge.

After unblinding terminal results, repairs built on the **solo lineage** (`E5_post`) raised BGE gates to 11/13 and then 13/13 with 34.68% durable storage reduction. This proves the target was achievable once terminal feedback was visible; it neither rescues either original arm nor credits multi-agent collaboration.

An earlier shared-error case (E1, a **60-item synthetic constrained scheduling/dispatch evaluation set**) clarifies the gap between complementarity and post-hoc selection. Solo, static-team, and multi-wave adaptive variants solved 50, 50, and 48 items respectively, sharing 7 identical misses. Even an omniscient oracle selecting the best answer per item across all three outputs reaches at most 53/60; relative to solo, the adaptive variant fixed 1 item while losing 3. Largest-to-smallest net token spend differed by 2.30× and estimated cost by 2.35×, failing both budget-balance and difficulty gates; E1 therefore provides descriptive overlap counts rather than a balanced comparison.

### 3.3 Negative results and broken instruments

| Case | Observation | Valid interpretation |
|---|---|---|
| E2 · retrieval | Starting seed 37.48; indexing-only control 56.23; subsequent team run 88.33 | An engineering gain over the seed. Two earlier four-policy blocks (E2a/E2b) remained stuck at 37.48; no matched solo comparison was established. |
| E3 · reporting contract | Solo reached 95.5 at 897.306 s and was halted at 2,617.932 s without passing | Best observed check, not an accepted final score. An underspecified contract is plausible, not proof that adding agents would break the deadlock. |
| E4 · runtime development | Both arms scored 83 originally; fixing only the test fixture moved the **same submissions** to 100. Interrupted totals: USD 3.0382 vs 11.0971 | A 17-point shift with zero code changes. *Caveat:* the team's 3.65× total reflects continued spending after the broken fixture blocked stopping on an earlier passing revision, so it is not a fair steady-state cost ratio. |

In E4, the fixture wrote untracked files that tripped the very clean-tree guard under test. Presenting original grades, revised grades, and fixture-induced overrun together prevents both false credit for score jumps and unfair cost penalties from a stalled judge. Similarly, E2's 37.48 is the untouched baseline program, not a measurement of solo agent ability.

### 3.4 Discovery and the cost of missing reports (E6)

In an independently orchestrated diagnostic exercise, several model families investigated a software system whose next engineering target was still open. Round 1 examined operational indicators, architecture, implementation, and alternative designs: a broad inspection timed out, a retry with another model timed out, and splitting the scope yielded one more timeout and one report. Round 2 ran adjudication, targeted verification, and synthesis concurrently. Cost accounting enumerated every retained worker attempt receipt rather than counting delivered reports.

| Worker scope | Attempts | Raw tokens | Tool calls | Catalog USD |
|---|---:|---:|---:|---:|
| Reports returned | 7 | 1,700,880 | 168 | 4.052316 |
| Timed out | 3 | 2,184,510 | 75 | 4.916049 |
| **Recorded total** | **10** | **3,885,390** | **243** | **8.968365** |

The initial nine-row table omitted a timed-out retry estimated at USD 0.0594. One broad inspection alone accounted for roughly 54.13% of total recorded worker spend, while the seven delivered reports represented only 45.18%. These are catalog estimates rather than provider invoices or total project costs, and interrupted calls lacking terminal usage records may still be understated.

One central disagreement concerned backlog estimation. An initial metric subtracted per-stream watermarks from a global event sequence ID; when streams interleave, gaps overcount unrelated events. Private drafts record that worker 8 refuted this proxy, yet worker 10's concurrent synthesis draft still cited it; only the final editorial report replaced it with a per-stream row-count probe (this draft evolution is not recoverable from the public cost table alone). In the [public counterexample](../smat_lab/probes.py), two pending records across two streams yield a gap sum of four. Separately, seven static code-pattern hits and one file-existence check in a local probe do not equal eight reproduced runtime behavioral defects.

## 4. Discussion: three organizational pitfalls hidden by standard metrics

Mapping the cases onto our three layers of decision rights clarifies both what happened and where evidence stops:

| Decision | Observed behavior | Limit of the evidence |
|---|---|---|
| Who defines the problem? | E5 began from a frozen engineering brief; E6 left diagnosis open but pre-assigned investigative roles. | Neither tests a team framing the problem and acceptance criteria from top-level goals alone. |
| Who allocates effort? | In E5 one member recruited two builders; in E6 a broad inspection was split externally after timeouts. | Re-scoping by an external coordinator is not autonomous team reorganization. |
| Who can overturn a claim? | E6 worker 8 refuted a flawed proxy, yet parallel draft 10 retained it until final editing. | Exercised criticism did not automatically become consequential authority. |
| Who decides what counts as success? | E4 fixture repair shifted both unchanged grades by 17 points; E5 terminal evaluation exposed baseline blind spots behind 100-point development runs. | Neither team independently detected or validated flaws in its measurement instrument. |

Across these cases, three sharper mechanisms emerge beyond parallel speedup:

1. **Authority collapse under proxy judges.** Exposing self-management primitives (available authority) does not ensure critical inquiry. When E5's development rubric provided dense local progress toward `stop_on_pass`, the shortest path was inheriting context and parallelizing implementation rather than spending budget to question a surrogate embedder. This mirrors Goodhart-style proxy failure [8] at the organizational level: a team capable of self-reorganization collapses into plain delegation whenever the visible rubric rewards fast compliance over premise checking.
2. **Evaluation and accounting illusions can flip verdicts with zero algorithmic change.** E4 demonstrates how a faulty fixture shifts grades by 17 points while distorting interrupted spend; E5 shows how a seemingly favorable 1.87× development speedup evaporates once unseen checks, size constraints, real-embedding gates, and starter-baseline inheritance are examined; E6 shows that reporting only successful workers hides 54.82% of recorded worker spend in timeouts. Conflating development clock, terminal acceptance, and partial-worker spend systematically biases multi-agent benchmarks.
3. **Evidence race conditions during parallel synthesis.** E6 shows that independent critique can identify an invalid measurement without preventing concurrent synthesis from publishing stale conclusions. A testable architectural response is decoupling parallel evidence gathering from dependency-checked release: every draft referencing a claim pins its evidence revision and becomes ineligible if that premise is refuted. The [offline board demo](../smat_lab/core.py) implements this dependency rule in memory only; whether it improves real team outcomes remains an open empirical test.

Routine tasks must beat a competent solo agent or deterministic script on total cost; engineering tasks must be judged on frozen terminal acceptance; exploratory tasks may instead succeed by posing a previously unasked, testable diagnosis that redirects engineering. Neither message count nor headcount is a proxy for collective intelligence.

## 5. Threats to validity and limitations

- **Selection and dependence.** Cases come from one evolving program across changing tasks, protocols, budgets, and stop policies; early calibration spend is incomplete, precluding pooled effect estimation.
- **Internal validity.** Concurrent machine contention, cache pricing tiers, system load, and run order can shift timings. E5 cannot isolate interaction from extra worker processes; E6 confounds model family, role, scope, and reasoning effort.
- **Measurement validity.** Surrogate judges can leave baseline flaws untouched, and fixtures themselves can contain bugs. Terminal gates are interdependent, synthetic passes do not guarantee field reliability, and post-evaluation repairs used revealed feedback.
- **Reproducibility and privacy.** Private code, prompts, raw activity, and model sessions are withheld. The public projection supports arithmetic verification, not source authentication or end-to-end replication. E5 retains arm-level usage for price reconciliation while E6 aggregates tokens/tools by status and rounds per-attempt USD; rare metric and cost combinations may still remain cross-linkable, and no claim of irreversible anonymization is made.
- **Researcher involvement.** Designers intervened in stopping, debugging, and fixture repairs; AI assistants helped draft code and text. Human review, licensing, and independent replication remain distinct steps.

## 6. Conclusion

The sharpest lesson of these early cases is not that agent teams are uniformly faster or slower, but that **decision rights readily collapse under proxy rubrics, accounting conventions can manufacture illusory wins, and individual critique does not automatically update concurrent team outputs**. In the single matched integration pair (E5), the peer team shortened development wall time but collapsed into inherited-context delegation, trailed solo on unseen checks and original size constraints, and joined both solo and the untouched starting baseline behind the same 8/13 real-embedding barrier. In exploration (E6), independent review overturned a flawed metric without automatically blocking a parallel draft, while timeouts absorbed over half of recorded worker cost. We therefore separate implementation speedup, error complementarity, and evidence-driven decision revision into **three independent testable hypotheses**. Prospective experiments should pit peer teams against both a strong solo agent and equally funded independent exploration with final synthesis on new tasks under frozen adjudication, alongside a dedicated decision-rights contrast on who frames intermediate diagnostics (see the [prospective protocol](../docs/protocol.md)).

## References

1. Qingyun Wu et al. [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155). arXiv:2308.08155, 2023.
2. Xinglang Zhang, Hang Li, Donglin Bai, Yiqiu Guo, Xueting Han, and Jing Bai. [Self-Managing Agent Teams Achieve Collective Intelligence](https://arxiv.org/abs/2612.34628). arXiv:2612.34628, 2026.
3. Mert Cemri et al. [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657). arXiv:2503.13657, 2025.
4. Anita Williams Woolley, Christopher F. Chabris, Alex Pentland, Nada Hashmi, and Thomas W. Malone. [Evidence for a Collective Intelligence Factor in the Performance of Human Groups](https://doi.org/10.1126/science.1193147). *Science*, 330(6004):686–688, 2010.
5. Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325). arXiv:2305.14325, 2023.
6. Junyou Li, Qin Zhang, Yangbin Yu, Qiang Fu, and Deheng Ye. [More Agents Is All You Need](https://arxiv.org/abs/2402.05120). arXiv:2402.05120, 2024.
7. Hyeong Kyu Choi, Xiaojin Zhu, and Sharon Li. [Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?](https://arxiv.org/abs/2508.17536). arXiv:2508.17536, 2025.
8. David Manheim and Scott Garrabrant. [Categorizing Variants of Goodhart's Law](https://arxiv.org/abs/1803.04585). arXiv:1803.04585, 2018.
