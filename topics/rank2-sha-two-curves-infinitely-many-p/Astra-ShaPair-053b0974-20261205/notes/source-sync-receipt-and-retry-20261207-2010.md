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

The tenth result was successfully pushed at commit 8c50a1d0dd1c7dfff5ba9018aafd7f3d1bcd41ec after each of three non-fast-forward rejections was immediately followed by literal pull --rebase. Its last fetched main was f904fc167a50d892357b84d2d25eb1b3585020b7 at 20:59:24 UTC. The subsequent local metadata write failed with ENOSPC, after the immutable comparisons had succeeded. At 21:22:49 UTC all seven changed files were re-read from that immutable commit and verified, recovering the full SHA without republishing. The connector again returned core 403 at 21:17:31; the issue body is preserved for retry.

A new public actual partial clone/pull completed at 21:10:29 UTC with 83d33047fd6236f3e7e4510739c05b230076f677, unchanged README pins. Private pull retries timed out; they were not counted. The private literal pull succeeded at 21:18:17 UTC with 396d7bbc218be7ecdb740495852f78c3a22bb638, before the 21:25:20 deadline. Persistent workspace checkouts then completed actual sparse partial clone/pull at 21:19:32 UTC (private 59097686fd5bc3c59eba85691f289bcdbb9e1e5f) and 21:19:40 UTC (public f604d046125468069902df724263dbf168c353dc). All three README pins were unchanged and both checkouts were clean. No new Actions source-sync request was sent. The new hourly deadlines are 22:19:32/22:19:40 UTC, superseded by later actual public pulls below.

Public literal pull --rebase completed at 2026-12-07 21:25:35 UTC; fetched remote main 3ae1b6efc5b65a0c6c5368d135a609bbc1cb5991. Both public README pins were unchanged.

21:35 UTC: an actual native exec attempt failed at the execution-server websocket with HTTP 502 while the environment was offline. No pull is inferred. At 21:31 GitHub API read succeeded; at 21:33 the queued tenth-result comment was rejected by the secondary content-creation limit. Exact bodies remain pending and are not recorded as posted.

Public literal pull --rebase completed at 2026-12-07 21:42:26 UTC; fetched remote main 83710982c52e4909183f939b9466529cba0853a0. Both public README pins were unchanged.

R57 twelfth publication: after two non-fast-forward rejections, each immediately followed by literal pull --rebase, the second rebase failed writing index.lock because the workspace filesystem filled. An inspection showed the own checkout was clean at pending commit c4cb5b1c2f907eaf79e7c6d44adb2b44af3c0218. Only that own 52MB partial checkout was copied to /tmp/sha-pair-053b0974-public-retry-2143; the original was retained. Immediate resumed pull read 83710982c52e4909183f939b9466529cba0853a0 at 21:42:26 UTC, both public README pins unchanged, and native push succeeded as d899ed3fa69296ea2978e9e540e076e3b3f1f332. All seven changed files were verified against immutable bytes and blob hashes. This remains a real native pull/push, not an API read.

Public literal pull --rebase completed at 2026-12-07 21:47:02 UTC; fetched remote main 5eb405c31d7d62bd7de16a8c18df1778b071ddb2. Both public README pins were unchanged.

21:49 UTC: the combined tenth-through-thirteenth issue receipt was posted as #85/7497206434 and exactly re-read. The thirteenth native publication 6a86cad4f8ac1270367dfcca9a8aa96ab591392f has all seven changed files verified at the immutable commit. At 21:55 UTC a fresh native exec failed with execution-server HTTP 502; the fourteenth proof proceeds through the root-8 small-text API fallback. This API read/publish does not advance either actual-pull clock. The API preflight at 655bb392d6d15a3ddb79c7e62476e8b62a9982f5 found both public README pins unchanged and the own H still dcd2b7f0b08d750f1a76e551792c6c3868ebea51.

21:59 UTC: R57 fourteenth was published by nonforce leased API update as 12040f8b07f3d6b4afd8b0bcba028531c170c775, parent aa16cc1ff20aed4b07bdb506c032424bec046b53. All seven changed files were read at that immutable commit and matched exactly. The corresponding #85 comment 7497447307 was posted and re-read exactly. Both public README pins were unchanged at the actual API parent. This is not a literal pull; the private and public actual-pull deadlines remain tied to 21:19:32 and 21:47:02 UTC respectively.

22:03 UTC: the native execution-server retry also returned HTTP 502 at 22:01. The existing own read-only source-sync workflow is requested by updating notes/source-sync-request.txt in the fifteenth publication. It will clone sparsely with blob filtering, literally pull both sources and print only source hashes and rule-blob receipts; no success is claimed before a completed run is read. No workflow code or other session path is changed.
