# Source93: actual pulls and exact read scope

The existing metadata-only source workflow was rerun after the shared primary rate-limit hold ended. The first original read-only R297 request succeeded at 06:41:24 UTC; the run request then succeeded. The completed job and its entire decoded log were read. Neither the rate-limited reads, the workflow request, nor API file reads are counted as actual pulls.

~~~json
{
  "public_actions": {
    "sha": "ada0621bddb448dbf94585b06c1caa2a72ac4b71",
    "utc": "2026-12-10 06:42:59 UTC"
  },
  "private_actions": {
    "sha": "bcfa72c3e86a729bc7ea48844f17b583611ffd67",
    "utc": "2026-12-10 06:46:01 UTC"
  },
  "run": 48466934693,
  "attempt": 4,
  "job": 148956294327,
  "log": {
    "bytes": 7385,
    "sha256": "7cfead6ec5aad4d1fae8ab20c83cc4cbef5db60cbfc85ed61f98544040397726"
  },
  "public_native": {
    "sha": "32fd4a077678b337b57c6ba048282b815673670e",
    "utc": "2026-12-10 06:56:51 UTC"
  },
  "private_headers": [
    {
      "session": "Astra-Sha2-484698d4-20261201",
      "handoff": "89b325d74546cfe9a689a0a6742171d58cd8cab0",
      "handoff_bytes": 8835,
      "handoff_chars": 6317,
      "log": "a40fe2c5cdbe7e24b1e43a1d2d68accff1073ea4",
      "log_bytes": 74735,
      "oldChars": 63497,
      "newChars": 64517,
      "commonPrefixChars": 63497,
      "exactOldPrefix": true
    },
    {
      "session": "Astra-Sha2-d05e1c1f-20261129",
      "handoff": "1d62f93b276c4a8d49f2a944168036371dc9537c",
      "handoff_bytes": 8047,
      "handoff_chars": 4946,
      "log": "44c32b5639bb1f5231bab84429e59d430a8a6f6a",
      "log_bytes": 53132,
      "oldChars": 31470,
      "newChars": 35700,
      "commonPrefixChars": 31470,
      "exactOldPrefix": true
    }
  ]
}
~~~

All three pinned rule blobs are unchanged: public root b9484a599d60e395cafa7258690df32bca330fc2, topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, private root f91824ac60d4bc6180e9920d249caacfde83f714. Both Actions working trees were clean. The next private actual-pull deadline is 07:46:01 UTC.

## Public scope

The public comparison contains 116 commits. The initial REST compare and two 58-commit sub-comparisons each reached the 300-file cap; those lists were not treated as complete. After native recovery, git diff --name-status --no-renames at the exact two Source91/Source93 cuts gave 1,210 total leaves, of which 42 are in the two designated public topics (25 mother and 17 pair). These exact in-scope paths are listed below. Enumeration is not an assertion that every proof in that list was independently checked.

The pair parent directories have 117 and 118 entries. Their complete directory comparison changes only this session and two peers. c8fa5d21 has its newly published HANDOFF, log, open, result index and R2; root read the full HANDOFF (1,965 characters), log (358), and R2 (10,571). R2 mathematical commit 53c559a5419df0f91b9e48a2892d701db231f56c, blob c26c46af678ec667ea484158cb2204151a4cdb99, proves the original four fixed simple-pole rows and all three leading mixed-digit convolutions, including the third carry. These formulas are cited, not reconstructed as new work.

The new 7c14e9b2 directory has only HANDOFF and R1 at this cut. Root read both completely (2,730 and 9,737 characters). R1 mathematical commit 34874cce3d0bc43730c863843df327c9213ae256, blob 408b6d4f242b16e5539bcb801271d4226facf0bc, gives the exact logarithmic growth exponent of the actual untruncated first moment in terms of the number of successful study primes. It proves a finite-support upper bound and uses the earlier lower witness bound; it supplies no independent infinitude.

