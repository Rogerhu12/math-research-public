# Source synchronization 50 and the common elliptic coordinate

The unchanged existing source-sync workflow, triggered by request commit fb675b9fe9f8888eb4a48a50422d91699618fb8f, completed successfully. Run 48178765223, job 147875768098. The root read the complete job log at 2026-12-08 22:47:05 UTC.

For each repository this job actually executed a partial clone with `--filter=blob:none --sparse --single-branch --branch main --no-tags`, followed by `git pull --ff-only --no-stat --no-tags --quiet origin main`. Both worktrees were clean. Every rule blob equals the already read version, so there is no new rule diff to read. API parent checks are tracked separately and are not counted as pulls.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "fb675b9fe9f8888eb4a48a50422d91699618fb8f",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 22:40:46 UTC",
    "repo": "math-research-public",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true,
    "status": ""
  },
  {
    "actual_pull": true,
    "actual_pull_read": "d4a1d0ef5611031a80b484e977fae373126c057e",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 22:42:48 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

The next public/private actual pulls are due before 23:40:46/23:42:48 UTC. The same synchronization preserves the original problem and completion criteria. Supplement 131 puts the two complete products on one fixed elliptic coordinate, retaining their different moving supports and their original weights. It does not prove nonvanishing for infinitely many study primes.
