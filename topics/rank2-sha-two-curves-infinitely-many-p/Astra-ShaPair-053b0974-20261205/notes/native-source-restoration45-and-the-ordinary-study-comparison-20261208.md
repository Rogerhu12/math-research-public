# Native source restoration 45

The executor disconnected again and the previous temporary partial checkouts disappeared. It became usable again at 18:37 UTC. Both repositories were partially cloned into new isolated directories, then each performed a literal pull --ff-only. The public root README, topic README and private root README blobs remain exactly the already-read versions. Both working trees are clean. This supplements, and does not replace, the complete source43/source44 receipts.

```json
[
  {
    "repo": "math-research-public",
    "directory": "/tmp/sha-pair-053b0974-public-1838",
    "actual_pull": true,
    "actual_pull_read": "7335bd619a001118722c00b847783cd6fe369fcc",
    "observed_utc": "2026-12-08 18:40:10 UTC",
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
    "directory": "/tmp/sha-pair-053b0974-private-1838",
    "actual_pull": true,
    "actual_pull_read": "e99b0774bba73c044af7a502202fcd5f886de924",
    "observed_utc": "2026-12-08 18:42:14 UTC",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": "",
    "executor": "native git"
  }
]
```

The new ordinary local proof was independently audited against R57.87's actual Poincaré cochains, the trace-normalized study quotient and the same complementary minors. Both original research targets remain open.
