# A smaller hard window with a full initial diameter bound

Keep Enneper scale \(C=1\), use material witness radius \(q_m=.8352\), and cover the whole hard disk through \(q=.8353\). The new fixed geometry is
\[
 R=.47,\quad r=.4699,\quad H=2.0048,\quad a=.9416,\quad\ell=.9426,\quad
 r_s=.47005,\quad \tau=.0001,\quad e=.0004,\quad c=.05,\quad\delta=.0001 .
\]
Here \(R\) is the parallel-body and fan radius, \(r\) is the intended global tube radius, \(r_s\) is the minimum physical rolling radius of the stationary lid, and \(a\) is its hole radius. The new upper floor is the actual reflected quarter continuing horizontally, before adding any further height. The stationary footprint retains a finite eccentricity \(c=.05\).

The directed physical hard hull has diameter at most **4.649646387697294**. The same bound holds for the complete filled initial parallel body of these parts. Its scale leaves
\[
 1-\frac{D_0}{10R}>.01071
\]
for each actual curvature magnitude at most \(1/R\). This includes the whole hard saddle disk, the lower roll, the true inner quarter and its reflection, and the \(-1/R\) principal curvature of the edge fans. It does not yet include the other principal curvature over those fans or a complete reach certificate for the new joined body. The [larger original input](R940-the-complete-raised-parallel-sphere-and-its-smooth-time-family-have-a-uniform-two-sided-tube-and-strict-marked-and-unmarked-motion.md) has its own all-phase proof. The [two-rim-point bound](R940-two-points-of-one-saddle-rim-limit-the-curvature-room-of-a-continuum-of-smaller-reflected-lid-completions.md) limits this design with the four-label budget to less than two percent room throughout the specified parameter range.

## Physical disks, aperture and the true floor

