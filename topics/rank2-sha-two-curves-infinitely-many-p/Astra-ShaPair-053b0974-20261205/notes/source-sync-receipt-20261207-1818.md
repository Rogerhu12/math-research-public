# Actual native partial clones and pulls, 2026-12-07 18:18 UTC

The native execution host became available again at 18:17 UTC. The previous `/tmp` checkouts were absent and the remaining workspace directories were not complete Git repositories. Two fresh, separate checkouts were therefore made with `git clone --filter=blob:none --depth=1 --no-checkout --single-branch --branch main`, sparse checkout, checkout of main, and an actual `git pull --rebase --no-stat --quiet origin main`. Both operations completed successfully; this receipt does not treat API reads as pulls.

| Repository | Actual pulled main | Completion UTC | Native checkout |
|---|---|---|---|
| Public | `91bf818854ff7d7a144ad6b86a58c23cccd8f6a8` | 2026-12-07 18:18:53 | `/tmp/sha-pair-053b0974-public-1819` |
| Private | `6db611c56a5e586d7343a6c519dbd7dab48302c0` | 2026-12-07 18:18:54 | `/tmp/sha-pair-053b0974-private-1819` |

Both status checks were clean and both configured partial-clone filters were `blob:none`. The public root README blob remained `b9484a599d60e395cafa7258690df32bca330fc2`; the public topic README remained `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`; the private root README remained `f91824ac60d4bc6180e9920d249caacfde83f714`. No rule differences therefore needed to be read. The private 957 HANDOFF was read from the actual checkout and remained blob `149d4ab8d5a7d86a0854a1bbe1f1cb285f146a99`, already read completely and attributed in the previous receipt.

At 18:17:57 UTC the GitHub core API again returned an explicit rate-limit 403. API requests were put into backoff until 18:28 UTC; the actual Git transport and mathematical work continued. Authentication was supplied only in the transient command environment and process arguments, with no token file, stored credential or credential-bearing Git remote. The next actual pull deadlines from these receipts are 19:18:53 and 19:18:54 UTC.

At 18:23 UTC a later native command failed before execution with an exec-server transport-disconnected error; the environment then reported reconnecting and offline. This later failure does not invalidate the two actual successful receipts above. Publication was retained in session memory for the next available transport.

The single API recovery probe at 18:28:03 UTC succeeded at public main `2d03d641842d02f09f9a7ddabc309f0df0c6f948`. This was an API observation, not an additional actual pull.
