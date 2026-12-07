# Exponentially separated Fourier blocks of the complete meridional wave

Use the [four-mode nonlinear radial solution](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md), its exact [two characteristic labels](R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) and the Wronskian-normalized slow and fast columns (16) of [R530](R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md). Let \(M\) be the actual two-component central Wronskian between the two turning circles, with both exterior Fourier halfweights \((1+|j|)^{1/2}\), in the normalized labels of period \(2\pi\). The bound applies in both orientations, to all signs and to the finite zero channel. At \(J=262144\), for the complete operator between \(|j|\ge J\) and \(|k|\le K\), we obtain

| \(K\) | Norm bound in either direction |
|---:|---:|
| 25 | \(1.4\,10^{-53}\) |
| 4096 | \(8.4\,10^{-38}\) |
| 8192 | \(1.2\,10^{-27}\) |
| 16384 | \(3.1\,10^{-8}\) |

The propagation contains the actual physical potential, both simple root crossings up to their physical Cauchy traces, and all intermediate angular orders. These bounds concern the central matrix before either polar graph is inserted. The [four-band Schur compression](../notes/2026-12-07-e68bc6c3-R566-four-complementary-angular-bands.md) and the [unequal-frequency polar bounds](../notes/2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.md) have different external projections.

## Every broken characteristic has the same Jacobian identity

Write \(Q=w(-C)/\sqrt W,\ z=\sqrt{-k_{\rm geom}},\ c_\pm=c_0\pm z/Q,\ c_0=-M_{12}/C\). The exact equation \(\partial_\tau Q+\partial_\theta(Qc_i)=hQ\) has the same right side for each of these three velocities because \(z\) is radial. Thus for **arbitrary switches** of velocity along a monotone material interval, \(Q_{\rm out}J/Q_{\rm in}=\exp\int h\). Joining pieces does not repeat a density ratio. All time integrations below use the real material clock, including at a polynomial knot.

Launch in the finite north label \(u_0=H_0(3\theta_N)\). On a backward path from the north down to a southern latitude followed by any switching forward path, the negative and positive adverse exponent integrals are bounded by exactly the corresponding two R561 material integrals. Each backwards or forwards traversal uses its own signed upper bound once per latitude. This remains true if the forward path is completed to the north on a chosen foot or on the common drift. On the .060 material Möbius strip the resulting derivative from normalized north physical angle to intermediate \(y\) is at most 3.426294, by the integrated R561 column bound. The same argument on .185 gives the finite-label endpoint derivative bound \(2.883\) from R564. No velocity-dependent increase occurs at a switch. For \(|\Im u_0|\le.0017\), the inverse \(H_0\) gives \(|\Im y|\le3.426294(.0017)/.86<.00678\) at all intermediate points by vertical continuation from the real circle. The outgoing finite northern label has imaginary part at most \(2.883(.0017)<.004902\). The endpoint contacts and straight disk enlargements below remain within \(|\Im y|<.008\).

For high southern incidence use the north-to-south **single** backward foot as the parameterization of the initial integration contour. The interpolating paths then run forward from that initial contour toward the north. The southern incident label is \(h(u_0)\) plus a real constant by the exact half-return. For high northern incidence start at that end, run backwards along any switched path, and when evaluating the southern label complete the appropriate foot to the north. The same two integrals and the same bounds apply. On the initial displaced contour of sign matching the high Fourier coefficient the incident phase height is at least \((1-.03886)(.0017)\); the absolute test phase height is at most \((1+.03886)(2.883)(.0017)\), by R561. The cutoffs used immediately below differ from these exact root launches by an ordinary single-foot segment of length \(10^{-19}\).

## The two exact physical Cauchy traces

Use \(t\) for inward material distance and put \(d=10^{-19}\). First solve the actual physical system analytically in angle on \(0\le t\le d\) at each end, in the regular variables \((y,p,y_\theta)\), \(p=A(\partial_\tau+c_0\partial_\theta)y,\ A=-C/W^{3/2}\). If \(a=1/A,\ bZ=z^2/(QwW)\), its three equations follow from
\[
 y_\tau=-c_0 y_\theta+ap,\qquad
 p_\tau=\partial_\theta(-c_0p+bZ y_\theta)-Vy,\qquad
 (y_\theta)_\tau=\partial_\theta(-c_0 y_\theta+ap).
\]
Reversing time at the other end changes no absolute estimate. These coefficients extend continuously through the turning circle.

