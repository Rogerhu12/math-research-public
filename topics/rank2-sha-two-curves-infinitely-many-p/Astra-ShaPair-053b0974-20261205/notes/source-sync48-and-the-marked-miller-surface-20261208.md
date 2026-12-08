# Source synchronization 48 and the marked Miller surface

The existing source-sync workflow ran after commit aded406009c9a4f833c9e0a5e5b20f8e5745e275. Run [48162393282](https://github.com/Rogerhu12/math-research-public/actions/runs/48162393282), job 147818088671, completed successfully. Root read the entire decoded job log at 2026-12-08 21:17 UTC. Both repositories were freshly cloned with `--filter=blob:none --sparse --single-branch --branch main --no-tags`; each then executed a literal `git pull --ff-only --no-stat --no-tags --quiet origin main`. These are actual source pulls, distinct from API fresh-parent reads.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "e2968b19ae98cf43a1729880bd07170cc7c677ec",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 21:12:37 UTC",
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
    "actual_pull_read": "79ab8ffb979945d25fe0e36ae5ff40264328c1c3",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 21:14:21 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

Both working trees were clean. The public root README, topic README and private root README blobs are identical to the already-read pins; there was no rule difference to read. Native execution was probed again at 2026-12-08 21:16:58 UTC and remained unavailable. The next public/private literal pulls are due before 22:12:37/22:14:21 UTC respectively. Small text publications continue through the authorized fallback with a fresh parent, rule checks and an expected-ref lease, never force.

R57.122 is published with complete surface and vertical divisors, J(O,O)=C_q, and the full Weil intersection T(Q)=L_q^(-16) for the separable αℓ graph list. Its publication does not identify these two evaluations. The remaining global intersections and both original Sha targets remain open. The previous exact HANDOFF is archived in handoff-through-the-two-parameter-flags-121-20261208.md.
