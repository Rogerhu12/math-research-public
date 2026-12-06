# A positively curved disk unfolds by a large finite amount on one metric, with the material fixed

Let \(x^2+y^2\le S^2,\ S=3.2,\ l=.02,\ k=.99,\ \epsilon=.004,\ \beta=.3\). There is a finite family \(F_\lambda\), \(l\le\lambda\le1\), of smooth embeddings with one common nonrotational metric of strictly positive Gaussian curvature. Four marks on the disk and its horizontal reflection move by more than 2.98213 modulo all Euclidean isometries as \(\lambda\) goes from 1 to .02. There is no time-dependent material change or ambient rotation. The two disks and a separate fixed vertical cylinder, with both signs of the unit normal, satisfy all hard point and ball comparisons throughout the motion. Their required initial interior-ball convex hull has diameter below 9.912. Any full closed extension preserving the strict initial-diameter budget and these caps has a genuinely noncongruent endpoint in every sufficiently short terminal open interval. The remaining object to construct is a compatible annulus to the receiver.

## Explicit common metric and full two-jets

Write \(p=\tanh(kx),\ q=(\epsilon/\beta)\tanh(\beta y),\ Q=\epsilon/\beta=1/75\). Use primitives vanishing at the coordinate axes and put
\[
 F_\lambda(x,y)=A_\lambda(x)+B_\lambda(y),\qquad
 A'_\lambda=(a,0,\lambda p),\quad B'_\lambda=(0,b,q/\lambda),
 \quad a=\sqrt{1-\lambda^2p^2},\quad b=\sqrt{1-q^2/\lambda^2}.
\]
Each primitive is a planar curve parametrized by arclength. In particular
\[
 g=dx^2+2pq\,dx\,dy+dy^2,\qquad
 W=\sqrt{1-p^2q^2},\qquad N={(-\lambda p b,-a q/\lambda,ab)\over W}.
\]
Here \(N\) points toward the designated interior. With this choice
\[
 II_{xx}={b\lambda p'\over Wa},\quad II_{xy}=0,\quad
 II_{yy}={a q'\over W\lambda b},\qquad K={p'q'\over(1-p^2q^2)^2}.
\]
The material coordinates, \(g\), and the whole scalar curvature field stay fixed throughout the motion. The finite change affects the actual second form already at the disk's center. The global coordinate primitives involve only elementary functions. For vertical speed \(v\tanh(jx)\), the horizontal primitive is
\[
 j^{-1}\left[B\,\mathrm{arsinh}(B\sinh(jx))+
 v\arctan\left({v\sinh(jx)\over\sqrt{1+B^2\sinh^2(jx)}}\right)\right],
 \qquad B=\sqrt{1-v^2}.
\]
The vertical primitive is \((v/j)\log\cosh(jx)\).

Both principal curvatures stay positive on the original disk. On the complete generating graphs, divide the diagonal quadratic form \(II\) by the lower bound \(g\ge(1-|p|Q)I\). For its first term use
\[
 {\sqrt{1-p^2}\over 1-Q|p|}\le {1\over\sqrt{1-Q^2}}.
\]
This gives \(\lambda_{\max}(g^{-1}II)\le k/(1-Q^2)<.991\), since the other diagonal quotient is at most \(\epsilon/[l\sqrt{1-(Q/l)^2}\sqrt{1-Q^2}(1-Q)]<.28\). On the original disk a common lower bound for all normal curvatures is
\[
 {\min\{l\,k\,\mathrm{sech}^2(kS)\sqrt{1-(Q/l)^2},
 \ \mathrm{sech}(kS)\epsilon\,\mathrm{sech}^2(\beta S)\}\over1+Q}
 >.000102.
\]
In particular, there are no characteristic directions anywhere on its material mouth, in any phase. The entire disk has \(K>.0000124\).

The formula for each primitive, its first two derivatives, and the polar transformation for both reflected six-jets are in the [field evaluator](../scripts/r940_evaluate_the_material_six_jets_of_the_large_positive_translation_disks_and_both_exact_hard_interfaces.py), source 833dab17217ba9854b0223b228e68070a4da0538. The function \(\texttt{polar}(S,u,\lambda)\) gives the full mouth with increasing material radius pointing out toward the free joining annulus. The six vectors are ordered \(F,F_\rho,F_u,F_{\rho\rho},F_{\rho u},F_{uu}\), followed by the physical outward normal \(-N\). At the separate receiver its top is \(\texttt{cylinder}(-.20,u)\), radial material direction downward, angular material direction clockwise in the view from above.

## Why the unit normal strips are globally single

For a positive disk one can use the convex graph beyond its boundary. A more general proof also covers the explicit mixed-sign extension described below. Before extending to the whole plane, smoothly cap the arguments \(x,y\) of the two hyperbolic tangents outside the required compact domain by bounded functions equal to the original arguments there and having absolute derivative at most one. Then \(a,b\) have strictly positive lower bounds, the horizontal projection of the entire generating surface is a proper diffeomorphism, and the same bound \(\|S_F\|<.991\) holds with either sign of the derivatives. For signed normal displacement \(|t|<1/.991\), projection of the offset surface is still a proper local diffeomorphism. Indeed its differential is the original horizontal projection restricted to the original tangent plane composed with \(I-tS_F\), and it differs in position by at most \(|t|\) from the original proper horizontal map. As the horizontal plane is simply connected, it is a global diffeomorphism. At a fixed horizontal coordinate the derivative of the offset graph height with respect to \(t\) is \(1/N_z>0\). Thus all the projected graphs are strictly ordered and each signed normal fiber is unique. Completeness and properness yield a nearest point, and a minimizing segment terminates normally. The whole graph therefore has reach at least \(1/.991\). Restricting its point and ball comparisons to any of the compact hard patches proves both ordinary and opposite unit-ball inequalities including their edges. In the opposite comparison one can equivalently use the global one-Lipschitz signed distance of the separating graph.

Choose the argument caps to preserve the signs of \(x,y\), so both vertical primitives have minimum zero. Since the whole graph bounds its epigraph, the inside unit ball tangent at any hard point has center height at least one. The exterior center has height at least minus one. Reflect the disk across \(z=h=-1.015\). The two upper and lower pieces have bare separation at least 2.03, both ordinary distances at least 1.03, and opposite-center distances at least 2.03.

## The fixed receiver, its cross comparisons and the initial diameter

The separate receiver is the radius \(a_0=1.15\) vertical round cylinder with horizontal center \((d,0)=(6.25,0)\) and \(|z-h|\le L=.20\). Its normal points away from the cylinder axis. First price the straight-generatrix comparison obtained by setting \(q=0\). For each \(\lambda,x\), let \(X=A_x,\ Z=A_z,\ p_1=\lambda p,\ c_1=\sqrt{1-p_1^2}\). Signs \(j=0,\pm1\) on the disk increase toward the inside, while \(i=0,\pm1\) on the cylinder increase toward the outside. All points with the same \(x\), all cylinder azimuths and all its heights are included with the squared lower bound
\[
 [d-a_0-i-(X-jp_1)]^2+
    \max(0,|Z+jc_1-h|-L)^2 .
\]
The horizontal bracket stays positive on every accepted enclosure. The \(y\) displacement increases the projected radial distance from the offset axis; the reflection \(x\mapsto-x\) is accounted for by \(X-jp_1\ge0\) when \(x\ge0\). For the last fact \(X'=\sqrt{1-p_1^2}\), and \(p_1'/X'\le k<1\). Thus the one sided interval \(x\in[0,S]\) suffices.

The joint Arb calculation covered the whole \((\arccos\lambda,x)\) rectangle by 82 accepted dyadic rectangles of exact total normalized area one, maximum depth seven, with no unresolved cell. After subtracting the required bare distance 2, ordinary distance 1 or opposite distance 2, respectively, its smallest strict margin exceeded .05534172. It also proved the straight-generatrix hard-hard diameter below 9.58 and the disk-to-receiver interior-ball diameter below 9.883678.

For the indicated nonzero \(q\) the estimates are sharper if the sign of the height change is used. Since the plane \(B\)-curve has nonnegative curvature at most \(\epsilon/l<1\), its height satisfies \(B_z(y)\ge1-b(y)\); differentiate \(B_z+b\) on \(y\ge0\) to see this directly. Also \(b\le b/W\le1\). For every \(j\) the perturbed signed height is consequently at least \(Z+jc_1\). All these heights exceed \(h-L\), on which interval distance to \([h-L,h+L]\) is nondecreasing. The horizontal signed \(x\) error costs at most
\[
 \lambda\left(1-\sqrt{1-Q^2/\lambda^2}\right)
 \le l-\sqrt{l^2-Q^2}<.005093 .
\]
The actual \(y\) coordinate of a signed point can only further increase its horizontal radius about \((d,0)\). All seven margins therefore exceed .05024, for the reflected disk as well.

At initial time set \(q_S=Q\tanh(\beta S)\). The total position-and-unit-normal change from the already priced comparison graph is at most
\[
 S q_S^2+{\epsilon\over\beta^2}\log\cosh(\beta S)+{q_S\over\sqrt{1-q_S^2}}<.028180 .
\]
The angular normal difference follows by writing \(N=(b/W)N_0-(a q/W)e_y\); its angular deviation from \(N_0\) is at most the displayed tangent bound. Thus the total forced interior-ball convex-hull diameter is less than
\(\max(9.58+2(.028180),\,9.883678+.028180,\,2.5)<9.912\). This bound concerns the prescribed pieces. An arbitrary connector would require its own diameter proof.

## All within-disk material short chords

Let \(\Delta=(s_x,s_y)\) be the difference in the two Cartesian material labels. The straight material segment stays on the disk. Its spatial curvature at unit arclength is at most .991: bound its acceleration by \(|A''|s_x^2+|B''|s_y^2\) and its speed squared below by \((1-Q|p|)(s_x^2+s_y^2)\). The same estimates as above give \(|A''|\le k\sqrt{1-p^2}\) and \(|B''|\le\epsilon/l\). If its actual length \(l_*\le\pi\), comparison by arc turning gives a bare chord at least \(2\sin(l_*/2)\).

If \(l_*\ge\pi\), then \(|\Delta|\ge\pi/\sqrt{1+Q}\). Each planar generator on the original disk has monotonic tangent turning of total range less than \(\pi\) and curvature at most \(k\). A piece of such a generator of length \(w\) has chord at least \(g_k(w)=2k^{-1}\sin(\min(kw,\pi)/2)\). To verify this, project the chord onto the direction halfway between its two extreme tangents. If the actual turning angle is \(T\), the projection is at least \(2\sin(T/2)/k+(w-T/k)\cos(T/2)\), minimized at \(T=\min(kw,\pi)\). The vertical fraction of an \(A\)-chord is at most \(\lambda\) and that of a \(B\)-chord is at most \(Q/\lambda\), by their tangent cones. Their cross term then yields
\[
 |\Delta F|^2\ge(1-Q)(g_k(|s_x|)^2+g_k(|s_y|)^2)
 \ge(1-Q)g_k(|\Delta|)^2>2^2 .
\]
The second step uses concavity in \(v\) of \(g_k(\sqrt v)^2\) and its zero initial value. The last lower bound on length is greater than 2.006. These comparisons account for every pair in the original positive disk throughout its motion, without appealing to a hypothetical shorter path outside its boundary.

## Four unchanged labels and unmarked shape

Take \((x,y)=(\pm S,0)\) on each disk and center at \((0,0,h)\). Let \((X_i,Z_i)\) be the true \((A_x,A_z)\) at \(S\) for the initial and final values of \(\lambda\). These four material points have independent signs in \((\pm X_i,0,\pm(Z_i-h))\). The cross-covariance of the initial and terminal quadruples is positive diagonal in the \(xz\) plane and their centroids are zero. Optimal orthogonal Procrustes alignment and translation therefore attain the least mean squared error at the identity. The four errors there are equal, giving the exact full-Euclidean-group supremum error
\[
 \sqrt{(X_1-X_0)^2+(Z_1-Z_0)^2}>2.9821382>0.3(9.912).
\]
These material coordinates are never moved. Their actual supporting spatial curves straighten as \(\lambda\) decreases, while the second family of generating curves bends.

Since \(p' = k(1-p^2)\), the logarithmic \(x\)-derivative of \(K\) equals \(-2kp[1-2(1-p^2)q^2/(1-p^2q^2)]\), with strictly positive bracket. The \(y\)-derivative has the same sign property with \(Q\tanh(\beta y)\); the bracket is \(1-2p^2 Q^2(1-\tanh^2(\beta y))/(1-p^2q^2)>0\). Thus \((0,0)\) is the only intrinsic local curvature maximum on the interior. It lies at material distance at least \(S\sqrt{1-Q}\) from the rim. In a fixed complete embedded initial image, the centers of all possible isometric open copies of this disk are separated by that distance unless they coincide: a shorter route cannot leave the first copy, and the second curvature maximum cannot lie elsewhere inside it. Compactness leaves only finitely many centers. At a copy's center the two principal curvatures in absolute value are \(\{k\lambda,\epsilon/\lambda\}\). Each fixed center in the initial image allows at most two \(\lambda\)'s with that unordered pair. Thus all but finitely many phases are noncongruent to any one fixed initial image of a closed completion. This yields a genuinely positive unmarked Hausdorff quotient at an endpoint in the strict marked-amplitude interval, conditionally on such a completion.

## Historical source

The finite flexibility of translation surfaces with planar generators in perpendicular planes is Bianchi’s construction. Nassar gives the modern statement and the two reciprocal vertical tangent scalings in Theorem 4 and its proof. The present quantitative choice supplies one thick positive-curvature disk, four unchanged material labels, and a simultaneous compared hard receiver. [H. Nassar, *Isometric deformations of surfaces of translation*, Mathematics and Mechanics of Complex Systems 12 (2024), Theorem 4](https://doi.org/10.2140/memocs.2024.12.1).

## Reproducibility

The directed primary calculation is [the scalar area certificate](../scripts/r940_certify_a_single_exact_nonrotational_positive_disk_metric_from_an_orthogonal_pair_of_large_finite_translation_bendings.py), source 3b5dd7878dc4f387312f74d91f988e96139f75c5, blob a6de15188d0a1dd43600b81411ceab0126200f89. Its first job rejected an over-wide nonfinite interval before accepting any estimate; the corrected implementation subdivides such rectangles. Run 47668822358, job 146142913522, artifact 15995652554, 434 bytes, SHA-256 9d22a647a7dbc4569a3bc28c2f5e2bd35cc06bd72680c311aca46e20684ade80. The artifact reports a smaller optional profile \(q=.00025\tanh y\) as well. Its straight-generatrix bounds and the one-sided transfer proof above give the larger profile in this paper without recomputing that comparison.
