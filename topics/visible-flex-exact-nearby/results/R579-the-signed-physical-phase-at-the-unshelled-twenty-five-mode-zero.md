# The signed physical phase at the unshelled 25-mode nonlinear solution

Let \(v=v_b+z,\ w=w_b\exp(g\,\delta\eta)\) be the actual solution in R577, including its auxiliary multiplier, both raw polar boundary rows and both normalization equations. Its complete signed physical finite-part coefficient in the R515 convention satisfies
\[
 |b(v,w)-b(v_b,w_b)|<.000254106329,\qquad
 .69862440140<b(v,w)<.70108918397 .
\]
This uses the point with no phase-control pulse. Its physical rotation is a separate quantity. [R577 nonlinear solution](R577-twenty-five-nonlinear-material-modes-with-the-two-genuine-polar-graphs.md) · [R515 reference and oriented return](R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md)

## Moving turning circles

The six uniform physical increments \((z,z_\tau/w,z_\theta/w,(\nabla^2z)_{11},(\nabla^2z)_{12},(\nabla^2z)_{22})\) have absolute bounds \((2.185\,10^{-10},6.070\,10^{-9},9.359\,10^{-10},9.709\,10^{-7},2.388\,10^{-7},4.896\,10^{-8})\) throughout the negative band. The R577 product bound gives \(|\delta\kappa|<2.48\,10^{-11}\) and \(|\delta\eta|<1.56\,10^{-12}\). On the two turning neighborhoods \(|\partial_\eta k|<2.221,4.467\) and \(|k_\tau|>20,2.25\), respectively. The south and north circles consequently move by less than \(2\,10^{-13},3.3\,10^{-12}\). The uniform six-jet bounds cover the small extensions at the two circles by the same middle radial windows used to evaluate the root equation.

Differentiate the actual compressed normalized equation in material time. The coefficient of \(z_{\tau\tau\tau}\) is the compression of \(B_{22}W^{-3/2}\); its negative has lower bounds .76654019 and .33606239 throughout the two core neighborhoods. The physical Fourier degree is 72, and on the reflection-even space of 25 cosines the \(L^2(d\theta/2\pi)\)-to-point-evaluation norm is at most \(\sqrt{49}=7\). In the remaining differentiated equation use the six physical increments, undo the Christoffel terms, and bound angular derivatives of the known pieces by the degree-72 Bernstein inequality. The frozen auxiliary term is evaluated at \(v_b,w_b\); its scalar factor is \(w_b^2\sqrt{W_b}/(4v_b^2)\) up to the fixed sign, with \(|Z|<2,\ |Z_\tau|<2.238\). For the original residual use the centered difference with two real values bounded by \(1.885\,10^{-9}\) on a single smooth background piece and its directed third derivative. This gives \(|z_{\tau\tau\tau}|<.016688,.040516\).

