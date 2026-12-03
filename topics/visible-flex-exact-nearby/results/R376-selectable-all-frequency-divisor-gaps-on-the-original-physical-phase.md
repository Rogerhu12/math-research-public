# R376. Selectable all-frequency divisor gaps on the original physical phase

**Every physical frequency, including the arithmetic low head.** The original quadratic target already has a golden continued-fraction tail and primitive discriminant five. Varying the already available actual subprincipal coefficient yields a quantitative all-frequency divisor gap, without replacing any finite diagonal multiplier. The true non-diagonal remainder and the nonlinear sewing discrepancy remain separate.

The material angular period is $L=\pi/2$, the physical rotation is $\Omega_{15}=L\rho_{15}$, and the Fourier frequency is $4j$. Therefore the exact normalized exponent is $2\pi j\rho_{15}+\beta/j$. The old target is defined in [R133 bounded-fifteen](R133-supplement-bounded-fifteen-target-and-paid-KAM-arithmetic-tradeoff.md); its actual exact-phase level and same-member construction are those of [R358](R358-unbounded-true-strict-finite-part-with-exact-phase-and-finite-values.md), [R359](R359-genuine-macroscopic-planar-waist-linear-Fredholm-return.md), and [R361](R361-one-actual-phase-fixed-member-controls-its-moving-finite-cokernel.md). The normalization here does not replace the physical rotation by $2\pi\rho_{15}$ in the material angular coordinate.


The existing $\rho_{15}$ itself is a golden-tail target, not merely near one. R133 bounded-fifteen (B.1)–(B.4) gives
$$
 \alpha=\rho_{15}=(5831714953207175+\sqrt5)/21212218271020390
 =[0;3,1,1,1,3,7,1,3,1,1,1,2,2,1,15,5,4,8,\overline1].
$$
Its primitive polynomial is $A X^2+B_1 X+C_1$, with $A=10606109135510195,\ B_1=-5831714953207175,\ C_1=801634672549129$, discriminant exactly 5. The last convergent before the infinite one-tail is 30462211/110802924. The physical frequencies are still 4j and the Maslov signs are still all fourth roots. Only the already attained continuous R358 subprincipal scan is used to select $b=\beta/(2\pi)$; the rotation and all physical infinite rows are unaltered.

For every integer $M\ge1$, a positive-measure set of $b\in[-2M,-M]$, in fact the interior of a finite union of intervals of total length at least $M/3$, satisfies, at every signed nonzero index and every fourth root $\zeta$,
$$
 |1+\zeta\exp i(2\pi j\alpha+2\pi b/j)|\ \ge\ 4\delta(M)/|j|.
 \tag{1}
$$
One explicit choice is
$$
 \begin{split}
 S&=\lceil\sqrt A\rceil,\quad N=24(M+1)S,\quad
 H=1+\lceil\log_2 M\rceil,\quad K=1+\lceil\log_2(49S)\rceil,\\
 C&=74\text{ if }4M\ge110802924,\qquad C=412\text{ otherwise},\\
 \delta(M)&=\min\{1/(128\sqrt5),\ 1/[16(1+5H+CK)]\}.
 \end{split}
$$
Thus no diagonal entry needs a finite-mode replacement at sufficiently negative selected values, and the quantitative lower degrades only logarithmically in the scan scale. For every M whose entire interval lies on the true R358 half-line, there is a genuine exact-phase R361-type member with (1): the rough waist preparation and ordinary phase-compatible controls are held fixed as in R361, and continuous unboundedness of the strict coefficient realizes any specified sufficiently negative b. No particular M from the scalar examples below is claimed already inside that nonquantitatively based half-line. The bounded inverse of the *arithmetic diagonal* has norm at most 1/(4δ) between the indicated neighboring Sobolev grades (with Bessel weights up to their usual unit conversion); the non-diagonal physical compact remainder and finite metric columns are separate.

