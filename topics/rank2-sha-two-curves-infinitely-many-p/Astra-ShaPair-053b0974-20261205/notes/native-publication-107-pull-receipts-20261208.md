# Native publication 107 pull receipts

Every entry is a literal pull--rebase of the existing isolated partial checkout. The checked public root and topic blobs are unchanged. The read commit records origin/main after the pull; any local unpushed proof commit is not confused with a remote source commit. All retries preserve other sessions' commits and use force=false.

```json
[
  {
    "actual_pull": true,
    "read_commit": "4820cac3464c4f98b23a6042911f263a625d89b1",
    "observed_utc": "2026-12-08 18:22:58 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  },
  {
    "actual_pull": true,
    "read_commit": "61541dd8cab835e75e2c5784671de1ac40039862",
    "observed_utc": "2026-12-08 18:23:12 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  },
  {
    "actual_pull": true,
    "read_commit": "4cf792219fac2afdb62b5c5d89841f0b41432a42",
    "observed_utc": "2026-12-08 18:23:22 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  },
  {
    "actual_pull": true,
    "read_commit": "160b19e068f7f69df4102b311608e887030b971b",
    "observed_utc": "2026-12-08 18:23:32 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "executor": "native git"
  }
]
```
