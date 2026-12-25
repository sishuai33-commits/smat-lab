# SMAT Lab

**When does a team of agents do more than finish sooner?**

[简体中文](README.zh-CN.md) · [Read the report](paper/en.md) · [Evidence register](docs/evidence.md) · [Next study](docs/protocol.md) · [How to contribute](CONTRIBUTING.md)

An independent, longitudinal research project on self-managing agent teams. Inspired by [Zhang et al.](https://arxiv.org/abs/2612.34628); **not** the authors' repository, a benchmark replication or a model service. This first research snapshot is a retrospective case series, not a peer-reviewed publication.

## What the first snapshot shows

In **one matched engineering case**, the three-agent development run took 929 seconds including cleanup, compared with 1,737 for a solo agent. At that point both had 100 points. A separate behavioral check then rejected the team submission. Neither submission passed the full terminal evaluation. That distinction is why this project reports the cost of unsuccessful work alongside speed.

![Development wall time and terminal outcomes for one comparison, plus the cost of incomplete work in a separate study](results/evidence.svg)

| Question | Observation | What remains open |
|---|---|---|
| Was parallel work faster? | E5: 1.87× on development wall time including cleanup, estimated cost +1.03% | Time to a fully accepted result was not observed |
| Did the team fix the solo blind spots? | E5: identical rank/flag values on 76 checks, including 14 failures | Which part of the shared environment caused this? |
| What happens when the judge is wrong? | E4: 83 → 100 on both unchanged submissions after a fixture correction | How can teams distinguish a broken instrument from a bad solution? |
| Does criticism reach the final decision? | E6: a reviewer rejected an invalid proxy; a parallel draft still used it | Can revision-aware evidence reduce stale conclusions? |

The [report](paper/en.md) covers four engineering pilots, six research cases, exclusions, one post-evaluation repair series and limitations. There is **no demonstrated general intelligence multiplier**.

## Reproduce the calculations

From the repository root, use Python 3.9+ with the standard library. No installation, model key, network, live repository or personal dataset is needed.

```sh
python3 -B -m smat_lab check
python3 -B -m unittest discover -s tests -v
python3 -B -m smat_lab report
python3 -B -m smat_lab demo
```

`check` verifies the frozen projection digest, recomputes the metrics and compares the generated artifacts byte for byte. `report` prints the results. `demo` runs **synthetic** counterexamples. `python3 -B -m smat_lab build` deliberately rewrites only the three derived files in `results/`. Open [the self-contained figure](results/evidence.html) locally, or inspect [metrics.json](results/metrics.json).

### What is available

- [Numeric observations](data/observations.json): aggregated outcomes, error-overlap cells, blinded checks on synthetic data, de-identified attempt costs and failure flags. Some measurements may still be linkable across sources. [Definitions](docs/evidence.md) give the denominators, ordering and exclusions.
- [Analysis](smat_lab/analysis.py): cost reconciliation, shared misses, terminal gates and retry-inclusive accounting.
- [System lineage](docs/systems.md): coordinator-led work, peer decisions and assigned discovery roles, with their distinct evidence boundaries.
- [Reference mechanisms](smat_lab/core.py) and [counterexamples](smat_lab/probes.py): branch-local stagnation, candidate frontiers, a revision-aware evidence board, and minimal measurement failures.
- [Prospective protocol](docs/protocol.md): separate solo, equally funded independent exploration with final synthesis, and peer interaction. It is a proposal, not a registered or completed trial.

### What is not available

The model-connected runner, host extensions, private tasks, production repositories, conversations, per-user telemetry, credentials, hidden solutions and original Git histories are not distributed. **Arithmetic reproduction is not end-to-end experimental replication.** The offline demonstrations are not the models that produced the observations. See [scope and disclosure](docs/disclosure.md).

## Status and citation

Research snapshot 1 · `0.1.0-rc.1` · local review candidate. Cite the report title, snapshot and version in [CITATION.cff](CITATION.cff). No DOI, official affiliation or publication status is implied. Public licensing and distribution are pending owner review; see [release notes](CHANGELOG.md).
