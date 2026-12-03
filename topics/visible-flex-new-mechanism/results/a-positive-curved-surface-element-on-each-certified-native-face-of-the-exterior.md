# A positive curved surface element on each actual native face of the exterior

**Status: proved on the actual certified native complex. This supplies exact curved-element formulas; it does not replace a numerical solve or a convergence certificate.**

The directed normal-degree certificate for job 143847903130 maps the native torus homeomorphically onto the analytic entropy torus $\Sigma=\{S=0\}$ by nearest projection $\pi$. At each native face its outward unit normal $m$ obeys $m\cdot\nabla S(\pi(q))\ge \mu$, where $\mu=21877597176887/140737488355328$. The full-site dual and normal-foot bracket theorem gives $|\lambda|<1/8$ at every native $q$. Write $y=\pi(q)$, $g=\nabla S(y)$, $n=g/|g|$, $T=n^\perp$, $P=I-nn^T$, and $q=y+\lambda g=y+t n$. The Hessian $H=D^2S(y)$ obeys $-2I\preceq H\preceq2I$. The following formulas use the original affine native triangles, including their original normals. The piecewise-flat surface through the projected vertices may have different normals.

## Physical Jacobian

The equations for a differential at a foot are
$
 (I+\lambda H)\,dy+g\,d\lambda=dq,\qquad g^Tdy=0 .
$
Set $A=I+\lambda H$. It is positive definite. Eliminating the scalar gives the ambient formula
$
 B=D\pi=A^{-1}-\frac{(A^{-1}g)(A^{-1}g)^T}{g^TA^{-1}g}.
$
Let $A_T=P A|_T$ act on the physical tangent plane. Projecting the same equation onto $T$ gives $dy=A_T^{-1}P\,dq$. On the original unit-normal-$m$ face, the orthogonal projection $P:m^\perp\to T$ has singular values $1$ and $s=m\cdot n>0$ and signed area factor $s$ in the prescribed orientations. Therefore
$
 \frac{s}{1+2|\lambda|}\le \sigma_{\min}(B|_{m^\perp}),\qquad
 \sigma_{\max}(B|_{m^\perp})\le\frac1{1-2|\lambda|},\qquad
 J_\pi=\frac{s}{\det_T A_T}>0 .
$
There is a global lower bound for $s$ on this actual complex. At a zero, the primal Gibbs identity $0=|y-\bar c|^2+\operatorname{Var}_\pi(c)/2-\sum_i\pi_iw_i+\tau\sum_i\pi_i\log\pi_i$ gives $|g|=2|y-\bar c|\le 2\sqrt{\max_i w_i+\tau\log N}$, with $N=852$. Hence $s\ge\mu/(2\sqrt{\max_i w_i+\tau\log N})$. Both factors come from the actual skin and native-face certificate.

A second derivation uses the inverse map. In a face plane $m\cdot q=d$, for $y$ whose preimage lies on this face,
$
 \iota(y)=y+t n(y),\qquad t=\frac{d-m\cdot y}{m\cdot n}.
$
Since $Dn|_T=P H|_T/|g|$,
$
 d\iota=\left(I-\frac{n m^T}{s}\right)A_T\,dy .
$
It lies in $m^\perp$ and is the inverse of $B|_{m^\perp}$. The formula holds on each open face and admits the corresponding one-sided derivatives on its edges.

## Dirichlet form and physical gradient

For a function $u$ on the abstract native face, let $v=\nabla_{\rm native}u\in m^\perp$ be its tangential gradient relative to the original Euclidean face. The gradient on $\Sigma$ of $u\circ\iota$ is
$
 L v=A_T\left(v-\frac{m(n\cdot v)}s\right)\in T .
$
Indeed the vector in parentheses is tangent to $\Sigma$, and its scalar product with $A_T\,dy$ equals $v\cdot d\iota$. Consequently the curved-element contribution of two scalar basis functions $\phi_i,\phi_j$ is
$
 \int_{K} J_\pi\, (L\nabla_{\rm native}\phi_i)\cdot
                      (L\nabla_{\rm native}\phi_j)\,dA_{\rm native}.
