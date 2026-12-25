# Contributing research

Submit only material you have the right to share under the relevant [code](LICENSE) or [content](LICENSE-CONTENT.md) license. Do not submit private traces, credentials, authenticated URLs, unpublished third-party code, usage screenshots or user prompts. Do not post proprietary artifacts to public issues for troubleshooting.

## Useful contributions

- A **minimal synthetic counterexample** to a measurement or coordination assumption.
- An **independent replication** on new, rights-cleared tasks that can be distributed in full.
- A **negative result** including incomplete attempts, stop criteria, uncertainty and the baseline.
- An **erratum** giving snapshot, case ID, old statement, corrected calculation and a public reproduction.

For a new study use [the design draft](docs/protocol.md). Record model/version labels, reasoning effort, task and judge revisions, worker and spending ceilings, unit of randomization, endpoint, cache policy and missing-usage treatment **before** unblinding. Distinguish a protocol suggestion from an observed result. Do not infer model rankings from roles assigned to different tasks.

## Offline checks

Run from the repository root:

```sh
python3 -B -m smat_lab check
python3 -B -m unittest discover -s tests -v
```

A changed projection is a new snapshot, not a fix to make a test green. Preserve the previous snapshot in version history, review the source boundary, update the digest explicitly, regenerate the results and document the changed denominator and conclusions. Do not use the historical synthetic examples as a new blind test.

## Decision policy

Research observations, hypotheses and adopted behavior are separate. Propose a mechanism only with its triggering condition, expected effect, counterexample and retirement rule. A deterministic defect can justify a regression test. An observed association in one case is not a reason to mandate a team-wide policy. Changes to the release scope, licensing and any new project-funded model runs require maintainer approval.
