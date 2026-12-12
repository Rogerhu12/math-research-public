# A common material annulus through every marked point of a thick moving sphere

Let \(X_t:M\to\mathbb R^3\), \(0\le t\le1\), be a smooth family of embedded oriented spheres with reach at least \(R>0\). Piecewise smooth time dependence with matching position and spatial derivatives suffices. Let \(p_1,\ldots,p_m\) be any finite set, including all material points in both signed displacement witnesses. There is a time-dependent orientation-preserving diffeomorphism \(\Psi_t\) with \(\Psi_0=\mathrm{id}\) fixing every \(p_j\), and one embedded material circle \(\Gamma\) through all the \(p_j\), such that
\[
 \left.(X_t\circ\Psi_t)^*e\right|_p
       =\left.X_0^*e\right|_p \quad(t\in[0,1],\ p\in\Gamma).
\]
The equality is of the entire two-dimensional quadratic forms at each point. The chart and circle can be fixed before choosing an error tolerance. For every \(\varepsilon>0\) there is a positive-width annulus about this same circle on which the relative full-tensor error is at most \(\varepsilon\) at every time. Cutting a short gap through the annulus away from the marks gives a closed disk containing all the marks; its complement on the sphere is a disk. All spatial images, their normal tubes, the initial diameter, and the actual marked positions throughout the motion remain the same.

## Matching the true subarc lengths

Write \(g_t=X_t^*e\). Begin with any smooth simple circle through all the distinct marks in a chosen cyclic order. On the sphere one explicit choice uses an axis for which the marks have distinct longitudes and avoid both poles. Interpolate their latitudes by a smooth single-valued periodic function of longitude, flat near each listed longitude. If fewer than two marks are prescribed, add two auxiliary ones. Fix one small rectangular material chart in the interior of each successive arc. Its coordinates \((x,y)\) put the arc at \(y=0\); the rectangles have disjoint closures and avoid all marked points. On a compact subrectangle the actual functions \(U=\partial_xX_t,\ V=\partial_yX_t,\ U_y,\ V_y\) are bounded, and \(v_*=\inf|V|>0\) uniformly in time.

