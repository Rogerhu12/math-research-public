# The signed phase of the nonlinear projected meridian and its finite diagonal gaps

On the closed rectangle \(|x|\le6.317\,10^{-8}\), \(|y|\le4.803\,10^{-7}\) of the nonlinear \(m=3\) meridional solution, let \(b_{\rm nl}(x,y)\) be its complete material finite-part functional in the R515 sign convention. Let \(b_0(x,y)\) be the corresponding value on the smooth trial \(v_b+q_3+\Gamma a_3\) with the same two controls. Then
\[
                  |b_{\rm nl}(x,y)-b_0(x,y)|<.000464926 .
\]
The reference value varies over the rectangle. The estimate includes the motion of both actual turning circles under the fitted meridional amplitude and the scalar change along the complete meridian. On the pair of controls selected in R540, \(b_0=b(c_*)\), where the physically locked value in the last section of R515 satisfies \(.69887212277<b(c_*)<.70084146260\). Consequently the *nonlinear* projected field at that control pair satisfies
\[
                       .69840719677<b_{\rm nl}<.70130638860 .
\]

The R549 equation is exact against \(1,\cos3\theta,\cos6\theta,\cos9\theta\) at all meridional times, with both genuine projected polar primitive matches. The phase calculation takes its physical Fourier tail and the source term in the full pointwise Gauss expression into account. The R549 tube gives the same 96 middle and two sets of 240 outer estimates over the stated rectangle. At both inner endpoint windows the compact controls vanish. All comparisons below use their uniform sum bound \(|x|+|y|<5.435\,10^{-7}\). [Nonlinear meridional solution](R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Smooth double lock](R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) · [Circle and signed phase convention](R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md)

## Summing the two root collars and the physical interval

| Part of the actual meridian | Upper bound for \(|\Delta b|\) |
|---|---:|
| Moving southern root to common fixed material cut | .000040504 |
| Fixed common interval, 24772 closed material cells | .000316790 |
| Common fixed material cut to moving northern root | .000107632 |

The meridional time of the southern root changes by less than \(2.031946\,10^{-11}\), the northern one by less than \(3.691727\,10^{-10}\). A shift of a root in the finite-part limit also shifts its subtractions. The calculation aligns each true root before subtracting the constant and linear coefficients, checks the third derivative of the actual nonlinear meridional correction on the inner interval, and prices the segment between the transported outer edge and the fixed common cut. The full directed proof includes the normalization by \(3\pi\) and verifies the coverage of every angle. [Complete material calculation](../notes/2026-12-07-e68bc6c3-R552-projected-finite-phase.md) · [Reproducible run receipt](../notes/2026-12-07-e68bc6c3-R552-projected-finite-phase-receipt.json)

## Finite frequencies at the selected controls

The independent R549 foot comparison bounds its actual rotation \(\rho\) by \(|\rho-\alpha|<2.9259\,10^{-8}\) cycles, with \(\alpha=(-1114+3\sqrt3)/1693\). Both scalar quantities in the following model therefore come from the same nonlinear field. For every \(1\le j\le8906\),
\[
                   j\left|1+\exp(2\pi i(j\rho+b_{\rm nl}/j))\right|>.58923781 .
\]
The active lower bound occurs at \(j=355\). The first integer for which the independent rotation and phase boxes contain an exact half-turn is 8907. Up to 16384, 32768, 65536, 131072, and 262144 there are respectively 7, 30, 124, 501, and 2009 such integers. Every remaining integer in these ranges has weighted chord greater than .1. A possible half-turn in the enclosing rectangle does not decide the value of the chord at the actual solution.

