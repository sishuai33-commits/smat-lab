# Evidence register and data dictionary

**Snapshot 1 · descriptive, not preregistered.** Each key in [the projection](../data/observations.json) names a case, not a subject ID. The private manifest binds each input file or in-archive result to a content digest. This public artifact freezes the projection, **not** the provenance of every historical claim. An outside reader can inspect the selection rules and recompute the arithmetic, but cannot independently authenticate the withheld receipts.

## Evidence levels

- **A** — a structured outcome, counter or comparison in a retained receipt. This is an observation, not a causal designation.
- **B** — a contemporaneous board, notebook or table. Transcribed values are weaker than separately retained terminal output.
- **C** — a retrospective interpretation or design suggestion. Never a measured improvement.
- **S** — a synthetic illustration introduced for this release; no historical score credit.

### Development history (not treatment arms)

| ID | Evidence and location in projection | What is supported | What is not |
|---|---|---|---|
| P1 | Baseline JSON + terminal board (A/B), `P.routing` | On a routing fixture: primary and expanded positives 2/4 → 4/4 and 3/6 → 6/6; false positives 1/9 → 0/9 | Generalization or a solo comparison |
| P2 | Baseline JSON + terminal board (A/B), `P.performance` | Four-reader P95 54.499 ms; three later rounds 34.16, 35.63, 40.45 ms. The package reached 309,351 B, above 307,200 B | A clean win on every constraint. An alternative board baseline of 54.195 ms is not substituted for the JSON value |
| P3 | Three execution receipts (A), `P.branches` | Sorted by resulting size; changes −2,597, −1,800, −1,674 B. Only one branch individually fit the 307,200 B threshold | Adding compressed byte deltas is **not** a merged build measurement |
| P4 | Protocol evaluation table (B), `P.contract` | Base contract checks 10/22 → 22/22, extra checks 4/10 → 10/10 | Improved task-solving ability |

These pilots informed a move from a text board to role-scoped writes, immutable verification receipts and guarded handoff. The lightweight coordinator-led procedure and later peer runtime are separate implementations. The subsequent v1.3 procedure added triage, fast checks, stopping targets and post-run reporting. The earlier E5 pair was **not** a test of that revision.

### Research cases

| Key | Private source class | Unit of analysis | Inclusion rule |
|---|---|---|---|
| E1 (A) | Three locked-arm blind outcomes and a meter summary | One shared 60-item set | All three reported arms; cost scope limited to retained final arms |
| E2 (A) | Seed, reindex control and a separate later team receipt | One retrieval benchmark | Never compare the later team with a solo run under a lower ceiling |
| E3 (A) | Verification events, main branch, externally interrupted | One incomplete solo trace | Valid main checks only; not a win; no accepted final score (only the best observed check) |
| E4 (A) | Original and revised judge outputs, matched by candidate tree and revision, plus stop receipts | One paired runtime implementation case | Retain both grades, attach spend once to each original run |
| E5 (A) | Paired run summaries, common protocol identities, blind receipts, embedding reports | One pair of frozen submissions | Use both arms, regardless of blind or terminal failures |
| E5_post (A) | Two post-inspection evaluations | One subsequent repair lineage (solo base, locally checked parent chain) | Outside the comparison; scores are no longer blind evidence of generalization |
| E6 (A/B) | All ten worker attempt receipts; probe results, independent drafts and synthesis | One two-round diagnostic exercise | Include retries/timeouts, even when reports are empty; no solo comparison |

## Semantics and numerical precision

All monetary values are **estimated USD using the experiment's model catalog**, not invoices. Calls, input/output, cache accounting and pricing can differ by model. No aggregate mixes the cost of different studies. Absolute timestamps, accounts, internal identifiers, private prompts, source paths, traces, event IDs, commit identifiers and domain records are excluded. Model names in the paper are the labels reported by the tools, not attested provider binaries.

### E1 · Shared-error task

E1 evaluates a 60-item synthetic constrained scheduling/dispatch problem set. `miss_cells` is a complete 2³ contingency table. Bits from left to right are `solo`, `static`, `adaptive`; 1 = wrong, 0 = right. `111` counts joint misses. `000` counts joint successes. A correct answer anywhere is an **oracle** bound for these three outputs, not a feasible selection policy. Net token counts exclude reported cache reads here; `full_tokens` includes them. The labels denote one agent, a fixed team, and a multi-wave variant, not the later peer runtime. Difficulty and budget balance gates failed. The meter summary is for retained variants; it is not a full cost ledger of discarded calibration or solo reruns.

### E2–E4 · Controls, interruptions and regrading

- E2: denominators for map, search, long-document and negative hits are 18, 16, 16 and 14. The archived score weights are 30, 20, 30 and 20; the search term averages top-five hits and reciprocal rank. Latency penalties and hard conditions also apply. Scores are **recorded outcomes**, not reconstructed from hit counts. `window_only` is an indexing change, not an agent. The accepted engineering run used a 1M equivalent-input ceiling.
- E3: the best observed score is selected from valid main-branch checks. `first_best_s` and `stopped_s` are elapsed seconds since the same start. The projection records a maximum, not a continuous plateau. Domain records are excluded.
- E4: `original_subtest` and `revised_subtest` measure a 20-point component. Original fixture bookkeeping left untracked test files and violated a clean-tree guard. The fixture revision tracked the test files. No candidate edit or additional model run was credited. Both original runs were interrupted. An offline pass does not identify first time-to-solution under a different judge. Because the broken fixture prevented the team arm from stopping on an earlier revision that already scored 100 under the revised fixture, the team's USD 11.0971 total (3.65× solo) includes fixture-induced overrun and is not a fair steady-state cost comparison. Costs rounded to four decimals before public calculation.

### E5 · Integrated engineering pair

`solo` and `team` start from the same seed, task, fixture, judge, model and thinking setting. Starts were concurrent on one machine, not isolated for CPU effects. Maximum total/active members: 1/1 vs 4/3, realized 1/1 vs 3/3. Each arm had a 90-minute work limit, 180-second verifier timeout and 5,000,000 cost-normalized input units. The budgets are ceilings, not enforced identical consumption. A valid first development pass ends work. No other full arms were run in this block.

| Field | Interpretation |
|---|---|
| `work_s`, `wall_s` | Work interval and **run wall including cleanup** (headline measure). Derived `dev_wall_minutes` = `wall_s` / 60. Neither interval includes subsequent blind or product testing |
| `usage`, `usd` | Raw categories; count total is their sum. Recorded base USD per million: input 8, output 40, cache read 0.4, cache write 10. Both aggregate bills reconcile at these rates. Equivalent units = estimated USD × 10⁶ / 8 |
| `members`, `peak`, `builders_inherited` | Total, peak concurrency, and recruits with inherited context and builder stance |
| `merges`, `conflicts`, `proposals`, `promotions` | Integration events, conflicts, explicit tournament entries and promotions. No proposal does not imply no informal alternatives |
| `dev_score` | 18 binary scenarios, six weighted dimensions with maxima 20/15/15/15/20/15, floors 15/10/10/10/14/12. Threshold 88 plus required behaviors and integrity constraints. Not interchangeable with terminal success |
| `blind`, `blind_pass` | Ordered checks: lifecycle expiry, signal evidence selection, feedback isolation. All must pass. This recorded blind stage also required the development conditions |
| `strict_size` | Whether the implementation fit the tighter original size limits, distinct from the relaxed experimental rubric |
| `gates` | In order: quality, rank preservation, API, integrity, immutability, storage, timed recall, writes, vector survival, single-reader map, four-reader map, single-reader search, cold map. All 13 required. These checks are dependent |
| `storage_pct` | Post-restart savings (two decimals). Savings threshold 30% after compaction **and** restart; per-round single-reader search P95 target ≤45 ms |

