# A fixed-width terminal part of the changed Hu shoulder below one ppm

For the analytic Hu initial meridian with convex-average parameters \((.4,.065,.65)\), take the whole length \(-.4\le s\le.4\) of the terminal planar face, its complete transverse width .064, and the adjacent .069 of the original material coordinate on **each** adjoining shoulder. There is an explicit \(C^2\) position map of this rectangle. Relative to the same induced initial metric its spectral error is below \(0.786\) ppm. With \(R=.270259\), both focal signs and the two signed ordinary tangent-ball tests for every ordered pair of points in this rectangle are below \(0.881\). Each shoulder has actual transverse arclength greater than .0689978. The tests include a point on each of the opposite shoulders. Contacts with the rest of the closed body and a simultaneous all-time construction are open.

## The position map

Use outward transverse arclength \(r\) on either shoulder. Write \(g=J(r)^2 ds^2+dr^2\). Use the positive symmetric trace \(f(s)\) from the [exact terminal collar](./R940-a-terminal-flat-Hu-face-has-an-exact-positive-width-isometric-shoulder-along-its-entire-straight-edge.md). With \(m=4\), it has \(f(0)=F=.31\alpha,\ f'(0)=0\), where \(\alpha=\sqrt{J^{(10)}(0)/8!}/5\). Its first integral is \(f'^2=\alpha^2[1-(f/F)^{5/2}]\). Choose the explicit height
\[
 H(s,r)=f(s)r^5e^{-5r}.
\]
Set \(q=g-dH^2,\ C=\sqrt{q_{rr}},\ A=q_{sr}/C,\ B=-\sqrt{\det q}/C,\ \nu=\sqrt{1-|dH|_g^2}\). In a planar orthonormal coordinate system write \(e=(\cos\theta,\sin\theta)\) and denote its positive right-angle rotation by \(e^\perp\). Define
\[
 \theta(s,0)=\pi/2,\quad
 \theta_r=\frac{A_r-C_s}{B}
       =\frac{H_s H_{rr}}{J\nu C^2},\qquad
 P(s,r)=(s,0)+\int_0^r C(s,u)e(s,u)\,du,\qquad X=(P,H).
\]
The vertical normal component in the formula for \(q\) stays above .99805. On the seam \(J=1,J'=0\), and all derivatives of \(H\) through second order vanish. The position, both first derivatives and the full second derivative therefore match the plane. Use the two opposite outward orthonormal coordinate systems on the opposite edges of the same flat rectangle. After these Euclidean placements the entire domain has common Cartesian material coordinates \((s,y)\), with \(y\) equal to signed arclength across the original face and both shoulders. The actual initial meridian is symmetric under reflection across the center of the flat face, including the paired shifts by equal amounts to either side. Both adjoining shoulders have the same \(J(r)\).

## A scalar curvature integral bounds the complete metric error

The rows \(U_*=A e+B e^\perp,\ V_*=C e\) have planar Gram \(q\). The actual second row is \(P_r=V_*\). If \(b=(B_r+A\theta_r)/C\), then
\[
 (P_s-U_*)_r=C(\theta_s-b)e^\perp,\qquad
 |b_r-(\theta_r)_s|=|K_q|\sqrt{\det q}.
\]
The second identity is the curvature identity of the orthonormal coframe specified by \(U_*,V_*\). Both differences of first derivatives vanish at the seam. Viewing \(g=q+dH^2\) as a graph in the product of the planar metric \(q\) and the height line gives
\[
 |K_q|\sqrt{\det q}
 =\frac{|\det(\nabla^2_g H)+J J''\nu^2|}{J\nu^3}.
\]
Here \(q\) is a two-dimensional metric and may have curvature. The product sectional curvature on the graph is \(K_q\nu^2\) and the graph second form is \(\nabla_g^2H/\nu\). It follows that
\[
 d(s,r)=\int_0^r(r-u)\frac{|\det(\nabla^2_g H)+JJ''\nu^2|}{J\nu^3}(s,u)\,du
 \quad\Longrightarrow\quad
 |P_s-U_*|\le d,\qquad
 \|g^{-1/2}(X^*e-g)g^{-1/2}\|_{\rm op}
       \le 2d/J+(d/J)^2 .
\]
Indeed \(C\le1\) and the comparison changes only the first column of the full three-dimensional frame, by at most \(d/J\) in a \(g\)-orthonormal frame.

## Full-width focal and ordinary feet

The directed calculation bounds \(\|DP-I\|_{\rm op}\) by \(b_0<.001962964\) and \(\sup_{|u|=1}|D^2X[u,u]|\) by \(M<3.245794\) in the common Cartesian material coordinates. For any ordered pair \(p,q\) in the entire convex rectangle, project the world chord horizontally to get \(|X(q)-X(p)|\ge(1-b_0)|q-p|\). At \(p\) the first-order Taylor term is tangent. Its remainder has length at most \(M|q-p|^2/2\), so both signed foot ratios are at most \(RM/(1-b_0)^2\). The same argument applied to the first and second derivatives bounds both focal signs. The estimate also applies across the two \(C^2\) joins by integrating along the same material segment.

The [outward-rounded calculation](../scripts/r940_certify_the_full_terminal_flat_Hu_face_and_both_adjacent_shoulders_from_a_prescribed_height.js) takes 1,800 original transverse intervals and 160 intervals of \(x=\sqrt{f/F}\in[0,1]\). The identities \(f=Fx^2,\ f'^2=\alpha^2(1-x^5),\ f''=-5\alpha^2x^3/(4F)\) and their derivative enclose all longitudinal locations. The sign of \(f'\) reverses under \(s\mapsto -s\). All scalar defect bounds and all derivative norms are invariant under that reflection. The true initial planar profile, its speed and \(J,J',J''\) use the [convex meridian enclosures](../scripts/r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js). The normalized metric bound is \(7.8575849145\,10^{-7}\), and the bound for every within-rectangle ordinary ratio is \(0.880658989\). For comparison the planar continuation alone already has terminal metric error above four ppm at the outer material station .069.

## The whole opening with the true initial surface on both fixed shoulders

There is also a single continuous opening that begins at the actual convex-average initial surface. It meets the one-ppm requirement on the entire central rectangle and on both adjacent shoulders up to the fixed original transverse coordinate .0589. The common shoulder arclength on each side exceeds .0588984. Both sides of every normal-ball test on this entire moving material set hold with radius .31, giving a ratio below .872 for \(R=.270259\). This all-time result has its own explicitly defined terminal position.

Let \(y\) increase across the full central strip and both shoulders in initial transverse arclength. In this coordinate write the initial plane section as \((x_0(y),z_0(y))\), with \(x_0\le0,\ z_0'>0,\ J=1-kx_0\) and \(k=997/310\). On the central strip \(x_0=0,\ z'_0=1\). Let \(C_t(s)\) be the actual opening directrix, with unit-speed tangent \(T_t\), inward unit normal \(n_t\), and
\[
 \kappa_t(s)=k(1-t)/(1-t+t e^{6s}),\qquad -.4\le s\le.4.
\]
Use its original initial frame. Put \(x_t=(1-t)x_0\), choose \(z_t'=\sqrt{1-x_t'^2}>0\) with the original height at the center, and set
\[
 X_t(s,y)=C_t(s)+x_t(y)n_t(s)+z_t(y)e_z.
\]
At \(t=0\) this gives the actual initial surface. At \(t=1\) it gives a plane. The actual metric is diagonal, with \(G_{yy}=1\) and \(1\le\sqrt{G_{ss}}=1-\kappa_t x_t\le J\). Thus throughout space and time the spectral cost is at most \(\sup(1-J^{-2})<.992\) ppm. The position and both spatial derivatives agree across the two seams.

For the full ordinary tests use the following planar inequality. If a unit-speed arc \(C\) has \(0\le\kappa\le k\) and turns through less than \(\pi\), then for all \(a_1,a_2\le1/k\)
\[
 |C(s_2)+a_2n(s_2)-C(s_1)-a_1n(s_1)|\ge|a_2-a_1|.
\]
To verify this, put \(Q=C+n/k\). For \(s_2>s_1\) its derivative is \((1-\kappa/k)T\), so its chord has nonnegative projection on \(n(s_1)\) and nonpositive projection on \(n(s_2)\). The signs follow directly from the sines of the tangent turning angles. Expanding the squared chord for the two nonnegative offsets \(1/k-a_i\) gives the inequality, including a circular arc where \(Q\) is constant.

Every \(C_t\) has total turn at most \(.8k<\pi\). The meridian \(\beta_t=(x_t,z_t)\) is also a unit-speed arc with nonnegative curvature in one orientation, since \(x_0''=-J''/k\le0\) on both shoulders and \(x_0''=0\) on the flat strip. The sign \(J''\ge0\) follows from the [full-width directed meridian calculation](./R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md#the-changed-initial-shoulder-with-its-original-exponential-face). Its vertical derivative is positive throughout; hence its monotone turning interval has length less than \(\pi\). The same directed computation bounds \(|x_0'|<.000024296\) and \(\kappa_{\beta_t}\le (J''/k)/\sqrt{1-(J'/k)^2}<.003393\) everywhere. Here \(J'\) is the outward arclength derivative on each shoulder, and all absolute bounds are unchanged after reflection.

With \(R_*=.31<1/k\), the center of either tangent ball at \((s_1,y_1)\) has horizontal offset \(a_1=x_t(y_1)\pm R_* z_t'(y_1)\) and height \(z_t(y_1)\mp R_*x_t'(y_1)\). At a second arbitrary point put \(a_2=x_t(y_2)\). Both offsets satisfy the planar inequality. It bounds the world distance from the ball center to that second point below by the planar distance from \(\beta_t(y_1)\pm R_*(z_t',-x_t')(y_1)\) to \(\beta_t(y_2)\). Apply the inequality on the meridian itself with offsets \(\pm R_*,0\), choosing the orientation of the inward normal consistently. The result is at least \(R_*\) for both signs. It includes all pairs across the two shoulders and across the central face. Infinitesimal limits give both focal signs.

The [same certificate](../scripts/r940_certify_the_full_terminal_flat_Hu_face_and_both_adjacent_shoulders_from_a_prescribed_height.js) encloses the actual initial section on 1,800 transverse cells. Its 1-ppm bound is \(9.9172428792\,10^{-7}\), and \(R/R_*<0.871803226\). The test concerns the displayed moving domain. Its contact with the exterior of that domain is still required in any closed completion.

### Continuous attachment to the explicit terminal shoulder

On that same fixed .0589 material width, the moving strip can reach the explicit terminal position from the first part. Carry out the original opening on the first half of time and then set \(H_\lambda=\lambda H\), \(0\le\lambda\le1\), rebuilding both components of \(P\) by the displayed integrals. At \(\lambda=0\) these integrals give the plane reached by the opening. The true initial surface, the nonconstant opening and the curved terminal shoulders therefore belong to a single continuous movie on the common material strip.

In the curvature integral the numerator before taking its absolute value is
\[
 JJ''+\lambda^2\{\det\nabla^2_g H-JJ''|dH|_g^2\}.
\]
Its magnitude is bounded on each full cell by the greater of the two endpoint magnitudes. All denominators are bounded with the whole interval \(\lambda\in[0,1]\). The longitudinal derivatives used for the focal and chord estimates include this same amplitude. The directed test uses 800 transverse cells and 32 trace intervals and covers all amplitudes in one pass. It gives spectral error \(<.997\) ppm and ordered-contact ratio \(<.591\) on the second half of time. Combined with the actual opening, the full movie has spectral error \(<.997\) ppm and every within-strip signed ratio \(<.872\) for the stated \(R\). The wider .069 terminal region has its separate final-time certificate above.

## Fitting the exterior of the protected terminal strip

Install the terminal chart by its true position and six material jets on both shoulders up to .069, preserving the original registration. To attach it to the seventeen attained exterior frames, compress the displacement argument outside the protected region by `x ↦ .069+.085 tanh((x−.069)/.085)`, and multiply by the quintic cutoff which reaches zero with two derivatives at .44. An additional 120 independent Cartesian Bernstein coefficients have zero two-jet at both .069 and .62. The nonlinear search retained 19 successive steps on its working grid after three least-squares updates.

The independent final-time check used the same 191 transverse stations and 19 longitudinal stations for both worlds. It evaluated the complete three-entry relative spectrum, both focal signs and 13,166,012 ordered foot pairs per world.

| Terminal world | Relative spectral error | Focal ratio | Ordinary foot ratio |
|---|---:|---:|---:|
| Compressed transition | .5692384567 | 2.054638061 | 2.044145151 |
| With 120 physical coefficients | .4000185968 | 1.261525940 | 1.214167796 |

The final focal hotspot moved to longitudinal coordinate .355556 and transverse coordinate 2.050571. Its value exceeds the desired unit bound. The correction vanishes on the previously certified terminal strip. [Physical maps and six-jet evaluator](../scripts/r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js) · [Full control arrays and independent comparisons](../computations/20261212-hu-terminal-projection-joins-and-physical-responses.json)
