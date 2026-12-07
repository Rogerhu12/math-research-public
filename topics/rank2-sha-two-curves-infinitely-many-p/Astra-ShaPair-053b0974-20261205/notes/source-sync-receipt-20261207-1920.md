# Actual source pulls after native recovery

The earlier successful public and private pulls were at 18:43:06 and 18:18:54 UTC respectively; their exact receipts are retained in the previous source-sync notes. The request committed at `0f910d8e51e30419042e2b3e7b1a3433a12e762e` also asked the authorized read-only runner to synchronize both sources. Its Actions receipt has not been obtained: native execution repeatedly disconnected, and workflow-run reads at 19:13:41 and 19:21:01 UTC returned GitHub primary-quota 403. No API observation or unobserved runner result is counted as a pull.

At 19:15:38 and 19:16:23 UTC new native sparse partial clone attempts were started; each was terminated after a 45-second timeout without a successful pull. The previous native directories had disappeared. At 19:19:35 UTC new independent clones used `git clone --filter=blob:none --depth=1 --no-tags --sparse --single-branch --branch main`, followed in each new checkout by the literal command `git pull --rebase --no-stat --quiet origin main`. Both commands completed successfully:

| Repository | Actual pulled main | Successful pull observed, UTC |
|---|---|---|
| Public | `52b1600f4a0177159c166e1f8e4209b3cab02c39` | 2026-12-07 19:20:05.513592 |
| Private | `0331265e3990c968115c95b6a749caeef7fd7a3b` | 2026-12-07 19:20:13.991649 |

Both worktrees were clean. After these actual pulls, the public root README was `b9484a599d60e395cafa7258690df32bca330fc2`, the topic README was `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`, and the private root README was `f91824ac60d4bc6180e9920d249caacfde83f714`. All match the already-read rules, so there is no new rule difference to read.

The private hourly deadline of 19:18:54 UTC was exceeded during these failures; the successful receipt is recorded at its real later time. Research and preservation of the pending proofs continued throughout. The next deadlines from these successful receipts are 20:20:05 and 20:20:13 UTC. Credentials were used only transiently in the authorized command line and were never written to a file or commit.

A non-fast-forward push was followed immediately by a successful literal pull --rebase at 2026-12-07 19:26:05 UTC, reaching local rebased commit `1142de3698efe5aa47b10f59f21386f854338ed2`; both public README pins were checked again and unchanged. This local commit includes the rebased pending result.
