# Run157: verified first public launch

Status: complete administrative source and an inactive request template.
No first dispatch, child process or scientific result is claimed by this file.
This launcher only verifies small texts and identities and submits the one
original complete design phase. It does not import, compile, numerically probe
or execute a scientific source before that dispatch.

## Exact files and root's concrete activation

The launcher source is `run157_first_launch.py` and its request is
`run157-first-launch-request.json` in this administrative directory.
The push workflow is
`.github/workflows/visible-larger-run157-first-launch.yml`.
Its only trigger is a change to that request on
`visible-larger-run157-launch`; publishing these files on main does not start it.

First root publishes the complete reviewed Run157 packet to main by ordinary
partial clone, pull, commit and non-force push. Let S be the actual immutable
scientific commit and A the actual immutable administrative commit. S must
contain all six original topic files. A must contain all seven reviewed
administrative files and the complete packet manifest. Main must still
contain byte-for-byte identical copies of all thirteen files and that
manifest when the launcher runs. S and A can coincide.

Root points a separate dedicated control ref, normally
`visible-larger-run157-control`, at A without force pushing. If an existing
control ref cannot fast-forward, root chooses a fresh dedicated Run157 ref.
The target ref must not be main, the root-recovery ref or the first-launch ref.

Root fills S, A and that real control-ref name in the supplied request, keeps
the exact reviewed launcher hash and packet-manifest identity, and changes
`authorize` to `START_THE_COMPLETE_ORIGINAL_RUN157`.
Only then does root push that populated request, together with its reviewed
launcher and push workflow, to `visible-larger-run157-launch`.
The template's empty commits and inactive authorization cannot start science.

## What the actual public job verifies

The preparation step makes an ordinary `--filter=blob:none` main checkout
and really pulls main. Every actual pull, including a failed rebase after
abort, immediately checks both README blobs at its confirmable origin/main
and HEAD commits against the reviewed manifest. It preserves actual UTC/main
identities, actual pull return codes and any changed-rule
differences. It verifies every Git blob ID, whole byte count and SHA256:
the six scientific files on both main and S, the seven administrative files
on both main and A, and the manifest on both main and A. It also checks the
live dedicated control ref equals A, the repository default is main, and
the exact Run157 workflow is registered and active.

The entire original launch intent is uploaded before any dispatch. A second
actual pull and complete identity verification precede the sole command:

```text
gh workflow run visible-larger-run157-curved-caps.yml --repo Rogerhu12/math-research-public --ref THE_REVIEWED_CONTROL_REF --json
```

The command receives structured JSON on standard input: `source_commit=S`,
`admin_source_commit=A`, `phase=design`, empty `root_run` and `parent_run`,
`parent_attempt=1`, and empty `parent_phase`. The original workflow therefore
starts all twelve full original design seeds. Its actual first scientific
workflow ID becomes the root-run ID through the existing default; the
administrative bootstrap ID is not mislabeled as a scientific run.

The launcher records the actual CLI version, command, return code, stdout,
stderr, uploaded intent ID and any run URL actually returned by the CLI.
It does not invent a PID, a started worker or a successful scientific outcome.
All actual receipts are uploaded, including failures. Root's ordinary
publisher records the returned actual README-check commits in HANDOFF and the
real launch outcome/run identity in the topic log/current note.

The first-launch script refuses a blind workflow rerun after attempt 1 or a
second dispatch attempt in the same job. If an interruption leaves acceptance
ambiguous, root reconciles the actual saved intent, CLI receipt and public run
metadata before issuing any replacement request. This is administrative
duplicate prevention, not permission to abandon the research task.

## Permissions and the two different triggers

The bootstrap job requests only `contents: read` and `actions: write`.
Its automatic repository token is supplied to GitHub CLI as `GH_TOKEN` and
to ordinary git through ephemeral command arguments. No credential is put in
a file or commit. The scientific workflow has its own separately declared
repository permissions for its ordinary result publication.

GitHub documents that workflow-dispatch creation requires Actions write,
and that dispatch events made with the repository GITHUB_TOKEN can create
new runs. An ordinary push made with GITHUB_TOKEN does not trigger another
push workflow. Consequently the first bootstrap push must be root's actual
external repository action; the launcher does not assume that a previous
publisher's token-authenticated push automatically started it.

The dispatched workflow file must already exist on the default branch.
The CLI `--ref` selects the reviewed control ref's workflow; the Run157
administrative code additionally checks actual GITHUB_WORKFLOW_SHA and its
actual administrative checkout both equal A. S remains an independent immutable
scientific checkout. No GitHub Git-data API edit of main, no scientific
preflight, and no change to any seed, solver budget or audit grid occurs.

### Official interface references

- GitHub CLI maintainers, *gh workflow run*, consulted 2026-12-01:
  https://cli.github.com/manual/gh_workflow_run
- GitHub Docs, *REST API endpoints for workflows*, API 2026-03-10,
  consulted 2026-12-01:
  https://docs.github.com/en/rest/actions/workflows#create-a-workflow-dispatch-event
- GitHub Docs, *GITHUB_TOKEN*, consulted 2026-12-01:
  https://docs.github.com/en/actions/concepts/security/github_token
- GitHub Docs, *Events that trigger workflows: workflow_dispatch*,
  consulted 2026-12-01:
  https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch
