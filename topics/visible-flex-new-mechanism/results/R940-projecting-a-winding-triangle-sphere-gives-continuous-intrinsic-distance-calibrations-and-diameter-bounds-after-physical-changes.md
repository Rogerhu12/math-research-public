# Continuous distance and diameter from a closed triangle mesh with actual vertices

Let \(S\) be a connected, closed \(C^2\) embedded surface in three-dimensional Euclidean space, oriented by the outward normal, with reach at least \(r>0\). Let a closed oriented abstract triangle mesh have actual vertices \(v_i\in S\) and affine position map \(Y\). For a face \(F\), let \(h_F\) be its longest chord. Assume \(h_F<r\) throughout. Put
\[
 \delta_F=\frac{h_F^2/3}{r+\sqrt{r^2-h_F^2/3}}.
\]
The starting mesh need not have been obtained by a particular material chart. The winding and slope conditions below are finite tests on the vertices and, for the second test, their oriented surface normals.

## A second-order enclosure of all true points

For \(y=\sum\lambda_i v_i\) in a face we have \(\operatorname{dist}(y,S)<r\). Write \(p=\pi_S(y)\) and \(d=|y-p|\). When \(d>0\), \((y-p)/d\) is normal. Applying the two-sided tangent-ball inequality at \(p\) to all three vertices and taking their barycentric average gives
\[
 2rd\le\sum_i\lambda_i|v_i-p|^2
       =d^2+\sum_i\lambda_i|v_i-y|^2,\qquad
 \sum_i\lambda_i|v_i-y|^2
 =\sum_{i<j}\lambda_i\lambda_j|v_i-v_j|^2\le h_F^2/3.
\]
The smaller root gives \(d\le\delta_F\). Let \(a\) have nonzero winding for the physical triangle chain and distance greater than \(\delta_F\) from each respective face. The straight homotopy \(Y\to\pi_S Y\) avoids \(a\); by degree and connectedness, \(\pi_S Y\) must be onto \(S\). In particular every *true* point occurs as the projection of some face point and the same two-sided Hausdorff estimate holds. If the winding is one the induced topological degree to the outward-oriented \(S\) is one. Indeed a closed embedded oriented surface has winding zero outside and one inside, and the winding of the composite through it is the product of the two degrees.

For a rapid lower distance screen take the chord joining marks \(A,B\) as the height axis. At a plane of height \(z_j\) let \(d_j\ge0\) be any lower bound for the distance to the chord axis of every surface point on that plane. One may minimize over the part of each physical face in the enlarged slab \(|z-z_j|\le\delta_F\) and subtract \(\delta_F\), then take the smallest nonnegative resulting bound (or zero). The map from space to \((z,\operatorname{dist}(\cdot,\mathrm{axis}))\) is 1-Lipschitz. Every path must cross the successively ordered heights, so its length is at least that of the upper concave polygonal envelope of \((A_z,0),(z_j,d_j),(B_z,0)\). To verify the last assertion, the chain of exposed envelope vertices has nonincreasing slopes. The gradient of its length with respect to each interior ordinate is nonnegative. Convexity of length and the lower ordinate constraints bound every competing polygon from below; the envelope itself realizes this value.

## A global piecewise affine potential on the actual surface

Let \(n_F\) be the oriented unit face normal, \(N_i\) the outward normal on \(S\) at \(v_i\), and
\[
 u_F=\max_{i\in F}|n_F-N_i|+\frac{h_F/\sqrt3+\delta_F}{r},
 \qquad c_F=\frac{1-u_F^2/2}{1+\delta_F/r}.
\]
Suppose that \(c_F>0\) for all faces and the winding test gives one. The outward normal is globally \(1/r\)-Lipschitz in the ambient chord distance: the interior/exterior balls at \(p,q\) satisfy \(|p-q\pm r(N_p+N_q)|\ge2r\). Add the squared inequalities. For any \(y\) in a face the variance bound gives at least one vertex with \(|v_i-y|\le h_F/\sqrt3\). Hence \(|n_F-N_p|\le u_F\). The differential of nearest projection is the orthogonal tangent projection followed by an inverse normal-offset shape operator. Its smallest singular value on the material face is at least \(c_F\), including at limiting points on its edges.

