# R2618. Shorter whole-time tests for the three actual B refinements

**A shorter whole-time test for the physical motion.** Let $P$ denote R2151 with the exact repaired bases and take $g$ from the three B initial layers of R2530. On the 26, 38 or 62 intervals from R2566 and its next uniform bisection, add any continuous spatial $C^2$ position correction $V$ of time degree at most eight per interval, keeping the required initial position. Use the interval-specific degrees below. Each test is of the actual Gram of $P+V$ relative to $g$, over all material points and directions. On $[a,b]$ use
$$
 t_j=(a+b+(b-a)\cos(j\pi/N))/2,\qquad 0\le j\le N.
$$
It suffices to certify either of the following sets of inequalities. Neighboring intervals share their endpoints.

* For one ppm, test $.68$ ppm at $N=2(d_9+8)$.
* For $.01$ ppb, test $.0066$ ppb at $N=4d_{13}$.

At most 81 and 149 clocks per interval suffice respectively, versus 307 and 581 in R2558. For any polynomial degree $h\ge8$ replace $N$ by $2(\max(d_9,h)+h)$ and $4\max(d_{13},h)$ respectively. This follows by using those maximum degrees in the same proof. In particular this includes the degree-sixteen corrections in run 48957662686.

The statement remains true separately on every smaller subinterval with the original degrees, even if extra breaks are inserted in the position correction there. There is no need to represent the physical background by a polynomial in the actual movie. The degree reduction concerns the proof alone. The grids below do not certify that the spatial hypotheses hold at the tested times.

**Uniform approximation of the exact tangent fields.** For each $g$-unit vector $v$ at any point, $A=dP(v)$ has a polynomial approximation $A_k$ of time degree $d_k$ satisfying $|A-A_k|\le 1.001\cdot10^{-k}$ for $k=9,13,14$. The small surplus permits binary64 thresholds. To see the uniformity, expand the true $P$ in the native 26 control fields from the relevant slab, the 17 corrected fields of the first interpolation and the 97 corrected fields of the second. For each scalar coefficient $f$ in this expansion take the first $d+1$ terms $S_d$ of the degree-320 interpolant at the indicated cosine rule. This is a discrete transform. Let $b_j$ be its coefficients multiplying $T_j$. At the 321 grid points,
$$
 |f-S_d|\le\sum_{j>d}|b_j|.
$$
Each $f=p/D$ has both degrees at most 96. Here $D$ is the positive denominator of that individual family. Its max/min ratio is at most 5 on the native block and at most $1.000001$ on both other blocks, by the original weight range and the global barycentric checks in R2570. The polynomial $p-D S_d$ has degree at most $96+d$. For $d\le120$ R2558 with constant denominator costs at most $\sec(216\pi/640)<2.06$. It follows that
$$
 \|f-S_d\|_\infty\le 2.06\,(\max D/\min D)\sum_{j>d}|b_j|.
$$
In particular this argument needs no assumption about the unknown series tail above 320.

**Pricing the physical tangents.** A unit material direction has Euclidean coordinate length at most 5 in either regular chart by R2159 and R2506. For each native time control use a derivative price of 1600. Indeed the native rational spatial controls of the regular derivative columns have absolute components below 101 by the full positive-weight checks recalled in R2553, and $5\sqrt6\cdot101<1600$. For the other two families apply the exact seam and waist repair first. On the shoulder a radial Chebyshev index $j$ and actual frequency $m$ cost $5(2j^2/X+m)$ times the absolute position coefficient, where $X$ is shoulder length.

On the disk the polynomial $p(u)=u^mP_j^{(0,m)}(2u^2-1)$, $u=r/R$, has degree $n=m+2j$ and modulus at most one for $|u|\le1$. Indeed the substitution by the orthogonal matrix with first row $(u,\sqrt{1-u^2})$ and second row $(-\sqrt{1-u^2},u)$ acts unitarily on the symmetric power of degree $n$. The diagonal entry at the monomial of bidegree $(m+j,j)$ is the sum
$$
 \sum_{l=0}^j \binom{j+m}{l}\binom{j}{l}
 u^{m+2j-2l}(u^2-1)^l=p(u).
