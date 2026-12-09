# Source sync 66 and the full ordinary comparison

Request commit: 64af10babcc9511255d0f0f4ee9110e1a8b43fda. Actual workflow run 48273180522, job 148196021282, both successful. Root read the complete job log at 2026-12-09 09:44:34 UTC. These are literal sparse partial clones followed by literal pulls of main; the request commit and API reads are not themselves counted as pulls.

```json
[
  {
    "actual_pull": true,
    "actual_pull_read": "d0eb2e8921932ee1e4f140ac0ab1bfaf2f2ea33e",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-09 09:41:48 UTC",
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
    "actual_pull_read": "34b6466f819a91f01d5dc318897c0b87d469677e",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-09 09:44:11 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
```

All three README blobs are unchanged, so there is no new rule difference to read. The native executor was retried in the same read batch and rejected before executing pwd; the root README small-text fallback remains necessary. The next actual-pull deadlines are 10:41:48 UTC for public and 10:44:11 UTC for private. Source 67 is to be requested before 10:20 UTC.

## Mathematical scope

R192 has been read in full against Castella's primary §4.1: the conjugated discrete CM representation, the ordinary Bloch–Kato local conditions and the p-inverted characteristic ideal are kept. The individual and the discriminant-three joint tests extend to all sufficiently large split primes. R193's full positive Katz comparison and R194's unsquared inverse-diagonal sign are being completed and independently reviewed. No finite-order or μ assertion is being substituted for order exactly two. The complete source-65 coordination and private R548–551 scope remain in the preceding note. The new source-66 topic, issue and external-session differences are to be read next and recorded here.
