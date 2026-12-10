# Source90 actual source refresh request

At 2026-12-10 05:01 UTC the existing source-read job 148881223499 was rerun through the authorized Actions job interface. The request succeeded, and the latest attempt of run 48466934693 has new job 148912864509, initially in progress. No actual pull is claimed until the full new log is read. The pending source-sync-request.txt change was restored to its exact prior content, to avoid also triggering a duplicate push workflow.

Local private recovery made a sparse index after an interrupted clone; its literal pull then timed out. No private native actual-pull success is claimed. The 04:50:12 hourly private deadline passed during these interruptions. The last successful private read remains Source89 at 03:50:12 UTC; the live Actions refresh is continuing.

Public native pull receipts include 2639cbd58818a56faa9bcd3136dc93e1bfc77f20 at 04:48:14 UTC and cada84258b79e4705c17137b05756005e4035f50 at 04:49:19 UTC, with both rules unchanged. Subsequent host interruption left a rebase in progress; its already-completed metadata was preserved, the sole stale lock in this session-owned clone removed after checking no process was working there, and the original rebase was continued normally. No ref was forced or work discarded.

The issue-comment creation endpoint remained rate-limited at 04:47 UTC; its next retry is delayed. Full mathematical drafts remain on persistent scratch, with raw hashes previously verified. The execution-state cache was lost on the environment switch at 05:02, so it is not treated as durable storage.

## Earlier prepared request, not an actual pull

Source sync 90 request, session Astra-ShaPair-053b0974-20261205. Prepared at 2026-12-10 04:44 UTC.
Use the unchanged sparse partial-clone and literal-pull workflow on both main branches.
Previous successful Source89 run 48466934693, job 148881223499: public 5e7f006f5f1e797a1a4b5645ee28454810f2ed1a at 2026-12-10 03:47:47 UTC; private bc763954c78522d2cad1ef7a3e883067cabc324d at 03:50:12 UTC. Root read the complete 7379-character / 7381-byte log; all three rule blobs were unchanged and both worktrees clean. The next private actual-pull deadline is 2026-12-10 04:50:12 UTC.
R295 is published at 1fbe7dfe584783ed30360838851f5958ba32ce44, mathematical commit 54b37104321bfba6a141b33b3d8cdece749bee3c. Last successful native public pull: 386f1125d05685556eba8098d3fd9027a66a1068 at 04:41:05 UTC, both public rules unchanged. R296 was locally committed as d22e221abba8e07ede2ba3d9536dcf7165c67cf9, but its publisher process failed to launch at the execution-host capability handshake. The persistent clone has now recovered; a literal pull and ordinary rebase retained all five exact native file hashes, with local rebased R296 commit f1c899da77d028efd78bfb3de2eb53c1384fbe69. The prepared API recovery was not published. Native publication is pending while the content-creation limit backs off. The source89 public and private read-scope receipts are complete; new private mathematical contents are not reproduced.
The existing workflow emits commit/time/rule metadata, not private source contents. Read the complete new job log before recording success; compare rules immediately and audit increments separately. Requests, queued jobs, API fetches and interrupted process starts are not actual-pull successes.