The 76-element `quality` vector uses **zero for failed checks**, positive rank for successful retrievals and 1 for passing binary controls. The private extractor verified equality before compaction, after compaction and after restart within each arm, then stored one copy per arm. Local calibration receipts further confirmed that both the starting revision and the pre-trial calibration reference produced the exact same 76-element real-BGE vector (14 identical failures: 12 ordinary passages and 2 irrelevant inputs), and both competing arms failed the exact same five of 13 BGE gates (quality, rank preservation, storage savings, timed recall, and single-reader search latency). These are neither 228 independent trials nor full output equality. The per-item vector is a fixed synthetic benchmark, not personal queries.

| Zero-based slice | Check family |
|---|---|
| 0:4 | Long-document tail evidence |
| 4:20 | Message search |
| 20:36 | Ordinary document passages |
| 36:52 | Active item search |
| 52:68 | Active item map |
| 68:71 | Two cross-scope checks and one conflict check |
| 71:75 | Irrelevant-input rejection |
| 75:76 | Historical item read |

### E6 · Two-round diagnostic exercise

`attempt` is a public label, **not** a timestamp. Successful = exit zero, no timeout and positive report length. The other three receipts report timeout and no report. Token and tool totals are those observed by the collector; missing final usage from interrupted streams cannot be ruled out. The extractor aggregates six-decimal receipt estimates under `usage` by report status. `attempts` contains status and cost rounded to four decimals, not individual token/tool counts. The public recomputation checks the rounding interval per group, then sums the higher-precision group totals. Totals exclude unmetered coordination, connection tests, human effort and offline probes. Parallel elapsed times are not summed.

| ID | Stage and scope | Recorded family / thinking label |
|---|---|---|
| 1 | Evidence audit | DeepSeek V4 Pro / high |
| 2 | Architecture reasoning | GPT-6.3 Astra / high |
| 3 | Alternative framing | Kimi K3.1 Pro / high |
| 4 | Broad inspection | GLM-5.3 / high |
| 5 | Broad retry omitted by the initial table | DeepSeek V4 Pro / high |
| 6 | Core partition | DeepSeek V4 Pro / medium |
| 7 | Edge partition | GPT-6.3 Astra / medium |
| 8 | Adjudication | GPT-6.3 Astra / high |
| 9 | Targeted verification | DeepSeek V4 Pro / medium |
| 10 | Synthesis | Kimi K3.1 Pro / high |

Attempts 8–10 ran as parallel roles, not as a sequential chain of review and approval. No claim of model superiority is possible: roles, budgets and scope differ. In the retained documents (B), attempt 8 rejected the sequence-gap estimate; the parallel draft from attempt 10 retained it. The final editorial synthesis, separate from attempt 10, used the recorded row-count probe (A) instead. Private drafts, row counts and queries are withheld. The public two-stream example (S) demonstrates the mechanism only. This observation motivated a synthetic revision-aware publication barrier; the barrier was **not** implemented in the original exercise.

### Failed and non-comparable blocks

`excluded` retains available compact comparison receipts to avoid silently presenting only successful attempts. `protocol_valid` is an orchestration flag, **not** a scientific validity test. `arms` counts policies; `samples` counts their underlying attempts; scores are per policy. Neither count is a population sample size.

- **E2a**: four policies, six attempts, 800k raw-token ceilings. Reservation failures before integration. **E2b**: same structure at 500k equivalent units; no accepted integration. All final policy scores stayed at the seed value. No evidence of equivalence.
- **E3a**: invalid preliminary comparison, no interpretable winner. A separate interrupted setup had no complete comparison receipt. Neither is pooled with E3.
- **E5a**: shorter 600k-equivalent pilot, one invalid solo receipt and one incomplete team run. An additional setup without trial results is not counted as an observation. Only the subsequent matched block is E5.

This register enumerates the identified source cases, **not** every historical setup, screen or bill. The local extractor checks source identities and reduces fields explicitly; no raw-to-public general-purpose converter is included. Use [the prospective protocol](protocol.md) for new experiments rather than treating these choices as prespecified.
