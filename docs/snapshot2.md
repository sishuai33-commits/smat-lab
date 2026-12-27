# Snapshot 2 · What the evidence can and cannot establish

[English paper](../paper/snapshot2.en.md) · [中文短文](../paper/snapshot2.zh-CN.md) · [Input](../data/snapshot2.json) · [Results](../results/snapshot2.json) · [Disclosure policy](disclosure.md)

This is a retrospective selection of mechanisms and counterexamples, not a registry of every run or a replication of another group's benchmark. The selections are not independent. Some tasks are shared across conditions or reused in later checks. No episode is a randomized test of self-management. The labels are local to this paper, not identifiers from an application.

| Case | Unit and observable | Decision supported | What would be an overclaim? |
|---|---|---|---|
| E7 | Six ordered questions; three evidence routes under each of two model configurations. H = complete, U = insufficient, X = wrong advice, M = interrupted. Raw means access to originals, baseline the established reader, candidate the revised reader. | Count lost H, new H and new X separately within each condition. A candidate can introduce a new error while matching the number of complete answers. | Treating the 36 submissions as independent questions or pooling across conditions as a model comparison. |
| E8 | Six answerable and two negative constructed cases. Complete means every required user source appeared; additional material is not penalized by that measure. A negative passes when no user candidate is returned. | Reject the sufficiency of a strict user-turn filter based on topic or identifier matches. Short replies need context. | Equating packet coverage with correct answers. These cases are reused in E11. |
| E9 | Two synthetic source states differing in a correction omitted by a projection. Before/after names designate the two states, not a production loss event. | Compare authoritative fields independently of projection round-trips. | Claiming an archived record actually disappeared in use. |
| E10 | Three transitions into the newer version under each loading policy in a controlled environment. | Test repeated switching in the same process, not just cold starts. | Six independent machines or reliability estimates. |
| E11 | Twenty synthetic questions per arm, including four negatives. One arm retrieves across anchors; the other supplies a bounded chronological window. Each reader sees only one version of each question. Exact means the minimum required set with no extras. Distractors count references supplied in the packets, not chosen answers. | Separate retrieval scope, selection accuracy and review burden. Byte totals refer to a later replay of the two formats. | A new trial on unseen developer tasks, equal functionality, or a measured saving in provider charges. |
| E12 | Six cards: two case notes, one authored synthesis including a boundary case, and three distractors. Two fixed queries, each with five pointers and zero direct original passages. | Distinguish finding a pointer from using the linked source. | Autonomous synthesis, generalization or repeatable transfer to a new domain. |
| Review comparison | Three pairs of informed and blind review attempts. One pair was interrupted, leaving two comparable pairs. Only marginal outcomes are released. | Report attrition; do not credit the alternative condition with a win for the interruption. | Proof of equal performance, pair-level agreement, or an advantage from independence. |

## Recomputing the public layer

Run from the repository root on Python 3.9 or later, without network or third-party packages:

```sh
python3 -B -m smat_lab.snapshot2 check
python3 -B -m smat_lab.snapshot2 report
python3 -B -m smat_lab.counterexamples
python3 -B -m unittest discover -s tests -v
```

`build` instead of `check` regenerates only the second results file. The parser checks the exact schema, closed grade alphabet, input digest and output bytes. Four new counterexamples use invented variables and are not observations. Existing first-snapshot analysis remains available through `python3 -B -m smat_lab check`.

The grade sequences, counts and audit outcomes are recorded inputs, not independently verifiable from this projection. No upstream run trees, original questions, transcripts, private integration code, runtime clients, machine identifiers or model assets are necessary or included. Corrections to a published result require an explicit new snapshot or erratum, retaining the previous data. Code and tests use [MIT](../LICENSE); original text and data compilations use [CC BY 4.0](../LICENSE-CONTENT.md) where applicable.
