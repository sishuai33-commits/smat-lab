# From Parallel Work to Correcting Mistaken Assumptions: Independent Counterevidence, Distorted Evaluation, and Knowledge Transfer in Self-Managing Agent Teams

Research snapshot 2 · Retrospective study, not an independent replication · [中文](snapshot2.zh-CN.md)

Two approaches identified all the required evidence. One took 19 fewer calls but supplied 20 more distractor references in its evidence packets. Show a successor only accuracy, and the approaches look equally good. Add call counts, and the successor might choose the lower-call arm (second in the data). If the job is to audit every citation, the successor needs a third column. The disagreement in E11 concerns **which evidence should guide a decision**. That is also where we should start when asking whether a team corrected its own mistakes.

We break correction into three questions. Who produced a counterexample strong enough to overturn the initial judgment? Who abandoned which action as a result? Can someone who has not seen the answers verify the value of the change on a new problem? The [second public data projection](../data/snapshot2.json) answers some of these questions but does not establish the full causal chain from teamwork to improvement.

## 1. Earlier evidence: a sound objection, a draft still in error

The [first evidence register](../docs/evidence.md) records two distinct failures. In E5, the solo and team submissions both earned full development scores but passed only 8 of 13 terminal gates. Across 76 check positions, both matched the starting version exactly, down to the same 14 failures. The team finished development faster in this pair but did not break through the shared blind spot.

In E6, someone did find counterevidence. The adjudicator (attempt 8) rejected the use of sequence-number gaps to estimate pending records. The writer working in parallel (attempt 10) retained the old estimate. Only a separate final editorial synthesis adopted a probe that counted rows directly. We can identify the critic and the stage at which the correction was adopted, but cannot credit the team with autonomous correction. Reading the two parallel efforts as review followed by writing would turn a failure to transmit evidence into an apparent review success.

## 2. E7–E8: which answers improved matters more than the total

E7 applied three routes under two model conditions to the same historical questions. The 36 records cover just six questions. Matching on question and model condition, the raw, baseline, and candidate routes produced 6/12, 3/12, and 2/12 complete answers, respectively. Against the raw route, the candidate lost four complete answers and gained none. Against baseline, it lost two, gained one, and introduced one instance of wrong advice.

Under condition B alone, baseline and candidate both scored 1/6. Yet the candidate went from insufficient to complete on question two, from complete to insufficient on question four, and from insufficient to wrong advice on question six. The unchanged total concealed three different transitions. A decision to replace the baseline should at least distinguish losses, gains, and new errors. E7 compared historical routes without randomizing team size. It cannot identify a causal effect of one agent versus many.

E8 used a separate synthetic set to test a seemingly conservative claim: retaining only complete user statements matching a topic or identifier supplies enough evidence to answer questions about that user. The filter did return no user candidate on both negatives. But on six answerable cases requiring all relevant sources for the same user, completeness fell from six at baseline to one. A filter that excludes unwanted candidates can also discard necessary corroboration. This refutes the sufficiency claim; it does not establish that the filter caused the losses in E7. **Experimental material is not user authorization.** Relevance and permission to use evidence require separate judgments.

## 3. E9–E10: what did the passing audit check?

In E9, two synthetic source states differed by one active correction (one versus zero). According to the public record, the two projections were byte-for-byte identical and both audits passed. This defeats a specific inference: the projection is unchanged, so the correction must still be active. If the projection omits the state that determines whether a correction applies, comparing the projection again cannot recover that distinction.

E10 moved the question to execution. In controlled, same-process version reloads, static imports passed 0/3 trials and resolving the reference again passed 3/3. Updating a definition does not guarantee that callers release old references. Future acceptance checks should examine both effective state and actual call behavior. These repeats tested a local mechanism, not its generality across environments. The public records for E7–E10 locate counterexamples but do not identify which team member first found them or establish that an independent worker would have missed them.

## 4. E11–E12: unseen by whom, and what transferred?

The developers in E11 knew the synthetic tasks. The two independent successors had not seen them before answering. They switched arms across tasks, each seeing only one arm per task. Each arm contained 16 positives and four negatives. Both matched the minimum evidence set exactly on 20/20 tasks, with zero fabricated citations. The opening trade-off comes from call counts (99 versus 80) and distractor references in the input packets (23 versus 43), not distractors selected in the answers. Ceiling scores left no room for higher accuracy and tell us nothing about equal ease of auditing. The tasks were unseen by the answerers only. This was neither a terminal holdout sealed throughout development nor a causal comparison of one agent versus many.

After the answers were in, offline repackaging reduced returned bytes from 28,325 to 25,760 and internal bytes from 100,544 to 50,083. Functionality differed, and no one answered the tasks again. Attaching these savings to the earlier perfect scores would yield a result never measured: perfect accuracy with fewer bytes.

The E12 fixture contained six cards: two case notes, one pre-authored synthesis and three distractors. The boundary example was incorporated in the synthesis, not indexed as a separate card. Each of two synthetic queries returned five pointers, the target first both times, with zero original passages in the initial payload. Retrieving a pre-authored counterexample falls short of autonomously discovering it, organizing it, and applying it correctly to a new task. A separate negative control had three pairs, one interrupted. Across the remaining pairs, the informed and blind arms each had one complete and one insufficient answer. Equal marginal counts establish neither pairwise agreement nor an advantage from being informed.

## 5. Next study: specify in advance what would count against a team advantage

The [study protocol](../docs/protocol.md) remains a draft. Before revealing new tasks, we propose publicly preregistering and freezing inclusion rules, the smallest worthwhile gain, sample size, repeats, stopping rules, and analysis code, with a separate log of subsequent changes. Use fresh, rights-cleared tasks. Calibrate the judge with a known failure, a minimal pass, and a broken variant that can fool the development rubric. Within each task, randomize the execution order of a strong solo policy A, independent work followed by synthesis B, and self-managing collaboration C. Match models, permissions, budget caps, and deadlines; charge integration and aborted attempts. Lock one submission per arm before a single held-out evaluation. Missing submissions and timeouts count as failures.

Average pass indicators over repeats within each task, then estimate C minus B with equal task weights, resampling whole task clusters. C minus A is secondary. Beating A without showing improvement over B would not warrant crediting interaction during work. Even if C wins, separating communication from the wider organizational policy requires fixing roles and budget allocations and varying only permission to exchange interim evidence.

Run a separate correction experiment. Freeze individual diagnoses and proposed actions before discussion. Compare parallel synthesis with a condition requiring drafts to track evidence revisions and resolve disputes before submission. Blinded reviewers should verify the counterexample, decision maker, abandoned action, and terminal improvement or confirmed avoidance of a mistaken intervention. If someone had independently proposed the chosen solution, count selection. If only the explanation changed, retain it as a hypothesis. **Recording the mistaken decisions that were abandoned gives us a way to tell what counterevidence changed.**

## What can be recomputed

From the repository root, run:

```sh
python3 -B -m smat_lab.snapshot2 check
python3 -B -m smat_lab.snapshot2 report
python3 -B -m smat_lab.counterexamples
```

The [analysis code](../smat_lab/snapshot2.py) recomputes paired changes, proportions, and byte differences from the public projection and checks the [derived results](../results/snapshot2.json). Original grades, audit outcomes, and aggregate measurements are inputs. The last command runs only [teaching examples](../smat_lab/counterexamples.py). These checks cannot establish completeness of the historical record, rerun the original experiments, or constitute independent replication. See the [disclosure policy](../docs/disclosure.md).
