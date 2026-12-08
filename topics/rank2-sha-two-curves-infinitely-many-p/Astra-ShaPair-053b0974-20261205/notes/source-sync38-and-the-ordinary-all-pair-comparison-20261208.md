# Source sync 38 and the ordinary all-pair comparison

The request in commit `d00d649bb83033c08af278d5a5b9312724d3940f` launched the existing read-only workflow. Run 48069212513, job 147487243586, completed successfully at 2026-12-08T13:24:24Z. Root read the complete decoded log: 7381 bytes, SHA-256 `47c9a8936675cf1b3ab2ab20a6d3df944fa1956a807edd2d7effea52666146a6`.

| Repository | Actual sparse clone and literal pull head | Observed UTC |
|---|---|---|
| math-research-public | 33ce870758759e09529fe4d9a0445c79c681d124 | 2026-12-08 13:22:14 |
| math-research | 162a96e233b4cee4b95c94c2764c721e871a6efb | 2026-12-08 13:24:24 |

Both working trees were clean. Public root b9484a599d60e395cafa7258690df32bca330fc2, topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b and private root f91824ac60d4bc6180e9920d249caacfde83f714 were unchanged. These are actual git pull receipts, not branch metadata.

Native execution recovered at 13:02–13:07. The unpushed duplicate of result 73 was preserved on backup/053b0974-unpushed73-20261208; its four non-metadata payloads matched the published tree byte for byte. Skipping that duplicate and completing literal pull/rebase preserved all later work. Results 79 and 80 were then independently pushed with native git. Only this session's checkout was moved to /tmp to relieve the shared full disk, retaining its original path as a symlink.

A private sparse clone succeeded; its first pull failed when fetch received signal 9. The executor disconnected again at about 13:19. Root retained all exact proof text and used the authorized small-text Git API with expected-ref leases and force disabled for 81 onward; the existing source workflow supplied the required actual pulls. Issue comment 7518045051 succeeded after the secondary-rate-limit backoff and records 77–78.

For result 83 root checked Burungale–Flach arXiv:2206.09874v3 Propositions 3.1/3.3 and their regular-representation comparison, and read the original R89 finite-branch formula, R57.8 complete donor and R57.10 full-depth basis-packet calibration at their immutable blobs cited in the proof. The argument uses restriction into the actual unramified completion at the split study place, not a trace divided by its degree. No hypothesis that the usual primary is finite is discharged by the all-pair formula.

The formal-curve literature check is already covered by the mother's 2026-11-12 Herblot trace-curve note and this session's eight-marker adelic scope note. Their missing whole finite-place jet budget is still missing on the present original objects. Both research goals remain unproved.