**Proof.** It suffices to avoid $|b+j(j\alpha-t/4)|<\delta$ for all positive j and integers t. The signed/conjugate case follows by changing the sign of t; for a given Maslov sector restrict t to the appropriate residue class modulo four only after this stronger estimate. With $e=j\alpha-t/4$, the integer field norm is
$$
 Z=A(4j\alpha-t)(4j\alpha'-t)=16A e^2-16\sqrt5\, j e .
$$
Hence a bad b would satisfy
$\operatorname{dist}(b,(16\sqrt5)^{-1}\mathbb Z)\le\delta+A(2M+\delta)^2/(\sqrt5\,j^2)$.
For $j>N$ the second fee is less than $1/(144\sqrt5)$. Write $L=1/(16\sqrt5)$. Retain the parts of the interval at distance >L/4 from $L\mathbb Z$. Their total length is ≥M/2−L, and the sum of the two fees above is <L/4. This disposes of every $j>N$.

For j≤M the possible bad centers $j(t/4-j\alpha)$ are spaced by j/4. At most $M+4(M+2\delta)H_M\le M(1+5H)$ pairs can matter across these indices; here $H_M=\sum_{j\le M}1/j\le1+\ln M$. For a dyadic block Q≤j<2Q, Q≥M, write $x=4j\alpha-t$. Any relevant center must have
$$
 2(M-\delta)/Q\le x\le(8M+4\delta)/Q ,
$$
a single real interval of length $(6M+6\delta)/Q$. Different real lifted points $4j\alpha-t$ here are spaced by at least $1/(68Q)$. Indeed the best-approximation property of continued-fraction convergents gives, for $q_k\le4Q<q_{k+1}$, $\min_{1\le n\le4Q}\|n\alpha\|=\|q_k\alpha\|>1/(q_k+q_{k+1})\ge1/(68Q)$ because the partial quotients are ≤15. Lifts belonging to the same j are spaced by 1. If $4Q\ge110802924$, all subsequent partial quotients are 1 and the lower gap is ≥1/(12Q). Thus the number of pairs, *including every t*, is at most CM on the block by spacing. At most K such blocks cover all remaining j≤N. The total length of finite bad intervals of radius δ is ≤2δM(1+5H+CK)≤M/8. The surviving open length ≥3M/8−L>M/3 (L<1/24). For any signed sector choose its nearest target at distance ≤1/2 in turns and apply $2|\sin\pi x|\ge4|x|$, proving (1). Smooth perturbation of a selected b by <δ/2 preserves a positive all-index gap.

**Exact inexpensive finite check for a chosen scan interval.** The accompanying R376-all-frequency-gap.py uses rational enclosures and integer square roots only; it does not enumerate all j up to the apparently large N. Write the convergent basis $(p_k,q_k),(p_{k-1},q_{k-1})$ for $q_k\le4Q<q_{k+1}$, and $(t,4j)=u(p_k,q_k)+w(p_{k-1},q_{k-1})$. Its integer determinant has absolute value 1. If the center lies within one unit of the scan interval, $|4j\alpha-t|\le4(2M+1)/Q$, so
$$
 |w|\le q_k\,4(2M+1)/Q+8Q/q_{k+1}
$$
by the field errors and the unimodular formula. The program enumerates these bounded w, the short integer interval of u fixing $4Q\le4j<8Q$, and the divisibility by 4. It handles j≤M directly. All candidate center enclosures use a common exact denominator and an integer-square-root enclosure of $\sqrt5$. At the high end it encloses each relevant lattice point with the uniform high fee $A(2M+1)^2/(2N^2)$, using $2<\sqrt5$. Sorting these finitely many intervals, inflating by a trial $\delta$ and taking any uncovered dyadic b proves (1) for that exact b. The proof and computation include all four residue classes. The number of candidates is $O(M\log M+M\log A)$ for this fixed bounded-digit rotation, before the interval sort; it does not scale like $M\sqrt A$.

## Reproducible finite certificate and its scope

The exact integer checker is [R376-all-frequency-gap.py](R376-all-frequency-gap.py). Its declared demonstration parameters are $M=1,16,256$. It checks the exact continued-fraction matrix and primitive polynomial, encloses every finite near-center in the indicated convergent basis, and covers every remaining frequency by the integer norm lattice. The dedicated public Actions workflow verified these inputs in [run 47218106975, workflow run 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47218106975), at commit `cdb3599baec6e9cd456e98da835662d73dfcd8f0`; its result was success. Recomputable raw outputs are not committed.

These numerical scan intervals are not asserted to lie beyond the presently nonquantitative starting threshold of the actual R358 half-line. The analytic positive-measure theorem applies to every sufficiently large interval that does lie there. Its complete diagonal gap does not by itself bound the finite Schur inverse, the genuine strong remainder, or the nonlinear output displacement required by R370.


### Exact returned examples

The script was invoked as `python3 topics/visible-flex-exact-nearby/results/R376-all-frequency-gap.py 1 16 256`. The SHA-256 of its three-line JSON output, independently recomputed from the retrieved Actions log, is `ad1be3d55d38a09f6e7b79cbe0fbb8d38d0e37feb9de0205b36866a5b31c028f`.

| $M$ | $N$ | $b$ numerator, denominator $536870912$ | $g$ numerator, denominator $4194304$ | finite near-centers | high lattice intervals |
|---:|---:|---:|---:|---:|---:|
| 1 | 4943326368 | -607742927 | 201700 | 276 | 108 |
| 16 | 42018274128 | -8771005937 | 179588 | 1832 | 644 |
| 256 | 635217438288 | -137627512305 | 176440 | 28648 | 9230 |

For each exact dyadic $b$ in the table, all signed nonzero frequencies and all four Maslov sectors satisfy $|jD_j|\ge g$. In the last example $g>0.0420$. These are complete arithmetic certificates, including the low diagonal; the actual metric scan threshold and the non-diagonal physical operator remain subject to the qualifications above. No raw certificate or Actions output file is stored.