$
Here $K$ is the retained native material region in the face. Equivalently, in a two-dimensional face parametrization $X(\xi)$, use $h=(B DX)^T(B DX)$ and the usual coefficient $\sqrt{\det h}\,h^{-1}$. The energy tensor is uniformly positive definite relative to orthonormal native coordinates by the preceding singular-value bounds. Across whole native edges the traces of the maps from the two faces coincide because they both evaluate $\pi$ at the same native points. Matching scalar traces gives a conforming weak form even though the material parametrization is only piecewise smooth at the edges. Quadrature with positive weights gives a nonnegative discrete element form. Boundary conditions, a nondegenerate finite basis and appropriate quadrature are still needed to obtain an invertible discrete Dirichlet problem.

For a plane, $H=0$ yields $J_\pi=s$. For a unit sphere with defining function $S=|y|^2-1$, one has $A_T=|q|I_T$ and $J_\pi=s/|q|^2$, agreeing with direct radial projection.

## Using a saved exterior projection

1. Restore the authentic complete or partial native vertex projection. A completed vertex is reused. If a physical quadrature point is needed inside an original native face, form its original affine position $q$, evaluate its normal foot by the addressed full-site equations, and record $y,g,H,\lambda$. Such quadrature queries are different from repeating the projection of the old vertex list. At an existing vertex one can evaluate the Gibbs field at its stored physical position and check the old KKT residual or an interval enclosure.
2. If the original physical-chord cut passes all its gates, it remains a separately identified chord-based approximation. When only the surrogate geometry fails, do not reinterpret its reversed triangle as one of the curved elements. Trace the two true outer rims on the original native complex. For $u=\pm0.11$, write $Y(s)=\gamma(s)+uB(s)+z(s)N(s)$ with $S(Y)=0$. The actual graph gives $g\cdot N>0$ there, and
   $
    z'=-\frac{g\cdot(\gamma'+uB'+zN')}{g\cdot N},\qquad
    n'=\frac{P H Y'}{|g|}.
   $
   For each candidate face the formula $\iota(Y(s))$ above determines the native-plane point. Retain it only when its barycentric coordinates put it inside that indexed triangle and in the certified normal tube. Trace edge crossings using the barycentric functions and their derivatives. Deal explicitly with edge/vertex coincidences, tangencies or unresolved crossings. Sharing each crossing on both incident faces preserves the material rim. A one-dimensional interpolation through finitely many sampled rim stations alone cannot prove that no face transition was missed.
3. An affected face can use an oriented curvilinear triangle with one arc $\Gamma(s)$ in the native plane and opposite interior point $c$. Its radial parametrization $(1-r)c+r\Gamma(s)$ has signed area factor $r\,\det_m(\Gamma-c,\Gamma')$ in coordinates $(r,s)$. Positive sign on the full arc, injective angular fan and matching edges are required. Subdivide a marginal cell or keep it unresolved. A genuine outer cut must still have the correct vertex links, two disjoint rims, winding, and consistent orientations. The degree-one certificate concerns the untrimmed analytic torus.
4. Use the curved-element form for one new Dirichlet system on the correct domain. A P1 field in reference coordinates has $Q=|\nabla_\Sigma u|^2=(\nabla_\xi u)^T h^{-1}\nabla_\xi u$, which may vary over each physical element. On a regular reference level, the true element flux is
   $
      \int Q\sqrt{\det h}\,\frac{d\ell_\xi}{|\nabla_\xi u|}.
   $
   This follows by coarea in the reference coordinates. Do not reuse a constant-face-$Q$ chord formula or claim a continuum uniform estimate from quadrature alone. For the full protected complement, the additional genuine shoulder elements must share these exact $\pm0.11$ rim traces and the $\pm0.015$ material boundary data. This construction supplies a positive pullback on the exterior, independently of whether the graft satisfies the global reach or common-metric equations.
