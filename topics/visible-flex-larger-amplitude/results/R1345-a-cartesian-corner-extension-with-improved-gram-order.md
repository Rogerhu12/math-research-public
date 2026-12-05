# R1345. A local Cartesian extension at a rolled flat corner

Use the true R1324 shoulder metric and a bare flat-cap corner, with either the original or the R1330 transverse sign. Write \(s\) for outward meridian arclength from the flat rim, \(t\) for tangential arclength there, and \(g=ds^2+\alpha(s)^2dt^2\). R1344 gives \(\alpha=r/R_*\), \(K=-ks^3+O(s^4)\) and the two nonzero signed rim coefficients \(c_\pm\). There is a local \(C^2\) embedded Cartesian map \(F\) equal to the physical cap on its flat side. For every finite \(M\), its actual induced metric satisfies
\[
 \sup_{|t|\le M s^{5/8}}\|g^{-1/2}(DF^TDF-g)g^{-1/2}\|_{\rm op}
 \le C_M s^{21/4}
\]
for sufficiently small positive \(s\). Both the domain and the estimate are local at each corner. No exact realization, finite-width global bound, or joining to the closed body follows.

## Smooth height with the true leading correction

Set \(a=25/8,\ b=5/8,\ \gamma=9/11,\ d=11/36\). Use the R1344 physical profile \(U=s^a F_0(t/s^b)\) with the actual \(k,c_\pm\), and \(G=c_\pm |t|^5/20\). On bounded intervals \(F_0\) is \(C^{2,\gamma}\), including the fronts and the opposite-sign join. Indeed, at a front put \(e=|p-p_c|\) in the fixed positive-time Legendre representation. On each nonconstant incident branch \(|A|=|V_{pp}|\asymp e^{-9/20}\), \(|A_p|=O(e^{-29/20})\), and \(|t-t_c|\asymp e^{11/20}\). These bounds follow in the endpoint integral with powers \(-7/10,-3/4\) by splitting at distance \(2e\) from the endpoint. On the inner part scale by \(e\), fixing the integrable interior singularity when present. On the outer part one derivative costs at most the inverse distance from the endpoint. Thus \(|\partial_t U_{tt}|=|A_p/A^3|=O(|t-t_c|^{-2/11})\). Integration and the common second jets in R1344 give the asserted exponent. Away from the finite fronts the profile is smooth.

In the similarity variable \(\xi=t/s^b\) smooth \(F_0\) at scale \(\delta=s^d\) near its finite fronts. Specifically convolve \(\chi F_0\) with a compact smooth even unit-mass kernel and add \((1-\chi)F_0\), where \(\chi=1\) near all fronts and has compact support. At each front subtract the quadratic Taylor polynomial there of the change times a fixed smooth cutoff equal to one nearby, with disjoint cutoffs. This keeps value, slope and second derivative at every front, for every \(\delta\). With \(D=\delta\partial_\delta\), each \(\partial_\xi^jD^\ell\) of the change for \(j\le2,\ j+\ell\le3\) is \(O(\delta^\gamma)\). For the smoothed profile the derivatives with \(j=3,\ell=0\) are \(O(\delta^{\gamma-1})\) on bounded intervals. The estimates follow by convolving the Hölder second derivative and subtracting its value in each zero-integral differentiated kernel. Lower derivatives and the finite Taylor corrections obey the same bounds.

Put \(W=s^a F_\delta(t/s^b)-G(t)\) and \(h=h_{\rm ext}+W\) on the shoulder. Keep the original cap on \(s\le0\). Applied to \(s^\lambda Z(\xi,\delta)\), a radial derivative acts by \(s^{\lambda-1}(\lambda-b\xi\partial_\xi+dD)\); a tangential one acts by \(s^{\lambda-b}\partial_\xi\). Thus the three normalized second-jet changes are \(O(s^{1/4})\). At order three the worst power on a bounded \(\xi\)-interval is \(s^{a-3}\delta^{\gamma-1}=s^{5/72}\). The cutoff leaves the far profile unchanged. For \(|t|\ge M_0s^b\) with sufficiently large fixed \(M_0\), it satisfies
\[
 |\partial_s^i\partial_t^j W|\le C s^{5-i}|t|^{-3-j},\qquad i+j\le3 .
\]
Indeed the R1344 average and its implicit inversion have convergent even expansions in \(\tau/p\) on that outer branch. Equivalently \(U=t_\mathrm{abs}^5\) times an analytic function of \(s^5/t^8\), with constant term \(c_\pm/20\). The outer third derivatives also tend to zero at the seam. Consequently \(h\) is \(C^3\) across the true cap. A fixed cutoff away from the chosen corner can localize this construction.

## Projected curvature on radial segments

