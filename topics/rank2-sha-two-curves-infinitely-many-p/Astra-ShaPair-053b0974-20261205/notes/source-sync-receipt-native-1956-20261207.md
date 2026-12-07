# Native source refresh during the two-polarized comparison

A fresh public blob:none sparse clone followed by literal git pull --rebase completed at 2026-12-07 19:55:46 UTC, reading main 9cf9be6d6919234c6d07ca60fdd0e8f55648f438. The checkout was clean. Root README blob b9484a599d60e395cafa7258690df32bca330fc2 and topic README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b were unchanged.

The private partial clone succeeded, but its subsequent literal pull timed out. That attempt is not counted as a completed pull. The latest private actual successful source read remains 0331265e3990c968115c95b6a749caeef7fd7a3b at 2026-12-07 19:20:13 UTC, with root README f91824ac60d4bc6180e9920d249caacfde83f714. Its next deadline is 20:20:13 UTC; the native retry continues.

The publication itself uses terminal git push. Every non-fast-forward triggers an immediate literal git pull --rebase, a fresh README-pin check and a non-force retry. The appended entries record the fetched remote source, never a temporary local rebased result.

Public literal pull --rebase completed at 2026-12-07 20:00:14 UTC; fetched source main f523307355923ff4c6a16b688f5dbb885f8a0916. Both public README pins were unchanged.
