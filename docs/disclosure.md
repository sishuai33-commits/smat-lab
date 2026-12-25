# Artifact and privacy boundary

## Three distinct claims

1. **Computational repeatability:** derived comparisons in the metrics file can be recomputed from the numeric projection. Grades, group usage totals and repair measurements are recorded inputs, not independently re-derived from model sessions. Synthetic examples are separate illustrations. The offline package checks a frozen digest, marginal counts, clock ordering, usage arithmetic, status groups and derived artifacts.
2. **Historical provenance:** the maintainers compared local, non-public experimental records. The public format does not let an external reviewer independently establish that these were the only observations or that the raw records were correct.
3. **Independent replication:** rerunning a study with systems, models, tasks and judges is a separate effort. This release is not an end-to-end reproduction package. New studies should use redistributable task data and publish controls prospectively.

## Disclosure policy

A new repository is populated from a positive list of newly prepared materials. No parent history is imported. Numeric fields are selected in a local audit workspace; strings, arbitrary metadata and unknown fields are not copied from raw observations. Public labels such as E5 are study-specific, not hashes of private identifiers. Text is written separately. No personal or business dataset is needed to run the examples.

| Material | Decision |
|---|---|
| Technical narrative, literature links, measurement rules | Include; do not mirror other authors’ papers or code |
| Aggregate score cells, synthetic check positions, elapsed durations and catalog estimates | Include with stated units and limitations |
| Per-worker costs in E6 | Round to four decimals; use group totals for exact arithmetic |
| Session text, personal records, raw telemetry, absolute dates and times of runs, machine paths, user names, endpoints and tokens | Withhold |
| Original task trees, actual integrations, credential adapters, third-party model assets, live runner, raw archives and debug captures | Withhold pending a separate review of ownership, permissions and distribution safety |
| Synthetic probes, analysis and derived figure | Include, clearly labeled as retrospective or illustrative |

A content hash detects change, not ground truth or anonymity. Sparse results, costs and public model labels can still be linked to another description of the same research. An owner must decide whether that residual risk and the public attribution are acceptable before publication. If not, coarsen or remove the affected fields and regenerate the claims. A public hosting account may itself identify the publisher even with neutral Git metadata.

## Publication boundary

This is a local review candidate. A license is **not** granted by the presence of these files. Before a public release, confirm the publishing account, attribution, repository name, license scope for code, data and manuscripts, and the exact reviewed tree. Verify a clean export rather than pushing an experimental working directory. Serve no untrusted logs or live secrets. If a sensitive item is discovered, stop release, notify the owner privately, replace the candidate with a clean export and review the history as well as the working tree. Revocation of any leaked secret is a separate owner-controlled action.

## Roadmap

- First: a reviewable baseline with reproducible analysis, preserved failed trials and correction policy.
- Next: a rights-cleared public task and isolated baseline policies, with application-independent evaluation. Publish study material only after the held-out comparison is locked.
- Later: a separately reviewed portable implementation of the peer execution layer. Do not publish host-specific model access or personal tooling under the assumption that anonymized metrics make the rest of the system safe.