Let \(B=g-dh^2\), positive definite on a sufficiently small neighborhood. Its Gauss curvature is
\[
 K_B=\frac{K(1-|\nabla_g h|^2)-\det_g(\nabla_g^2 h)}
                {(1-|\nabla_g h|^2)^2}.
\]
This follows by the Gauss equation of the graph of \(h\) in \((B+dz^2)\) and \(g=B+dh^2\). In this formula \(\det_g\) divides the coordinate Hessian determinant by \(\det g\). The formula gives \(K_B\in C^1\) for this height and metric. In the bounded similarity sector the normalized \(O(s^{1/4})\) smoothing perturbation preserves the R1344 estimate \(K_B=O(s^{13/4})\).

In the outer region only one roll is active, after increasing \(M_0\) and shrinking the fixed coordinate patch. With \(g_0=ds^2+(1+s/R_*)^2dt^2\), the matrix \(H_0=\nabla_{g_0}^2 h_{\rm ext}\) has determinant zero. Its entries are \(O(|t|^3)\), and \((H_0)_{tt}-G''=O(|t|^4+s|t|^2)\) by the true threshold expansion. Subtract the model determinant \(\det D^2(G+W)=-ks^3\) from \(\det(H_0+D^2 W)\). The difference is \(((H_0)_{tt}-G'')W_{ss}+(H_0)_{ss}W_{tt}-2(H_0)_{st}W_{st}\). It is \(O(s^3|t|+s^4/|t|+s^5/|t|^2)\). The true connection differs from the flat polar connection by \(O(s^4)\). The two connection entries for \(W\) are \(O(|W_s|)\) in \(tt\) and \(O(|W_t|)\) in \(st\). The largest additional product \(O(s^7/|t|^6)\) is \(O(s^{13/4})\). Finally the slope factor contributes \(O(s^3|t|^8+s^4)\) or smaller terms because \(|dh_{\rm ext}|=O(|t|^4)\). The inner and outer estimates yield, on the entire small rectangle,
\[
 |K_B(x,t)|\le C x^3(|t|+x^{1/4})\qquad (x>0).
\]

## Actual three-dimensional coordinates

Choose an oriented orthonormal coframe \(e\) of \(B\), viewed as an \(\mathbb R^2\)-valued one-form, with \(J\) the positive quarter-turn. Its \(C^1\) connection satisfies \(de+\omega\wedge Je=0\), \(d\omega=-K_B\sqrt{\det B}\,ds\wedge dt\). On the cap the true projected Cartesian coordinates \(Y_0\) induce \(B\). Choose the boundary rotation angle so \(R_{\theta}e=dY_0\) there and extend by \(\theta_s=\omega_s\). Put \(\eta=R_\theta e\) and
\[
 Y(s,t)=Y_0(0,t)+\int_0^s\eta_s(x,t)\,dx,\qquad F=(h,Y).
\]
The cap fixes \(\theta_t(0,t)=\omega_t(0,t)\). Hence \(L=\omega_t-\theta_t=-\int_0^s K_B\sqrt{\det B}\,dx\) and \(d\eta=LJ\eta_s\,ds\wedge dt\). Therefore \(Y_s=\eta_s,\ Y_t=\eta_t+E,\ E=-\int_0^s L J\eta_s\,dx\). The coframe \(\eta\) is \(C^1\). Since the integrand for \(L\) is \(C^1\), \(E_t\) exists continuously, and the identity for \(Y_t\) gives continuous \(Y_{tt}\). The other second derivatives follow from \(Y_s\). Taking the same construction on the flat side recovers \(Y_0\), so the complete two-jet agrees across the rim. The projection has invertible derivative at the corner and is injective on a smaller neighborhood.

All induced-metric discrepancies are linear or quadratic in \(E\). On \(|t|\le M s^b\) the radial-segment estimate gives
\[
 |E|\le C\int_0^s(s-x)x^3(|t|+x^{1/4})\,dx
       \le C_M (s^{5+b}+s^{21/4}).
\]
This proves the assertion for the actual Cartesian map.

## Numerical ray

Run `python computations/199e704e_flat_corner_development.py` with SciPy. The script uses the rounded R1329 true endpoint parameters and the R1330 opposite roll sign. On the central ray the jet-preserving smoothing keeps \(U=U_s=U_{ss}=U_{tt}=0,\ U_t=-2\sqrt{k}s^{5/2}/5,\ U_{st}=-\sqrt{k}s^{3/2}\). With the projected axes rigidly aligned at this rim point, \(s=10^{-4}\) gives the displacement \((9.02574794\,10^{-13},\;1.00000000\,10^{-4},\;8.63067943\,10^{-19})\). The relative Gram discrepancies there and for the same Cartesian development of the uncorrected height are \(1.24934454\,10^{-13}\) and \(3.39212560\,10^{-12}\). At \(10^{-5}\) they are \(1.33731181\,10^{-19}\) and \(3.53396910\,10^{-17}\). The code computes the difference through the curvature integral before adding the unit metric. These floating-point ray diagnostics do not supply constants for the sector estimate.
