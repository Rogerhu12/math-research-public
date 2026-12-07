# Source refresh and the next read-only retry

The public actual sparse partial clone and literal pull completed at 2026-12-07 19:55:46 UTC, reading 9cf9be6d6919234c6d07ca60fdd0e8f55648f438. The next actual public pull, immediately before R57 sixth publication, completed at 20:00:14 UTC, reading f523307355923ff4c6a16b688f5dbb885f8a0916. In both cases the root/topic README blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, unchanged.

The private clone attempt's subsequent pull timed out; a native retry launched at 20:04:25 UTC ended with fetch terminated by signal 9. Neither is recorded as a successful pull. Its latest actual success remains 0331265e3990c968115c95b6a749caeef7fd7a3b at 19:20:13 UTC, root README f91824ac60d4bc6180e9920d249caacfde83f714; deadline 20:20:13 UTC. A new root-rule-13 read-only source-sync request was prepared while native retries continued; the later recovery paragraph records why it was not sent.

GitHub connector reads explicitly returned the primary rate limit at 20:05 UTC. They are backed off; the existing native checkout and proofs remain available. API reads never count as actual pulls. Pending issue receipts are retained exactly and will be sent once available.

Every appended public pull receipt below records fetched remote main, not a temporary local rebased result.

Recovery at 20:23 UTC allowed fresh native sparse partial clones. Actual literal pulls completed successfully for public main fe15adc3600f79f46f1b4db18801a09028b6f6bf at 2026-12-07 20:25:19 UTC and private main 28942589495d5e31e0c4c194ff7d34d38193c4d8 at 20:25:20 UTC. All three previously read README pins were unchanged; both checkouts were clean. The private actual-pull interval exceeded one hour by 5 minutes 7 seconds. The failed attempts and API reads are not retroactively counted as pulls. Since both native pulls are now complete, the prepared new Actions request was not sent. New deadlines are 21:25:19/21:25:20 UTC, updated by any later actual public rebase below.

Public literal pull --rebase completed at 2026-12-07 20:28:24 UTC; fetched remote main 8289b252a7433dfbd3b5be335b370da50c1a0189. Both public README pins were unchanged.

The native execution environment lost its transient clone after the seventh publication. A fresh public sparse partial clone followed by literal pull --rebase completed at 2026-12-07 20:37:15 UTC, reading 1900b70d8e098db26ddb7866e0ff9044327964ca; both public README pins were unchanged and the checkout was clean.

Public literal pull --rebase completed at 2026-12-07 20:39:20 UTC; fetched remote main 0ff7fcb8983ea1867ed30aa2879e5d69a085e984. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-07 20:44:18 UTC; fetched remote main 47ca505a2a715c8c3b3178d004dc61cf6df11aad. Both public README pins were unchanged.

Another native reset removed the transient checkout before the tenth publication. Fresh public sparse partial clone and literal pull completed at 2026-12-07 20:52:34 UTC, reading ab69661962fc38706b380d90a6a00c2e55d8e2b8, both README pins unchanged and checkout clean. The parallel private literal pull timed out and is not counted as a success; its last actual completion remains 20:25:20 UTC. Native private retries continue before its 21:25:20 deadline.

Public literal pull --rebase completed at 2026-12-07 20:57:43 UTC; fetched remote main 89247e1487a5d2e3eac651ccd775bf706770e960. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-07 20:58:22 UTC; fetched remote main 803be259ef022bbe4814471fbe402e5b60ee3d63. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-07 20:58:36 UTC; fetched remote main e8797a40c291d5a1f21af99b9ec30637a53aa44a. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-07 20:59:24 UTC; fetched remote main f904fc167a50d892357b84d2d25eb1b3585020b7. Both public README pins were unchanged.
