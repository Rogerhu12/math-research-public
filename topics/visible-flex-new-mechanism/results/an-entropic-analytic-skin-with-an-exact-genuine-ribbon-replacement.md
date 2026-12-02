# An analytic weighted skin and an exact smooth replacement by the genuine Frenet ribbon

Use the corrected finite centers \(c_i\), squared radii \(q_i^2\) and half-shrink function \(S\) of the local Frenet graph theorem. For \(\lambda\) in the probability simplex set \(d_i=|c_i|^2/2-q_i^2\), \(y=\sum_i\lambda_i c_i\). At \(\tau>0\) define
\[
 S_\tau(x)=\min_{\lambda}\{|x|^2-2x\cdot y+|y|^2/2+\sum_i\lambda_i d_i+\tau\sum_i\lambda_i\log\lambda_i\},\qquad 0\log0=0.
\]
In the new implementation the entropy scale defaults to \(10^{-8}\). It defines a single function on the entire ambient space. With \(n\) sites and \(\delta\ge\tau\log n\),
\[
                S-\delta\le S_\tau\le S .
\]
In particular the new zero level lies on the outside level range \(0\le S\le\delta\) of the old function. The code uses \(n<1024\) and \(\delta=7\tau\), since \(e^{0.7}>1+0.7+0.7^2/2+0.7^3/6>2\).

## Smooth function and exact curvature control on its full zero set

At the minimum all probabilities are positive: introducing a previously missing site gives a first-order entropy contribution with derivative \(-\infty\), while the other terms have bounded derivatives on the simplex. With \(a=2x-y\), the first-order equation is
\[
 \pi_i=\frac{\exp((a\cdot c_i-d_i)/\tau)}{\sum_j\exp((a\cdot c_j-d_j)/\tau)},\qquad
 a+\sum_i\pi_i c_i=2x.
\]
The latter map of \(a\) has symmetric derivative \(I+\mathrm{Cov}_\pi(c)/\tau\succeq I\), and existence and uniqueness follow also from strict convexity in the probabilities. The analytic inverse function theorem therefore gives a real analytic \(S_\tau\) everywhere. Direct differentiation yields
\[
 \nabla S_\tau=2(a-x),\qquad D^2S_\tau=4(I+\mathrm{Cov}_\pi(c)/\tau)^{-1}-2I,\qquad
 \|D^2S_\tau\|_{\rm op}\le2 .
\]
For the original minimizer \(y_0\), the objective minimized over the center hull is 1-strongly convex in \(y\), as in the local graph proof. The unregularized objective at the new probability vector is at most \(S+\delta\). Thus \(|y-y_0|\le\sqrt{2\delta}\) and
\[
             |\nabla S_\tau-\nabla S|\le2\sqrt{2\delta}.
\]

Use the old regular triangulation of the **corrected** finite weights \(w_i=2q_i^2\). On a Delaunay simplex let \(A,B\) be the smallest and largest actual power on its dual face, and let \(L,U\) be the corresponding minimum and maximum affine circumcenter power on its closed simplex as in the verified half-shrink mixed-cell formula. Specifically, on the simplex write its barycentric point as \(y=\sum\lambda_i c_i\) and define \(V(y)=\sum\lambda_i(|c_i|^2-w_i)-|y|^2\). Then \(L=-\max_{i\in\sigma}w_i\) and \(U=\max_{y\in\sigma}V(y)\). The maxima on faces occur at their affine power centers if those centers lie in the faces, or on smaller faces otherwise. On level zero the realized common dual power ranges in
\[
                [A,B]\cap[-U,-L],
\]
and the square of half the norm of the physical gradient is half this common power. These are the shrink-\(1/2\) identities of the finite skin theorem, which computes \(U\) by testing the affine power center of every subface within that subface and taking the largest resulting power. A uniform change \(q_i^2\mapsto q_i^2+b\) replaces \(S\) by \(S-b\) and translates all four powers \(A,B,L,U\) by \(-2b\). It leaves the regular triangulation unchanged. Thus at level \(S=b\) the feasible power interval is
\[
       [\max(A-2b,-U+2b),\ \min(B-2b,-L+2b)].
\]
For some \(b\in[0,\delta]\) this is nonempty exactly on
\[
 I_\sigma=[0,\delta]\cap [(A+L)/4,(B+U)/4]
\]
with the natural infinite endpoint convention. Internal consistency \(A\le B,\ L\le U\) is already implicit. On this interval the left endpoint attains its minimum at \((A+U)/4\) projected onto \(I_\sigma\). Taking the minimum over all nonempty cells and dividing by two gives exactly
\[
   R_c^2=\min_{\{0\le S\le\delta\}}|\nabla S|^2/4.
\]
The implementation scales all powers by one common squared dyadic integer before performing these rational comparisons, and verifies the actual corrected triangulation by integer predicates. An old proposed triangulation is first tried against the corrected weights. If it fails, one candidate is generated for the new weights and verified before any multi-level calculation. This step does not re-mesh the physical surface.

