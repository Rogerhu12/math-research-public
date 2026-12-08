# The integral four-torus identity and source-sync29

## Actual periods and audit

[Complete proof](../results/R57-forty-fifth-supplement-four-toric-periods-in-the-integral-signed-hecke-algebra.md). global_review's complete draft has Git blob hash 73a509724cc16f9a0a79602e22d99d26e6751c58, 19377 UTF-8 bytes. Root and original_cycle read the full draft independently, including the appended integral self-twist and full-depth principal-ideal factorizations. The published text is unchanged.

Root directly reread R57.22's complete measure and local-factor comparison, and Cai--Shu--Tian's published equation(2-1), printed pages2542–2543, with the weighted finite-set pairing and class-sum conventions. [Published paper](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). Root independently multiplied the old ramified local expressions: the raw factor $1+ca_r/(r+1)$, reciprocal Rankin factor $1-ca_r/r+1/r$, and the adjoint and zeta factors give exactly $1$. The new Steinberg factor is $(q-1)/q$, common to all four rows. The two dyadic factors and both vector norms cancel in pairs.

The raw class-count constants give the exact factor $4$, independent of the classical eigensystem. The perfect signed pairing is not divided by the total mass. The full integral algebra relation is obtained from actual self-adjoint Hecke operators and the registered honest multiplicity-one result, rather than by assuming a higher-congruence classical lift.

In the appended comparison, a genuine three-support rational rank-zero component has singular support at only one prime. Its relaxed Selmer group maps isomorphically to its free singular line because the usual group and its dual vanish. Thus its scalar has the ideal of the original lower period, even if that period is zero or divisible by $p$. This is the step that permits the full-depth comparison without assuming the original period primitive. The Gaussian induced representation's two rational summands remain separate.

Neither this relation nor the Gaussian unit supplies an original nonzero input.

## Exact previous-state archive

R57.44: 7a7991775c89afd5f8a967a6f2be9b57ad542131, issue85 comment7507912756. Its complete HANDOFF is [archived verbatim](handoff-through-the-integral-oscillator-20261208.md), blob 57cb1fc963dcfb627a28f2002d77a47ca3b39661. The archive recursively retains earlier source reads, literature audits and all prior actual pull receipts.

## Actual two-repository source synchronization

The existing read-only source-sync workflow ran actual sparse partial clones followed by literal pulls of both main branches. Root read the entire decoded job log and independently compared all three README blob identifiers with the previously read pins. They are unchanged; both worktrees were clean. This is a completed pull record, distinct from the earlier trigger request.

Run: 48000262094; job: 147253384981.
Decoded log: 7381 UTF-8 bytes.
SHA256: 8db0c62435aef28d8589a10a1287b88118cdffb324d4cd4497920e43fb179b55.

\`\`\`json
[
  {
    "actual_pull": true,
    "actual_pull_read": "ff8f8f1dc557feb744a40661279a4203058f4be6",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 06:13:06 UTC",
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
    "actual_pull_read": "a79a611c41eef1d3c87bec4f43f281ae7615be70",
    "executor": "GitHub Actions",
    "observed_utc": "2026-12-08 06:15:08 UTC",
    "repo": "math-research",
    "rule_blobs": {
      "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "rules_unchanged": true,
    "status": ""
  }
]
\`\`\`

Native public checkout remains at the successful 06:05:28 UTC rebase-pull noted in the previous archive. The newer public and private source reads above were performed by the Actions runner. At the next actual pull all root and topic rules will again be compared before use.
