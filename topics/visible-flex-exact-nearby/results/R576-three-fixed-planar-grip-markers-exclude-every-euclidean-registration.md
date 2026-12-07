# R576. Three fixed planar grip markers exclude every Euclidean registration

Suppose \(F_t\), \(0\le t\le1\), is a \(C^2\)-continuous family of \(C^2\) embeddings of one compact closed surface, all inducing the same metric. A closed grip \(H\) is fixed pointwise in material coordinates and contains an open disk whose common image lies in a plane \(P\). Suppose that for some \(t_*\), \(d_H(F_0(M),F_{t_*}(M))=s_*>0\). For every sufficiently small \(\epsilon>0\) there is a new exact family, uniformly \(C^2\)-close by \(O(\epsilon)\), for which **no element of the full Euclidean group maps the image at \(t_*\) onto the initial image**. It has a single common induced metric and the same pointwise fixed material grip. All changes are inside three disks compactly contained in the original flat patch. One can leave open flat subdisks in each of two given grips. Every strict lower margin in the grip diameter, held Hausdorff displacement and all-time reach, measured using the initial whole diameter, persists for sufficiently small \(\epsilon\).

### Construction and identification of the three disks

Use Euclidean coordinates \(p\) on the fixed patch, choose three noncollinear centers \(c_i\), and choose three disjoint larger flat disks around them. Within the \(i\)-th disk replace the common planar parametrization by the graph
\[
 p\longmapsto p+\epsilon R_i^2 b(|p-c_i|^2/R_i^2)n,\qquad
 b(q)=
 \begin{cases}e^{-1/(1-q)},&0\le q<1,\\0,&q\ge1,\end{cases}
\]
where \(n\) is a single unit normal to \(P\). Each adjustable \(R_i>0\) lies in a small positive interval interior to its larger disk. The unchanged annulus surrounds the graph disk. The bump and its derivatives match the plane at its rim. Its first and second derivatives are bounded by \(O(\epsilon R_i)\) and \(O(\epsilon)\). In the fixed material chart this gives the asserted uniform bound. The graph is the same at every time, so its induced metric is independent of \(t\) and agrees with the old metric on the surrounding annulus.

For a closed embedded \(C^2\) surface \(S\), form \(C(S)=\overline{\{K_S\ne0\}}\) with closure in \(S\). Each connected component of this compact set is closed. Only countably many have positive surface area, since the area of \(S\) is finite. Make one list of these positive areas for the two **original** images at \(0,t_*\). In the open graph disk the determinant of the Hessian is real analytic and is nonzero at the center, as \(b'(0)\ne0\). Thus nonzero Gaussian curvature is dense in the disk. Its closed graph is a connected component of the new \(C(S)\), isolated by its flat annulus. All other original components and their areas survive unchanged. The area of the marked component is
\[
 A_\epsilon(R)=2\pi R^2\int_0^1 u
 \sqrt{1+4\epsilon^2 R^2 u^2\,b'(u^2)^2}\,du .
\]
It is strictly increasing on \(R>0\). Choose the three radii so that their areas are pairwise distinct and avoid the list. This argument only compares the two endpoints. Even a finite exclusion suffices on any closed positive interval of radii, since only finitely many disjoint components can exceed its minimum area.

Any rigid motion carrying one new endpoint to the other preserves \(C(S)\), its components and their areas. It must carry each of the three marked disks onto the very same disk in space. Their boundaries are round circles. It fixes each of their Euclidean centers and therefore fixes \(P\) pointwise. The two possibilities are the identity and reflection across \(P\). Reflection sends the interior of every marked disk to the opposite open half-space. The identity cannot identify the images either, since their Hausdorff distance is at least \(s_* - 2\sup_{t,p}|F^\epsilon_t(p)-F_t(p)|>0\). The infimum of the Hausdorff distance after Euclidean registration is achieved: translations in a bounded-distance minimizing sequence are bounded, and \(O(3)\) is compact. This proves \(\delta_{\rm E}>0\) with reflections included.

### Uniform geometric margins

Embedding is open in \(C^1\) for a compact source, uniformly on the compact family. Diameters change by at most twice the uniform displacement, as does the distance between two endpoint images. For reach, fix \(0<r<r_0<\inf_t\operatorname{reach}(F_t(M))\). The tangent-ball inequality on the old images gives
\[
 2\operatorname{dist}(q-p,T_p S)\le |q-p|^2/r_0,\qquad p,q\in S .
\]
Here \(T_p S\) denotes the linear tangent plane. This inequality follows by expanding the empty tangent balls of radius \(r_0\) on both sides. Conversely the inequality with \(r\) implies reach at least \(r\): two equal nearest points to a point at distance \(d<r\) would give \(|q-p|^2=2\langle y-p,q-p\rangle\le (d/r)|q-p|^2\).

If the inequality with \(r\) failed along new images tending uniformly in \(C^2\) to the old family, pass to subsequences in time and in the two material points. Distinct limit points contradict the old inequality. At coincident limit points use one regular chart and the second-order Taylor formula in the material difference. The first-order term is tangent. The limiting ratio \(2\operatorname{dist}(q-p,T_p S)/|q-p|^2\) is at most the norm of the original normal curvature in that limiting tangent direction, at most \(1/r_0\) by the old two-point inequality. Taylor remainders are uniform along the sequence by \(C^2\) convergence to the limiting immersion. This again contradicts failure at \(r\). In particular, if the initial family has a strict uniform ratio \(\inf_t\operatorname{reach}(F_t(M))/D>.03\), choose \(r>.03 D\) inside that margin and then take \(\epsilon\) small compared to the diameter margin.

This transfers a closed gripped flex with strict geometric margins to the full registration condition in the [topic criteria](../README.md). The construction can be applied after solving for the flex and choosing its metric. It requires no symmetry or outward support condition on the moving core. An earlier marker theorem uses adjustable cylindrical pieces and a volume moment under different geometric hypotheses. [R67](../../visible-flex-held-10pct/results/R67-universal-threefold-marker-and-euclidean-noncongruence.md)
