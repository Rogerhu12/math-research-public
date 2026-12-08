# Local Sturm columns and the signed northern radial block at R607

At the exact [R607 rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), the two complete [R616 cap remainders](../results/R616-complete-physical-caps-at-the-explicit-rotation-lock.md) satisfy \(\|\Pi_JB_S\Pi_J\|+\|\Pi_JB_N\Pi_J\|<.333055\) for every \(J\ge2^{23}\). At \(J=16384\) the complete northern price is below 182.942880, including a scalar radial price below 144.395333. All intermediate frequencies, both mean channels and both directions of the permitted \(10^{-8}\) cut-map perturbations remain present.

| Exterior cut | South | North | Sum |
|---:|---:|---:|---:|
| 16384 | 61.947349017 | 182.942879658 | 244.890228673 |
| 20480 | 47.080107899 | 115.667195454 | 162.747303352 |
| 24576 | 37.11150609 | 75.559166457 | 112.670672546 |
| 28672 | 30.748090164 | 52.850129255 | 83.598219417 |
| 32768 | 26.31549628 | 44.497424749 | 70.812921028 |
| 49152 | 16.07903284 | 17.069890564 | 33.148923403 |
| 65536 | 11.393168693 | 10.427949475 | 21.821118167 |
| 131072 | 5.044648864 | 4.960998109 | 10.005646971 |
| 262144 | 2.312757729 | 2.06784712 | 4.380604847 |
| 524288 | 1.095112197 | 1.173728244 | 2.26884044 |
| 2^20 | 0.539843071 | 0.724550951 | 1.26439402 |
| 2^21 | 0.279777528 | 0.477491503 | 0.757269029 |
| 2^22 | 0.151719939 | 0.334618113 | 0.48633805 |
| 2^23 | 0.087299432 | 0.245755176 | 0.333054606 |
| 2^24 | 0.054265125 | 0.185856067 | 0.24012119 |
| 2^26 | 0.024715883 | 0.110741275 | 0.135457157 |
| 2^30 | 0.007899941 | 0.042563061 | 0.050463 |
| 2^32 | 0.004839967 | 0.026703035 | 0.031543001 |
| 2^36 | 0.001893103 | 0.010570801 | 0.012463902 |
| 2^40 | 0.000749702 | 0.004193856 | 0.004943556 |
| 2^42 | 0.000472176 | 0.002641892 | 0.003114066 |
| 2^46 | 0.00018736 | 0.001048421 | 0.00123578 |
| 2^48 | 0.000118029 | 0.000660463 | 0.00077849 |

| Low exterior cut | South \(2^{42}\) | North \(2^{42}\) | South \(2^{46}\) | North \(2^{46}\) |
|---:|---:|---:|---:|---:|
| 16384 | 0.059549193 | 0.507380747 | 0.037020791 | 0.319315643 |
| 20480 | 0.050004275 | 0.403539737 | 0.031060616 | 0.25393403 |
| 24576 | 0.043413901 | 0.326616558 | 0.02695048 | 0.205503467 |
| 28672 | 0.038589779 | 0.272437021 | 0.023944216 | 0.171389961 |
| 32768 | 0.034903305 | 0.248875519 | 0.021644919 | 0.156559774 |
| 49152 | 0.025992995 | 0.148478109 | 0.016093598 | 0.093347726 |
| 65536 | 0.021334881 | 0.11213536 | 0.013191852 | 0.070477637 |
| 131072 | 0.013810887 | 0.07862007 | 0.008530132 | 0.049407258 |
| 262144 | 0.009922081 | 0.04919738 | 0.006122942 | 0.030902642 |
| 1048576 | 0.006511396 | 0.034826369 | 0.004036472 | 0.021888905 |
| 8388608 | 0.004358589 | 0.023948612 | 0.002723631 | 0.015064831 |
| 67108864 | 0.003027725 | 0.016829712 | 0.001900006 | 0.010595371 |

## A signed near-cut radial block

Use the physical northern root of R612 and the full R578 metric interval for \(\eta\). Starting at this root, carry the exact positive scalar transfer to \(a=.012\). The remaining positive interval up to \(1/16\) has nonnegative terminal impedance. Terminal Neumann and Dirichlet data at \(a\) bound every allowed continuation by the Dirichlet principle. The compact metric pulse vanishes there. The 512 parent cells, each split 16 ways with extra subdivisions at metric chart boundaries, produce 8240 directed cell averages. For \(y''=\lambda^3 k y\), the R578 primitive bound on their joint spatial error is \(\lambda^3 B\), \(B<9.882330\,10^{-12}\). The R578 positive transfer and its parameter derivative enclose every point in each of 64 consecutive closed boxes of width 16 from 768 to 1792.

