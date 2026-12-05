# Run 49 intermediate reports for the spatial-ring search

The original R775 spatial-ring run finished successfully on 2026-11-28. It used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Its scientific process (PID 3205) returned 0 at 18:57:06Z. All seven job steps succeeded. The reports were committed directly to the original Git return, and the official artifact list is empty. The run tested two complete fitted families. Their final reported full-grid Gram maxima were 10.248033437304642 and 5.564214426416111. The terminal reports and the original account of their finite mesh, curvature and unresolved requirements remain available. [Official run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/46174104900/job/141068805488) · [Original interpretation and all report identities](https://github.com/Rogerhu12/math-research-public/blob/6b78d946e93c619e0f23b8ec1320dac188427558/topics/visible-flex-larger-amplitude/notes/2026-11-28-run49-spatial-rings-and-hard-whole-image-motion.md)

The following ten files contain derived fits and measurements. Their common path is `topics/visible-flex-larger-amplitude/notes/run49-spatial-ring-46174104900-1-stage-NN-return.json`. The original human-readable launch already links each file at its immutable commit. The full status receipt records every byte length and SHA256 under `scientific_documents`, and identifies all fifteen independent inputs under `scientific_inputs`. These fifteen input files total 114044 bytes. Their paths, Git hashes, full sizes and SHA256s were checked at both the source commit and the audited tree `6b78d946e93c619e0f23b8ec1320dac188427558`. Each of the ten individual output blobs and SHA256 values below was independently checked at both the original return and that audited tree. Together they account for **168486 bytes**. [Complete original receipt](https://github.com/Rogerhu12/math-research-public/blob/551fdb544a4fbde3409e663e7d458ad67c115c6c/topics/visible-flex-larger-amplitude/notes/run49-spatial-ring-46174104900-1.json) · [Source and parameter delivery](https://github.com/Rogerhu12/math-research-public/blob/10e5814d73de52150078281c164ae245d9edd276/topics/visible-flex-larger-amplitude/computations/run49-complete-spatial-ring-source-and-launch-delivery.json)

| NN | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| 00 | 14265 | `64a57e663f0e2f48dffca570c714f417714b4800` | `f93b643edc936ee6074233dde99d9ac0a06c1665d6ff740e9490a022f98b002d` |
| 01 | 14445 | `954a4c5b8f126fb9c4dbd051ea3162bc67c4b0de` | `f0fee425dded5313c535f967db8fa52cb12cc05b8419c912ec2f41f5daaf8861` |
| 02 | 14428 | `60485b9830548c0136fc0321b783166cc70938dc` | `b8be23afa25955ba44c1ae9b8d5647ad4ed24cb4f781ef1decae44254d0a39e2` |
| 03 | 14981 | `b39690edd976c25016315f5f1e13536df2d1d268` | `72c7d05c30c6f58c2b35ea50f1a79a5e4749a2ba424411ca3a1d3fb7b81e52e6` |
| 04 | 15160 | `a0e6e26e124b9e9eafbe5d0574c4bb9e71c83e6b` | `639f3e4757ec9bad760ba196ab2a9fd82888f18ff395d401fab275bc455117be` |
| 05 | 15076 | `30046a4e0ae37c283ca6c0f43de56b79220bad83` | `18bdd73226a891e68d3bddd7f0477bc588db38a26bd63a9541b657481067e717` |
| 06 | 17628 | `d8874d54d3a9274e062a4bba47a86d6f83c19eeb` | `1d1201ba5873ff93abf6fb4df5f2cc19c85b7aa766e447839b61a4885ddafebf` |
| 07 | 18392 | `257f49bff615e3a47d017395401963c56c54209a` | `278cfea7772bceaf8025990139465f4b87c2657ec3d7ab9d7a59eac7c48be434` |
| 08 | 21652 | `79cc3099a2cf268857870a5e419ec1e53c07cfa6` | `82474afb9a7e86fd4bf2c131258af94a51736f2f7416192b117c6fe8319183fd` |
| 09 | 22459 | `08224c6b4698366eca8e23ea711d62922c3f2c07` | `860abb266de970eeb8e245a81b9801a6ac21a835a95f55f501be11c6f5ed25ab` |

The two retained terminal reports are stages 10 and 11. Stage 10 is 28320 bytes, Git `857abbfe09e6f283dea4345ceecd00507d0e0eea`, SHA256 `b970ca7a84dbb504f51e5566b7a4a9d7b99363abc3f1eb8263f5da4bb443a8b5`. Stage 11 is 29143 bytes, Git `185fb7ad6fac2a44707552cff97ba6efdfb6b478`, SHA256 `56b14dccc9fa130622a1aa6786ccb85c3bed406dda4f2eb4884c2a85a0229a51`. Both trees give these same Git blobs. The historical final field identities and their two complete mesh series are in the immutable launch links.

## Reconstruct the original observations

In a clean checkout of `10e5814d73de52150078281c164ae245d9edd276`, run the scientific entry below. The original parameter file specifies both families, independent design points, radial and angular checks, time nodes, optimization budgets and all three refinement levels. The producer passes the computed state to subsequent stages in memory and writes `stage-NN-return.json` in its own output directory. The numerical quantities are reproducible by this command. For the exact 2026-11-28 timings, restore the original Git bytes. [Original request](https://github.com/Rogerhu12/math-research-public/blob/10e5814d73de52150078281c164ae245d9edd276/topics/visible-flex-larger-amplitude/computations/run49-spatial-ring-request.json) · [Original fixed parameters](https://github.com/Rogerhu12/math-research-public/blob/10e5814d73de52150078281c164ae245d9edd276/topics/visible-flex-larger-amplitude/computations/bent-spatial-ring-phase-design-v1.json)

```bash
topic=topics/visible-flex-larger-amplitude
export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u "$topic/scripts/resume_20261128/bent_spatial_ring_phase.py" \
  --params "$topic/computations/bent-spatial-ring-phase-design-v1.json" \
  --geometry-source "$topic/scripts/resume_20261126/r775_nonplanar_compensated_section_two_jets.py" \
  --export-source "$topic/scripts/resume_20261128/closed_body_mesh_r772_terminal.py" \
  --out /tmp/run49-spatial-ring-reconstruction
```

At the audited tree, a literal-path search across all 13644 tracked topic paths and 400 `visible-larger-*` workflow paths found the intermediate filename prefix only in the original pinned-link launch and the historical status receipt. A separate search for run ID 46174104900 across the computations, scripts and workflows found no executable or input reader using it. The observer publishes fresh reports created in its runner output. Stage 00, for example, can be restored with its exact historical timing by the following command followed by a SHA256 check against the table.

```bash
git show 551fdb544a4fbde3409e663e7d458ad67c115c6c:topics/visible-flex-larger-amplitude/notes/run49-spatial-ring-46174104900-1-stage-00-return.json > /tmp/run49-stage-00.json
sha256sum /tmp/run49-stage-00.json
```
