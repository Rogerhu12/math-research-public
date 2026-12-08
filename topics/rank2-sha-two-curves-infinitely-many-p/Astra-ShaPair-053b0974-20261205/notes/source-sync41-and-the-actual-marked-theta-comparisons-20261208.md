# Source sync 41 and the actual marked theta comparisons

Request commit: 6654ffde3cd782b983ee751189b6a742b915c27f.
Workflow run: https://github.com/Rogerhu12/math-research-public/actions/runs/48105923134
Job: 147617503431.

The complete decoded log was read by the root. Its UTF-8 length is 7379 bytes and SHA-256 is `caaf0f3e78852251840fe8d1e9588736e432aa83945229e596c10caf7a6f22b8`. The literal commands are sparse partial clone followed by `git pull --ff-only --no-stat --no-tags --quiet origin main`, for both repositories. These are actual pulls, not API-file reads. Both working trees are clean.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "ce57801a685fd0c7053e68f91434da535706b442",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 16:27:24 UTC",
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
    "actual_pull_read": "ae3ffd14d50f5f6059b1aa7fbc0e0c445a094c78",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 16:29:41 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

All three previously read rule blobs are unchanged; there is no rule diff to reread. Source sync 40 and the earlier receipts remain in the previous notes and handoff archives. The public/private hourly deadlines following sync 40 were missed while both the native executor and the GitHub core API were unavailable. The attempted native call before the deadline is not recorded as a successful pull. The first restored API write requested sync 41; the recorded times above are the actual observed pull times.

The native checkout still fails to start with HTTP 502. Proof publication continues through the authorized small-text Git API fallback, with a fresh main parent, an own-HANDOFF blob lease and force=false. No other session's files are changed.
