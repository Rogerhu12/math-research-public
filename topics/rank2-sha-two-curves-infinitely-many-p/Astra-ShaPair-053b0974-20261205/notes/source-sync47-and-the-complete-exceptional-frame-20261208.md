# Source sync 47 and the complete exceptional frame

The existing source-sync workflow was triggered by commit e2bcabad9ca8f2c63609980dc075206678774dc3. Run 48154663976, job 147790667752, finished successfully. The root read the entire decoded log. Both checkouts used `git clone --filter=blob:none --sparse --single-branch --branch main --no-tags` and then an actual `git pull --ff-only --no-stat --no-tags --quiet origin main`. The worktrees were clean. All three pinned rule blobs are unchanged, so there is no rule diff to reread.

The request was prepared at 20:14 UTC. REST quota was exhausted through the 20:24 retry, and native probes remained offline with 502. Publication succeeded after recovery at 20:30 UTC; the overdue window is recorded rather than backdated. API or failed web requests were not counted as pulls.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "609a3977ad712faa2950cb43ecf0a0676992a7f0",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 20:32:25 UTC",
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
    "actual_pull_read": "f2c904028be4b1b663365415c696a83a50eec82b",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 20:35:07 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

The current proof identifies the finite-depth absolute higher Chow class through the published finite-coefficient comparison and separately gives its canonical exceptional functions. Its fixed old family reads the entire original four-colour product, retaining every moving direction and its colour. Neither the absolute class nor the exceptional normalization supplies a nonzero original coordinate for infinitely many study primes. The primary finite-coefficient sources and the exact scope of the calculations appear in R57.118.