Here are bounds for the actual Frobenius initial data, before multiplying by the exterior halfweight. In the common drift coordinate put \(\mu=z^2/t,\ r_e=H'_e(3\theta)/Q_e\) with the derivative in normalized physical angle. At either root \(s_e=t^{3/2}b_e(1+l t+O(t^{3/2}))\), \(b_e=(2/3)\sqrt{\mu_e}\,r_e\). Also the derivative of the optical spatial angle along the common drift vanishes there, since the two angular speeds coincide. The inward logarithmic correction is \(l=(3/5)((\sqrt\mu)'/\sqrt\mu\ \pm h_e)\): the densities of the two feet have the same first inward drift derivative \(\pm h_e r_e\). Equivalently, differentiate \(D_0s_e=\pm z(r_++r_-)/2\) in the inward orientation. For the slow unit coefficient \(s_e^{1/6}\) the material height is \(b_e^{1/6}\sqrt{wW}/\mu_e^{1/4}\), and the inward derivative is this value times \((\log(wW))'/2-\mu'/ (4\mu)+l/6\). For the fast unit coefficient \(s_e^{5/6}\) the height is zero and the inward derivative is \(b_e^{5/6}\sqrt{wW}/\mu_e^{1/4}\). Multiply derivatives by the signed \(A_e\) and all entries by the incident Fourier mode in the true label. These formulas include the order-zero physical shift of the slow column. The next terms of the two reference Frobenius solutions for the cosecant potential do not affect the data.

