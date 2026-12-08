# Native publication 109 pull receipts

Every entry is a literal pull--rebase of the existing isolated partial checkout. The checked public root and topic blobs are unchanged. The read commit records origin/main after the pull; any local unpushed proof commit is not confused with a remote source commit. All retries preserve other sessions' commits and use force=false.

```json
[
  {
    "actual_pull": true,
    "read_commit": "9bca0c310a844380934e3cfdd80e3bd2f4a444d1",
    "observed_utc": "2026-12-08 18:43:56 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  },
  {
    "actual_pull": true,
    "read_commit": "25d985591230da8d7920f6e7af47105764e5cb03",
    "observed_utc": "2026-12-08 18:44:10 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  }
]
```
