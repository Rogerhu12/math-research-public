# Source synchronization 54 and the fixed-phase criterion

The unchanged workflow `.github/workflows/sha-pair-053b0974-source-sync.yml` was triggered by commit 3829fe3d9249c796d8d96e3438b26540304dd986. Run 48202848260, job 147959296157, completed the two literal source pulls. Root read the full decoded job log at 2026-12-09 01:16:56 UTC.

| Source | Actual main after partial clone and pull | Observed UTC |
|---|---|---|
| Public | 18f730efabb0045651c15a42a876d933c57ea34d | 2026-12-09 01:13:51 |
| Private | f58679612cc6316797211d45914879bc7281d234 | 2026-12-09 01:16:09 |

Both working trees were clean. The public root README blob b9484a599d60e395cafa7258690df32bca330fc2, topic README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, and private root README blob f91824ac60d4bc6180e9920d249caacfde83f714 were unchanged. There was no rule diff to read. The next actual pulls are due before 02:13:51 and 02:16:09 UTC respectively.

The executed clone used `--filter=blob:none --sparse --single-branch --branch main --no-tags`, followed in each repository by `git pull --ff-only --no-stat --no-tags --quiet origin main`. The API fresh-parent read is not a pull. Native execution remained unavailable at 01:10:45; the attempted `pwd` did not execute.

The earlier secondary comment limit recovered on the single retry at 00:59:41. R142–144 were reported together in issue85 comment 7536496288; R145 and R146 were reported in comments 7536610994 and 7536768183. At 01:16:52 the complete topic-title search still returned nine issues. Issue84 had 205 comments and no addition since 00:15:32; the other sessions had no new topic issue update.

## Newly checked published inputs and their exact scope

Root read Jordan–Ribet–Scholl, *Modular curves and Néron models of generalized Jacobians*, Compos. Math. 160 (2024), §1.6 Theorem 1.16 and the paragraph before Corollary 1.18. It concerns the complete integral rigidification. R145 computes the horizontal factor needed to preserve that frame; separatedness does not discard the factor.

For R146 root read Zarhin, Invent. Math. 79 (1985), Corollary 5.4.3(b) and its proof, and Larsen–Pink, JAMS 24 (2011), Theorem 0.2 in the authors' published offprint. The new argument proves that a fixed abelian residual image over the original CM layer has no nontrivial $p$-group quotient for large $p$. It therefore cannot absorb the original mixed central translation. This supplies the stated sufficient fixed-phase criterion; the geometric phase expression is still missing.

Root also read the indexed original text of Scholl's *An introduction to Kato's Euler systems*, p.384 Theorem 1.2.1 and p.396 Lemma 2.3.1. Its normalized Kato–Siegel function has the specified torsion divisor; an isogeny norm of degree prime to the fixed torsion index preserves it. Applying this to the present source would require an actual decomposition into those full normalized fibres. The current non-torsion genus-two or signed-grid divisor is not identified with such a function.

## New December manuscript check

The official arXiv records identify the authors as Ashay Burungale and Marco Sangiovanni Vincentelli: *Theta classes on modular curves and Euler systems I: Constructions*, arXiv:2612.00677v1, and *II: A rank-zero p-adic Gross–Zagier formula and applications*, arXiv:2612.04472v1.

Root read the official abstract records, II Theorem C/(3.3.1) and its surrounding CM-literature qualification, and I's normal-basis comparison passages. The global agent also checked I's absolute-lift and reciprocal-law interfaces. II's stated new Selmer application assumes a non-CM newform and a nonzero critical value. The nearby weight-two CM assertion likewise requires the analytic-rank-zero value. No rank-two original $T^2$ Mellin coefficient or complete signed-grid product is identified with these classes. The chosen unramified normal basis gives an integral comparison on a specified module; it does not identify distinct physical marked functions. These are scope checks, and no unaccepted external proof is used as a black box.
