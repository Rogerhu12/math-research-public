# A deep material core and a second exact disk for the hairpin return

The [radius-\(3.64\) flat disk on the thick hairpin](R940-turning-a-flat-disk-across-a-deep-bend-forces-both-displacements-under-every-isometric-return.md) imposes both a depth and an area requirement on its return. The same closed geometric carrier already contains a second exact flat material disk of area \(>87.1\), leaving a single annulus to join. The carrier's original annulus changes the total physical area by too much for the fixed-metric test, regardless of its material assignment.

### A point at intrinsic distance exceeding 4.22 from the entire rim

Use material coordinates \((p,q)\) on the given disk \(D_a\), \(a=3.64\). In two endpoint worlds of any exact closed extension let
\[
                    F=(y_{\rm final},y_{\rm initial}):M\longrightarrow\mathbb R^2 .
\]
Each component is the physical projection onto the unit straight-ruling direction in its own pose. Thus \(F=(p,q)\) on \(D_a\). On the return there is a point \(m\) with \(F(m)=0\). Otherwise its boundary map about zero would have both winding number one and zero; equivalently, the signed degree of the entire compact closed material surface in the plane is zero. A compact embedded closed surface in three-space is orientable.

A shortest material path from \(m\) to the rim, traversed from the rim, begins in its outward radial direction by the first variation of length. The metric coming from a \(C^2\) embedding is \(C^1\); the minimizing curve satisfies the geodesic Euler equation with continuous coefficients, including the free endpoint transversality. It lies in the return up to its endpoint. At its starting angle \(\phi\), choose the larger of \(|\cos\phi|,|\sin\phi|\), call it \(c\), and choose the sign of the corresponding world coordinate. The starting height is \(ac\), and its outward unit velocity has height component \(+c\). The final height is zero. A unit-speed space image of this common geodesic has curvature \(\le1/R\), where we may take \(R=1\). By spherical distance between velocity directions, its height derivative at elapsed length \(s\) is at least \(\cos(\arccos c+s/R)\) until \(T=R(\pi/2+\arcsin c)\), and is at least \(-1\) thereafter. At any time up to \(T\), the height drop can be at most \(R\sqrt{1-c^2}\). This is less than \(ac\). Integrating the lower bound to the endpoint gives
\[
 \operatorname{dist}_g(m,\partial D_a)
 \ \ge\ ac+R\left(\frac\pi2+\arcsin c-\sqrt{1-c^2}\right)
 \ \ge\frac a{\sqrt2}+R\left(\frac{3\pi}{4}-\frac1{\sqrt2}\right)>4.2229 .
\]
The material distance from the center of the given disk to this same point exceeds \(7.8629\), since any such path has to reach the rim.

### Area required of an arbitrary common return

From every rim point follow the radial material geodesic outward. In each endpoint world estimate its two coordinate changes using the same unit-velocity angle bound, including the initial signs. For \(0\le s\le \pi R/2\),
\[
 F(\gamma_\phi(s))\cdot n_\phi
 \ge a+R\{\sin(s/R)-|\sin(2\phi)|(1-\cos(s/R))\},
 \qquad n_\phi=(\cos\phi,\sin\phi).
\]
This follows component by component from the lower bound \(c\cos(s/R)-\sqrt{1-c^2}\sin(s/R)\) for the signed velocity projection of initial value \(c\ge0\). At \(s=R\arctan(1/d)\), \(d=|\sin2\phi|\), use \(s=\pi R/2\) at \(d=0\). The resulting lower bound is \(h_*(\phi)=a+R(\sqrt{1+d^2}-d)\).

For any convex body \(Q\) containing the original disk with support function \(h_Q\le h_*\), this construction places its interior in the image of \(F\). With a smooth material metric, the outgoing terminal loop has winding one about each \(y\in\operatorname{int}Q\): its difference from \(y\) has positive dot product with \(n_\phi\) for every \(\phi\). This loop is contractible as a loop in \(M\), by the outgoing homotopy to the original rim and then its given material disk. Thus \(y\) is attained. Geodesic self-intersections do not affect the argument. For a \(C^1\) material metric, choose smooth metrics converging in \(C^1\). Use their unit-speed continuations from the same outward vectors after normalization. Their tangential acceleration for the true metric is uniformly \(o(1)\), by uniform convergence of the connections, and their true speeds are \(1+o(1)\). Their ambient unit tangents in both worlds therefore turn at rate at most \(1/R+o(1)\). All time intervals here are bounded. On every compact subset of \(\operatorname{int}Q\) the strict separation in the loop argument persists. This proves the same coverage without requiring uniqueness of a geodesic for a merely \(C^1\) metric.

At regular values in \(Q\) there must be at least two preimages, since the total signed degree of \(F\) is zero. Also
\[
      1-|\operatorname{Jac}_g F|
           \ \ge\ 1-\tfrac12(|\nabla y_{\rm initial}|^2+|\nabla y_{\rm final}|^2)
           =\tfrac12\{(N_{\rm initial}\cdot e_y)^2+(N_{\rm final}\cdot e_y)^2\}.
\]
Each of the two Gauss maps covers almost every direction at an outward support foot with positive Gaussian curvature. Exclude the critical values by the area formula; a support foot then has definite second form. Its signed degree is \(1-g\) for genus \(g\), so the unsigned multiplicity in such a direction is at least \(1+g\). Using \(|K|\le1/R^2\) yields \(\int_M (N\cdot e_y)^2 dA\ge (1+g)4\pi R^2/3\). The last two estimates use the same material area measure because the two immersions are isometric. Consequently
\[
                     A(M)\ge 2\,|Q|+(1+g)4\pi R^2/3 .               \tag{1}
\]