All six cross-piece ordered ball tests pass on every phase and the whole disk with the **larger** radius \(R\) itself. The least directed clearance is \(>.00168147097705\). Every upper inward \(R\)-center lies above its true reflected floor or the joining disk, with vertical clearance \(>.00160320835468\). The true roll parameter obeys \(r_s\le g\le r_s+\tau\), giving
\[
 .00145\le p_0=a-g-R\le .00155,\qquad a-g-r\ge .00155.
\]
The first is the core neck radius. The physical neck radius is \(a-g\ge .47145\); its two absolute principal curvatures are bounded by \(1/r_s\) and \(1/(a-g)\) on the inner physical quarter. The reflected physical stationary-style quarter has absolute meridional curvature bounded by \(1/r_s\) on the concave parallel side as well: its core curvature satisfies \(-y_0'\le 1/(R+r_s)\), and conversion to the physical parallel bounds the positive physical curvature by \(1/r_s\). Its angular core curvature is nonpositive, hence its absolute physical curvature after the outward parallel is at most \(1/R\). The true upper Enneper disk has absolute curvatures \(2/(1+p^2)^2\le2<1/R\).

For completeness the true upper core has a single-valued horizontal graph. On any material rim of radius \(q_*\in[q_m,q]\), its planar projection is
\[
 P(u)=q_* e^{iu}+h e^{-iu}-B e^{-3iu},
 \quad h=2Rq_* /(1+q_*^2),\quad B=q_*^3/3 .
\]
At two distinct angles a zero difference would give \(q_* W^2-hW+Bz=0\), with \(W=e^{i(u_1+u_2)}\) and \(z=1+2\cos(u_2-u_1)\in[-1,3]\). If \(W\) is real the real part is at least \(q_*-h-B> .17\). Otherwise the imaginary part gives \(2q_*\Re W=h\), and the real part is \(-q_*+Bz<0\). Thus the rim is Jordan. For the full projected disk the local determinant is positive: \(R<1/2\) keeps the inward parallel nonsingular, and \(N_z=(1-p^2)/(1+p^2)>0\). The boundary degree gives one preimage for each interior point of the Jordan domain. The pole projects to zero and the rim has radius at least \(q_*-h-B>.17\). Therefore its domain contains the entire neck disk of radius at most .00155.

The directed certificate uses the exact quarter estimate
\[
 f_0(\rho)\le r_s+2\tau+
 \sqrt{\max\{0,(r_s+R)^2-(a-\rho-\tau)_+^2\}} .
\]
Over \(\rho<p_0\) the expression on the right also bounds the actual joining height \(g\); only the disk at height \(g\) is required there. The [program](../scripts/r940_certify_a_smaller_saddle_disk_and_the_actual_larger_inside_balls_over_a_new_reflected_floor.py) prices the larger inward \(R\)-balls directly. It evaluated 550 dyadic boxes from the full normalized \((p,v)\) rectangle. All 339 terminal boxes passed the hard diameter, six separation orders and floor test simultaneously; their exact area sums to one, with zero unresolved boxes.

## From the hard hull to the whole initial body

Let \(A\) be the certified convex hull of the hard inward \(R\)-balls and hard points; any explicit hard point also belongs to its own ball. The lower inner quarter adds no diameter. Its exact center \((\rho_c,z_c)=(a-w-R\sin\gamma,d-R\cos\gamma)\) satisfies
\[
 \rho_c+(a/H)(z_c+R)\le a
\]
because \(w\ge d,\ \sin\gamma\ge1-\cos\gamma,\ a/H<1\). Its height is between \(-R\) and \(g<H-R\). The cone from the full lower hard center circle \((a,-R)\) to the upper hard pole center \((0,H-R)\) therefore contains it. Adding its radius-\(R\) ball preserves inclusion in \(A\).

Let \(Q\) be all radius-\(R\) balls about the reflected upper floor. Each curtain center is on a vertical segment between an upper hard center and its floor endpoint; each compact core is in the convex hull of its boundary. The complete initial parallel body is consequently within \(\operatorname{conv}(A\cup Q)\), independent of any reach claim. The following bounds suffice for all pairs involving \(Q\).

| Center set | Horizontal radius | Height |
| --- | ---: | ---: |
| Reflected upper floor | \(<1.493\) | \(.4700<z<1.411\) |
| Upper hard inward \(R\)-centers | \(<1.493\) | \(.83<z<2.619\) |
| Lower stationary inward \(R\)-centers | \(<.994\) | \(-.472<z\le0\) |

The radial upper bound follows from \(p+p^3/3+2Rp/(1+p^2)\) at the outer disk. The floor heights lie between \(g\) and \(2g+R\). The top heights use the true \(H+p^2v-R(1-p^2)/(1+p^2)\). The lower bounds follow from \(\ell+c+\delta+\tau+(r_s-R)<.994\) and the actual bottom height \(-2g-e+R>-.472\). The largest of the three coarse pair bounds is at most
\[
 \sqrt{2.986^2+2.149^2}+.94<4.62 .
\]
Thus \(Q\) contributes less than the certified diameter of \(A\). There is no repeated inflation by \(4(R-r)\).

At the last quarter turn the two true inward radius-\(R\) centers include \((0,\ell+c,-R)\) and \((0,-X,Z)\), with
\[
 X=q_m-q_m^3/3+2Rq_m/(1+q_m^2),\qquad
 Z=H+q_m^2-R(1-q_m^2)/(1+q_m^2).
\]
The complete parallel body contains both balls. The exact decimal-rational comparison
\((X+\ell+c)^2+(Z+R)^2>(4.6727-2R)^2\) gives \(D_1>4.6727\). The initial and terminal boundaries of these compact bodies have Hausdorff distance \(>.0115268\) modulo every Euclidean rigid motion. Any closed marked continuation retaining the four prescribed material labels inherits the hard inequality
\[
 \delta_{\rm mat}\ge2(.8352)^2=1.39511808>.3(4.649646387697294).
\]
The original [four-label support argument](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md) applies because \(H+r_s+e>2q_m^2\) and its strict endpoint concavity inequality was checked with these exact inputs. The complete new exterior normal balls, the two fan tangential principal curvatures, a marked smooth closed spacetime surface, and a common metric require additional work on this input.

GitHub Actions run **47643025286**, job **146061504491**; artifact **15984404411**, 11548 bytes, SHA-256 `ab1053af276da8c402e19f47f062c2d631db705b1aa11aa84ea89d73cf3ff6ab`. [All new parameters](../computations/r940-positive-curvature-headroom-smaller-rim-and-reflected-floor-20261206.json)

## A changed floor gives the curvature room on every actual piece

For a second explicit input keep all the preceding hard data, and change the floor by
\[
 y(\rho)=y_0(\rho)+.16 S_7((\rho-.55)/.50),\qquad
 f'=y/\sqrt{1-y^2}.
\]
Here \(y_0=f_0'/\sqrt{1+(f_0')^2}\); the integration constant is chosen so \(f=f_0\) for \(\rho\le.55\). The clipped step on \([0,1]\) is \(S_7(t)=35t^4-84t^5+70t^6-20t^7\). The new width is .50. This changes the actual initial surface, including its lower edge and its lower fan.

