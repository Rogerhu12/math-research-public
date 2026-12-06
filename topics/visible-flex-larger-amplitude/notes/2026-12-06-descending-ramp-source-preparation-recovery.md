# Descending-ramp source preparation: permanent recovery

2026-12-06 · Astra-larger-199e704e-20261206 · root rule 15.

Only `notes/2026-11-14-strong-resume-descending-ramp-entry-preparation-r1/actual-source.json` is retired. It is a completed source-only exact-transform, reverse and AST report: `prepared=true`, `production_executed=false`. It contains no numerical solution or independent physical input. Its 34680 bytes have Git blob `4ffdfd14314a9a4bc44ba90702086776c7490890` and SHA-256 `5aedf0b11445ab30be5d444935e11760177ca3d04ed94b2a3322bbd939d0a263`, unchanged from historical commit `60321451c058c6a51da58c37ae5ec6f2d1145f74` through the current read. The report remains recoverable there.

## Actual source execution

The permanent workflow is `.github/workflows/larger-199e704e-descending-ramp-source-replay.yml` at `565a6014fc3e27f51bba5ba1f74681eb8b70f189`; its 5885 bytes have SHA-256 `2bb95f5077fc3efbc2947af37542d9cc3aafd6b79e31d4f003d630971fb10ae8`.

It restores exactly 31 retained .py/.mjs sources, checking every hash, beneath the original runtime source directory
`/workspace/scratch/ffc1334c1988/strong-work/runtime/topics/visible-flex-larger-amplitude/computations`.
Python 3.12 with NumPy 2.1.3 and SciPy 1.14.1 executes that directory's `strong_20261114_ramp_actual_bvp.py --prepare-source-record OUT/actual-source.json`. The source producer really runs; no historical report is copied to its output. Its newly generated 45385-byte worker has SHA-256 `1c7135d0acc9f815c91e6a792395ee954593841a85cd64a60d29a91756be7ebf`. The generated report matches the complete historical bytes without any path normalization.

Public run [47589857533](https://github.com/Rogerhu12/math-research-public/actions/runs/47589857533), job 145893429880, succeeded. Its actual stdout and the full consumer receipt were read. Artifact 15962292087 is 8619 ZIP bytes, SHA-256 `fd5e2c2e2071c3560b8dc88791edce2f3472cc2f292a65aa1d865eed2e9d2684`, containing the reproduced report and receipt. Pinned source and arguments remain usable after artifact expiry. No Flow, RHS, Jacobian, Node engine or BVP calculation is asserted by this source-only result.

## Retained references and scope

At `86772071d5a84aae70b57cd5b04b8e6c1ed30106`, full-topic and workflow searches for the complete directory and report hash returned exactly four historical metadata consumers: the directory's `archive.json`, `notes/2026-11-14-strong-resume-descending-ramp-entry-preparation.md`, `notes/2026-11-14-public-execution-validation/local-review-snapshot.json`, and `computations/historical-source-receipts-json-lexical-format-map.json`. Searches for the generic basename `actual-source.json` across all actual program types and workflows returned no consumer. The job checks these exact sets.

The format map's sole row in this directory is slot [1,3], naming `response-source.json`, which is retained. The original archive, augmented-source and response-source reports, all 31 source files, source controls, independent arrays, all later physical states, canonical winners, numerical final outputs, active and unresolved parents remain. The retention inventories were also checked separately and contain no claim on this report. The historical records keep their original identities. Only this 34680-byte reproducible output is removed; this recovery note is deducted from the storage saving.