Take \(R=1\), \(B=(1-1/\sqrt2)/4\), \(A_*=a+\sqrt2-1+B\), and \(h_Q=A_*+B\cos4\phi\). This is a genuine convex support since \(h_Q+h_Q''>0\). Convexity of \(d\mapsto\sqrt{1+d^2}-d\) and the tangent at \(d=1\), followed by \(1-d\ge(1-d^2)/2\), give \(h_Q\le h_*\). Its area is \(\pi(A_*^2-15B^2/2)\). Thus on a sphere the total area is \(>110.9748\), and the return area is \(>69.3499\) after subtracting \(\pi a^2\). Each further handle adds \(4\pi/3\) to (1). These are necessary lower bounds; the depth conclusion concerns an actual single material point throughout the two worlds.

### A second complete flat patch on the actual carrier

Use the notation of the hairpin construction, with offset radius \(r=1.006\), developed front patch radius \(A=3.67\), and \(u\in[1.018,1.019]\). On the back copy of its center sheet the longitudinal world coordinate is \(\gamma(s)-r n(s)\). Its true arclength is
\[
                     z=s+r\omega(s)=x+2r\omega(s),\qquad x=s-r\omega(s).
\]
The back sheet is exactly flat in \((z,y)\). In the zero-smoothing limit its planar development has horizontal sections
\[
      |z|\le X+2r\min(X/u,\pi/2),\qquad X=\sqrt{A^2-y^2}.
\]
These domains are convex, nested as \(u\) increases and smooth away from the two turning transitions. At the largest \(u\) their area is
\[
      \pi A^2+4r\int_{-\pi/2}^{\pi/2}\sqrt{A^2-u^2w^2}\,dw >87.15 .
\]
For a direct lower bound, \(\sqrt{1-z}\ge1-z/1.89\) on \(0\le z\le(1.019\pi/(2A))^2\). Integrate using \(\int_{-\pi/2}^{\pi/2}w^2dw=\pi^3/12\).

Take a fixed smooth convex material disk of area \(>87.1\) compactly inside this last development, by a small inner dilation and smooth convex approximation. All the smoothed families still contain that disk with an open collar for a sufficiently small single turn smoothing, by uniform convergence of the section boundaries on the compact family. The distance-level smoothing of the carrier can be arranged to leave both this compact back patch and the original front disk exact: use disjoint cutoffs, each with its transition inside the corresponding regular distance chart. The same previous \(C^1\) convergence and Hessian margins prove the full tube. Register the back by \((z,y)\), independently of the given rotation on the front. Over short time intervals the two smooth true charts can be imposed simultaneously as in the original registration proof, keeping their disjoint closed collars. Their complement in the sphere is an annulus. This gives a real thick closed carrier with **two** isometric flat material disks of combined area \(>128.72\), including all the original front labels. The two exterior witness labels chosen in the original carrier proof lie on the rounded rim, away from both fixed disks. Their original endpoint prescription is still achievable by a two-point isotopy in the connected open annulus; the physical images and their unmarked witness are unchanged. The statement that any exact closed extension of the front has the required displacements continues to apply. A common metric on the remaining annulus has yet to be constructed.

### The original return changes its total area

For the unrounded level surface the exact area is
\[
                   A_\Sigma=2\,\operatorname{area}(S)
                             +\pi r\,\operatorname{per}(\partial S)
                             +4\pi r^2 .
\]
Indeed the two sheet offsets give twice the area after the opposite mean terms cancel; the center has \(K=0\). On the edge semicircle the longitudinal factor is \(1+r(\kappa_g\sin\theta+\kappa_n\cos\theta)\) in center-boundary arclength, with the normal curvature sign chosen for the frame. Torsion contributes only in the angular tangent and cancels in the area element. The normal curvature term integrates out, and the outward turning convention for the planar development gives \(\int\kappa_g=2\pi\). Regularity up to offsets \(r\) keeps the longitudinal factor positive.

At zero turn smoothing the center development has half-width \(X+r\min(X/u,\pi/2)\). Its perimeter is nonincreasing with \(u\) by inclusion of convex planar bodies. Its area is \(\pi A^2+2r\int_{-\pi/2}^{\pi/2}\sqrt{A^2-u^2w^2}\,dw\), whose negative derivative is at least \(ru\pi^3/(6A)>1.44\). The original two endpoint surface areas consequently differ by \(>.00288\). Uniformly their upper bound is
\[
       2\pi A^2+4\pi r A+2\pi^2 r(A+\pi r/2)+4\pi r^2<248 .
\]
For the center perimeter bound its development is contained in the radius-\(A+\pi r/2\) disk and is convex. Turn smoothing gives convergent areas and perimeters (the smooth center domains are convex), and the smooth distance levels converge in \(C^1\). Make both smoothings small enough to preserve an area difference \(>.00285\) and area upper bound \(<249\) along with the two exact compact disks. For every static comparison metric, under any registration the relative Loewner error \(e\) of these two full worlds must satisfy
\[
       e\ge \frac{|A_\Sigma(0)-A_\Sigma(1)|}{A_\Sigma(0)+A_\Sigma(1)}
              >5.72\times 10^{-6}.
\]
The area test applies to these actual choices of the original tube carriers; it does not price a redesigned joining annulus.