Every smooth physical piece in the complete construction now has both absolute principal curvatures at most \(1/R\) at all phases, including the interior of each joining fan and both limiting one-sided face curvatures at its seams. The complete initial diameter is still at most 4.649646387697294; the resulting local curvature room relative to \(10/D_0\) exceeds **1.071%**. The offset pieces meet tangentially. The full exterior-ball test across distinct pieces, a global \(C^2\) replacement and a common metric for these new data remain separate.

Where the change is active, \(y\le(a-.55)/(R+r_s)+.16\), so \(d[y/\sqrt{1-y^2}]/dy<1.85\). Integrating the clipped step yields
\[
 0\le f-f_0\le 1.85(.16)(.50)\int_0^{(\rho-.55)/.50}S_7(t)\,dt
\]
with the integral taken as zero for a nonpositive endpoint. Its bound on \(\rho<1.493\) gives \(f<1.617\). The largest distance from a floor ball to an upper hard ball is still bounded by \(\sqrt{2.986^2+2.149^2}+.94<4.62\). The floor self-distance is below \(\sqrt{2.986^2+1.147^2}+.94\) and its distance to the lower hard balls is below \(\sqrt{2.487^2+2.089^2}+.94\); both are below 4.62. Thus the full initial diameter and the terminal two-ball estimates above apply with the new floor.

The actual top and bottom edge curves have horizontal part \(P(u)\) from the rim formula and respective heights \(H+q_m^2\cos2u-RN_z\) and \(f(|P|)\). For an edge with tangent \(V=C'\), every allowed fan normal \(n\) has one curvature \(-1/R\); the other is \(k/(1-Rk)\) with \(k=n\cdot C''/|V|^2\). For an arc from \(n_0\) to the horizontal wall normal \(W\), choose the unit tangent-plane complement \(T\) in the normal plane pointing toward \(W\), and use \(n=n_0\cos\theta+T\sin\theta\). For the scalar product with \(C''\), its maximum is at an endpoint when its derivative at the start is nonpositive or its derivative at the end nonnegative. Otherwise the Euclidean norm of its two normal-plane components gives the upper bound. The full arc is shorter than \(\pi\). Every lower fan normal has nonpositive vertical component. Thus replacing the old \(y_0'\) in \(C''_z\) by the directed lower bound \(-1/(R+r_s)\) in the curved region and 0 in the flat region raises the tested directional product for every lower normal. The added term is the exact derivative of the new clipped step.

The [actual all-angle calculation](../scripts/r940_enclose_the_entire_changed_floor_and_both_real_normal_fans_of_the_smaller_saddle_body.py) restored all 339 previously certified hard rectangles. It made zero new hard-pair evaluations. The complete changed-floor test took 340 terminal rectangles and gives \(h-f>.001603193075316\). The two edge calculations together used 150 one-dimensional angle intervals, normalized length one, and prove
\[
 k_{\rm upper}\le .602179046255,\qquad k_{\rm lower}\le1.059338716791
 <1/(2R)=50/47 .
\]
Both arc families are regular under the finite parallel and their two true curvatures have absolute value at most \(1/R\).

The wall also requires its own curvature bound, since its planar-speed denominator differs from both spatial edge speeds. With \(q_m\) written \(q\) just in this calculation, \(t=\cos 2u\), \(h=2Rq/(1+q^2)\), let \(D=|P'|^2\). Direct expansion of \(P\) and its two derivatives gives
\[
 \frac{P_y'P_x''-P_x'P_y''}{D^{3/2}}
 =\frac{D-J}{D^{3/2}},\qquad
 J=2(q-q^3)(q+q^3-h t)>.48.
\]
The left side is the curvature in the true outward wall normal. For \(D>0\), the right side is at most \(\max_{d>0}(d-.48)/d^{3/2}=5/9<1/(2R)\). The other wall curvature is zero. For the radial floor itself, \(y'<0\) can have magnitude at most \(1/(R+r_s)\), since the added step is increasing; therefore its positive core curvature \(-y'\) gives a positive physical curvature at most \(1/r_s\). Its angular core curvature is \(-y/\rho\le0\), and all negative core curvatures have physical magnitude below \(1/R\) under the outward parallel. The unchanged lower and hard pieces have the bounds above. Rigid rotation of the complete upper piece and the fixed lower region preserve all these estimates through the whole phase interval.

Run **47644239963**, job **146065371784**, zero unresolved boxes. Artifact **15985730974**, 7793 bytes, SHA-256 `ff45ef0a3d729e84c0d66afcf9775428aa9e8d6bdf087075b5c5b80f5ba960f5`. [New moving-body parameters](../computations/r940-new-raised-floor-and-local-fans-on-the-smaller-saddle-20261206.json)
