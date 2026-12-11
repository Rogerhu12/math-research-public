# A two-dimensional common saddle metric on an actual open rolling port

All material coordinates below are Euclidean developed lengths. The original marked rolling domain, with its two concave grafts, has an exposed cylindrical extension on a particular rectangle. We construct actual positions on this rectangle for every phase, joining the protected surface without changing its jets there. Relative to a single explicitly fixed metric the spectral error is below \(6.794375\,10^{-7}\). At the source center that metric has \(K<-.00249994867\). Its continuation along the rulings has prescribed nonzero outgoing height and slope. A separate first-order compatibility calculation explains the need for those data.

## Compact returns

Let \(e_\phi=(\cos\phi,-\sin\phi)\), \(z_\phi=(\sin\phi,\cos\phi)\), and write \(x=e_\phi\cdot m,\ z=z_\phi\cdot m\). A cylindrical rolling immersion \(F_\phi\) with outward \(dN_\phi(e_\phi)=\kappa_\phi(x)dF_\phi(e_\phi)\) has Euclidean first form. Every displacement splits as \(V_\phi=dF_\phi U_\phi+f_\phi N_\phi\). Its first metric variation is
\[
 E_\phi=2\operatorname{sym}DU_\phi+2\kappa_\phi(x)f_\phi e_\phi\otimes e_\phi.
\]
In these orthonormal coordinates the operator \(D E=\partial_{zz}E_{xx}-2\partial_{xz}E_{xz}+\partial_{xx}E_{zz}\) is independent of \(\phi\). If \(E_\phi=E\) then \(DE=2\kappa_\phi\partial_{zz}f_\phi\), also distributionally. Thus for a finite full traversal of a ruling
\[
 \int DE\,dz=2\kappa_\phi[f_{\phi,z}],\qquad
 \int z\,DE\,dz=2\kappa_\phi[z f_{\phi,z}-f_\phi].
\]
If \(E\) is compactly supported on the plane and all displacements return compactly to zero for an interval of ruling directions, the first identity makes the line integrals of \(DE\) vanish in those directions. The one-dimensional Fourier transform along the transverse line parameter gives \(\widehat{DE}(\sigma e_\phi)=0\). The Fourier transform of a compact distribution is real analytic on the real plane. The open wedge therefore gives \(DE=0\), hence zero first variation of Gaussian curvature there. This argument requires a complete returned ruling through the support for every direction in the interval.

## An open source on the true cylinder

Use \(m=(m_1,m_2)\), \(c=(-.28,2.47)\), \(w=.0225\), and all \(0\leq\phi\leq .86\). Set
\[
 P=[-.325,-.235]\times[2.32,2.55],\quad H=(1-|m-c|^2/w^2)_+^4,\quad
 h_\phi(m)=\int_{-\infty}^{z}(z-v)H(xe_\phi+vz_\phi)\,dv .
\]
The source is separated from the protected material polygon and both dent shadows by its upper sloping support line. The lower edge of \(P\) is inside that polygon. For all \(\phi\), the entire rectangle has \(x\) between \(-2.145572\) and \(-.234726\), strictly inside the nine consecutive cells with \(\kappa=.9995\). The same continuous enclosure places every rolling core point within radius \(2.889432\) of the prescribed center, with the sloped exposure gate above \(3.77457\). These checks use rectangle vertices and 512 phase intervals with the rotation Lipschitz remainder. On the source disk the signed distance outside the hard supporting half-plane exceeds .05685119 at its closest point. Both forward ruling directions \(z_0,z_\phi\) point to the exterior side, uniformly throughout the phase interval. In particular all the following fields can vanish identically on the original protected domain.

Let \(E=h_0e_0\otimes e_0\), \(C=E-h_\phi e_\phi\otimes e_\phi\), \(J(a,b)=(-b,a)\), and use
\[
 \omega(m)=-\frac12\int_{\xi_1\le m_1,\ e_\phi\cdot\xi\ge e_\phi\cdot m} H(\xi)\,d\xi,\qquad
 DU_\phi=C/2+\omega J,\quad f_\phi=h_\phi/(2\kappa).
\]
At \(\phi=0\) the wedge has zero area. For \(\phi>0\), its two boundary line terms give
\(\nabla\omega=(e_\phi\partial_{z_\phi}h_\phi-e_0\partial_2h_0)/2\).
This identity makes both row one-forms of \(DU_\phi\) closed. Take their straight-line primitives from \((c_1,2.32)\). Both forms vanish on the protected half-plane, as does \(f_\phi\). The resulting spatial map is
\[
 Y_\phi=F_\phi+\beta V_\phi,\quad V_\phi=dF_\phi U_\phi+f_\phi N_\phi,\qquad
 \beta=.005 .
\]
It joins the unchanged protected material including the two genuine grafts. The signed boundary normal derivative of the normal correction in the ruling direction at \(m=c+.045z_\phi\) is \(\beta w(256/315)/(2\kappa)>.00004573715429\). The value of the normal correction there is exactly .045 times this slope. These points lie past the entirety of the source on that ruling. They specify outgoing data within \(P\); further continuation and gluing to a closed complement are separate requirements.