Multiply the two columns by \(\sqrt{3/2}\,R_*^{-1/2}\) and \(\sqrt{3/2}\,R_*^{1/2}\), respectively. Both multipliers are bounded by \(10(1+|j|)\), including \(j=0\), from R530 (15) and the gamma inequalities \(x/(x+2/3)^{1/3}\le\Gamma(x+2/3)/\Gamma(x)\le x^{2/3}\) at \(x=|3j|/\omega+1/6\). On the present complex root disks the lower and upper bounds for \(|r_e|\) are .13 and 2.26: write it as \(h'H'_0 \exp(\int h)/Q_N\) on the single remaining foot and use R561, with the appropriate orientation. The larger .185-strip adverse bound is .319. The aligned metric gives \(2<\mu<36,\ |\mu'|<18001\). The material bounds below give \(|A|<224,\ |h_e|<37,\ |D_0\log W|<27\). In particular the slow height coefficient before its \(R_*\) factor costs less than 20. Both momentum coefficients before that factor cost less than \(10^8\). The full physical phase derivative obeys \(|\partial_\theta H_e(3\theta)|=|3Q_er_e|<2000\).

Take concentric disks of radius \(10^{-8}\) and \(2\,10^{-8}\) in physical \(\theta\) about each transported point on the two near-root sections. Enlarging the radius by \(2\,10^{-8}\) changes the true phase height by at most .00004. To check that the bounds apply on the enlargements, the derivative of the finite northern label from a root equals \(3Q_eH'_0\exp(\int h)/Q_N\), of magnitude \(<2000\) on the .060 material tube; the material angle throughout the corresponding foot changes by at most \(2\,10^{-8}\sup |Q_e|\, \sup|(dy/d\theta)/Q|\,e^{.319}\). The latter is below .00092 using \(|Q_e|<248,\ |dy/d\theta|<8,\ |Q|>.06\). Adding it to .00678 leaves the whole foot inside the .008 sheet. Vertical continuation keeps the finite northern argument within .005139 and \(y\) within .008. Moving the center by a single foot for time \(d\) costs less than \(50d\) in physical angle. Thus the high phase retains height \(>.00155\), and the test height is below .0052 throughout the disks.

Cauchy on the larger disk bounds the height derivative on the smaller one. Each of the three initial physical components is consequently at most \(6\,10^{10}(1+|j|)^2\) times its exponential phase factor. For the short evolution the upper matrix row norms of the first-derivative and zeroth-derivative coefficients are below \(10^4\) and \(10^{10}\) on these root disks. Indeed \(|a|<900,\ |c_0|<22,\ |bZ|<3\), and their first angular derivatives cost at most \(10^9\) by Cauchy on an additional material-angle neighborhood of radius \(10^{-6}\) (only physical coefficients are needed there). In the ordered Picard term of order \(q\), spend a radius \(10^{-8}/q\) per factor. Its norm from the disk to the center is at most \([d(10^4 q/10^{-8}+10^{10})]^q/q!\). The sum of all orders costs less than 2. This gives the exact Cauchy traces on the two cuts, for either orientation. It uses only continuity in real material time.

## The complete interior crossing

Use the [three divergence-form densities](../notes/2026-12-07-e68bc6c3-R540-complete-riemann-kernel.md) with \(\ell=2.74,\ f^2=z/(wW)\),
\[
 T_\pm=(p\pm f^2y_\theta)/f,\qquad
 T_0=2\ell z A e^{H_0^d}y/f,\qquad H_0^d=\int_\tau^N h\ {\rm along}\ c_0.
\]
Here \(H_0^d\) denotes the remaining drift integral and is unrelated to the finite boundary label \(H_0\). In their ordered characteristic expansion each path pushes forward a density. On testing against the other wave and integrating at the *initial* angle, all intermediate transport Jacobians cancel. Each ordered term is the integral of its initial density, the ordinary three-by-three coupling entries at its vertices, and the test at its final point. Deform this periodic initial contour as above. The velocities, vertex factors, and phase signs are continued holomorphically; an adjoint test Fourier mode is continued from its real conjugate boundary data. Absolute column sums control the sum over all choices of branches. Equivalently this expansion is first made on closed time subintervals, where it converges in norm by the bounds below.

On \(|\Im y|<.008\) the R566 material jets give
\[
 |W|<52,\quad |C|<114,\quad |B_{11}|<15,\quad |M_{12}|<9.58,\quad
 |v_\tau|<4.92,\quad |v_\theta|<4.35,\quad |c_0|<21.3 .
\]
They follow from the same positive polynomial operations as `--broad-complex` in the [jet source](../notes/2026-12-07-e68bc6c3-R566-counterpropagating-prices.mjs), with \(\Re W>.64,\ -\Re C>.45\). Also \(|F|<.03\). Indeed the degree-196 original determinant residual on this strip costs less than \(e^{196(.008)}(1.885\,10^{-9})\); each of the three Hessian errors from the R566 degree-nine low increment and metric increments is below .00013, and \(|\Delta W|<.000015,\ |\Delta k|<.000003281,\ |\Delta w/w|<10^{-9}\). Substituting in \(F=B_{11}C-M_{12}^2-kW/w^2\) gives the indicated bound. The aligned root slivers obey the same fixed-field bounds by the simple root metric and the R556 shift.

Write \(g_1=-u_{\rm metric}-D_0\log W\). The two exact physical identities in the three-density note give
\[
 |g_1|/2<12.49,\qquad (z/Q)\,|(\log W)_\theta|/2<137.82 z
\]
where the second left side is read in modulus, with the complex \(Q\). The remaining column contributions in the ordered absolute sum cost at most \(z(\ell e^{.021}+2e^{.319}/(\ell\cdot.45))+.468/z\). There is just one singular \(\tfrac12|(\log z)'|\) term in each column, including the self-interaction of the drift component. In these two bounds one may substitute directly \(D_0\log W=2v_\tau(-z^2+w^2F/W)/(w^2(-C))\) and \((z/Q)\partial_\theta\log W=\pm2z(v_\theta-c_0v_\tau)/(w\sqrt W)\), taking absolute values. Using the R556 \(\int z^{-1}<5.156\), length \(<1.56\) and \(\int z<.669\) gives a regular exponent below 118. For the last integral the [2048-cell upper sum](../notes/2026-12-07-e68bc6c3-R573-physical-action.mjs) for the reference metric plus .000003281 on \([4.671,6.232]\) is below .667889. Even if both aligned end slivers of length .000102 each are charged separately at \(z<.05\), the stated .669 holds. The exact R564 adverse logarithmic-variation bound gives \(\sqrt{z_s z_t}\exp(\int|(\log z)'|/2)<2.443\). At the two fixed interior cuts \(z_e>\sqrt{2d}\), so the singular exponential costs less than \(6\,10^9\).

At these cuts \(2\,10^{-6}<|f|<.00006,\ |Q|>.06\). At injection the sum of the absolute values of the three densities is bounded by \(2\,10^6\) times the physical Cauchy triple norm. At the other cut recover \(p=f(T_++T_-)/2\) and \(y=T_0/(2\ell Q e^{H_0^d}f)\), which costs less than \(3\,10^6\) in the boundary Wronskian against the other triple. The initial contour factor \(|d\theta/du_0|<10^2\) follows from \(du_0/d\theta=3Q r_{\rm own}/h'\), and covers normalized material measure. Including both short propagations and the two exterior halfweights, the complete matrix entry from the larger magnitude \(j\) to the smaller \(k\), or its reverse, costs at most
\[
       e^{230}(1+j)^3(1+k)^3 e^{-.00155j+.0052k}.
\]
Indeed \(100(2\cdot6\,10^{10})^2(2\,10^6)(3\,10^6)(6\,10^9)e^{118}<e^{226}\); the remaining margin covers change between normalized real and signed complex angular bases and the fixed reference-row signs. The proof prices the full heterogeneous propagation and never assumes that the angular mean potential is the full potential.

Finally, sum squares of these bounds over the separated signed Fourier indices and both components. For \(j\ge262144\) the polynomial growth from \(J\) is at most \(e^{.00002(j-J)}\). A common upper bound is
\[
 {8e^{230}(1+J)^3(1+K)^3 e^{-.00155J+.0052K}
 \over\sqrt{(1-e^{-.00306})(1-e^{-.0104})}} .
\]
It gives the four bounds in the table. These are remote central blocks. The neighboring frequencies, actual finite Schur feedback, and nonlinear residual remain part of the closed-surface problem.
