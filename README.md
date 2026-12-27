# SMAT Lab · Organizing Intelligence

> As intelligence becomes a scalable resource, how we organize it may become as consequential as how powerful each individual model is.

[简体中文](README.zh-CN.md) · [Read the report](paper/en.md) · [Evidence register](docs/evidence.md) · [Next study](docs/protocol.md) · [How to contribute](CONTRIBUTING.md)

An independent, longitudinal research project on self-managing agent teams. Inspired by [Zhang et al.](https://arxiv.org/abs/2612.34628); **not** the authors' repository, a benchmark replication, or a model service. **Research snapshot 1** is our first retrospective technical report: [*Organizing Intelligence: Mechanisms and Early Evidence on Self-Managing Agent Teams*](paper/en.md) (not peer reviewed).

## Research snapshot 2 · v0.2.0

**[From Parallel Work to Correcting Mistaken Assumptions](paper/snapshot2.en.md)** · [中文](paper/snapshot2.zh-CN.md) · [Data and limits](docs/snapshot2.md)

A filter can discard essential evidence. An audit can pass after information has disappeared. Two systems can tie on every answer while imposing different review burdens. E7–E12 examine those failure modes, plus a review comparison with an interrupted pair. This is retrospective work, not a measured team advantage.

```sh
python3 -B -m smat_lab.snapshot2 check
python3 -B -m smat_lab.counterexamples
python3 -B -m unittest discover -s tests -v
```

## Long-term research question

A team can execute a plan or help decide **what the plan should be**. When people set goals and non-negotiable boundaries, can agents diagnose bottlenecks, challenge initial premises, reorganize around new evidence, and propose stronger verification?

We track three layers of decision rights: **available authority**, **exercised authority**, and **consequential authority**. Speed, cost, and quality are evidence about organizational mechanisms, not standalone definitions of collective intelligence.

## Research snapshot 1: authority collapse, evaluation illusions, and evidence races

In **one matched engineering pair (E5)**, a three-agent peer team finished the development run including cleanup in 929 seconds versus 1,737 for a solo agent (1.87× development speedup at +1.03% estimated cost), with both scoring 100 on the development judge. However, the team trailed solo on an unseen behavioral holdout (2/3 vs 3/3), tighter original size limits, and post-restart storage reduction; under full real-embedding evaluation, both arms—along with the untouched starting revision—stopped behind the exact same 8/13 gate barrier.

![Development wall time and terminal outcomes for one comparison, plus the cost of incomplete work in a separate study](results/evidence.svg)

| Question | Observation | Takeaway and what remains open |
|---|---|---|
| Was parallel work faster? | E5: 1.87× on development wall time including cleanup, estimated cost +1.03% | Time to an accepted deliverable was unobserved; team trailed solo on post-dev checks |
| Did the team break blind spots? | E5: identical values across 76 checks (14 failures), matching the starter and calibration reference | Surrogate dev judge left inherited baseline blind spots untouched; peer team collapsed into delegated builders |
| What happens when the judge is wrong? | E4: 83 → 100 on both unchanged submissions after fixture repair; team spend includes stalled overrun | Faulty fixtures distort both grades and interrupted cost ratios |
| Does criticism reach the final decision? | E6: reviewer refuted an invalid proxy, yet a parallel draft retained it; 3 timeouts cost 54.82% of spend | Can revision-pinned evidence barriers stop refuted claims from propagating? |

The [report](paper/en.md) covers four engineering pilots (P1–P4), six research cases (E1–E6), excluded blocks, one post-evaluation repair series, and threats to validity. There is **no demonstrated general intelligence multiplier**.

## Reproduce the calculations

From the repository root, use Python 3.9+ with the standard library. No installation, model key, network, live repository, or personal dataset is needed.

```sh
python3 -B -m smat_lab check
python3 -B -m unittest discover -s tests -v
python3 -B -m smat_lab report
python3 -B -m smat_lab demo
```

`check` verifies the frozen projection digest, recomputes the metrics, and compares the generated artifacts byte for byte. `report` prints the results. `demo` runs **synthetic** counterexamples. `python3 -B -m smat_lab build` deliberately rewrites only the three derived files in `results/`. Open [the self-contained figure](results/evidence.html) locally, or inspect [metrics.json](results/metrics.json).

### What is available

- [Numeric observations](data/observations.json): aggregated outcomes, error-overlap cells, blinded checks on synthetic data, de-identified attempt costs, and failure flags. Some measurements may still be linkable across sources. [Definitions](docs/evidence.md) give the denominators, ordering, and exclusions.
- [Analysis](smat_lab/analysis.py): cost reconciliation, shared misses, terminal gates, and retry-inclusive accounting.
- [System lineage](docs/systems.md): coordinator-led work, peer decisions, and assigned discovery roles, with their distinct evidence boundaries.
- [Reference mechanisms](smat_lab/core.py) and [counterexamples](smat_lab/probes.py): branch-local stagnation, candidate frontiers, a revision-aware evidence board, and minimal measurement failures.
- [Prospective protocol](docs/protocol.md): matched solo, independent search with synthesis, peer interaction, and a separate decision-rights study. It is a proposal, not a registered or completed trial.

### What is not available

The model-connected runner, host extensions, private tasks, production repositories, conversations, per-user telemetry, credentials, hidden solutions, and original Git histories are not distributed. **Arithmetic reproduction is not end-to-end experimental replication.** The offline demonstrations are not the models that produced the observations. See [scope and disclosure](docs/disclosure.md).

## Status and citation

Research snapshot 1 · [v0.1.0](CHANGELOG.md). Cite the report title, snapshot, and version in [CITATION.cff](CITATION.cff). No DOI, official affiliation, or peer review is implied.

**Licensing:** [MIT](LICENSE) for the code and tests. The reports, documentation, figures, and original data compilations are available under [CC BY 4.0](LICENSE-CONTENT.md) to the extent rights apply. Third-party material is excluded.
