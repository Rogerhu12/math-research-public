# Transporting a complete, changing generator across a second curved region with the same metric

A Bianchi patch whose moving planar generators are in perpendicular planes has a distinguished ambient direction on every genuinely deforming curved generating edge. This imposes a global restriction on coordinate-edge tilings. A profile-affine continuation changes that direction while keeping an entire material curve and one common metric. Classical sources are [Nassar, Theorem 4](https://doi.org/10.2140/memocs.2024.12.1) for the translation family, [Izmestiev, Rasoulzadeh and Tervooren](https://doi.org/10.1016/j.comgeo.2024.102104) for T-surfaces, and [Sharifmoghaddam, Maleczek and Nawratil](https://doi.org/10.1016/j.mechrescom.2023.104151) for tubular assemblies. Their tube constructions require a separate check of smooth turning and of the second period before they could close the material in the present question.

## A curved coordinate edge determines the ambient scaling axis

At two phases the tangent to the same material planar generator, in its actual plane in either world, has the form \(H_i\sqrt{1-c_i^2 q^2}+Z_i c_iq\) with \(H_i,Z_i\) orthonormal, \(c_i>0,\ c_1\ne c_2\), and \(q\) nonconstant on the edge. The only nonzero covector in each of the two planes whose evaluations on the paired unit tangent fields differ by one constant factor has direction \(Z_i\) in that plane. Indeed the difference is \(a\sqrt{1-c_1^2q^2}-b\sqrt{1-c_2^2q^2}+cq\). It vanishes on an open interval of \(q\) values, so analytic continuation to zero followed by the constant and quadratic coefficients gives \(a=b=0\). The conclusion permits reversing the common material coordinate, interchanging the two generator families, and using a reciprocal amplitude. A common arclength parameter exists on the matched arc.

Suppose finitely many regular Bianchi rectangles or finite coordinate polygons cover an immersed surface, all gluing edges being generating arcs, and the marked seams have these same two phases. Take an interior working phase at which both generators have strictly positive horizontal speed in all charts under consideration. A shared genuinely deforming bent coordinate edge fixes its true plane and, by the preceding two-phase argument, its preferred vertical line in both worlds. Applying the argument between the reference and the working phase supplies the same line there. The other generator plane, perpendicular to this plane and containing this line, is fixed as well. Within the component of charts reached across such edges there are therefore common mutually orthogonal unoriented horizontal axes \(H_x,H_y\) at the working phase, even if local names of the families interchange.

Start from a bent \(B\)-arc with nonzero curvature on an open subarc. Pick a level \(Y_0\) of the ambient \(H_y\) coordinate in its image avoiding the finitely many vertices and levels of edges parallel to the \(x\)-coordinate lines. Within a chart the locus \(Y=Y_0\) is an \(A\)-generator, strictly monotone in ambient \(X\). Follow it toward increasing \(X\). Its next exit must be a \(B\)-edge, where the same \(B\)-profile at \(Y_0\) remains actually bent, since it is a translate of the entering profile. A genuine Bianchi amplitude change alters its actual curvature, by the strictly varying factor \(c/\sqrt{1-c^2q^2}\) wherever \(q'\ne0\); hence the opposite chart cannot have made that whole edge rigid. It belongs to the same propagated component. At the seam both tangent planes agree and have nonzero projected area, so the increasing continuation exists. Each of the finitely many possible edges has at most one crossing of \(Y=Y_0\), and increasing \(X\) prevents a repeated crossing. On a compact boundaryless surface this is impossible. This argument permits other groups attached to straight seams. It requires that each traversed interface be an actual generator edge and that a regular interior phase with the stated nonzero horizontal components be used. Arbitrary seam curves and other flexible surface families remain separate possibilities.

## Exact transport of the whole changing profile

Use the [mixed-to-flat donor](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md) with \(f(y)=\int_0^yq,\ b_\lambda'(y)=\sqrt{1-q(y)^2/\lambda^2}, b_\lambda(0)=0\). Choose scalar controls \(G(x),v(x)\) and a primitive \(C'=2vG\) so that \(t+C-G^2>0\), \(t=\lambda^{-2}\), and \(1+vf>0\). In the \(xz\) plane take \(\xi=\rho e(\theta),\ \rho=\sqrt{t+C}\) and
\[
 \gamma'=(G/\rho)e+\sqrt{1-G^2/\rho^2}\,e_\perp,\qquad
 \theta'=v\sqrt{t+C-G^2}/(t+C).
\]
The oriented choice of \(e_\perp\) is fixed by the incoming tangent. Direct differentiation gives \(\xi'=v\gamma'\). Then
\[
 Y=\gamma(x)+f(y)\xi(x)+b_\lambda(y)e_y,\qquad
 I=(1+vf)^2 dx^2+2(1+vf)Gq\,dxdy+(1+Cq^2)dy^2 .
\]
On an incoming open collar take \(v=0,\ C=0,\ G=p(x),\ \xi=e_z/\lambda\) for the true stored donor. There is then literal agreement throughout that collar, in both derivatives and position. A segment with \(C=0,\ v=0\) again at its exit transports the complete \(B_\lambda\) arc, without approximation, by an \(xz\)-plane rigid motion. The outgoing common scaling axis is rotated through \(\int v\sqrt{t+C-G^2}/(t+C)\,dx\). All full-curve placements must use the simultaneous translational part \(\int\gamma'\,dx\). Matching three position coordinates or fitting the angle at selected phases cannot replace this requirement.

In oriented Frenet variables \(T=\gamma'\), choose the sign of \(n\) so \(m=\xi\cdot n=\sqrt{t+C-G^2}>0\), hence \(\xi=GT+mn\). One obtains \(\kappa=(G'-v)/m,\ m'=-G\kappa\). In particular a single such corridor with bounded regular material controls cannot turn a starting horizontal limiting tangent into a perpendicular fixed limiting tangent at every \(\lambda\): all its total angular increments are real analytic for large \(t\) and tend to zero as \(t\to\infty\). A transfer asserted on a phase interval continues to that limit if the same radicands remain positive on the connecting ray. This also prohibits a single such regular planar trajectory from making a nonzero closed turning number at every phase. It leaves genuine multi-axis assemblies, singular transitions, non-coordinate cuts and independent material corridors to be checked on their own terms.

## A real Neumann seam and a positive-width turning cell

At the right donor end put \(G_*=p(3.2)\), \(\bar X>3.22+\sup|G_* f|\), and let \(T_\lambda=A_\lambda'(\bar X)\). On the actual constant-\(p\) band, \(T_\lambda\cdot B_\lambda(y)=G_* f(y)\). Consequently the fixed material curve \(x=\bar X-G_*f(y)\) lies exactly in the plane through \(A_\lambda(\bar X)\) perpendicular to \(T_\lambda\). The material collar coordinate \(\sigma=x-\bar X+G_*f(y)\) gives
\[
 F=A_\lambda(\bar X)+\sigma T_\lambda
       + m_\lambda f(y)n_\lambda +b_\lambda(y)e_y,\qquad
 m_\lambda=\sqrt{\lambda^{-2}-G_*^2}.
\]
Here \(n_\lambda=(-\lambda G_*,0,\sqrt{1-\lambda^2G_*^2})\). Thus the complete bent material curve can be reflected at \(\sigma=0\) with no two-jet discrepancy. It can instead enter a true positive-width turning cell: specify \(a(\sigma)\) zero on the incoming collar, let the signed curvature of \(\gamma_\lambda\) be \(a(\sigma)m_1/m_\lambda\), and carry \(n_\lambda\) as its oriented plane normal. The two coordinates of the continuation are
\[
 Y=\gamma_\lambda(\sigma)+m_\lambda f(y)n_\lambda(\sigma)+b_\lambda(y)e_y,\quad
 I=(1-m_1 a f)^2d\sigma^2+(1-G_*^2q^2)dy^2.
\]
This has exactly one metric even when the initial and final turning angles are widely different. Its coordinate lines are principal. With the inward normal and \(b'=b_\lambda'(y),\ w=\sqrt{1-G_*^2q^2}\), its two curvatures are
\[
 {m_1a\,b'\over m_\lambda(1-m_1af)w},\qquad
 {m_\lambda q'\over b' w^3}.
\]
For \(0\le a\le.98, |y|\le1\) the absolute curvatures are below .983 and .205 respectively, directly from \(m_1=\operatorname{sech}(.99\cdot3.2)<.085\), \(m_\lambda\ge m_1\), \(|q|<.00341,\ |q'|\le.004\) and \(f(y)<.00341\). For a constant piece \(a=.98\), the initial interior unit centers follow circles of small residual radius near \(1/.98-1\), while the true terminal material bend rate is less than .00168. These are pointwise geometry and exact-metric assertions on the new curved piece. A completed shell must still check its other seams, all nonlocal pairs and the global diameter.
