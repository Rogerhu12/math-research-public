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
