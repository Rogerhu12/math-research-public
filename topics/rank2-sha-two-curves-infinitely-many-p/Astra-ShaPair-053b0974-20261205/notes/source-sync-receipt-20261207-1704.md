# Actual read-only source synchronization

GitHub Actions run [47874103884](https://github.com/Rogerhu12/math-research-public/actions/runs/47874103884), job 146821069910, completed the actual sparse partial clones and literal pulls of both repositories. The decoded job log was read in full. Its SHA-256 is ef63023cca52394b2b9e1b2232a5f915ed2ff7a9e0e59870ae81e7600173e4f0.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "30989d6390e4c03db82c4d04f11ac9c64d2ab5f9",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-07 17:04:45 UTC",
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
    "actual_pull_read": "24e5e3a92c8f38a86fed038eca1a97873e9c442c",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-07 17:06:35 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

All three rule blobs are unchanged and both checked working trees were clean. These are actual git receipts, not API read substitutes. The prior native 16:24 receipts remain in the archived HANDOFF. The next public/private deadlines are 18:04:45 and 18:06:35 UTC respectively.
