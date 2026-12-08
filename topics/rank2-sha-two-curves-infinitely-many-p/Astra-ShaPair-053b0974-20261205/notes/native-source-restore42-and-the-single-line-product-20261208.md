# Native source restoration 42

The replacement execution environment became available at 17:14 UTC. Both repositories were newly cloned with `--filter=blob:none --sparse --single-branch --branch main --no-tags`, followed by literal `git pull --ff-only --no-stat --no-tags origin main`. The complete outputs were read. Both working trees were clean. All three root/topic rule blobs are identical to the previously read pins, so there was no changed rule text to reread.

```json
[
  {
    "repo": "math-research-public",
    "directory": "/tmp/sha-pair-053b0974-public-1714",
    "actual_pull": true,
    "commit": "5f3a0bc41f432aea97d970ea7c8acefab98c2904",
    "observed_utc": "2026-12-08 17:16:33 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "status": ""
  },
  {
    "repo": "math-research",
    "directory": "/tmp/sha-pair-053b0974-private-1714",
    "actual_pull": true,
    "commit": "9c098df35ea196db8adcaa7fe59942ad3be7e974",
    "observed_utc": "2026-12-08 17:18:24 UTC",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "status": ""
  }
]
```

The older native temporary checkouts were absent in the replacement environment. All published results were retained in the repositories and all unpublished proof texts were preserved before restoration. The current public checkout is `/tmp/sha-pair-053b0974-public-1714`; the private source checkout is `/tmp/sha-pair-053b0974-private-1714`. Publications have resumed native Git, with a pull and rule check before each commit/push and a pull--rebase retry on a non-fast-forward rejection. The command-line credential is held only in process environment and Git's transient configuration, never in a file or commit. Source-sync41 and earlier complete logs remain referenced in the archived handoffs.
