# Original signed exchange, the quartic unit, and actual source-sync28

The [full proof](../results/R57-forty-second-supplement-exchanging-the-original-signed-primes-and-detecting-the-quartic-period.md) is an existence comparison between the actual original signed and quartic units. It keeps the same conductor-one genus character and old dyadic marking. The initial unit is an explicit hypothesis, not a claimed nonvanishing theorem.

The independent global-review draft was 11980 bytes, Git blob 40f905cf6060bb53ffab3ec581495642e383af2d. The root added the explicit complementary-period check: all nonbalanced genus functionals vanish, so the full product of the four involutions acts by +1 on the surviving six signs in the complex-conjugation ray; hence both factors in R57.26(7)–(8) are units. The root read it in full, checked the two-color basis exchange and the simultaneous prescription of the three distinct residual types, and re-read R57.33's precise $p^a\mid q+1$ assumption and formula(4), plus R57.27 PartI and the R57.23 sparse packet. The original-cycle reviewer independently re-read the same original sources and checked the higher-depth distinction and the old dyadic transfer.

The crucial residual transfer has no extra $(q+1)/p$: its value is the finite Frobenius-square Kummer reading, with the rational quadratic restriction factor two. The Gaussian step uses the actual order-$p^a$ characters of R57.27. R57.33's one-dimensional honest eigenspace is applied only after residual reduction. The inverse Walsh step is the actual change of matching local lines; the complete old genus character remains in the representative sum.

## Actual pulls and rule comparison

The source-sync28 workflow completed successfully. The root read the full decoded job log, extracted both receipts and compared every pin with the previously read rules. Both working trees are clean. This is a receipt for literal sparse partial clones and pulls, not an API head read.

```json
{
  "run_id": 47995212702,
  "job_id": 147236798488,
  "log_bytes": 7378,
  "log_sha256": "80ec0946bd35201f2b18f18bd8ca5ee063e2d0965752c48d8d1c9968448aa9d6",
  "repositories": [
    {
      "actual_pull": true,
      "actual_pull_read": "cef8ae02e1108d9c67d4bb6c8df2d928c0cd01ca",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 05:34:54 UTC",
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
      "actual_pull_read": "59fa21d99871a66e04fbf22ced539dee2a583c62",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 05:37:27 UTC",
      "repo": "math-research",
      "rule_blobs": {
        "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
      },
      "rules_unchanged": true,
      "status": ""
    }
  ]
}
```

The native executor recovered as a new generation without the old working directory. A fresh public partial sparse checkout was created at /workspace/scratch/1353d4881126/sha-pair-053b0974-public-0535. The command $git\ pull\ --rebase\ --no-stat\ origin\ main$ then completed with exit zero, fast-forwarding from 06b94894df to the following read head. The root compared both public README blobs and found no changes.

```json
{
  "head": "0c40c9e48b2dec312504279a3c816b9f6b1513d5",
  "observed_utc": "2026-12-08 05:37:47 UTC",
  "status": "",
  "rule_blobs": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "rules_unchanged": true
}
```

The preceding API outage and unavailable native checkout were not counted as pulls. No existing other-session file was changed. The next actual-pull interval is measured from these observed completions.

## Newly checked height notation

The literature agent separately checked the immutable R90 supplementary statement (blob 45e9f5a399a0e8464ec6e2dbe0f9802d8e45a6b7) and the earlier transfer to the two original curves (4ec5 R9, blob 4ca5913594ab0a801851af658afa048344f4e756). The ordinary-basis alternating height entry there must be distinguished from the compatible arithmetic bivector of R83/R89. Even with the former nonzero, the new Wappler quadratic-pencil manuscript permits its Katz scalar to vanish at higher Selmer rank. Neither that manuscript nor an arbitrary basis exterior product supplies the missing original nonvanishing.
