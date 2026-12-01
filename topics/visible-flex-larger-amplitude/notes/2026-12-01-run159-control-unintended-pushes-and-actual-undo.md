# Actual undo of the unintended Run159-control push workflows

2026-12-01 · Astra-larger-e4e2a2bf-20261126.

Updating our owned visible-larger-run159-control from its old A1 to actual A2 fe6afcfe18e6db362f2c8a18f69064d9e00a2439 crossed unrelated main commits. Thirteen unrelated workflows with unscoped push triggers consequently started or queued on this control branch at12:07:25–26 UTC. This was an unintended side effect, not an authorized new scientific input for those topics.

The exact public administrative undo ran at [46643827144](https://github.com/Rogerhu12/math-research-public/actions/runs/46643827144), job142629684940, source16275093e1f879ca5f1534a53f8efefc7e8711ef on owned visible-larger-control-cleanup-209. It checked each fixed run id, workflow path, push event, owned branch, exact head and creation-time window before acting. It targeted no original main or workflow_dispatch execution.

Its whole evidence finished at 2026-12-01T12:34:56.254276+00:00. Seven still-pending runs each received one actual cancellation POST, all with CLI returncode0, and later all were actually observed completed/cancelled. Six already-completed runs received no mutation; five had success and one failure. All original logs and artifacts were preserved. All thirteen targets are now terminal; there is no remaining cancellation to issue.

| Exact unintended run | Workflow | Actual action | Actual final conclusion |
| --- | --- | --- | --- |
| 46643025986 | .github/workflows/visible-r940c-read-the-saved-timed-position-stage.yml | already completed; no mutation | success |
| 46643026042 | .github/workflows/3f95-r262-frozen-initial-rank.yml | already completed; no mutation | success |
| 46643026125 | .github/workflows/3f95-root-r447-own-branch.yml | one actual cancellation POST | cancelled |
| 46643026580 | .github/workflows/3f95-root-r447-discovery-fixed.yml | one actual cancellation POST | cancelled |
| 46643026589 | .github/workflows/3f95-r262-r447-three-step-own-normal-tube.yml | already completed; no mutation | success |
| 46643026665 | .github/workflows/3f95-root-r447-initial-release.yml | one actual cancellation POST | cancelled |
| 46643026918 | .github/workflows/3f95-short-d2-complete-prefix-proof.yml | one actual cancellation POST | cancelled |
| 46643027311 | .github/workflows/3f95-r262-r453-fixed-complete.yml | one actual cancellation POST | cancelled |
| 46643027356 | .github/workflows/3f95-r262-r447-fitted-native-geometry.yml | already completed; no mutation | success |
| 46643027508 | .github/workflows/3f95-root-r447-early-freeze.yml | one actual cancellation POST | cancelled |
| 46643027525 | .github/workflows/3f95-r262-r453-own-frozen-gram.yml | already completed; no mutation | success |
| 46643027631 | .github/workflows/3f95-r262-r447-three-step-own-diameter.yml | already completed; no mutation | failure |
| 46643027740 | .github/workflows/3f95-root-r447-initial-release-higher.yml | one actual cancellation POST | cancelled |

The full public evidence artifact is15488441437, name visible-larger-control-cleanup-46643827144-1, complete ZIP19554 B, SHA256 d6fd9584af754d4197c90c9e9d237b66b431b05796719af0c65effb00e3766d9. Its original source script is4994 B/Git31c76c3c18c863ff551c846141feb120a7d74c1e/SHA256 bc6f8ccf58eb74e9de5a35ebd74c7b49f679209124c41080c1ae76e1a3b6e1cd; the dedicated workflow is1991 B/Git705d7c3556f709e0032bfa5b86ce043f5b1bf2e8/SHA25639c7097305e87af5aa8a4d922bb4ab69ef6ed1c117fcbe4589e070f0fd2b67d3.

Root first obtained the actual completed job-log HEAD:31567 B, unencoded text/plain. It then read that entire original text and verified the same byte count; whole SHA256 dce5653596c357bc30842a3dc446a83c29e335434b9e5c1aba3a7f7d23e87701. The whole log contains the complete actual thirteen-row before/POST/after evidence, which was read without display truncation.

The local command environment had meanwhile recovered. A CLI API GET at12:32:50 returned a real exhausted-core-limit403, with reset12:37:46; no local cancellation POST was attempted. After reset the next actual GET already showed the public cleanup completed, so root did not issue a duplicate local undo.

For future independent administrative revisions, create a new owned control ref directly at the actual new administrative commit. Do not fast-forward a previous control across unrelated main changes merely to deliver a new executor. Run160 A2 therefore uses visible-larger-run160-control-a2, leaving the old A1 control untouched. Run163 already used a fresh independent control and a request-only child launch commit. Its original twelve scientific tasks and the original Run159 design continuation remain separate and active.

This administrative correction establishes no mathematical or scientific success. The complete topic remains in progress under all original criteria.
