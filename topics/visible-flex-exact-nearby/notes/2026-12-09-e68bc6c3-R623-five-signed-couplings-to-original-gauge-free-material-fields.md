# Five signed scalar couplings to original gauge-free material tests

Use the forward and reverse R623 height trials, denoted by \(H_F,H_R\). Each field is the recorded P7 wave between the two true turns and the **complete** homogeneous Poisson field on each positive wing and polar disk. The off-diagonal below uses the R608 scalar material form \(B=-a_-+a_S+a_N\) at the fixed R607 lock, with scalar input and scalar test and all parameter increments zero.

Let \(a\) be the original binary64 mark at node 2032, printed as 5.244888502563817. Let \(b\) be the recorded northern inner limit, printed as 6.23092033107630. In the entire material annulus between the two original polar cuts put
\[
 q_m(\tau,\theta)=\psi(\tau)\sqrt2\cos(3m\theta),\qquad
 \psi=(\tau-a)_+/(b-a).
\]
The only break in this real piecewise affine field is an actual original P6 node. Its scalar angular order is at most 354 for the five tests below. On both original outer cuts the height has zero physical mean, and at the original marked latitude the entire height vanishes. Both original material gauges therefore vanish identically. No phase statement for these five directions is needed. At the actual southern turn its trace vanishes. The northern turn belongs to the R612 bracket, hence \(1\le\psi(\tau_N)<1+4\cdot10^{-12}\) and \(|\psi'|<1.02\) on the negative interval.

The low test on each material wing keeps exactly this P1 field. It is not replaced there by a homogeneous low-mode solution. In the complete natural form the **first** argument is \(U_h\), the actual homogeneous wing solution. For any shape \(q\) having turn trace \(g\), \(q-U_g\) is admissible on the zero-turn space. The weak equation there gives \(a_e(U_h,q-U_g)=0\), with the material bulk and the natural quadratic form of the original polar cut both present. Consequently \(a_e(U_h,q)=\langle\Lambda_e h,g\rangle\) for this particular full P1 test too. Non-axisymmetric mixing in the homogeneous extension does not change the prescribed outercut values of the P1 field.

Writing \(g=p+D h_\tau+S h_\theta\) and \(r=p_\tau-\partial_\theta(S h_\tau+G h_\theta)+Vh\) in the complete R607 negative form, integration by parts now gives
\[
 B(H_F,q_m)=\psi(\tau_N)
 (p_{N,m}+\langle\Lambda_N h_F,e_m\rangle)
 -\int_{\tau_S}^{\tau_N}
     (\psi'\langle g,e_m\rangle+\psi\langle r,e_m\rangle)\,d\tau .
\]
All traces and inner products use physical angle with measure \(d\theta/(2\pi)\). The two constant root extensions are included. The true differential operator includes its nonzero Gauss potential.

The positive-row construction of the corrected full source bounds both \(\int\|r\|_2<.001347848\) and \(\int\|g_\theta\|_2<20(.000217392)\). To see the second assertion directly, the positive height-price numerator contains the full \(g_\theta\) charge before division by a lower bound for \(|D|\). On the real interval \(|D|=|C|W^{-3/2}<20\) from the complete original \(C,W\) estimates and their small real perturbations. The two separately priced root pads use the larger reciprocal coefficient 100 and include the same derivative. Each of the two valid row-wise angular corrections in the source comparison still bounds this derivative term. For \(m>0\), physical integration by parts gives \(|\langle g,e_m\rangle|\le\|g_\theta\|_2/(3m)\). Thus the complete volume subtraction for \(m\ge347\) costs less than
\[
 (1+4\cdot10^{-12})(.001347848)
  +1.02\frac{20(.000217392)}{3\cdot347}<.001353 .
\]
The northern readings include the native pressure of the same trial. If one keeps the native port at the recorded endpoint, its displacement costs the additional factor \(4\\cdot10^{-12}|p_m|\), already inside the displayed upward rounding. Equivalently extend its canonical pressure constantly across the strict root pad and use the certified complete residual on that pad. Multiplying the interval endpoints by the positive \(\psi(\tau_N)\) before paying this amount gives the following outward numbers.

| \(m\) | Complete \(B(H_F,q_m)\) |
|---:|---:|
| 349 | \([-.010792,-.001971]\) |
| 350 | \([.011429,.020239]\) |
| 352 | \([.004961,.013753]\) |
| 353 | \([.002287,.011071]\) |
| 354 | \([-.015176,-.006396]\) |

There is also a quantitative lower bound on this mixed row in the original continuous radial norm. Take the unit physical angular vector
\[
 v=(-3e_{349}+13e_{350}+6e_{352}+4e_{353}-8e_{354})/\sqrt{294}.
\]
Multiply \(v\) by the material tent \(\varphi(\tau)=(1-|\tau-b|/.00215)_+\) on the entire annulus. This test lies in the continuous radial \(H^1\) domain of R608 and vanishes at both original polar cuts and the amplitude mark. At the true northern turn \(\varphi\ge 1-4\cdot10^{-12}/.00215\). The conormal sum before this factor is greater than .0169479478. The entire radial-density price is bounded by \(20(.000217392)(\sum_{j}|v_j/(3j)|^2)^{1/2}/.00215 <.00000412624/.00215\). The value-density price remains .001347848. Thus \(B(H_F,\varphi v)>.0136809\). In physical mean measure,
\[
 \|\varphi v\|_{H^1}^2={2\over .00215}
  +{2(.00215)\over3}\left(1+\sum_j(3j v_j)^2\right)<50.218^2 .
\]
In particular the actual norm of this scalar row on the intersection of the two original gauge kernels is greater than .0002723. No angular \(H^1\) regularity of the Poisson test outside the material annulus is required to compute this material norm.

These are five entries of the full material mixed form with the old \(0,\ldots,354\) scalar space. They give a concrete coupling that must be kept in a finite Schur complement. The positivity of the separate two-dimensional trial block does not determine the inertia after this coupling.

The true conormal intervals and the full positive-wing test identity are from [the seventeen terminal measurements](2026-12-08-e68bc6c3-R623-seventeen-neighbouring-polar-tests-and-a-positive-two-dimensional-material-form.md). The two complete source-slot bounds, their angular correction and both end pads are in [the full physical source comparison](2026-12-08-e68bc6c3-R623-the-two-complete-physical-body-residuals-and-single-insertions.md). The two original gauge rows use the original material mesh and the marked latitude in r508_physical_material_integral/material_two_turn_meridian_center.py.
