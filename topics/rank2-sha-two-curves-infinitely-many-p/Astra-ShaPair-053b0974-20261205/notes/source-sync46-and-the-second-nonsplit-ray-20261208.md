# Source 46: actual pulls and the second nonsplit auxiliary ray

Run [48142170434](https://github.com/Rogerhu12/math-research-public/actions/runs/48142170434), job 147746475682, completed successfully. Its complete 7 KB decoded log was read. The existing workflow cloned each repository with `--filter=blob:none --sparse --single-branch --branch main --no-tags`, performed literal `git pull --ff-only`, read the rule files, and compared their blob identifiers. Both worktrees were clean and all three rule blobs unchanged. These receipts record actual git operations, independently of the later API publication.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "650deeadd067988e1603ef0ac8e3e0d3aa401e08",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 19:27:52 UTC",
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
    "actual_pull_read": "ec8fc1cc2eb2a05cb80a6d293214522c3d5cc065",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 19:29:32 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

The executor still returned 502 on the 19:32 UTC probe. The code runtime was replaced at 19:31 UTC; published results through supplement 113 and the complete draft blob for supplement 114 were recovered from their exact Git objects. No conclusion was reconstructed from a numerical guess. Supplement 114 was independently checked by enumerating all 192 dyadic unit permutations and all 32^4 Hurwitz residues, and by recalculating the class/genus factors and both elliptic normalizations. The actual positive-density or unbounded-order supply remains open.