## A single specified metric and complete error bound

Use \(g=(1+\beta h_0/2)^2dm_1^2+dm_2^2\) on \(P\), and the existing fixed metric on the connected protected material. Direct differentiation gives \(K_g=-\beta H/(2+\beta h_0)\) and \(\int_P K_g\,dA_g=-\beta\pi w^2/10\). The exact spatial Gram on \(P\) is \(I+\beta E+\beta^2 dV_\phi^T dV_\phi\). This also proves immersion once the relative error bound is established.

Every point of \(P\) is within .16 of \(c\). Write \(M=2w(.16+w)\), \(D=M+\pi w^2/10\). Then \(0\le h_\phi\le M,\ \|DU_\phi\|\le D,\ |U_\phi|\le .32D\). For the transverse derivative of \(h_\phi\), integrate the absolute derivative of \(H\) along the full centered slice before multiplying by \(.16+w\). Its maximum is at most \((8/\sqrt8)(7/8)^{7/2}(32/35)\), from maximizing \(|x/w|(1-(x/w)^2)^{7/2}\). The longitudinal derivative is at most \(2w\). In the true rolling frame this gives
\[
 \|dV_\phi\|\le D+\kappa|f_\phi|+|\nabla f_\phi|+\kappa |U_\phi|<.16480485 .
\]
Since \(g\succeq I\) on \(P\), the relative spectral error is at most \(\beta^2(\|dV_\phi\|^2+M^2/4)<6.794375\,10^{-7}\). The integrated source and linear spin fields have sufficient regularity for \(Y_\phi\) to be \(C^2\); they vanish in an open neighborhood of the hard interface. The fixed metric is exactly preserved on the protected set. The construction prices the union of that set and this rectangle. It supplies no closed global fixed-metric error or frozen refinement theorem.