$$
The normalized monomials are orthonormal by symmetrizing the two orthonormal coordinate vectors, and normalization does not change this diagonal coefficient. Markov's inequality now gives $|p'|\le n^2$. For $m>0$ also $|p(u)/u|\le n^2$, since $p(0)=0$. Thus $5(1+m)n^2/R$ suffices in the regular disk frame, including its polar limit. Sum these prices with the absolute coefficients over all coordinates and both charts. Use 256-bit balls for the contribution of every cardinal function and the complete discrete cosine matrix. This gives the asserted $d_k$ by summing all the scaled tails and checking their upper endpoints.

**Transfer to the true Gram.** Put $B=dV(v)$, $e=|A+B|^2-1$ and $\eta_k=1.001\cdot10^{-k}$. At the coarse test clocks $|A|<1.02$ by R2558 and R2259, so $|B|<2.03$ there. A polynomial of degree at most eight has norm extension factor at most $\sqrt2$ here, also for vectors by scalar projections. Hence $|B|<3$ throughout. Subtract $|A|^2-|dP_0(v)|^2$ from $e$, with absolute cost below $.0077$ ppm by R2558. Replacing $A$ by $A_9$ in $2A\cdot B$ costs at most $6\eta_9$. The resulting polynomial has degree at most $d_9+8$. Its norm extension factor is $\sqrt2$. In ppm the final bound is at most $\sqrt2(.68+.01371)+.01371<1$.

For the fine rule approximate $e$ directly by $|A_{13}+B|^2-1$ of degree at most $2d_{13}$. At the grid points with $|e|\le6.6\cdot10^{-12}$ this replacement costs at most $2\eta_{13}\sqrt{1+6.6\cdot10^{-12}}+\eta_{13}^2<.201\cdot10^{-12}$. The norm extension factor is again $\sqrt2$, giving a polynomial norm below $9.62\cdot10^{-12}$. Undoing the replacement now costs at most $2\eta_{13}\sqrt{1+9.62\cdot10^{-12}}+\eta_{13}^2$. This proves the fine threshold. Both arguments apply simultaneously to every material direction, including those at polar and seam limits.

