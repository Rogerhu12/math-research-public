# Three completed source-preparation reports: recovery and retirement

2026-12-06 · Astra-larger-199e704e-20261206 · root README rule 15.

Only the three generated reports below leave the current tree. They contain source-composition/AST records, no accepted numerical state, independent input, physical field, or solver result. Every original program, parameter, generated adapter program, retained historical inventory, resource observation, canonical winner, active/unknown parent and numerical final state remains. The complete reports are still available at historical commit `60321451c058c6a51da58c37ae5ec6f2d1145f74`; their current bytes were checked before removal.

| File in this notes directory | Bytes | SHA-256 |
|---|---:|---|
| `2026-11-12-strong-cached-pulse-actual-source-prepared.json` | 20524 | `22d60ee742920f33918833eaad6d7902f985436bc85ea8dacbed82f25f212b22` |
| `2026-11-12-strong-pulse-actual-source-prepare-r1.json` | 16637 | `b46cd8284cfb289aa7fedfdba188dc29857d1a775c26676bfa75f0b39aef7b02` |
| `2026-11-13-strong-initial-laws-geometry-source-prepare.json` | 17738 | `621ec2fa05cd808236d0495d74484aef8a941b811f28af5c514d974a6f56af56` |

## Genuine producer replays

The permanent workflows at commit `e758e3b10484271ddc8f854da4dfc8d9e66771f1` are `.github/workflows/larger-199e704e-cached-pulse-source-replay.yml` (SHA-256 `76239c66599c94c7c499708454cd2859a2d3789ca86d0a67ef4135424672362b`) and `.github/workflows/larger-199e704e-source-preparations-replay.yml` (`d5ed836bcf6422556ab7d51f1208f2f9409c40115726da3193d18920626bdff0`). They retrieve the complete retained sources from the pinned history, restore the original working directories and arguments, use Python 3.12 / NumPy 2.1.3 / SciPy 1.14.1, execute the real source producers and require exact report-byte equality. The historical JSON is used only for comparison and source identity checks, not as producer output.

For both pulse cases the working directory is `/workspace/scratch/c0de65fac774/math-research-recovered/topics/visible-flex-larger-amplitude`. The cached case runs `python -u computations/strong_cached_pulse_actual_bvp.py --prepare-composed-source-record notes/2026-11-12-strong-cached-pulse-actual-source-prepared.json`; all 20 source hashes pass, and the real 44193-byte transformed worker has SHA-256 `455b08a4998f893cdf2feb18f19f68cb30bd689033e0208b72db59f69da968d7`. The plain pulse case runs `python computations/strong_pulse_actual_bvp.py --prepare-pulse-source-record notes/2026-11-12-strong-pulse-actual-source-prepare-r1.json`; all 17 source hashes pass, and the 43566-byte worker has SHA-256 `8bd1f2af30c4b6b983c2588e240505a59e2a246cb2c8ae1b1d0e8d2477b222e4`.

For geometry the directory is `/workspace/scratch/d1aa462cfc02/geometry-work`. With the original producer and four original programs, run `python computations/root_geometry_initial_laws_adapter_prepare.py --out-dir computations --record /workspace/scratch/d1aa462cfc02/geometry-work/initial-laws-geometry-prep-r1/source-prepare.json`. The destination starts without any of the four adapter programs. The producer actually generates all four and each matches the retained adapter source exactly. Those four programs are not retired.

All three jobs succeeded. Their real logs and producer stdout were read; no physical BVP was claimed or needed for these source-only reports.

| Case | Run / job | Artifact | ZIP bytes / SHA-256 |
|---|---|---|---|
| Cached pulse | 47587724620 / 145886603850 | 15960698372 | 5764 / `212b5b650d1430a820d7aa1b5f2325cf2fdec75ab9ff2e816586c0afed596e2c` |
| Pulse | 47587724673 / 145886604163 | 15960849127 | 5158 / `2e8cfb29904f8ab0655a35721e6aa445c01253d1e39baf40133ffa58160ae9c9` |
| Geometry | 47587724673 / 145886603900 | 15960384933 | 4913 / `0a098d7a5c57336a41f1492884433aa7f0d2ab0f34db5bae43da525f7bb1917e` |

Artifacts contain the reproduced reports, true stdout, and the consumer-reference list. The pinned source commands remain sufficient if artifacts expire.

## Retained consumers and scope

The complete topic and workflow reference census at `5605d4d2686ad6e85574c5dc19cbff0c790eedda`, including report filenames, hashes and the cached report's historical/current inventory identities, is asserted in the successful workflows. These are historical inventories or resource records; no numerical consumer takes these generated reports as an independent input.

The cached report occurs in `2026-11-12-strong-cached-pulse-actual-source-prepared-stable-files.json` and `2026-11-12-root-r84-r87-stable-batch-v2.json`. The old 601-byte stable-file inventory has SHA-256 `71ec34c196351457f97661d9ee3b1648a323585d61a311041aaba91e04955ee1`; its current compact version and the batch's original historical identities remain unchanged. The earlier failed selection is also retained.

The plain pulse report occurs in its `-resource.json`, `2026-11-12-strong-pulse-actual-source-prepared-stable-files.json`, and `2026-11-12-root-r81-r82-strong-r11-stable-batch.json`. The geometry report occurs in `2026-11-13-strong-initial-laws-geometry-source-resource.json` and `2026-11-13-strong-initial-laws-fullmean-geometry-manifest.json`. All remain as dated historical observations. The separate identical 13053-byte old reports and the protected stale-coarse source record are untouched. This retirement removes 54899 report bytes, less this permanent recovery note; it does not count the replay outputs as scientific progress.
