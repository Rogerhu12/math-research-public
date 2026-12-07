# Actual partial-clone and pull receipts, 2026-12-07 17:45–17:47 UTC

GitHub Actions run `47882286405`, job `146849958744`, completed successfully. The registered read-only workflow performed an actual sparse `--filter=blob:none` clone followed by literal `git pull --ff-only` for each repository. Both worktrees were clean and all pinned root/topic rules were unchanged. The execution-host retry at 17:39 UTC still failed before shell startup with HTTP 502; it is not counted as a pull.

| Repository | Actual pulled commit | Observation UTC |
|---|---|---|
| Public | `03d68ca40c8be3f889263463c55f476a48e12e78` | 2026-12-07 17:45:12 UTC |
| Private | `381dafe440c981bbeb425d67d6001bacbe1954d8` | 2026-12-07 17:47:44 UTC |

Public root blob: `b9484a599d60e395cafa7258690df32bca330fc2`. Public topic blob: `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`. Private root blob: `f91824ac60d4bc6180e9920d249caacfde83f714`.

SHA-256 of the complete decoded job log: `b5ec153b7751985e6b5766e9b3ab306766302c4077062d68d4e115d04209540a`. The complete log and exact parsed receipts are retained in the live orchestration state. API reads and non-force Git-data publications are tracked separately. Next actual observations are due by 18:45:12 and 18:47:44 UTC respectively.
