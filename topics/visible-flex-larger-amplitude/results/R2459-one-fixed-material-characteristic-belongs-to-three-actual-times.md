# R2459. One material characteristic belongs to at least three times of the actual closed sphere

**Theorem.** On the R2151 sphere there are a fixed shoulder point and a single fixed real material tangent direction which is asymptotic at three distinct times in $(0,1)$. Thus the at-most-two-positions hypothesis of the neighboring R940 does not hold for the full continuous R2151 family.

Use the binary64 numbers represented by the following round-trippable decimal strings.
$$
 x=.25,\qquad q=1.3435397086813399,\qquad
 (u,v)=(.999997019346734,.0024415768772943483).
$$
The direction is nonzero. Normalization is immaterial to a zero of the second form. For $z=P_t(x,q)$, use the orientation $n=(z_x\times z_q)/|z_x\times z_q|$. The complete initial body and every spectral correction are included. With $f(t)=n\cdot(u^2z_{xx}+2uvz_{xq}+v^2z_{qq})$, the 320-bit Arb enclosures give:

| Fixed time | Outward interval containing $f(t)$ |
|---:|---|
| 0 | $[9.56977003027208,9.56977003027210]\,10^{-6}$ |
| .484375 | $[-3.63177464053421,-3.63177464053420]\,10^{-5}$ |
| .9583333333333333 | $[5.93732377148752,5.93732377148753]\,10^{-7}$ |
| 1 | $[-9.17777311870332,-9.17777311870330]\,10^{-7}$ |

The actual position is $C^2$ in space continuously in $t$ and immersed, so $f$ is continuous. The three open intervals between consecutive rows contain distinct zeros. The same label occurred on a common edge of two search bands; this is one witness. Floating root approximations are .07050109911, .92884688513 and .98579545742. The three spatial Poisson bracket estimates are .00603468, .00600198 and .0000336678 using the code's signs. These estimates use finite differences; only the distinct zero count above is asserted here.

**Search and reproduction.** Each of five shoulder bands tested 23 radial and 29 angular labels on 193 uniform clocks and six additional prescribed values (duplicates removed). At a label, the signed quadratic form at each time partitions the projective angle circle at its at most two zeros. Each open angular cell has a constant vector of sampled signs. The search screened cells with large sign-change counts, then selected separated labels and a robust subsequence of alternating times. Exact physical jets at the selected times use the dyadic source coefficients, six-jet seam repair, and the exact native interpolation weights in the public script. The search need not enumerate all multiple crossings for the theorem.

| Radial band | Screened labels with at least 1 / 2 / 3 changes | SHA-256 of the shard's JSON |
|---|---|---|
| [.003,.25] | 557 / 427 / 1 | `aa05b6ff23ca2d5ff486272be6cd34d761082b87ba1d42dc8772365849c0f0f4` |
| [.25,.85] | 667 / 505 / 1 | `f307e4d8c2cfa6a03c5ab51e5d87941bba0f391112a63c5c8a267b43a1bc31f5` |
| [.85,1.50] | 667 / 554 / 0 | `ded8cf629ccd92bc1c5a88594d50608c7e27fdcef543a68985f3d9fc56ff4543` |
| [1.50,2.45] | 204 / 145 / 0 | `941193cef96006a1fb3f0c3e2801c768f90f5b887847aab41d19eef2dbf6f847` |
| [2.45,3.19] | 0 / 0 / 0 | `37078adb6b5a798da8e26c223abfda69bdf2419be795d611b2c3f928a35061d1` |

[Immutable workflow and native evaluator recovery](https://github.com/Rogerhu12/math-research-public/blob/cd6cd85963588cf2c275ba11f970fe9a023bc6a1/.github/workflows/larger-6b811939-continuous-time-multiplicity-of-actual-material-asymptotic-directions.yml) · [Five successful public jobs and the five archived reports](https://github.com/Rogerhu12/math-research-public/actions/runs/48939890427) · [R940 simultaneous local inverse for at most two vanishing positions per covector](https://github.com/Rogerhu12/math-research-public/blob/8deb0e2a4b2f00b73c3303cf126debb27101e5a0/topics/visible-flex-new-mechanism/results/R940-a-local-half-derivative-right-inverse-at-the-actual-crossing-waist-directions.md).
