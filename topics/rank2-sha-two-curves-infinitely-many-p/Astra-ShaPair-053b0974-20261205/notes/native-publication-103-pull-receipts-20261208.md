# Native publication 103 pull receipts

Every entry is a literal pull--rebase of the existing isolated partial checkout. The checked public root and topic blobs are unchanged. The read commit records origin/main after the pull; any local unpushed proof commit is not confused with a remote source commit. All retries preserve other sessions' commits and use force=false.

```json
[
  {
    "actual_pull": true,
    "read_commit": "2bdd62d2b2226c46218b076df2b8fcecb4fbaf21",
    "observed_utc": "2026-12-08 17:26:27 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  }
]
```