If \(R_c>\sqrt{2\delta}\), the homotopy \(S_t=(1-t)S+tS_\tau\), \(0\le t\le1\), has \(|\nabla S_t|\ge2(R_c-\sqrt{2\delta})>0\) at every zero. All such zeros lie in the compact band \(0\le S\le\delta\). A cutoff of the vector field \(-(\partial_tS_t)\nabla S_t/|\nabla S_t|^2\) on a neighborhood of this compact space-time zero set yields an ambient isotopy of zero levels. The field is locally Lipschitz in space, uniformly on the chosen compact neighborhood. The weighted alpha body has the homology of the half-shrink body. In the case of body \(\mathbb F_2\)-Betti numbers \(1,1,0,0\), the regular compact body's interior is connected, and its boundary is connected: the long exact pair sequence and Poincaré–Lefschetz duality give \(H_1(K,\partial K;\mathbb F_2)=H^2(K;\mathbb F_2)=0\), hence \(H_0(\partial K)\to H_0(K)\) is injective. The boundary is nonempty and orientable, and \(\chi(\partial K)=2\chi(K)=0\), so it is a torus.

For any two points of \(\{S_\tau=0\}\), Taylor's inequality with the ambient Hessian bound 2 shows that the absolute chord component in the unit normal at the first point is at most the square chord length divided by its gradient norm. Federer's tangent-chord criterion then yields the whole, smooth-surface bound
\[
     \operatorname{reach}\{S_\tau=0\}\ge R_c-\sqrt{2\delta}.
\]
This uses the corrected level geometry and the entropy perturbation explicitly.

## Exact prescribed patch with a nonsingular transverse transition

Let \(P=\gamma+uB\), \(X(s,u,z)=P(s,u)+zN(s)\) on an embedded local cylinder \(|u|\le w,\ |z|\le z_c\) as in the previous certificate. Let \(E_0\) be a directed upper for \(|S(P)|\) throughout this entire strip, and let \(m_0\) be a directed lower for \(\partial_z S(X)\) throughout the column. Set
\[
      E=E_0+\delta,\qquad m=m_0-2\sqrt{2\delta}.
\]
The assumptions for the replacement are \(m>0,\ m z_c>2E\). Choose a protected width \(0<w_i<w\), a smooth \(0\le\chi\le1\) equal to one on \([-w_i,w_i]\) and vanishing near \(\pm w\). Choose \(z_i\in(2E/m,z_c)\) and a smooth \(0\le\eta\le1\) equal to one on \([-z_i,z_i]\) and vanishing near \(\pm z_c\). In the ambient cylinder set
\[
 G_t(X(s,u,z))=S_\tau(X(s,u,z))-t\chi(u)\eta(z)S_\tau(P(s,u)),\qquad0\le t\le1.
\]
Outside use \(S_\tau\). Agreement on a full neighborhood of the cutting boundary makes this a global \(C^2\) function for the specified \(C^2\) frame. On \(|z|\ge z_i\), within this local cylinder, its sign is the sign of \(z\): the magnitude benefit \(m z_i\) exceeds the two possible \(E\) terms. Inside \(|z|\le z_i\), the cutoff \(\eta\) is identically one and its transverse derivative disappears; \(\partial_zG_t\ge m\). Thus every column has exactly one regular zero. Its height lies between the old entropy-skin height and zero, since \(S_\tau(X)\) increases and the target value \(t\chi S_\tau(P)\) is between \(0\) and \(S_\tau(P)\). At \(t=1\), \(|u|\le w_i\), the zero point is exactly \(P(s,u)\). The implicit function theorem and the same isotopy argument as above show that the entire new zero is a connected embedded \(C^2\) torus. This gives an exact true ribbon inclusion, independently of any physical triangulation or finite contact sample.

## Full diameter after replacement

Any point of \(\{S_\tau=0\}\) lies in
\[
        \operatorname{conv}\{c_i\}+\overline B(0,\sqrt{\max_i q_i^2+\delta}).
\]
Indeed \(S\le\delta\) there, and the unregularized primal formula has a nonnegative variance. Every altered zero \(X(s,u,Z_t)\) lies on the segment joining the old zero in the same column and \(P(s,u)\). Hence all the new zeros for all \(t\) belong to the convex hull of the union of the above rounded center hull and the whole true patch \(\mathcal P=P(\mathbb R/L\mathbb Z,[-w,w])\). Set \(r_\delta=\sqrt{\max q_i^2+\delta}\). A diameter upper follows by taking the maximum of
\[
 \operatorname{diam}\{c_i\}+2r_\delta,\qquad
 \max_{i,p\in\mathcal P}|c_i-p|+r_\delta,\qquad
 \operatorname{diam}\mathcal P .
\]
For every \(s\) the true \(P(s,u)\) lies on the segment between \(P(s,\pm w)\). On an arclength grid of step \(h\), each endpoint curve is within \((K\sqrt{1+w^2}+w)h^2/8\) of its linear interpolation. Apply this plus the directed endpoint array errors to the exact center-center, center-to-true-grid and true-grid diameter calculations. This bounding argument does not add the maximum graph-height discrepancy to the two-ball diameter.

Consequently, when the interval and graph tests pass, the last surface has a genuine protected band and a whole diameter bound usable in the material inequality. The whole reach statement above applies to the entropy level before the graft. Checking the modified shoulders and their distant normal contacts, and obtaining a fixed intrinsic metric throughout a sufficiently large actual deformation, are separate requirements. In particular the graph replacement is a geometric isotopy and does not enforce a Killing metric.