**Reproduction.** Use [the physical source and directed enclosure](../scripts/r940_carry_a_two_dimensional_compact_curvature_source_through_a_real_cylindrical_rolling_port_with_nonzero_outgoing_height_and_slope.py) with [the fixed input](../computations/20261211-a-two-dimensional-curvature-source-with-real-outgoing-rolling-data.json). [Native data](https://github.com/Rogerhu12/math-research-public/actions/runs/48710464078/artifacts/16484674385) preserve the directed enclosure and true positions and first derivatives at 27 independent quadrature/phase settings, ZIP SHA-256 1348916b49b1bb56afe708e775eb00a980826ce34bca42f0a7191b575aead546. The reported complete estimate comes from interval bounds over the rectangle and full phase range. The 96-node evaluations additionally compare the true position derivative with an independent centered difference and give maximum sampled relative error below \(4.30\,10^{-8}\).


## Refinement of the actual position at the same metric and amplitude

Keep the source, hard interface, amplitude, phase range and target metric above. In the rotating developed coordinates write \(F=F_{\rm cyl}+A T+B E+C N\). Differentiate the true circular frame by \((D_x-\partial_x)(A,B,C)=(\kappa C,0,-\kappa A)\). Let \(n\) denote the unit normal with the chosen frame orientation, \(k=F_{xx}\cdot n,\ m=F_{xz}\cdot n\). Evolve a single position and its velocity from the unperturbed cylinder on \(z=-.030\) by
\[
 F_{zz}=\Gamma^x_{zz}(g)F_x+\Gamma^z_{zz}(g)F_z+
       \frac{K_g\det g+m^2}{k}\,n .
\]
This imposes the required tangential acceleration and the Gauss equation. The incoming cylinder has \(k=-.9995\). To price the resulting material metric we reconstruct all three coordinates with quintic splines in both spatial coordinates and a cubic spline across phases. Fixed \(C^2\) cutoffs give literal agreement with the incoming cylinder and protected half-plane. The independent evaluation differentiates this position in both material directions, including the frame derivatives and cutoff derivatives.

| Transverse nodes | Stored ruling levels | RK4 steps | Solved phases | Tested phase–point pairs | Largest relative Gram error | Largest error on solved phases |
|---:|---:|---:|---:|---:|---:|---:|
| 240 | 41 | 80 | 9 | 101,598 | \(7.90110\,10^{-7}\) | \(2.00555\,10^{-9}\) |
| 480 | 81 | 160 | 17 | 179,006 | \(5.11778\,10^{-8}\) | \(8.88523\,10^{-11}\) |
| 960 | 161 | 320 | 33 | 333,822 | \(3.40945\,10^{-9}\) | \(2.69868\,10^{-12}\) |

Each evaluation includes all phase midpoints, four additional off-grid phases, the complete fixed rectangular test grid, randomized locations and a true outgoing location at every tested phase. On the last run the minimum sampled \(-k\) in the evolution exceeded .92045 and the minimum sampled area exceeded .99999999997. Thus the improvement comes at fixed data and the residual on this test is driven principally by interpolation between solved phases. These are finite checks on the nonlinear continuation. The interval estimate in the preceding section applies to the explicit first correction.

For a smooth solution a geodesic formulation gives direct propagation of the metric constraints. Launch orthogonal unit \(g\)-geodesics from the same incoming line. While regular their target metric is \(J^2 dx^2+d\ell^2\). Prescribe
\[
 F_{\ell\ell}=(m^2-JJ_{\ell\ell})n/k,\quad m=n\cdot F_{x\ell},\quad k=n\cdot F_{xx}\ne0 .
\]
Normal acceleration preserves \(|F_\ell|=1\); differentiating \(\langle F_x,F_\ell\rangle\) then preserves zero. Hence the actual metric is \(L^2 dx^2+d\ell^2\), \(L=|F_x|>0\). Its Gauss equation gives \(LL_{\ell\ell}=JJ_{\ell\ell}\). Initial \(L=J,\ L_\ell=J_\ell\) and ordinary differential equation uniqueness on \(L>0\) give \(L=J\) at every attained depth. This identity does not establish existence up to the outer boundary or furnish a closed completion.

The [Cartesian continuation](../scripts/r940_continue_one_actual_rolling_saddle_metric_by_the_cartesian_gauss_equation_at_a_fixed_finite_amplitude.py) reads the same physical source and the [three refinement levels](../computations/20261211-fixed-metric-cartesian-continuation-of-the-two-dimensional-open-rolling-source.json). [The preserved field](https://github.com/Rogerhu12/math-research-public/actions/runs/48712141083/artifacts/16486347189) contains all 33 final phase positions in the actual rolling frame and the outgoing positions and full derivatives for all three levels, ZIP SHA-256 baee92bf7f2f4ecf6995f36b37a419f215e997851049a9ee6300a89e76cba84b.


### The known first-order position resolves intermediate phases

Subtract the exact first amplitude coefficient from the 33 preserved nonlinear fields, in the stored rolling frames. Its second derivative along a ruling is explicit. With \(c=\cos\phi,\ s=\sin\phi,\ t=\beta/2\), let
\[
 b_x=t(s^2\partial_1h_0+2sc\,\partial_2h_0),\qquad
 b_y=-t s^2\partial_2 h_0 .
\]
The three moving-frame components of the first position have ruling acceleration
\((cb_x-sb_y,sb_x+cb_y,tH/\kappa)\), zero incoming position and zero incoming velocity. This is the amplitude derivative of the displayed position equation evaluated on the actual cylinder, with the factor \(\beta\) included. Add the exact continuous-phase first coefficient back to the interpolated remainder using a one-dimensional integral on each true ruling. For the stored RK4 field use the same first variation of its time stepping when forming the remainder. The evaluation splits the physical quadrature at both source-circle crossings and both vertical outgoing-ray crossings; its transverse derivative differentiates the integrand. The known first position is identically zero in the hard cutoff strip.

The same finest spatial data, 69 test phases and 333,822 actual phase–point pairs gave a maximum relative error of \(1.27388\,10^{-11}\) with the 16-point quadrature, for 9, 17 or 33 retained phase nodes and cubic remainder interpolation. With 33 nodes, degree-seven phase interpolation and the 26-point integral the maximum fell to \(4.36596\,10^{-13}\); its maximizing phase was the solved endpoint .86. Changing the first-coefficient quadrature from 16 to 26 at the last interpolation rule changed a Cartesian derivative component by up to \(4.276\,10^{-12}\). The refinement comparison therefore distinguishes quadrature sensitivity from the effect of phase interpolation. The original closed carrier, source strength and metric data were held fixed on this open patch. No additional nonlinear PDE steps were performed.

[Evaluation source](../scripts/r940_remove_the_known_first_position_before_interpolating_the_actual_fixed_saddle_between_phases.py), [quadrature and phase rules](../computations/20261211-nonlinear-phase-remainders-on-the-preserved-open-saddle-at-fixed-amplitude.json), and [physical off-node values](https://github.com/Rogerhu12/math-research-public/actions/runs/48712767185/artifacts/16485773262), ZIP SHA-256 95c88647359fe2cbcf0f45b08bce5d5a0ac1942633c3b3a7e1d774e8d7937cf3.
