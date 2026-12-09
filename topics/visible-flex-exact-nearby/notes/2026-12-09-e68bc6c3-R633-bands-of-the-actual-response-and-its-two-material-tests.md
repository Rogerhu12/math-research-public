# Frequency bands of the actual response in the two material tests

On elements 3031–3039 and 3076–3084 of the R628 mesh, the two first tests for the real Gauss equation now have separate bounds for their signed radial and angular components and their first derivatives. For the 128-order cutoff the coefficient of the low-frequency response energy in their angular return is below 21.249 on both patches. The cross and high-frequency coefficients remain much larger. The estimates hold throughout the original allowed set of the measured R628 direction. [Actual material response](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md)

## The components of the first test

Use the normalized angle \(d\theta/(2\pi)\), \(X=3\theta\), the projection \(P\) through order 354, and \(Q=I-P\). Let \(B\) be the raw \(2\times2\) Hessian matrix of the selected field, with diagonal entries \(X_b,C_b\) and off-diagonal entry \(M_b\). Write \(A=-J\operatorname{cof}B\), \(a=A_{11}>0\). The known smooth test coefficient is \(\widetilde U=-w_A^{-2}B(v_b,g_A)^{-1}\), at the same true metric; \(\alpha=j_\lambda/j_A\) includes the permitted path variation. For each old complete physical test \(q=q_1,q_3\), the sign and both contractions are retained in \(V=\alpha\widetilde U\nabla q\). The complete first test is \(\chi V\cdot(h_\tau,h_\theta)\). For a radially varying cutoff the radial derivative has the additional term \(\chi'V\). The separate whole-volume cost of substituting \(\widetilde U\) and the repair of every jump in \(q_\tau\) retain their own bounds. [Same raw matrix and smooth first test](2026-12-09-e68bc6c3-R633-a-smooth-first-test-for-the-fixed-raw-material-operator.md) · [Jump repair](../results/R633-the-jumps-in-the-first-compensated-test.md)

The maxima below include all points and all 355 orders in each closed patch. Each pair is ordered by the radial and angular \(\nabla h\) components. The three pairs bound \(V,\partial_\tau V,\partial_\theta V\), using one-sided radial traces at the knots.

| Elements | Test | Components | Radial derivatives | Angular derivatives |
|---|---|---:|---:|---:|
| 3031–3039 | \(q_1\) | 131.366, 45.984 | 136055, 120898 | 120428, 49883 |
| 3031–3039 | \(q_3\) | 119.758, 43.901 | 141550, 128347 | 103142, 47835 |
| 3076–3084 | \(q_1\) | 130.987, 34.751 | 35480, 22202 | 120937, 40044 |
| 3076–3084 | \(q_3\) | 142.860, 32.825 | 35141, 20400 | 117331, 37112 |

The computation intersects the original time models with the measured force, actual R607 metric, regular scalar intervals and all thin derivative sleeves. This gives 146 intervals on the first patch and 105 on the second. On each interval the original dyadic P6 field has seven Bernstein controls; the conversion of each Legendre polynomial and its derivatives uses the exact binary64 endpoints as rationals. The angular representation retains the unnormalized cosine convention, the corresponding sine sign, and the factor \(3j\) at every angular derivative. For the second derivative the square of this physical frequency occurs. One multiplication of the symmetric degree-32 trial for the full \(\widetilde U\) by each gradient or Hessian control forms each signed component. The resulting degree is at most 386. A grid of 4096 in \(X\), including both reflected halves, gives a continuous bound for any of these polynomials or its residual against an order-\(m\) trial. At a point of absolute maximum the mesh error is at most \((386\pi/4096)^2/2\) times that absolute maximum. The implemented inflation and arithmetic terms cover this loss. For a true coefficient trial the measured interval residual on this grid is extended by the smaller of its first-derivative and second-derivative interpolation costs. The latter uses the actual original scalar jets through total order four. Its true determinant enclosure includes \(F_A\); the regular reference and true coefficient errors both enter before division. The matrix error, the path error in \(\alpha\), and the upper bounds on derivatives of \(\alpha\widetilde U\) are added on the entire interpolating interval. The artifact retains the two signed endpoints of each component range.

## The angular return

Let \(C_a\) be the projection onto the same order-354 space in the metric with density \(a\), and put \(g=(h_\tau,h_\theta)\). The actual flat Codazzi equations give the angular and first-order remainder of \(L_Ah/a\) as
\[
 r_h=2s\,\partial_\theta g_1+t\,\partial_\theta g_2+
       [\lambda p+(t-1)u]g_1+[\lambda z-2su]g_2,
 \qquad (s,t,\lambda)=(-M_b/C_b,X_b/C_b,(2K+3F_A/W)/C_b).
\]
Here \(p=(v_A)_\tau,z=(v_A)_\theta\) and \(u=(\log w_A)_\tau\). The radial second-derivative term belongs to \(\operatorname{ran}P\). Weighted orthogonality and the least-squares error property on both factors give
\[
 \left|\int a(I-C_a)r_h\,\chi V\cdot g\,d\theta/(2\pi)\right|
 \le a_+\|Qr_h\|_2\|Q(\chi V\cdot g)\|_2 .
\]
The true field \(h\) on these two patches satisfies the projected R618 equation; the original compact held field is supported elsewhere. The returned term is a property of this projected equation and its first test, separate from the compensated return with \(q\) on the operator side.

For \(m=64,96,128\), let \(L,H\) be the space-time gradient norms of \(P_{354-m}g\) and \((P-P_{354-m})g\) on the patch. Multiplying the low part by an order-\(m\) coefficient sends it into \(\operatorname{ran}P\), including the case where its angular derivative is used. Price \(2s,t\) and the two undifferentiated coefficients by their full uniform degree-\(m\) approximation errors for the low part. In \(\lambda\) fit the \(F=0\) part and retain the full true \(3F_A/(WC_b)\) term. The high part uses the full coefficient and the 1062 derivative bound. The low and high parts of the test use complete measured bounds for the signed products and independent coefficient-tail bounds. Form each product on its own subinterval before taking the maximum. Angular Cauchy–Schwarz and then radial Cauchy–Schwarz give \(b_0L^2+b_1LH+b_2H^2\). For \(m=128\) the following numbers round each of the three coefficients upward.

| Elements | Test | \(b_0\) | \(b_1\) | \(b_2\) |
|---|---|---:|---:|---:|
| 3031–3039 | \(q_1\) | 14.643 | 51662 | 48264 |
| 3031–3039 | \(q_3\) | 10.746 | 40359 | 44119 |
| 3076–3084 | \(q_1\) | 18.805 | 36553 | 43386 |
| 3076–3084 | \(q_3\) | 21.249 | 38923 | 47135 |

All three cutoffs and all 18 cellwise triples are retained. The artifact separately gives the signed \(2\times2\) gradient Gram matrices for the two original test waves in both angular bands, with each interval radius. Those matrices concern \(q_1,q_3\); the unknown response has its own high-frequency energy.

For the strong radial equation the same measurement includes the genuine Gauss body density \(N_A=w_A^2J_AF_A\). On each overlap with the 12877-row real tape its determinant price includes the original real \(1.885\,10^{-9}\) residual. For interval width \(\Delta\), peak \(P_N\) and integral bound \(I_N\), use the smaller of \(\Delta P_N^2\) and \(P_N I_N\), retaining the independent original cell integral. Prices for \(w_A^2J_A\) come from the same physical piece. The resulting full \(L^2\) bounds are \(1.138566\,10^{-9}\) and \(1.680900\,10^{-9}\) on the two respective patches. The original parameter columns, potential and compact type correction in the projected radial equation must still be charged with the same physical response. The table alone gives no complete nonlinear remainder or neighborhood theorem.

## Both original parameter coordinates

The complete curvature-coordinate bound on this same solution is \(|\delta\kappa|<1.155323\,10^{-15}\). The unscaled metric coordinate obeys \(|\delta\eta|<6.177084\,10^{-15}\). In the [complete calibrated-source comparison](2026-12-09-e68bc6c3-R628-physical-constraint-covariance-and-controlled-source.md), the two additional residual coordinates satisfy \(P_1<8.546210\,10^{-14}\), \(P_2<1.108264\,10^{-15}\) **after** charging the pulse defect at the bounded \(|\delta\xi|<1.503783\,10^{-9}\). Restore the actual comparison field \(a_f\), whose complete product norm is \(<4.395\,10^{-17}\), and the actual calibrated pulse trial. The latter's uncalibrated coordinate pair is \((8.860492687696134\,10^{-6},5.634053794318613\,10^{-11})\) in the order \(16\eta,\kappa\). These are the signed entries read by the [original phase gate](r508_physical_material_integral/material_terminal_original_phase_gate.py) from `two-sided.json` in artifact 16173374564, run 48071506968. The member has SHA-256 `c96a2edc1e1cf610db6f828e3b4a1ce66d9f62a5466dfc6496f170acce803973`. The two gauge calibration trials add at most \(M=3.358096\,10^{-11}\,(31.433103)+1.002192\,10^{-11}\,(95.329815)\) in either coordinate. Thus
\[
 \begin{split}
 |\delta\kappa|&\le P_2+4.395\,10^{-17}
             +1.503783\,10^{-9}(5.634054\,10^{-11}+M)
             <1.155322743670\,10^{-15},\\
 |\delta\eta|&\le [P_1+4.395\,10^{-17}
             +1.503783\,10^{-9}(8.860493\,10^{-6}+M)]/16
             <6.177083297797\,10^{-15}.
 \end{split}
\]
The original removed auxiliary is already in \(a_f\); the held pulse adds only to the scalar field. Both inequalities concern the original allowed set at the fixed R607 anchor. They can be inserted directly in the separate physical metric and frozen-column terms of the local strong equation.

## Reproducibility

Run 48404632807, job 148663396782, made its actual pull at 21:03:16.210259 UTC on 9 December 2026 at `7d2bdf798cb9b1b9eb2f38b60f2bfee64bf30622`. It read the original root and topic README blobs, verified the original physical inputs by SHA, regenerated the fixed raw intervals, and completed the two-band calculation. Artifact 16334807046 has ZIP SHA-256 `9d61465410e75546e333d70d960ecf3ee4f788a541d9c48305f0ab9da3916f8d`. Its member `two-band-material-returns.jsonl` has SHA-256 `e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528` and contains all 251 sets of physical body and principal-coefficient data. [Reader](r508_physical_material_integral/r633_band_returns_of_the_material_response.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48404632807)