Writing \(R_0(\lambda)=D_0(\lambda^3)-r_A\kappa_1^{1/3}\lambda-\kappa_2/(5\kappa_1)\), the signed enclosures include

| Parameter window | Lower bound | Upper bound |
|---:|---:|---:|
| 768 to 1024 | 19.67198739 | 40.53813610 |
| 1024 to 1280 | 8.49733568 | 20.12199715 |
| 1280 to 1536 | 3.23529099 | 8.89852906 |
| 1536 to 1792 | 1.01151782 | 3.72288365 |

For the periodic Sturm pair indexed by \(j\), spectral minmax gives
\[
 (9j^2-v)/q_{\max}^2\ \le\lambda^3\le\
 (9j^2+v)/q_{\min}^2 .
\]
Use \(v=1.295724,\ .9195273948<q_0<.9195273975\) at the actual north root. Consequently \(R_0>1.01151782558\) on **all** true Sturm eigenspaces indexed by 6524 through 23251. From the individual parameter boxes, the stronger lower bounds for the intervals 10044–10279, 14037–14299 and 18452–18739 are 18.733265073, 8.030863203 and 3.030501091 respectively. In a label-space quadratic form this term is the signed spectral factor acting on the full transformed height. Its projection is taken through the true height Gram matrix. Other summands of the full cap and its incoming/outgoing wave rows retain their own signs.

## Fractional powers on a restricted spectral space

Let \(H=-9\partial_x^2+V\ge0,\ \|V\|_\infty\le v\), \(D=|\partial_x|\), \(A=1+(H+v)/9\), and \(T f=(\psi')^{5/6}f\circ\psi\). For the R607 label bounds \(0<m\le\psi'\le M,\ |\psi''|\le B\), write \(a_1=5Bm^{-2/3}/6,\ L_0=M^{1/3},\ L_1=M^{4/3}\). For any true spectral interval starting at \(k\), put \(P\) equal to its full projection. Minmax gives \(A\ge1+k^2\) on \(P\). The change of variables and one ordinary derivative give
\[
 \|TP\|\le L_0,\qquad
 \|DT A^{-1/2}P\|\le L_1+a_1/\sqrt{1+k^2}.
\]
On the first line of complex interpolation \(D^{it}\) is a contraction on the nonconstant output and \(A^{-it/2}P\) has norm at most one. The second boundary line uses the displayed derivative estimate. Thus for \(0\le s\le1\),
\[
 \|D^s T A^{-s/2}P\|\le
 L_0^{1-s}(L_1+a_1/\sqrt{1+k^2})^s.                       \tag{1}
\]
The zero output is immaterial after \(\Pi_J\).

For a weight \(W(H)\), apply (1) and \(D^{1/6}\Pi_J\le J^{1/6-s}D^s\Pi_J\), \(s\ge1/6\). The squared incoming column uses \(\sup W^2 A^s\) over this same spectral interval. On each finite Sturm block the consumer minimizes over \(s=2/12,\ldots,12/12\), the original integer derivative estimates through order 16, and the original fractional bound. It sums squared costs over orthogonal input intervals, minimizing the resulting total over partitions. The last infinite interval uses \(s=1/3\) with \(W_j^2\le c j^{-2/3}\) from the complete scaled radial continuation. In the finite radial intervals, \(W^2=|R_0|\) and the new signed boxes are combined with all larger-parameter bounds by a suffix maximum and the old complete continuation beyond 1792. Observed monotonicity of the physical impedance is unnecessary.

For the complete positive form apply (1) to the high column of the actual \(W(K_0+K_1)W\), preserving the complete middle operator and the price \(1+\gamma\). For the exact anticommutator let \(b=A_1-D_1\); use (1) also with \(T M_b\). Its endpoints are \(L_0\|b\|_\infty\) and \(L_1\|b\|_\infty+(a_1\|b\|_\infty+L_1\|\partial_x b\|_\infty)/\sqrt{1+k^2}\). This applies before the outside projection and pays multiplication across the split. For the angular remainder apply (1) on each high dyadic input and retain both low–high cross terms, the original low term and the full high–high sum. The conformal principal is the full R616 price. The unequal-cut table follows from the same five separate two-sided products as R616. The exact moment products at different cuts retain equal exponents on both sides of their shared spectral split.

The [Q160 source](2026-12-08-e68bc6c3-R616-local-spectral-cap-columns.mjs) takes the two R616 artifact paths and verifies their hashes. These are the previously retained inputs of runs 48079016666 and 48073824027. The ordered 64 new physical interval records with one final LF have SHA-256 `aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8`. Their directed derivative ranges, signed remainders, all-order covers, partition and the individual contributions to every row are reproducible using the pinned sources.