The map \(\pi_S Y\) is a homeomorphism. On the interior of each triangle it has positive Jacobian. Along an edge the two adjacent oriented faces give a local homeomorphism. At a vertex the derivatives of its cyclically ordered edges give a cyclic list of nonzero tangent rays at the target; consecutive positive oriented angles lie in \((0,\pi)\), since the differential on each closed face has positive determinant. Their sum is a positive integer multiple of \(2\pi\). It is the local degree by restricting to a sufficiently small link and using the face derivatives. Thus every local degree is positive. The total degree is one, forcing exactly one preimage everywhere and local degree one. Compactness gives the stated homeomorphism.

Any continuous scalar \(H\) affine on each physical triangle with \(|\nabla_F H|\le c_F\) therefore gives a globally 1-Lipschitz function on \(S\) by composition with the inverse of \(\pi_SY\). The face slope bound extends across edges by continuity and the finite piecewise-\(C^1\) local charts (equivalently by the weak gradient bound in a material coordinate ball). In particular \(d_S(v_a,v_b)\ge |H_a-H_b|\). For two side vectors with Gram matrix \(G_F\) and vertex differences \(\ell=(H_1-H_0,H_2-H_0)\), the finite test is \(\ell^\top\operatorname{adj}(G_F)\ell\le c_F^2\det G_F\). The continuous certificate holds for any verified list of heights. Sparse second-order cone optimization only proposes such a list; an independently enclosed global scale makes any finite output feasible. A route of true vertices on the other pose gives the complementary upper sum \(\sum 2r\arcsin(|v_{i+1}-v_i|/(2r))\) under the same positive-reach premise. A ratio \(q>1\) between the first lower and second upper bounds forces common relative metric error at least \((q^2-1)/(q^2+1)\) for the specified actual labels. [Boissonnat, Lieutier and Wintraecken, Theorem 1 on intrinsic metric distortion](https://doi.org/10.1007/s41468-019-00029-8).

## Keeping the barycentric weights through ambient deformation and parallel offset

A separate unconditional diameter test starts with a parent whose reach is already proved. For every \(p=\pi_SY\) retain its face barycentric weights and set
\[
 e=\Big|p-\sum\lambda_i v_i\Big|\le\delta_F,\qquad
 q^2=\sum\lambda_i|p-v_i|^2\le h_F^2/3+\delta_F^2 .
\]
Apply the physical change \(Z=s(\Psi(X)+dN_{\Psi})\) with \(s>0\), \(\|D\Psi\|\le L\), \(\|D^2\Psi\|\le b\), a proved raw reach \(R>0\), and \(|d|<R\). The transformed discrepancy \(e'\) and root mean square \(q'\) for the *same* weights satisfy
\[
 e'\le s(Le+\tfrac12 bq^2+|d|Lq/R),\qquad
 q'\le sL(1+|d|/R)q .
\]
For the first inequality Taylor-expand \(\Psi(v_i)\) at \(p\) and use Cauchy–Schwarz for the barycentric mean of \(|N_\Psi(\Psi(v_i))-N_\Psi(\Psi(p))|\). The preceding global normal Lipschitz estimate applies with \(R\). For the second inequality use it before taking the root mean square. These two numbers can be propagated through successive physical layers. Every final image point is within the corresponding \(e'\) of a convex combination of final vertices. Its full diameter is consequently at most the diameter of the finite transformed vertex set plus twice the largest propagated discrepancy. This proof requires a mesh first on the certified parent; later mesh edges can exceed a conservative propagated reach.
 
[Actual endpoint solver and directed calibration](../scripts/r940_lower_bound_the_true_marked_spherical_intrinsic_distance_by_a_global_calibration_on_a_projecting_triangle_sphere.py).