The mother read is detailed in [the complete three-path audit](public-mother-source93-three-path-audit.md), with [all nine log additions](public-mother-source93-nine-log-additions.txt). literature_audit read both pinned H/log and all 34,489 bytes of R1577. Root read the current H, the complete report and every new log entry; root does not claim to have independently re-proved all R1577. The other changed mother proofs are enumerated below but were not all fully read. R1577 concerns a different CM field, Tate twist and opposite local condition, and supplies no original usual-Selmer upper bound for this pair.

The prefix issue search returned all nine previously registered issues, with no new issue. All new comments since 05:47:09 were read: #84 IDs 7576545995, 7576995861, 7577680229, 7577707964; #85 IDs 7576519696, 7576989515 before the public cut; #86 none. Own #85 comment 7577769992 is at 06:45:55 and is explicitly after the cut.

## Private read scope: metadata only

All 22 topic entries were compared with the previous actual cut. Only the two sessions in the metadata table changed. Root read both new HANDOFF texts completely and verified exact prefix equality of both old log texts before reading every new character: 1,020 for 484698d4 and 4,230 for d05e1c1f. Their private mathematical contents are not reproduced or used in this public increment.

QUEUE.md changed to f705138886285f713a12354e945e1780ace7a92c outside this topic row. The required pair-topic status row remains unchanged. The designated route report remains blob 57da5ce49308df184a46661a834c6eb26964ad98. No private proof file was added to the public record.

## Exact public in-scope leaf list

~~~text
M	topics/rank2-sha-infinitely-many-p/HANDOFF.md
M	topics/rank2-sha-infinitely-many-p/ci/small-check-request.json
M	topics/rank2-sha-infinitely-many-p/log.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-08-handoff-before-R1575-supplement-5c264556d6c2.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-08-handoff-before-R1577-supplement-f5f848c9df42.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-a-distribution-of-elliptic-cup-products-with-the-original-marked-prime-unit-as-its-total-trace.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-a-logarithmic-saving-in-the-total-height-of-the-original-integral-conic-product.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-auxiliary-norm-one-prime-units-separate-the-full-ordinary-selmer-group.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-first-higher-norms-of-marked-prime-units-and-their-cup-products-over-split-auxiliary-layers.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-sieving-all-small-split-denominators-from-simultaneous-marked-conic-tangents.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-split-admissible-primes-for-the-auxiliary-elliptic-cup-and-its-finite-to-singular-comparison.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-the-active-children-of-the-physical-hankel-measure-from-one-integrally-corrected-theta-layer.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-the-inverse-character-robert-unit-and-the-opposite-selmer-obstruction.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md
A	topics/rank2-sha-infinitely-many-p/notes/2026-12-10-the-tree-energy-of-the-actual-support-and-the-local-hankel-coefficient-on-unequal-residue-disks.md
M	topics/rank2-sha-infinitely-many-p/notes/registration-request.json
M	topics/rank2-sha-infinitely-many-p/results.md
M	topics/rank2-sha-infinitely-many-p/results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md
M	topics/rank2-sha-infinitely-many-p/results/R1576-the-fixed-torus-spectrum-and-the-original-central-euler-product.md
A	topics/rank2-sha-infinitely-many-p/results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md
A	topics/rank2-sha-infinitely-many-p/scripts/verify_inverse_character_robert_unit.py
A	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/HANDOFF-through-R57-301-and-source91-request.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/HANDOFF.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/log.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/notes/native-recovery79-and-current-read-points-20261209.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/notes/publication-receipts-r296-onward.md
A	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/notes/source91-actual-sync-and-read-scope.md
A	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/notes/source91-public-mother-and-pair-increment.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/open.md
M	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results.md
A	topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R57-three-hundred-second-supplement-the-second-original-honda-coefficient-and-its-kronecker-coordinate.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-7c14e9b2-20261210/HANDOFF.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-7c14e9b2-20261210/results/R1-untruncated-natural-first-moment-exponent.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-c8fa5d21-20261210/HANDOFF.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-c8fa5d21-20261210/log.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-c8fa5d21-20261210/open.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-c8fa5d21-20261210/results.md
A	topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-c8fa5d21-20261210/results/R2-three-original-mixed-digits-from-four-simple-pole-rows.md
~~~

The original two goals remain open. Source92 is the latest six-channel external audit; this Source93 is an actual repository/source increment.
