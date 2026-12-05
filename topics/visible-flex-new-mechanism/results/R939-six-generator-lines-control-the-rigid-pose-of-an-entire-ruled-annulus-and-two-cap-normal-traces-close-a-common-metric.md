# Six generator lines control the complete terminal rigid motion of an isometric ruled annulus

Take a material strip with finite radial interval \(r_-\le r\le r_+\) and \(0\le v\le L\). Its shared scalar data are \(\alpha(v),\beta(v)\). Let \(Q=(d,e,f)\in SO(3)\) and \(C\in\mathbb R^3\) solve
\[
 Q'=Q[(k,0,1)]_\times,\qquad C'=Q(\alpha,0,\beta)^T .
\]
Then \(d'=e,\ e'=-d+kf,\ f'=-ke\), and \(Y=C+rd\) has exactly the material metric
\[
             g=(dr+\alpha\,dv)^2+(r^2+\beta^2)dv^2 .
\]
It is positive wherever \(r^2+\beta^2>0\). This formula holds for every control \(k(v)\). For a closed annulus assume periodic data and initial pose. If the terminal Euclidean frame equals the initial frame, \(Y\) and its derivatives glue under \(v=0\sim L\). Compact changes of \(k\) strictly inside \((0,L)\) preserve all collar data at a closed terminal pose. Alternatively keep given initial and final material rulings with prescribed rigid poses on the end collars. This is an immersion construction. Global embedding and a uniform normal tube still require physical estimates.

## Full endpoint derivative and solvability

Write the pose \(G=\bigl(\begin{smallmatrix}Q&C\\0&1\end{smallmatrix}\bigr)\), and identify an infinitesimal Euclidean motion with \((\omega,p)\) acting on physical points by \(\omega\times x+p\). For a variation \(k\mapsto k+\epsilon u\) with fixed initial pose,
\[
 \delta G(L)G(L)^{-1}=\int_0^L \bigl(d(v),C(v)\times d(v)\bigr)u(v)\,dv .
\]
Indeed \(G'=G B\) gives \((\delta G\,G^{-1})'=G\,\delta B\,G^{-1}\). The adjoint of the pure first body-axis rotation is the infinitesimal rotation about the physical generator line \(C+\mathbb R d\). Its translational part has the displayed sign. This derivative includes both terminal position and frame.

Suppose six free sites give independent six-vectors \((d,C\times d)\). By continuity choose disjoint closed intervals around them in the free region and nonnegative smooth bumps \(b_i\) of integral one. With sufficiently narrow intervals the columns obtained by integrating each six-vector against the corresponding bump remain independent. The endpoint map
\[
 c\ \longmapsto\ \log\bigl(G_{k+\sum c_i b_i}(L)G_k(L)^{-1}\bigr)
\]
is a local diffeomorphism at zero by the standard finite-dimensional inverse function theorem. Consequently every nearby terminal *rigid motion* is attained by an actual smooth ruling field with the same entire material metric. More generally \(k+u+\sum c_i b_i\), for small \(u\) in \(C^m\), uniquely restores any nearby terminal pose with the coefficients near zero. The solution depends smoothly on the data in the chosen topology, by differentiable parameter dependence of the finite-interval linear frame ODE. For a periodic baseline, prescribe its original terminal pose to recover an actual annulus for every such parameter. An additional perturbation supported away from the six bump intervals changes the physical second form there. At \(r=0,\beta\ne0\),
\[
 |II(\partial_v,\partial_v)|=|\alpha-\beta k|
\]
up to the fixed compatible orientation. A perturbation changing this magnitude on a marked interval supplies noncongruent material immersions. An unmarked conclusion requires excluding intrinsic isometries as well. For the baseline \(\alpha=0,\beta=1\) on the symmetric annulus, \(K=-1/(1+r^2)^2\) determines the central circle \(r=0\) intrinsically. Every isometry restricts there to \(v\mapsto\pm v+c\) since its arclength equals \(dv\). On this central circle the squared normal curvature in its tangent direction is \(k(v)^2\). Suppose the baseline \(k\) is real analytic on the circle. Apply a nonzero smooth compactly supported signed perturbation on one free interval and six corrections with disjoint supports, leaving another open interval frozen. A small perturbation chosen where \(k\ne0\) changes \(k^2\) somewhere, while \(k^2\) stays equal to the analytic baseline on the frozen interval. The new function cannot be real analytic on the entire circle by the identity theorem. Thus it cannot be the square of the old curvature after any circle isometry. If both physical annuli are embedded, their compact images cannot be related by any element of \(O(3)\) and a translation. For sufficiently small control perturbations of a compact embedded baseline, embedding persists by \(C^1\) openness. A numerical cubic interpolant for \(k\) is an approximation to the analytic baseline and does not establish a quantitative displacement.

The independent-line test is invariant under reanchoring the origin or ambient rigid motion. A fixed line coordinate system changes by an invertible adjoint. It admits a direct interval test from six positions and unit directions and from their uniform oscillation in the six bump intervals. The inverse-function conclusion is local in terminal pose and control. A compact sequence with directed inverse bounds and closed neighborhoods supporting the endpoint solver could continue it farther. A single successful determinant at one time supplies no macroscopic continuation bound.


### A certified finite neighborhood

Translate the initial carrier origin to zero, set \(S=\int_0^L\sqrt{\alpha^2+\beta^2}\,dv\), and equip the six control coefficients with their \(\ell^1\) norm. Let \(M\) be the actual six-by-six integrated-bump derivative at the reference pose, and suppose \(\|M^{-1}\|_{2\to1}\le B\). Set \(D=\|u\|_{L^1}+b\), where \(b\) is the proposed \(\ell^1\) radius of the correction. Write the endpoint in the chart \(\chi(H)=(\operatorname{ax}\operatorname{skew}R_H,p_H)\) for \(H=G(L)G_0(L)^{-1}\); the identity is its origin. If the target chart value is \(y\), the following are sufficient:
\[
 D<\pi/2,\qquad B\sqrt{9+16S^2}\,D\le\tfrac12,\qquad
 B\bigl(\sqrt{1+4S^2}\,\|u\|_{L^1}+|y|\bigr)\le b/2 .
\]
The target must use the rotation-angle branch below \(\pi/2\). These conditions supply a convergent fixed-point iteration on the closed radius-\(b\) coefficient ball.

Indeed a change of total control \(L^1\) norm \(\delta\) changes every rotation by operator norm at most \(\delta\) and every position by at most \(S\delta\). The first estimate follows by differentiating relative rotations or integrating the transported infinitesimal angular velocity. Consequently each integrated unit-bump screw differs from its baseline by at most \(\delta\) in its rotation component and \(2S\delta\) in its translation component. The relative endpoint itself has \(|p_H|\le2S\delta\). Its left spatial twist \((\omega,p)\) gives translation derivative \(p+\omega\times p_H\). Each unit bump has \(|\omega|\le1\). In the rotation chart, the derivative differs from \(\omega\) by at most \(2\|R_H-I\|\,|\omega|\), by taking the skew part of \([\omega]_\times R_H\). Thus each derivative column differs from the corresponding column of \(M\) in Euclidean norm by at most \(\sqrt{9+16S^2}\,\delta\). The \(\ell^1\)-to-Euclidean operator norm obeys the same bound. At zero coefficients the chart residual has norm at most \(\sqrt{1+4S^2}\,\|u\|_1+|y|\). The map \(c\mapsto c-M^{-1}(\chi(H_{u,c})-y)\) now preserves the ball and contracts there. These are inequalities on the full spatial ODE and the actual bump integrals. Six point screws with a nonzero determinant select bump intervals, but the numeric coefficient \(B\) requires interval bounds over those intervals.

## Matching a true ruled wing

Given any ruled patch \(C_0(v)+wD(v)\) with unit \(D\) and \(|D'|>0\), change \(v\) to the arc length of \(D\). Write \(C=C_0-(C_0'\cdot e)d\) in this new variable, where \(d=D,e=d'\). Then \(C'\cdot e=0\), so \(C'=\alpha d+\beta f\) and \(r=w+C_0'\cdot e\). The offset \(C_0'\cdot e\), the coefficient \(\alpha\), and \(\beta^2\) follow from the metric of the ruled patch. Specifically \(I_{wv}=C_0'\cdot d\), the linear coefficient of \(I_{vv}\) is \(2C_0'\cdot e\), and its quadratic coefficient is one in this normalized variable. The sign of \(\beta\) is fixed on a connected nondevelopable oriented branch. Thus normalized strip coordinates and these data agree on a family with the same ruled metric, in particular on the two asymptotic wings of the helicoidal disks.

Two transverse generator seams can be connected by interpolating their common \(\alpha,\beta\), with the actual physical collar control \(k\) at each end left intact. The endpoint theorem permits independently prescribed small changes of the relative rigid pose when there is a baseline connecting the seams with the six-line rank condition. Position matching along a single line without its full frame would miss part of this condition. The other two long boundaries of this annulus have complete material functions as boundary data. Closing those boundaries by two convex caps requires a separate nonlinear boundary match, even after the six pose equations have been solved. Radius-\(r\) closure of an arbitrary physical skin supplies no such match.

## Closing the two circular boundary components with positive-curvature caps

Let \(M=A\cup D_-\cup D_+\) have a smooth single candidate metric \(g\), fixed on the whole movie. Each strictly positive-curvature interface has an open material collar. The construction of an actual annular immersion \(Y_\tau\) includes periodic material frame and position and any passage through \(K=0\). At each boundary choose a vertical direction \(e_i\) for which the intended graphs have \(N\cdot e_i>0\), after a consistent choice of orientations. The two vertical directions need not coincide. Set \(z_i=\langle Y_\tau,e_i\rangle\), \(f_i=z_i|_{\partial D_i}\). Use the *same* unit normal \(\nu_i\) in the material metric when reading the annular and disk derivatives. Write \(\mathcal D_i(f_i)\) for a chosen real graphical disk branch for the equation
\[
 \det_g(\nabla^2 z)=K_g(1-|\nabla z|_g^2),\qquad z|_{\partial D_i}=f_i.
\]
Assume the branch provides a genuine single-valued embedded disk with this \(g\), and has \(|\nabla z|_g<1\) and nonzero normal curvature of the material boundary. The two scalar boundary residual functions are
\[
       \mathcal F_i(Y_\tau,g)=\partial_{\nu_i}\mathcal D_i(f_i)
                                    -\partial_{\nu_i}z_i .
\]
Their vanishing suffices for exact \(C^2\) attachment of the *two entire disks*, up to one horizontal rigid motion for each disk. Indeed the two traces give the same covector \(dz\) along the circle. Its tangential covariant derivative fixes the \(TT,T\nu\) entries of \(\nabla^2z\) for the material unit tangent \(T\). With \(II=N\cdot X_{ij}\) one has \(\nabla^2z=(N\cdot e_i)II\), and \(N\cdot e_i=\sqrt{1-|\nabla z|_g^2}\). Both surfaces thus have the same two second-form entries involving \(T\). The common Gauss equation then fixes \(II_{\nu\nu}=(K+II_{T\nu}^2)/II_{TT}\) on the strictly convex seam. Choose the rigid motion matching one point and its oriented frame. It fixes the vertical direction, because its components in the two frames are identical. The common boundary Darboux equations now enforce position and frame equality around the entire circle, followed by equality of all second derivatives in a common material chart. The two independent disk placements leave the annular image unchanged. This gives a closed common-\(g\) immersion. To give the required embedded movie, its complete image must have the required topology, two-sided reach and both displacement estimates, uniformly in \(\tau\).

For a smooth strictly convex cap solution \(z\), the linearized cap with Dirichlet datum \(\varphi\) solves the uniformly elliptic equation
\[
 (\operatorname{cof}_g\nabla^2 z):\nabla^2 u+2K\langle\nabla z,\nabla u\rangle_g
   =w^{-1}\operatorname{div}_g(w\,\operatorname{cof}_g\nabla^2 z\,\nabla u)=0,\qquad
 w=(1-|\nabla z|_g^2)^{-3/2}.
\]
Here \(\operatorname{div}_g\operatorname{cof}_g\nabla^2z=-K\nabla z\), and multiplication of \(\nabla|\nabla z|_g^2\) by the cofactor gives \(2K(1-|\nabla z|_g^2)\nabla z\). Consequently the physical normal derivative can be recovered from the conormal Dirichlet-to-Neumann operator by subtracting its known tangential boundary term and dividing by its strictly nonzero normal coefficient. Uniform ellipticity requires the cap Hessian to have its two eigenvalues uniformly of the same nonzero sign.

A precise local solvability test is consequently available. Parameterize actual full-period annuli with this \(g\) by coordinates \((b,y)\), where \(b\) contains a chosen nonrigid direction and \(y\) is a space of correction parameters. Suppose the annuli and both cap solution branches give a continuously differentiable residual map \(\mathcal F(b,y)\) between specified Banach spaces after fixing rigid gauges. If \(\mathcal F(0,0)=0\) and \(D_y\mathcal F(0,0)\) is a bounded isomorphism onto the residual space (or onto a proved local range with all other components identically determined), the implicit function theorem gives a curve of actual closed common-\(g\) immersions. For unmarked motion the resulting normal velocity, including the correcting \(y'(0)\), must differ from the normal component of every ambient Killing field; for a material-only witness one must state explicitly what has been measured. Intrinsic Killing reparametrizations preserve the image, even when their marked motion is nonzero. The finite amplitude and quantitative normal tube remain separate conditions. A Fredholm index-zero self-adjoint matching operator with a kernel also has a cokernel; in that case one must solve the remaining finite-dimensional bifurcation equations. Choosing \(g\) additionally as a *shared parameter* could cancel those components, but it has to be selected once for the entire solved family. Solving a different metric for each time breaks the implication.

The R444 positive-Darboux disk in the neighboring exact-nearby session supplies a genuine family of even fourfold boundary heights on its particular strict positive R433 metric for \(\sum j^2|h_j|\le0.006\), with certified derivative bounds. See [R444, A quantified all-harmonic Dirichlet neighborhood on the original positive fourfold disk](../../visible-flex-exact-nearby/results/R444-a-quantified-all-harmonic-dirichlet-neighborhood-on-the-original-positive-fourfold-disk.md), commit `b04493b9ffdeab35c4277697ca87c13882c91e17`. It supplies no existence result for a shoulder of the same metric propagated through the parabolic region, no unrestricted boundary-height theorem beyond its symmetry/size window, and no inverse or finite-amplitude continuation bound for the coupled two-cap operator. The present straight-generator band has \(K=-\beta^2/(r^2+\beta^2)^2<0\) for \(\beta\ne0\); placing a strict positive disk immediately on either long boundary fails the common Gauss equation. Any application must include genuine transition collars before measuring these two residual functions.