In each moving inward coordinate \(t\), subtract \(A(0)+t(A'(0)+B(0))\) from \(A(t)+tB(t)\) before multiplying by \(t^{-5/2}\), as in R552. For \(t\le .00002\) use the third derivative just obtained. On the rest of the collar through \(t=.0009\) differences of the first derivative of \(A\) and the value of \(B\) suffice. At the outer edge account for the interval between the moved and original cuts. All material angular integrals use 512 closed Möbius cells and their physical Jacobian. On the shared middle interval use the complete finite two-point determinant expression, the \(\eta\)-dependence of the metric and both terms containing \(\partial_\theta\log W\). The real original bounds and the above six jets imply \(|F|<.0004\), \(|B_{11}|<8.17,\ |B_{12}|<1.16,\ .386<-B_{22}<7.56,\ .629<W<7.03\); the mean-density rate is below 8.51. The turning means are below 1.008 and .921. [Aligned subtraction](R552-the-signed-phase-of-the-nonlinear-projected-meridian-and-its-finite-diagonal-gaps.md) · [Earlier interval kernels and metric bounds](R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md)

| Part of the physical phase difference | Strict upper bound |
|---|---:|
| Southern aligned collar, including its boundary | .000022544153 |
| Common material interval, 23177 closed cells | .000141037560 |
| Northern aligned collar, including its boundary | .000090524616 |

R515 directly encloses the original unshelled scalar value between .6988785077340 and .7008350776317. Adding the directed sum establishes both claims. The read-only verification used the original physical archive, time metadata and scalar jet stream with their three independently checked SHA256 identities. [P24 specialization of the interval kernels](../notes/r508_physical_material_integral/unshelled_p24_phase.py) · [Directed numerical receipt](../notes/2026-12-07-e68bc6c3-R579-unshelled-physical-phase-receipt.json) · [Verification run](https://github.com/Rogerhu12/math-research-public/actions/runs/47884571108)

Let \(\rho\) denote the rotation of this solution and \(\alpha=(-1114+3\sqrt3)/1693\). For its signed diagonal model,
\[
 j\left|1+\exp(2\pi i(j\rho+b/j))\right|
 >g_j-2\pi j^2|\rho-\alpha|,\qquad
 g_j=\begin{cases}.6012329&1\le j<200,\\ .6107572&j\ge200.\end{cases}
\]
Indeed R515 prices \(|b(v_b,w_b)-b(c_*)|<.000006384954\) and supplies its all-integer and large-integer chord bounds at \(\alpha\). The complex exponential is 1-Lipschitz in its real argument in radians. This comparison keeps the physical rotation error explicit at every frequency.

## The point where the 25 equations and physical rotation hold together

At the actual R580 controlled solution, with the moderate pulse \(d_1\) supported strictly between the two turns,
\[
 \rho=\alpha,\qquad .69235791178<b<.70735567359,\qquad
 \inf_{j\ge1}j\,|1+\exp(2\pi i(j\alpha+b/j))|>.5714555 .
\]
All 25 material Gauss rows through angular index 24, their two raw polar boundaries and both gauges hold on this same field. The displayed chord concerns its signed diagonal model. The remaining physical harmonics and their nonlinear interaction still require control. [R580 actual rotation and field](R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md)

Write the field as \(v_b+\xi d_1A_3+z\), with metric radius \(w_b\exp(\xi d_1+g\,\delta\eta)\). For the entire comparison tube \(|\xi|\le10^{-6}\), use \(E\le1.1\,10^{-10}\), \(|\delta\eta|<6.88\,10^{-12}\) and six negative-band jet bounds \((9.010\,10^{-10},2.393\,10^{-8},3.862\,10^{-9},3.660\,10^{-6},9.266\,10^{-7},2.020\,10^{-7})\). Compare first to its own smooth pulse field at the same \(\xi\). The fixed pulse vanishes on each .0009 root collar. The root movements are below \(8\,10^{-13},1.4\,10^{-11}\). On the rest of the band bound the fixed pulse in \(q=-k,\ q_\tau,u,w\) before taking the finite difference. In the relative Hessian comparison include the common pulse's log-radius and slope when converting the supplied original-frame jets. This gives the following bounds.

| Southern collar | Common material interval, 23177 cells | Northern collar | Directed total |
|---:|---:|---:|---:|
| .000083195803 | .000544182329 | .000341007213 | .000968385345 |

The R549 wide smooth column bounds \(|\partial_\xi b_0|<22365.31914\) for \(b_0=b(v_b+\xi d_1A_3,w_b e^{\xi d_1})\). The original input bounds treat all additional quintic coefficients in symmetric intervals containing zero. At the R580 solution the iterated phase and strong-field enclosure gives \(|\xi|<2.482509\,10^{-7}\), \(E<4.505093\,10^{-11}\). Thus \(|b-b(v_b,w_b)|<.006520595951\). Applying the R515 base interval gives the displayed enclosure. With \(d=.09095\) the discriminant test of R515 excludes \(|j(j\alpha-t/2)+b|\le d\) for odd \(t\) and \(j\ge200\). For \(1\le j<200\) the exact square-root bracket gives a minimum larger than .10057496 at \(j=7,t=-9\). The directed sine bound gives weighted chords above .6214687 on the finite range and .5714555 on the infinite range. [Smooth scalar and metric pulse](../notes/2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) · [Complete moderate comparison](../notes/r508_physical_material_integral/p24_phase_continuation.py) · [Integer calculation](../notes/2026-12-07-e68bc6c3-R579-moderate-signed-chord.mjs)

The true narrower R580 point admits separate six-jet bounds on the southern and northern root groups. Evaluate the complete 97-mode background and its balanced time integrals on each root box. Enclose the perturbation in physical degree 72, using its measured angular second and mixed derivatives for the base of each Bernstein bound. On 1024 half-angle cells for the principal and 2048 for the Liouville potential the following strict bounds result.

| True R580 quantity | South | North |
|---|---:|---:|
| Root time | (4.671418214845317,4.671418214845931) | (6.230920331072435,6.230920331083521) |
| Material density mean \(q_0\) | (1.00700402338196,1.00700446196270) | (.91952730798238,.91952748431739) |
| \(\|V\|_\infty,\ \|\partial_\phi V\|_\infty\) | 2.519588, 8.770201 | 1.295750, 4.643397 |
| \(\max(\|A_1^{(4)}\|,\|D_1^{(4)}\|)\) | 1267.706 | 161.428 |

These root, amplitude and mean-density intervals fit inside the R556 inputs for the pure radial comparison, and the moderate pulse is identically zero on the positive collars. The angular fourth derivatives have their own new prices. The root-symbol calculation does not determine the two global analytic foot labels. [Root and angular evaluator](../notes/2026-12-07-e68bc6c3-R579-physical-root-symbols.mjs) · [Full phase and root receipt](../notes/2026-12-07-e68bc6c3-R579-moderate-phase-and-root-symbols-receipt.json)
