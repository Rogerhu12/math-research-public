# Source sync 43 and native source restoration 44

Source request 43 was committed with 0d273fe2d7ee5356457a1e7258b17df55bb32992. [Workflow 48126036230](https://github.com/Rogerhu12/math-research-public/actions/runs/48126036230), job 147689140837, completed successfully. The entire decoded 7379-byte log was read; its Git blob SHA is 5fd19c03cc7daf17bea05fe034625baa50e0a2a1. It contains literal partial sparse clones followed by literal pull--ff-only for both repositories. Both trees are clean and all three rule pins unchanged.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "1b8768dc00b28b03bc2b58a87482acc49a1fa8e7",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 18:06:37 UTC",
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
    "actual_pull_read": "73d2b88193f07ee83450d2dc87442b5456eaa574",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 18:08:58 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

At 18:14:54 UTC the native executor was available again; the earlier temporary directories were absent. A new pair of independent isolated partial sparse clones and literal pulls completed as follows. The full command outputs were read. All three rule pins again match, so there is no changed rule text to reread.

```json
[
  {
    "repo": "math-research-public",
    "directory": "/tmp/sha-pair-053b0974-public-1814",
    "actual_pull": true,
    "actual_pull_read": "07cdb2891be7ba6e2cb30ffacd6be348e50dfbec",
    "observed_utc": "2026-12-08 18:18:30 UTC",
    "rule_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
    },
    "rules_unchanged": true,
    "status": "",
    "executor": "native git"
  },
  {
    "repo": "math-research",
    "directory": "/tmp/sha-pair-053b0974-private-1814",
    "actual_pull": true,
    "actual_pull_read": "24f13163ecfe1d2760bfbf2aa5066bc4eee505e3",
    "observed_utc": "2026-12-08 18:20:10 UTC",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": "",
    "executor": "native git"
  }
]
```

Publication resumes native git in the new public checkout. Credentials are only in transient process environment and Git configuration. An independent private source checkout remains read-only. Every publication pulls and compares root/topic pins; non-fast-forward rejection is followed immediately by pull--rebase and another non-force push. Source 42 and all earlier complete receipts are retained in the preceding notes and handoff archives.