Replace that part of the arc by \(y=a h_N(x)\), where \(|h_N|\le1\), \(h_N\) is smooth with compact support there, and \(Q_N=\int|h_N'|\,dx\to\infty\). For example multiply a sine of frequency \(N\) by one fixed smooth nonzero bump. This remains a simple graph throughout the amplitude range. Take \(a_{\max}>0\) so small that the new graph stays in the rectangle and \(a_{\max}\sup|V_y|<v_*/2\). Write \(v^*=\sup|V|\) and choose \(0<a_{\min}<a_{\max}v_*/(2v^*)\). For the full subarc length \(L_t(a)\), the triangle inequality gives
\[
      a v_* Q_N-C \ \le L_t(a)\le\ a v^* Q_N+C
\]
with \(C\) independent of \(N\) and \(t\). It includes the length of the unmodified part of this arc. At a point of the new graph put \(S=U+a h_N'V\), \(\widehat S=S/|S|\); immersivity gives \(S\ne0\). For \(a\ge a_{\min}\),
\[
  \widehat S\cdot h_N' V
   =(|S|-\widehat S\cdot U)/a
   \ge |h_N'||V|-2|U|/a .
\]
The other two terms in \(\partial_a|S|\) are \(\widehat S\cdot(h_NU_y+a h_N h_N'V_y)\). Integration gives \(L_t'(a)\ge v_*Q_N/2-C'\) uniformly, with \(C'\) independent of \(N\). Hence for one sufficiently large finite frequency the subarc is strictly increasing in amplitude, and
\[
       \max_t L_t(a_{\min})<\min_t L_t(a_{\max}).
\]
Choose a fixed length strictly between these two numbers. Its unique amplitude \(a(t)\) varies smoothly with the input. This construction is independent on the disjoint rectangles and keeps the joining pieces smooth. It yields a smooth simple material curve \(\Gamma_t\) for which each true \(g_t\)-subarc between consecutive marks has the same length throughout time.

## One material chart and a quantitative width test

Parametrize \(\Gamma_t\) by its \(g_t\)-arclength \(s\), starting at the same marked point and using the continued orientation. Every mark has the same \(s\) for all times. Let \(H_t(s,y)\) follow the \(g_t\)-unit normal geodesic of this material curve by signed distance \(y\) inside \(M\). There is a uniform positive collar radius for the compact smooth family of embedded circles: local invertibility is uniform at \(y=0\), and two feet with parameters separated by a fixed positive arclength have a uniform positive separation by compactness. Take a slightly smaller closed collar. The local chart \(H_t\circ H_0^{-1}\) is an isotopy fixing exactly the prescribed positions of the marks. Its time derivative gives a material velocity field on its moving image. Multiply it by a smooth cutoff equal to one on the smaller collar and zero near the outer edge of the larger collar, then integrate in time. This gives a global diffeomorphism \(\Psi_t\) agreeing with the stated local chart there and fixing each prescribed mark. If the original parameters do not vary smoothly at finitely many time joins, construct the isotopy on successive smooth intervals and compose the maps.

In this chart the actual first forms are \(dy^2+j_t(s,y)^2ds^2\), with
\[
 j_t(s,0)=1,\quad \partial_y j_t(s,0)=-k_{g,t}(s),\quad
 \partial_y^2 j_t=-K_t(H_t)j_t .
\]
Reach gives \(|K_t|\le R^{-2}\). Let \(B=\max_{s,t}|k_{g,t}(s)|\), finite for the constructed finite-frequency curves. The absolute-value majorant in the integral Jacobi equation, on either side, gives
\[
 |j_t-1|\le\eta(h)=\cosh(h/R)-1+BR\sinh(h/R),\qquad |y|\le h .
\]
Consequently the two relative eigenvalues of the re-registered metric against \(X_0^*e\) are 1 and \((j_t/j_0)^2\). Any \(h\) within the collar for which
\[
             \eta(h)\le
             \frac{\sqrt{1+\varepsilon}-1}{\sqrt{1+\varepsilon}+1}
\]
suffices for both sides of the relative error. This construction pays the whole normal direction and mixed term exactly along the moving common circle. The width depends on the requested error and on the chosen corrugations.

## Application to a returned closed sphere

The [actual two-step normal-field sphere](R940-two-physical-sheets-over-one-gauss-disk-can-move-inside-the-unchanged-convex-hull-on-an-exact-linear-area-level.md#the-complete-normal-tube-of-the-two-step-normal-field-sphere) is a fixed smooth physical movie with \(R=.70997655669546\) available (one may use the smaller rational \(R=.70997\)). Use the union of the supports of the two true endpoint witness weights for the \(p_j\). The resulting registration has its two signed terminal bounds \(>2.13421624,\ >2.61282249\), its unmarked gap \(>.21568750\), and the same full time normal tube. Taking \(\varepsilon=10^{-6}\) gives a connected, positive-width, all-time material annulus containing every one of those actual marks and using the frozen initial metric. This is an existence and width criterion. No numerical annulus radius for that returned sphere or tensor estimate on its complementary disks follows from it. A strict initial/half-time difference of positive Gaussian mass is already known on this same object and continues to obstruct exact common-metric convergence under the appropriate compactness hypotheses.


## A \(C^2\) graph with any prescribed finite cell structure

Choose a finite smoothly embedded graph on \(M\) containing the marks as vertices, with pairwise distinct tangent rays at each vertex. Subdivision inserts any additional marks and vertices needed. The spatial curves between the vertices may be changed within their isotopy classes. The assertion is not that the original arbitrary edge lengths already match. The construction below arranges one new initial graph, fixed after this choice, on which the full first form agrees throughout the movie.

Choose at every vertex \(v\) a smoothly varying linear isometry from \(T_v(M,g_0)\) to \(T_v(M,g_t)\), equal to the identity initially. In small disjoint vertex neighborhoods make the edges near their ends unit-speed metric geodesic rays at the corresponding fixed angles \(\theta_i\). These rays can be attached to a smooth embedded evolving graph: extend the orientation-preserving maps from the vertex exponential disks by a cutoff of the isotopy velocity, and apply that global map to the initial edges. Use the interior corrugations proved above on the middle parts of the edges. They preserve all the geodesic spokes and give each complete edge its own fixed length. Its arclength parameter, measured from either vertex, agrees with the original radial distance on each of the unchanged end spokes.

There is a compatible full material two-jet at every vertex, even when the actual curvatures at this vertex differ between times. In the two corresponding geodesic polar charts write the metrics \(dr^2+J_0(r,\theta)^2d\theta^2\) and \(dr^2+J_t(r,\theta)^2d\theta^2\), with \(J(0)=0,\ J_r(0)=1\). Pick smooth periodic functions \(H_i\) with \(H_i(\theta_j)=0,\ H_i'(\theta_j)=\delta_{ij}\). Use the local map
\[
 (r,\theta)\longmapsto
 \left(r,\theta+\sum_iH_i(\theta)
        \left[\frac{J_0(r,\theta_i)}{J_t(r,\theta_i)}-1\right]\right).
\]
Along every designated ray it fixes the angle, has radial angular derivative zero, and changes the angular speed by precisely \(J_0/J_t\). Its pullback thus agrees with the entire initial tensor there. For smooth input, \(J=r-K_t(v)r^3/6+O(r^4)\) along each of the finitely many spokes, with uniform differentiated Taylor bounds. The bracket is \(O(r^2)\), its first two radial derivatives are \(O(r)\) and \(O(1)\), and the angle remains strictly increasing on a sufficiently small disk for all times. In exponential Cartesian coordinates the change from the linear tangent isometry has value \(O(r^3)\), first derivative \(O(r^2)\) and second derivative \(O(r)\). It extends with zero additional two-jet at the center. This yields a true \(C^2\) registration there without prescribing a common vertex curvature.

Use the edge Fermi maps away from the vertices. The vertex map and the edge map have the same position and differential on each common spoke: each maps the oriented unit tangent and its oriented unit normal to their chosen counterparts isometrically. In a small overlap away from the vertex interpolate the two maps in one smooth target chart, using a cutoff on the longitudinal coordinate. The position and derivative on the centerline remain unchanged. In a thin enough edge tube this interpolation is locally invertible, uniformly throughout the compact time interval. Different edges have disjoint overlaps outside each vertex disk. The resulting local map is an embedding on a uniform neighborhood of the graph: a hypothetical sequence of coincident pairs tending to the graph contradicts either its injectivity on the graph or local invertibility at a common limit. Extending the corresponding velocity again gives a single global material isotopy. The same construction with smooth time parameters has continuous spatial second derivatives also for the velocity across each vertex. On a sufficiently thin fixed neighborhood, continuity then gives the prescribed relative tensor error at all times.

In particular a one-face spine through all the marks leaves a single complementary disk on any closed oriented surface. On a sphere an embedded tree suffices. Alternatively choose a sufficiently fine initial triangulation with any specified finite set of vertices. The equal-length corrugations can be confined to arbitrarily small material neighborhoods of the original edges, by choosing higher finite frequencies after the transverse width is fixed. Thus the remaining complementary material disks can each be made arbitrarily small in the initial intrinsic diameter by choosing a fine triangulation first. This changes the graph and registration with the requested mesh diameter; it gives no common error estimate inside those disks and no derivative bound uniform under mesh refinement.


## Exact area density on the whole closed sphere with the same protected marks

Assume in addition that the physical area \(\int_M dA_t\) is constant, as it is on the two-step sphere. Keep a long open arc of the common circle containing all the marks; choose its two ends in a gap between successive marks and extend the arc slightly beyond the protected closed subarc. In its two Fermi collars use the map
\[
       (s,y)\longmapsto(s,Y_t(s,y)),\qquad
       \int_0^{Y_t(s,y)} j_t(s,z)\,dz=\int_0^y j_0(s,z)\,dz .
\]
The positive density gives a unique smooth \(Y_t\) on a uniform smaller neighborhood. This local map preserves the area form exactly. At \(y=0\) it has \(Y_t=0,\ (Y_t)_y=1,\ (Y_t)_s=0\), so both full forms agree on the whole marked arc. Its support can be protected on a closed disk with smooth boundary contained strictly inside this coordinate chart.

There is also an explicit full-tensor width check for this area-preserving choice. On a larger collar \(|z|\le h_*\), choose \(\eta<1\) with \(|j_i-1|\le\eta\) and \(L\) with \(|(j_i)_s(s,z)|\le L|z|\) for all \(i,t\). Such an \(L\) exists because the \(s\) parameter is true arclength for every curve and \((j_i)_s(s,0)=0\). Put \(q=(1+\eta)/(1-\eta)\). At \(|y|\le h\), \(qh<h_*\), comparison of the two integrals gives \(|Y_t|\le qh\). Set \(A=j_t(s,Y_t)/j_0(s,y)\) and \(B=(Y_t)_s/j_0(s,y)\). In orthonormal frames the two columns of the differential are \((A,B)\) and \((0,A^{-1})\). Hence the larger relative metric eigenvalue is at most \(1+\varepsilon\) exactly when
\[
                      (A-A^{-1})^2+B^2\le\varepsilon^2/(1+\varepsilon).
\]
The lower eigenvalue is its reciprocal. Here \(|A-A^{-1}|\le q-1/q\) and
\[
                      |B|\le L(1+q^2)h^2/[2(1-\eta)^2]
\]
by differentiating the two integrals in \(s\). Shrinking the larger collar first and then the smaller collar yields any requested positive tolerance.

Extend this local isotopy globally as above, agreeing with it on a neighborhood of the chosen closed disk. Write \(\nu_t\) for the resulting global pullback area form. The difference \(\sigma_t=\nu_t-\nu_0\) has total integral zero and compact support in the complementary open disk, uniformly in \(t\). In coordinates identifying that disk with \(\mathbb R^2\), write \(\sigma_t=f(x,y)\,dx\wedge dy\) and choose a compactly supported smooth \(\rho\) with \(\int\rho=1\). Let
\[
 g(y)=\int f(x,y)\,dx,\quad G(y)=\int_{-\infty}^y g(v)\,dv,\quad
 P(x,y)=\int_{-\infty}^x (f(u,y)-\rho(u)g(y))\,du .
\]
The one-form \(\alpha_t=P\,dy-\rho(x)G(y)\,dx\) is compactly supported in these coordinates and \(d\alpha_t=\sigma_t\). For \(0\le a\le1\) solve
\[
 \iota_{V_{a,t}}(\nu_0+a\sigma_t)=-\alpha_t .
\]
The convex combination of the two positive forms stays positive, and the auxiliary-time flow is the identity on the protected disk. Differentiating its pullback of \(\nu_0+a\sigma_t\) gives zero; at \(a=1\) its pullback of \(\nu_t\) is exactly \(\nu_0\). Composing it with the prior material map preserves the whole protected disk estimate and gives equality of the area density at every material point of the closed sphere for every physical time. The resulting two-by-two relative Gram determinants are identically one, globally. On the remaining material disk the missing common-metric bound is entirely a bound for the ratio of the two singular values. Preserving the entire two-sided closed annulus instead would in general require matching both complementary areas; the selected open arc avoids this extra restriction.


One can also keep the whole closed annulus while enforcing global pointwise area equality. First choose an area-matching registration fixing all the marked points. For instance take any smoothly time-dependent primitive of \(dA_t-dA_0\) on the closed sphere (solve a scalar Poisson equation with zero mean relative to the fixed initial area form). For each of the finitely many distinct marked points subtract the differential of a compact local function with the same first derivative there. The primitive now vanishes at every marked point. The auxiliary-time construction just given furnishes the required registration and fixes those points. Work in this new initial material area form, which is the same at every time.

Choose the corrugation rectangles with this common area form \(dx\wedge dy\), leaving the original edge \(y=0\); one obtains \(y\) by integrating the positive local density along the transverse coordinate starting at that edge. Take the bump even about the middle of its interval and the oscillatory factor odd. Then \(\int h_N(x)\,dx=0\) exactly whereas \(\int|h_N'|\,dx\to\infty\). Every length correction now sweeps zero oriented material area, for every amplitude. Thus \(\Gamma_t\) separates the two sphere components with exactly the same respective areas for all \(t\). The local cumulative-\(j_t\) map is area preserving throughout the closed annulus. Each of the two remaining open disks has area error of total integral zero after global isotopy extension, since its associated component inside the centerline already had the right area and the intervening annular region is matched pointwise. Perform the compact-primitive correction separately in the two disks. This strengthens the conclusion on the same physical two-step sphere to global exact area density and a whole closed positive-width common annulus through every marked witness, at any chosen tolerance. Each of the two complementary physical disks now comes with matched boundary data and the correct total area; their interior shear remains to be controlled.


A direct spherical chart implements the area-balanced choice before solving for the lengths. In a pole frame with distinct marked longitudes \(\phi_i\), use \(z=\cos v\) and write \(dA_t=\rho_t(\phi,z)\,d\phi\,dz\). Define \(B_t(\phi,z)=\int_{-1}^z\rho_t(\phi,\zeta)\,d\zeta,\ m_t(\phi)=B_t(\phi,1)\). Then \((\phi,y=B_t(\phi,z))\) are area coordinates off the poles. Choose disjoint smooth longitude bumps \(w_i\) with \(0\le w_i\le1,\ w_i(\phi_i)=1\), supported close to the marks and away from the central corrugation subintervals. Write \(s_i=B_t(\phi_i,z_i)/m_t(\phi_i)\), \(b_i=\int w_i m_t\,d\phi\), and \(A=\int m_t\,d\phi\). The graph
\[
  y=m_t(\phi)\left[c_t+\sum_i w_i(\phi)(s_i-c_t)\right],\qquad
  c_t=\frac{A/2-\sum_i s_i b_i}{A-\sum_i b_i}
\]
contains exactly the prescribed mark on each marked longitude and divides the physical area into equal halves. The bump supports may be chosen uniformly small enough that \(c_t\) remains in a compact subinterval of \((0,1)\). On each central interval the graph has uniform positive clearance from the ends of its area column. Adding a sufficiently small zero-integral graph in \(y\) retains both true half-areas. The earlier subarc estimates apply in this smooth, time-dependent chart, with a uniform lower bound on the physical derivative in \(y\). This replaces a global preliminary coordinate solve by one-dimensional cumulative area, one scalar balance per time, and one monotone scalar length equation per marked arc.


## Actual equal-area circle on the two-step world

The material support of the two signed displacement witnesses contains 203 distinct points. A single pole frame separates their longitudes by at least (0.00108879711577) radians and recovers each original marked unit vector to within (6.67\times 10^{-16}) in Cartesian components. At seven times, four waves on each of the 203 arcs gave a common length interval on the working rule. Its smallest overlap was (0.1328164472). The requested arc lengths summed to (1017.18706514) in physical units. Their maximum working discrepancy was (1.73986\times10^{-5}).

A separate quadrature with more nodes on the same physical curves found a maximum single-arc discrepancy of **7.66714305**. The finer cumulative-area chart gave a maximum error **0.002789362** in the lower half-area. Thus the saved amplitudes do not verify equal physical lengths or exact half-area at these tolerances. The marked windows occupy only a fraction of the smaller adjacent longitude gap. In the longer adjacent arc, a fixed quadrature in normalized longitude may place all its nodes outside much of this window. The curve formulas and existence proof above retain the windows. A numerical continuation must split the short end windows at their actual angular widths and reprice them before solving the length equations. The discrepancy affects the registration proposal. Its spatial images and signed material witnesses remain those of the separately certified two-step world.

The numerical input and both sets of tests are in [the actual marked-circle source](../scripts/r940_construct_an_arclength_registered_material_circle_through_all_actual_marks_of_the_certified_two_step_sphere.py) and its [configuration](../computations/20261212-construct-one-material-circle-through-all-true-marks-of-the-certified-two-step-sphere.json). For reproducing the uncommitted arrays, use run `48926627058`, artifact `16596017462`, ZIP SHA-256 `b095fe0668f96a118dd8d83d5ff764a920b8643a920b0db3c99b8b2e7b110c47`, member `actual-marked-material-circle-and-its-equal-arclength-amplitude-controls.npz`.


A continuation used the saved physical pole and the stored material indices, including their original angular order. Each endpoint window now has its own quadrature in its physical longitude width. The transferred old controls missed their target lengths by up to 6.24930271 on this test. Solving the same 203 length conditions again gave a minimum intersection width of 0.77819694 and total requested length 1001.45725509 at the same seven times, with four waves per marked subarc. The working maximum error was $2.684\times10^{-7}$. The independent angular and spatial rules found a maximum length error of 0.00029134, a maximum relative error of 0.000098968, and a half-area error of 0.000018630. Thus resolving the physical mark windows removed the large numerical bias. The held residual remains above one ppm for some arcs. [Resolved-window source](../scripts/r940_resolve_both_actual_marked_windows_before_correcting_the_physical_subarc_lengths.py). Run `48927717802`, artifact `16596581886`, ZIP SHA-256 `f7b0530aca22d2fa407b3d19d769a7f04b51c7274cee32712193c8d7db0a7bf0`.


## One monotone scalar inverse on each complete complementary disk

Suppose each actual marked boundary arc has the same true length at all times, the two complementary areas are constant, and the marked circle is the graph above. The following construction covers both poles, both disk interiors, and a single neighborhood of their common boundary. It requires only one-dimensional inverses and line integrals of the true position. The same smooth physical hypotheses as in the marked-circle construction apply.

Write \(H_t(\phi)\) for the area-coordinate height of the boundary. For the lower disk use \(y=B_t(\phi,z)\), with \(0\le y\le H_t\). For the upper disk take \(y=m_t-B_t\) and replace the boundary column height by \(m_t-H_t\). The two signs of the oriented area coordinate are fixed separately. On a disk of constant area \(A_D\) define
\[
 \psi_t(\phi)=\frac{2\pi}{A_D}\int_0^\phi H_t(v)\,dv,\qquad r=y/H_t(\phi).
\]
In these coordinates its positive area density is \(A_D\,d\psi\,dr/(2\pi)\). The desired map at the boundary takes the initial angle \(u\) to a strictly increasing lift \(f_t(u)\) determined by true arclength from one protected mark. The map fixing the original physical material longitude near the pole induces a second lift \(F_t=\psi_t\circ\psi_0^{-1}\). Both lifts commute with translation by \(2\pi\).

Here is an explicit chart through the boundary on both disks together. Temporarily use the lower disk's signed \(y\), even above its boundary. Let \(s\) be boundary arclength and let \(\phi_t(s)\) be its longitude. Put
\[
 w=\big(y-H_t(\phi_t(s))\big)\phi_t'(s).
\]
The physical area is \(ds\,dw\), the centerline has unit physical speed, and its metric at \(w=0\) is \(\bigl(\begin{smallmatrix}1&b_t\\b_t&1+b_t^2\end{smallmatrix}\bigr)\), with \(b_t=\partial_s X_t\cdot\partial_w X_t\). For the initial and current charts, define a map \((s,w)\mapsto(U,W)\) by
\[
  J_t(s,W)=sW+\tfrac12 (b_0-b_t)(s)W^2,\qquad w=(J_t)_s,\quad U=(J_t)_W .
\]
On a fixed sufficiently thin collar, \((J_t)_{sW}>0\). The mixed generating function gives \(dU\wedge dW=ds\wedge dw\). At zero its tangent derivative is \((1,0)\) and its transverse derivative is \((b_0-b_t,1)\). Pulling back the full physical metric therefore gives the initial metric on the entire curve. This one formula extends across it, so the upper and lower charts share their complete jets. Compactness then gives a positive-width full-metric tolerance band at all times.

Extend this collar separately over each disk. In the equal-area disk coordinates above write \((u,r)\mapsto(U,R)\). Near \(R=1\), the collar satisfies \(r=1,\ U=f_t(u)\) at the boundary and \(R_r=1/f_t'(u)>0\) there. The one-form \((r-R)\,du+(U-u)\,dR\) in the variables \((u,R)\) is closed, by area preservation. Its period vanishes at the boundary and therefore throughout the collar. Choose its periodic primitive \(E\) with \(E(u,1)=0\). It satisfies
\[
 E(u,R)=(R-1)(f_t(u)-u)+E_2(u,R),\quad E_2=O((R-1)^2).
\]
The bound also holds after differentiating in \(u\), uniformly in physical time; one \(R\) derivative costs one power.

Choose smooth disjoint radial functions \(K_0,K_1\), with \(K_0=R\) near \(0\), \(K_1=R-1\) near \(1\), and zero away from their corresponding ends. Arrange \(K_i'\le1\) and \(K_i'\ge-C\delta\), with \(\delta>0\) arbitrarily small. For instance take \(K_i'=1\) near the endpoint in a band of width at most \(2\delta\), smoothly reduce to zero there, then compensate its integral by a nonpositive smooth function on a fixed interior interval. The two end constructions use disjoint interior intervals. Let \(\chi_\delta=1\) near \(1\), zero outside the collar where \(K_1=R-1\), with \(|\chi_\delta'|\le C/\delta\). Form
\[
 S(u,R)=uR+K_0(R)(F_t(u)-u)+K_1(R)(f_t(u)-u)+\chi_\delta(R)E_2(u,R).
\]
On the nonnegative derivative part of either end function, the mixed derivative before the last term is bounded below by \(\min(1,\inf F_t',\inf f_t')>0\). The negative derivative portions deduct at most \(C\delta\max(|F_t'-1|,|f_t'-1|)\). The last term changes \(S_{uR}\) by \(O(\delta)\). Hence \(S_{uR}>0\) on the entire compact cylinder for sufficiently small \(\delta\). At fixed \(u\), \(r=S_u\) maps \([0,1]\) increasingly onto \([0,1]\), giving a unique \(R\); then set \(U=S_R\). At fixed \(R\), \(U\) also increases with \(u\) and covers its circle once. This is a global positive diffeomorphism off the pole, exactly area preserving, and agrees with the prescribed physical collar on an open neighborhood of the common boundary.

At the pole it fixes the original longitude and matches the actual cumulative area along that longitude. To check smoothness, use a true Cartesian coordinate \(x\) around the pole in which the radial half lines have constant longitude. If \(\rho_t(x)\) is the smooth area density there, set \(a_t(x)=\int_0^1 v\rho_t(vx)\,dv\). The map has the form \(x\mapsto b(x)x\) with \(b^2a_t(bx)=a_0(x)\). At the origin \(a_t>0\), and the derivative in \(b\) is nonzero. The positive root is smooth in \(x\) across zero. At initial time the full construction is the identity. Thus both complete physical disks are now given in a single common area registration with all actual displacement marks fixed. Their interior shear remains directly evaluable from \(dX\), the cumulative-area charts, and implicit differentiation of \(r=S_u\); curvature, reach, and unmarked image distances remain those of the physical surfaces.

The number of protected labels can be reduced before computing these disks. For endpoint pairs \((x_i,y_i)\) with normalized positive weights, the weighted mean-square error minimized over all translations and either fixed sign of orthogonal alignment depends only on the averages of \(x_i,y_i,x_i y_i^\top,|x_i|^2+|y_i|^2\). These are sixteen real quantities. Their common weighted vector belongs to the convex hull of the individual vectors and can be represented by at most seventeen original pairs. In particular each of the two signed lower witnesses admits this reduction with its value unchanged. The union needs at most 34 distinct material points. A single set of weights that certifies both signs needs at most 17. Selecting a smaller support by floating point optimization requires rerunning the actual signed endpoint lower bounds for its chosen weights.


In fact the collar primitive \(E_2\) can be evaluated without a two-dimensional integral. Write \(d=A_D/(2\pi)\) and \(\epsilon=+1\) on the lower disk, \(-1\) on the upper. Use \(s\) from the common boundary, and let \(u_i(s)=\psi_i(\phi_i(s))\), so \(u_0(s)=u\) at the initial point. The signed collar and disk coordinates satisfy \(w=\epsilon d\,u_0'(s)(r-1)\) and \(W=\epsilon d\,u_t'(U_s)(R-1)\). For \(P=R-1\), \(B=b_0-b_t\), solve the single near-boundary equation
\[
 W=\epsilon d\,P\,u_t'\big(s+B(s)W\big),\qquad U_s=s+B(s)W .
\]
It has a unique small root on a uniform collar, since the derivative of its left-minus-right side in \(W\) is one at \(P=0\). The required periodic primitive is
\[
 E(u,R)=P\big(u_t(U_s)-u\big)-\frac{\epsilon B(s)W^2}{2d}.
\]
To check it, add \(uR\) and write the result as \(u+P u_t(U_s)+(\epsilon/d)(J_t(s,W)-U_s W)\). Its derivatives through \(W,U_s\) cancel by their two defining equations. Its \(u\) derivative is \(r\), and its \(R\) derivative is \(u_t(U_s)\). Subtract \(P(f_t(u)-u)\) to obtain the second-order remainder used in the full disk chart.

There is a smooth finite-residual version when the saved curves have slightly different arc lengths. On marked arc \(i\), choose a nonnegative smooth bump \(w_i\) supported away from its ends. With \(\ell_t\) denoting true physical arclength on that arc and \(L_{ti}\) its total length, use the clock
\[
 ds=(1+c_iw_i)\,d\ell_t,\qquad
 c_i=\frac{L_{0i}-L_{ti}}{\int_i w_i\,d\ell_t}.
\]
If \(1+c_i w_i>0\), the resulting circle clock is globally smooth and fixes all mark coincidences with the initial arc clock, even when the numerical length proposal is imperfect. Let \(\lambda_i=|\partial_s X_i|\) at a boundary point for each of the initial and current surfaces. With the same area transverse coordinate as above, their metrics there are \((\lambda_i^2,b_i;(b_i),(1+b_i^2)/\lambda_i^2)\) in symmetric matrix notation. Take \(B=b_0/\lambda_0^2-b_t/\lambda_t^2\) in \(J_t\). In tangent and perpendicular orthonormal axes the two singular values at the boundary are then \(\lambda_t/\lambda_0\) and \(\lambda_0/\lambda_t\), with vanishing shear. Thus the remaining boundary error can be computed directly from the individual length residuals and bump integrals. Both complementary physical disks still have their full positive area charts. This smoothing matters at shared marks; independent constant rescalings of adjacent arc clocks can give different tangential derivatives at the same mark.


### Three material points certify both signs on the actual two-step sphere

The 203 distinct points in the support of the old two displacement witnesses reduce to the **same three points with the same positive weights for both signs of orthogonal alignment**. They are the stored zero-based material indices 3, 189 and 197. Both true weighted and centered Cartesian Procrustes lower bounds exceed \(2.13519359775\); the outward-rounded required displacement is below \(2.12992937009\). Initially each sixteen-moment linear program reduced the support for each sign to seventeen points. Smaller candidate supports were then optimized and their endpoint coordinates were evaluated afresh from the literal physical and material coefficients by interval arithmetic. The acceptable triangle is therefore a new directed certificate, not an estimate from the optimizer. With three points the centered configurations span at most a plane, so the optimal orthogonal action on that span can indeed be extended with either determinant sign.

This is the already independently certified two-step closed sphere, with its original all-time reach and its positive unmarked endpoint distance. The common area registration, the marked boundary and the two complementary disks can now be chosen to fix only these three material points. The two disks' interior metrics still require real physical corrections. [Sparse endpoint certificate](../scripts/r940_reduce_the_true_procrustes_witnesses_on_the_certified_thick_sphere_and_recheck_every_signed_weight.py). Run 48928844262, artifact 16596992455, ZIP SHA-256 09c5a19409a3d6b6324a6ed06846b47ce811dac35a7e0382e879fd47e77e25f7; the member sparse-directed-two-step-marked-physical-witnesses.npz contains the material vectors and both weight rows.

## Two complete disks with the same three actual marked material points

On the same two-step physical sphere we evaluated both disk registrations across seven times and 645 material sites. The calculation uses the actual position and its two tangent vectors, with the common marked boundary clock and the positive radial generating function above. The largest error in the three marked sphere directions was below (1.88 × 10⁻¹³). The generating-function mixed derivative was above .3935 at all tested positive-time sites. The physical endpoint gave weighted displacements 2.13521144 for both rigid signs on this numerical reconstruction. The one exact three-point certificate above uses interval arithmetic on the underlying endpoint fields.

The largest sampled absolute log generalized eigenvalue relative to the initial metric was 1.51875666, at one third of the path. On the seven-clock mesh the maximum discrepancy in the relative Gram determinant from one was .003008. Halving the material differentiation step changed a computed log eigenvalue by as much as .0002754. These figures price the numerical tables and their material derivatives. The exact area-form construction above holds for the continuous inputs.

Six Cartesian deformations supported inside the two complementary disks were then tested on this same registration. The half step moved a sampled physical point by .04304232, kept the marked boundary fixed and reduced the largest interior log strain from 1.51875666 to 1.46816768. The full-sphere peak then lay outside the permitted correction region and was 1.48421922. The corresponding 95th percentile rose from .65325842 to .65978734. Continuous focal and two-foot estimates for the changed sphere remain open. The complete inputs, positions of the sampled contacts, deformation matrices, times and tested fractions are in `both-complete-genuine-physical-disk-registrations-and-shear-contacts.npz`, artifact 16598190690, ZIP SHA-256 `2cce64938f8e509852dddf6fcd8861ba8ce35374d080987b69f63ba2a11929f2`. [Actual disk and physical field calculation](../scripts/r940_recover_the_actual_material_shear_on_both_complete_marked_spherical_disks.py).

## The three original marked distances require a physical or endpoint change

On this same two-step sphere the intrinsic intervals for **each of the three pairs are disjoint** between the initial and terminal surfaces. The third pair alone forces a relative common-metric error greater than .17375640 if its marked correspondence is retained.

| Original indices | Initial intrinsic lower bound | Terminal intrinsic upper bound | Number of terminal links | Error floor |
|---|---:|---:|---:|---:|
| 3, 189 | 7.65152999 | 6.79804487 | 21 | .11772219 |
| 3, 197 | 4.98830353 | 4.85183480 | 14 | .02773182 |
| 189, 197 | 4.94836895 | 4.15171122 | 12 | .17375640 |

At a point whose unit surface normal is \(n\), a unit tangent velocity makes an angle of at least \(\alpha=\arcsin|e\cdot n|\) with a chosen unit world direction \(e\). An intrinsic minimizing geodesic on the true closed surface has world curvature at most \(1/r\), where \(r=.70997645\) lies below the proved reach. For a path of length at least \(r(\alpha_i+\alpha_j)\), its accumulated projection deficit at the two ends is therefore at least \(r\sum_{h=i,j}(\alpha_h-\sin\alpha_h)\). The calculation uses this stronger bound only when the endpoint projected separation itself already exceeds \(r(\alpha_i+\alpha_j)\). All four directed initial and terminal normals and positions in a pair test were evaluated on the same physical endpoint sections. The terminal upper bounds sum \(2r\arcsin(c/(2r))\) on a genuine chain of marked and interior points, after independently enclosing every world chord \(c<2r\). The launch search used a sphere mesh only to select those chains.

If both registered forms have relative error at most \(\varepsilon\) from one tensor, initial and terminal lengths permit a ratio at most \(\sqrt{(1+\varepsilon)/(1-\varepsilon)}\). Thus rigorous bounds \(a>b\) give \(\varepsilon\ge(a^2-b^2)/(a^2+b^2)\). The initial chord alone for pair 189,197 exceeds 4.88861245, already giving error greater than .16194936 with that terminal chain. Every actual direct endpoint chord exceeds \(2r\). The upper lengths therefore belong to the tabulated terminal surface and its intervening points; preserving the three endpoint positions alone does not force them on an arbitrary different completion.

The same three original labels continue to certify the signed motion. Reaching the common metric requires changing their correspondence or enough of the physical geometry to remove the incompatible chains. The incoming six world chord lengths suffice to retest the signed displacement of a changed triangle: if \(D_i^2\) is its matrix of squared Euclidean pair distances, \(w\) the fixed positive unit-sum weights and \(U\) an orthonormal basis of \(\sqrt w^\perp\), put \(C_i=-U^\top{\rm diag}(\sqrt w)D_i^2{\rm diag}(\sqrt w)U/2\). For either rigid sign the minimum weighted mean square is \({\rm tr}(C_0+C_1)-2\sqrt{{\rm tr}(C_0C_1)+2\sqrt{\det C_0\det C_1}}\). This follows by polar alignment of the two centered Cartesian triangles; their affine dimension is at most two.

[Directed world link and tangent-cone calculation](../scripts/r940_bound_the_actual_intrinsic_lengths_required_between_the_three_signed_witnesses_of_the_two_step_sphere.py). The numerical chains, physical material indices and interval results are in artifact 16597543251, ZIP SHA-256 `5a2d7d1ef9f515fb05abca9b5a8c4b3ae4c2c0c0a010ec30b47203a01c14a02c`.

### A geometric displacement is required even when the terminal surface changes

Keep the true initial sphere and suppose a new terminal sphere satisfies the one-ppm common metric and the required reach. Fix the terminal positions of marks 189 and 197 after one rigid alignment. **At least one of the eleven interior vertices of the old twelve-link terminal chain lies more than .032 from the new terminal surface.** If both endpoint positions may move by .0295 under that same alignment, at least one of the eleven interior distances must exceed .0295. The result uses only a one-sided distance to the proposed new surface at those specific old vertices.

Indeed the initial diameter exceeds the initial chord 7.05379699, so the required reach of the changed terminal sphere exceeds \(r=.70537\). Put \(F_r(c)=2r\arcsin(c/(2r))\). The old twelve-link sum at \(R=.70997645\) is below 4.15171122 and every old chord is below .561528. For \(0\le c\le.561528\),
\[
  0\le F_r(c)-F_R(c)<.00035.
\]
With \(s=c/(2r')<.4\) for intermediate \(r'\), the magnitude of the radius derivative is \(2(s/\sqrt{1-s^2}-\arcsin s)\le 2s[(1-s^2)^{-1/2}-1]<.8\cdot .092\). Also \(F_r'(c)<1.117\) up to \(c=.561528+.064\). Each selected vertex on the new surface changes either adjacent chord by at most its own position error, by the triangle inequality. All new chords remain below \(2r\). Hence if all eleven interior vertices were within \(\delta=.032\) and the endpoints fixed, their new chain would have intrinsic length less than \(4.15171122+12(.00035)+22(1.117)\delta=4.94227922\). With all thirteen distances at most \(\delta=.0295\) the analogous upper bound is \(4.15171122+12(.00035)+24(1.117)\delta=4.94674722\). In both cases the retained initial intrinsic lower bound and one-ppm comparison require terminal distance greater than \(4.94836895\sqrt{(1-10^{-6})/(1+10^{-6})}>4.94836400\). This proves the stated alternatives.

## Two original marks suffice for both rigid signs

In fact indices **3 and 189 alone** retain a signed material displacement greater than **2.13519427** against each orthogonal sign, with weights \(1/2,1/2\). For two centered points the least root mean square over rigid motions equals half the absolute change of their Euclidean separation. The reverse triangle inequality proves the lower bound; align their midpoint and their chord to attain it. Either determinant sign can realize that chord alignment. The directed initial chord exceeds 7.05379699 and the directed terminal chord is below 2.78340844. Hence the result exceeds the required 2.12992937009. The third mark in the earlier sparse certificate can be released freely. The two remaining labels still require relative error greater than .11772219 on the original two endpoint sections by their certified intrinsic windows above.

In particular an exact conformal material registration on the unchanged oriented spheres may fix those two marked correspondences and still vary by \(z\mapsto az\), \(a\in\mathbb C\setminus\{0\}\), in charts sending the marks to zero and infinity. A third mark can also be selected or varied while preserving this two-point displacement. Intrinsic feasibility still requires a change of the old two protected correspondences or their physical shortcut geometry.
