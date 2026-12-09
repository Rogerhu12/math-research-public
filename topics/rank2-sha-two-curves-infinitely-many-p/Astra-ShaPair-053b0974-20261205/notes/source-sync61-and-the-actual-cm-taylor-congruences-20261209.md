# Source sync 61 and the exact scope of the CM Taylor congruences

## Actual source reads

The read-only source workflow was requested in commit 5e76c7aa15bb1dba1a3529f7c141582661b8c71f. Run 48244196802, job 148098512376 completed successfully. Root read the entire completed job log on 2026-12-09 06:34:09 UTC. Both operations were actual sparse partial clones followed by literal git pulls, not API-head lookups.

| Repository | Actually pulled main | Observed UTC |
| --- | --- | --- |
| Rogerhu12/math-research-public | 5e76c7aa15bb1dba1a3529f7c141582661b8c71f | 2026-12-09 06:31:14 |
| Rogerhu12/math-research | 1db1aa77b1f289a6b73f6600d476cfe6ddfdd6a8 | 2026-12-09 06:33:48 |

Both worktrees were clean. The three rules remained identical to the previously read blobs:

- Public root: b9484a599d60e395cafa7258690df32bca330fc2.
- Topic README: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b.
- Private root: f91824ac60d4bc6180e9920d249caacfde83f714.

No rule differences therefore required a reread. The next actual-pull deadlines are 07:31:14 and 07:33:48 UTC; request source62 by 07:12 to leave retry room.

The first request met shared GitHub API quota exhaustion on 06:27:27 before mutation. The complete prepared files were retained. A single probe on 06:29:38 succeeded, and the actual-pull request was published first. A native pwd retry still failed before command execution. The R173 first ref update returned UNKNOWN; inspection found the own HANDOFF unchanged and main advanced, so the fresh-parent retry succeeded as 3c26fd7b8063c7ee6406f5f4214de29e54dc7175. No force push or overwrite was used. R173 was reported in issue85 comment7542613858.

## Fixed-source residue: theorem scope checked

Root read Paul Kiefer, *Orthogonal Eisenstein series at harmonic points and modular forms of singular weight*, Math. Z. 301 (2022), Theorem8.10 and its proof, together with the full null-point sum in Theorem5.1 of arXiv:2109.06603v2.

The result concerns the residue of the additive lift at s=1. For signature (2,4), its extra term is constant in the theorem's tube trivialization; it is part of the complete residue and must not be dropped after a change of automorphic frame. The general setup assumes rational Witt rank two. In the proposed norm-difference lattice N(Z)-N(X)-3N(Y), the plane Z=X, Y=0 supplies the needed rational isotropic plane. A particular old-weighted sum still requires the exact lattice-coset comparison and the ball-frame factor. Holomorphy alone says nothing about whether that particular residue or its selected Taylor coefficient is nonzero. The candidate fixed-source proof is under root review and is not asserted here.

Primary sources:

- https://doi.org/10.1007/s00209-022-03011-w
- https://arxiv.org/pdf/2109.06603

## Ordinary Taylor congruences: available and missing input

Root read Guerzhoy–Mertens–Rolen, *Periodicities for Taylor coefficients of half-integral weight modular forms*, arXiv:1904.09040v2, Theorems1.2–1.3, the precise Cayley expansion (1.1), and the beginning of their Katz comparison. The published article is Pacific J. Math.307 (2020), 131–157.

For a fixed split ordinary prime, their normalized derivatives are congruent for positive indices exceeding A when the indices differ by a multiple of (p−1)p^A. Theorem1.2 also specifies its unit hypothesis and p-dependent period; Theorem1.3 supplies a common period under its class-number-one and rational CM-curve hypotheses. These are statements about normalized derivatives, with the factorial and Cayley factors of (1.1) still required to obtain literal Taylor coefficients. In particular one may not compare a positive multiple of p−1 to index zero using Theorem1.2 at A=0.

Root also read Eischen–Fintzen–Mantovan–Varma, *Differential operators and families of automorphic forms on unitary groups of arbitrary signature*, Theorem5.2.6, Corollary5.2.8 and the underlying Proposition5.2.4. Their congruence is at one fixed split p, on the Igusa/Serre–Tate integral model, for the specified symmetric weights. It requires congruent weights modulo (p−1)p^m and strict lower bounds on each weight component or adjacent difference that changes. The interpolation uses weights satisfying those conditions. The actual matrix-minor polynomials in the proof retain the nonunit strata.

Neither theorem alone identifies the particular double Taylor coefficients and common projection-norm denominator proposed from R172. Neither supplies a cross-prime upper bound below 3(1+v_p(t)) for the actual combination alpha_pi A_t+B_{t,pi mod M}. One fixed positive t is divisible by p−1 for only finitely many p. These are exact scope observations, not a claim that a new comparison cannot be proved. The next work is the actual common-source identity, its complete arithmetic normalization and, after that, a nonzero common object with a sufficient net valuation budget.

Primary sources:

- https://arxiv.org/pdf/1904.09040
- https://msp.org/pjm/2020/307-1/pjm-v307-n1-p.pdf
- https://www.math.toronto.edu/~ila/DifferentialOperatorsOct2017.pdf

The original usual-Sha infinitude and eventual finiteness goals remain unproved; work continues.