**Reproduction.** The 26, 38 and 62 intervals are obtained by augmenting the uniform 12, 24 and 48 interval grids with the same 14 physical labels. Use the binary64 labels as exact dyadics throughout, including in the affine change of coordinates.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1749682e903d7611b4416abca0d779e7791c4f22/.github/workflows/larger-6b811939-intervalwise-cosine-tails-of-the-true-tangent-columns.yml) · [Public run 48959802648](https://github.com/Rogerhu12/math-research-public/actions/runs/48959802648). Below are slab index, newly encountered intervals in that slab across the three grids, and coupled-report.json SHA256. The complete list of distinct intervals follows, with columns $a,b,d_9,d_{13},d_{14}$. The archived certificates include the individual upper bounds through degree 120.

```
0 24 893e39133f0cf16b556c5b4735245f78909f4b6b0619f54a8e71ce7dacf7f8b4
1 48 1e0f0f818b565630e560936b50eecbae2cabe46c00492ea8aaf388db57499f87
2 26 1b45a3013a1c761cba393f271662f73d9468f9bef8a640f464a3b28d6ed724d7

0.0 0.013671875 21 24 25
0.013671875 0.015225383132953851 8 10 11
0.015225383132953851 0.01953125 10 13 14
0.01953125 0.08333333333333333 32 37 39
0.08333333333333333 0.16666666666666666 29 34 35
0.16666666666666666 0.25 25 30 32
0.01953125 0.041666666666666664 19 24 25
0.041666666666666664 0.08333333333333333 23 28 29
0.08333333333333333 0.125 20 25 26
0.125 0.16666666666666666 19 23 24
0.16666666666666666 0.20833333333333334 18 22 23
0.20833333333333334 0.25 17 21 22
0.01953125 0.020833333333333332 8 9 10
0.020833333333333332 0.041666666666666664 19 23 24
0.041666666666666664 0.0625 16 21 22
0.0625 0.08333333333333333 15 19 20
0.08333333333333333 0.10416666666666667 15 18 19
0.10416666666666667 0.125 14 18 19
0.125 0.14583333333333334 14 17 18
0.14583333333333334 0.16666666666666666 13 17 18
0.16666666666666666 0.1875 13 17 18
0.1875 0.20833333333333334 13 16 17
0.20833333333333334 0.22916666666666666 13 16 17
0.22916666666666666 0.25 14 16 17
0.25 0.31640625 21 26 27
0.31640625 0.3333333333333333 11 14 15
0.3333333333333333 0.4166666666666667 23 28 29
0.4166666666666667 0.5 23 28 29
0.5 0.51953125 12 15 16
0.51953125 0.5833333333333334 20 24 25
0.5833333333333334 0.622 16 20 21
0.622 0.6666666666666666 17 21 22
0.6666666666666666 0.697 14 18 19
0.697 0.703125 8 10 11
0.703125 0.735 15 19 20
0.735 0.75 11 14 15
0.25 0.2916666666666667 17 21 22
0.2916666666666667 0.31640625 13 17 17
0.3333333333333333 0.375 16 20 21
0.375 0.4166666666666667 16 20 21
0.4166666666666667 0.4583333333333333 16 20 21
0.4583333333333333 0.5 16 20 21
0.51953125 0.5416666666666666 12 16 16
0.5416666666666666 0.5833333333333334 16 20 21
0.622 0.625 8 8 9
0.625 0.6666666666666666 16 20 21
0.703125 0.7083333333333334 8 10 11
0.7083333333333334 0.735 14 17 18
0.25 0.2708333333333333 12 16 17
0.2708333333333333 0.2916666666666667 12 16 17
0.2916666666666667 0.3125 12 16 16
0.3125 0.31640625 8 9 10
0.3333333333333333 0.3541666666666667 12 15 16
0.3541666666666667 0.375 12 15 16
0.375 0.3958333333333333 12 15 16
0.3958333333333333 0.4166666666666667 12 15 16
0.4166666666666667 0.4375 12 15 16
0.4375 0.4583333333333333 12 15 16
0.4583333333333333 0.4791666666666667 12 15 16
0.4791666666666667 0.5 12 15 16
0.51953125 0.5208333333333334 8 8 8
0.5208333333333334 0.5416666666666666 12 15 16
0.5416666666666666 0.5625 12 15 16
0.5625 0.5833333333333334 12 15 16
0.5833333333333334 0.6041666666666666 12 15 16
0.6041666666666666 0.622 11 15 15
0.625 0.6458333333333334 12 15 16
0.6458333333333334 0.6666666666666666 12 16 16
0.6666666666666666 0.6875 12 16 16
0.6875 0.697 9 12 13
0.7083333333333334 0.7291666666666666 12 16 17
0.7291666666666666 0.735 8 10 11
0.75 0.776 15 18 19
0.776 0.8333333333333334 21 26 27
0.8333333333333334 0.856 14 18 19
0.856 0.916 24 29 31
0.916 0.9166666666666666 8 8 8
0.9166666666666666 0.951 21 25 26
0.951 0.972 18 23 24
0.972 1.0 27 31 32
0.776 0.7916666666666666 12 15 16
0.7916666666666666 0.8333333333333334 18 22 23
0.856 0.875 13 17 18
0.875 0.916 20 25 26
0.951 0.9583333333333334 11 14 15
0.9583333333333334 0.972 15 19 20
0.75 0.7708333333333334 14 17 17
0.7708333333333334 0.776 9 11 12
0.7916666666666666 0.8125 13 17 18
0.8125 0.8333333333333334 13 17 18
0.8333333333333334 0.8541666666666666 14 17 18
0.8541666666666666 0.856 8 8 9
0.875 0.8958333333333334 14 18 19
0.8958333333333334 0.916 15 19 19
0.9166666666666666 0.9375 16 20 21
0.9375 0.951 14 17 18
0.972 0.9791666666666666 12 16 17
0.9791666666666666 1.0 24 28 29
```