For the enumeration, form directed dyadic intervals for \(j\alpha+[.69840719677,.70130638860]/j\) and widen by \(j\,2.9259\,10^{-8}\). Measure the distance \(d\) of the resulting closed interval to the translated integer lattice \(\mathbb Z+1/2\). It suffices to check the three nearest translates since the interval width remains below one in this range. The lower polynomial \(2j[\pi d-(\pi d)^3/6]\) supplies the reported uniform bound for the chord. The integer square root, interval division and all trigonometric lower prices use 160-bit directed arithmetic. The table concerns the signed diagonal model made from the physical rotation and finite-part mean. The off-diagonal wave interactions, high-angular inverse, higher angular Gauss rows and simultaneous exact rotation at the nonlinear solution remain separate obligations. [Physical rotation comparison](../notes/2026-12-07-e68bc6c3-R549-projected-rotation-drift.md) · [Integer arithmetic](../notes/2026-12-07-e68bc6c3-R552-projected-finite-phase-postprocessor.mjs)


## An exact signed-phase level on the nonlinear meridional family

The nonlinear solution is continuous over the R549 rectangle by the uniform shooting inverse. Its signed coefficient is continuous there as well. Both roots are simple and stay inside their smooth material pieces. Aligning their inward times gives continuous zeroth and first counterterms, and the regularized integrals have a common integrable majorant by the estimates above. On the fixed middle interval ordinary dominated convergence applies.

For each \(|y|\le2.5\,10^{-8}\) there exists \(|x|<6.317\,10^{-8}\) on this **true nonlinear solution family** with \(b_{\rm nl}(x,y)=b(c_*)\). Indeed the R540 starting trial obeys \(|b_0(0,0)-b(c_*)|<.00014134\), \(\partial_x b_0>10004.86008\), and \(0<\partial_y b_0<1021.53421\). At the two \(x\) faces the signed deviations of the nonlinear values have opposite signs, with margin
\[
 10004.86008(6.317\,10^{-8})-.00014134-.000464926-1021.53421(2.5\,10^{-8})
 >2.02655\,10^{-7}.
\]
Continuity gives a zero in every such section. In fact a compact connected subset of this level meets both \(y\) faces. To see this, take uniformly convergent piecewise linear interpolants on finer triangulations, perturb each level slightly to avoid vertex values, and keep the strict \(x\)-face signs. Intersections with the lower \(y\) face have odd total parity, so a polygonal level component must run from lower to upper face. A Hausdorff limit of a subsequence is compact and connected, meets both faces, and lies at the exact level. No derivative bound for \(b_{\rm nl}\) or single-valued parametrization of its level is needed.

On the **whole** R549 rectangle the uniform upper derivative \(\partial_x b_0<23722.80136\) from R540 gives
\[
 |b_{\rm nl}(x,y)-b(c_*)|
 <.000464926+.00014134+23722.80136(6.317\,10^{-8})+
                 1021.53421(4.803\,10^{-7})<.002595479 .
\]
Thus \(.69627664452<b_{\rm nl}<.70343694085\) everywhere. At any member of this rectangle whose actual rotation equals \(\alpha_{1693}\), the complete signed **diagonal model** has
\[
 j\left|1+\exp[2\pi i(j\alpha_{1693}+b_{\rm nl}/j)]\right|>.5960862
 \qquad(j\ge1).
\]
Indeed R515 gives lattice-distance lower bounds \(.10708\) for \(j<200\) and \(.09746558\) for \(j\ge200\), in the variable \(j(j\alpha-t/2)+b(c_*)\), \(t\) odd. Subtract the preceding variation and use the monotonicity of \(j\sin(\pi d/j)\) for \(0<d<1/2\). At \(j=1\) and \(j=200\), the seventh-degree lower sine polynomial gives respectively \(>.6447697\) and \(>.5960862\). This last implication requires only the exact rotation in the rectangle. Achieving that rotation, or transferring the corresponding optical basis and the remainder operator to the nonlinear solution, requires additional work. [Uniform nonlinear solution family](R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Oriented parameter bounds and the two physical controls](R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) · [Directed arithmetic](../notes/2026-12-07-e68bc6c3-R552-projected-finite-phase-postprocessor.mjs)
