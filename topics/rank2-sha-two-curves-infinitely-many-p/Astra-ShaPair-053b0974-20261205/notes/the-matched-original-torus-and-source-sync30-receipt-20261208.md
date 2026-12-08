# The matched original torus and actual source-sync30 receipt

R57.47 retains the original genus class at 3 in the complete equal-similitude quotient. The root and both reviewing agents checked the explicit character-lattice isomorphism, the global multinorm and kernel arguments, the dyadic determinant correction, and the fixed unramified character. The raw equal-similitude draft was bd63d78a6ac51a7ec0101f77e6d95d5d91552757. The companion split-representative/Hermitian draft is 2746d6fbb85e6f73c8e305424ba8a6a9495ff615, including the inverse-period convention.

The root independently computed the powers of the actual prime form $[17,11,443]$ using integer Hensel lifts and proper form reduction. At powers $4,5,10,20$ the reduced forms are respectively $[61,-3,123],[11,-7,683],[73,73,121],[1,1,7501]$. Thus its order is twenty and it is the complete kernel of the original genus character. The original dyadic vector and moving embeddings are unchanged.

Primary sources read in full at the used passages:

- Pollio and Rapinchuk, *The multinorm principle for linearly disjoint Galois extensions*, J. Number Theory 133 (2013), 802–821, main theorem p. 803 and its subsequent local/global proof; [author's published reprint](https://uva.theopenscholar.com/files/ixqrlw/files/multinorm_reprint_01_9.pdf).
- Borade, Franzel, Girsch, Yao, Yu and Zelingher, *On tori periods of Weil representations of unitary groups*, Selecta Math. 31 (2025), article 49, [published article](https://doi.org/10.1007/s00029-025-01047-4). The root read §§3.2.1, 4.2.1, 4.2.2 and Theorem 5.6 with its proof. The compatibility of splittings and the character in 5.6(3) agree with the actual marked construction. The nonvanishing in condition (3) remains a separate hypothesis.

The full source-sync30 decoded job log has been read; all three rule blob pins were compared and are unchanged. Both actual working trees were clean. The following is the receipt from the existing authorized read-only workflow:

```json
{
  "run_id": 48006150766,
  "job_id": 147272743264,
  "decoded_log_bytes": 7379,
  "decoded_log_sha256": "7fc38ead600b73e9b566a44ce2482dc39f1fd592bfc22ccae9c060d1e159f6a5",
  "receipts": [
    {
      "actual_pull": true,
      "actual_pull_read": "265e464e21059c7d4cf54c52b7df6ebe1a7c61ed",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 06:55:33 UTC",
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
      "actual_pull_read": "28c74b9975bf412b0140d331d27648121967fd1d",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 06:57:01 UTC",
      "repo": "math-research",
      "rule_blobs": {
        "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
      },
      "rules_unchanged": true,
      "status": ""
    }
  ],
  "root_read_full_log": true
}
```

R57.46 is 72b522cdee219c8b0a01033e1318624888d07bbe, issue #85 comment 7508852666. Its first ref update was non-fast-forward, followed immediately by the literal native pull --rebase and the checked public README pins at 2147869d320fa2865e777f680b6a5f22085b7312, 06:53:57 UTC. A fresh base was used for the successful push. Issues #84 and #86 were reread for new comments; their latest mathematical claims retain the original nonvanishing gap.

These proofs do not establish an original nonzero period. Work on the whole integral theta family and its Gaussian normalization continues; neither requested target is complete.
