# An ambient first-derivative load for the curved-material Green test

Fix one material atlas, its true waist and its log-polar tail. The world surface varies by $X_\epsilon=X+\epsilon\,H\circ X$ with $H$ smooth and zero with two derivatives on the protected pieces. The material cells, field spaces and endpoint load stay fixed. This is crucial when comparing two physical shapes. Let $a=\sqrt{\det g}$, $A=ag^{-1}$, and use
$$
 K_g(v,p)=\int dv^\top A\,dp,\qquad
 L_{g,v}(p)=\int {\operatorname{sech}v\over |dv|_g}
                         (v_xp_t-v_tp_x)\,dx\,dt .
$$
The Green trial $v$ solves $K_g(v,w)=2\pi w_T$ in the waist-zero, polar-constant source space. The Neumann trial $p$ solves $K_g(p,z)=L_{g,v}(z)$, up to its harmless constant. Write $J=K_g(p,p)$. In the finite problem all integrals use the same actual curved material rule. The following derivative applies at states having nonzero physical Green speed at the evaluation sites.

One adjoint $q$, in the same essential source space as the variations of $v$, satisfies $K_g(q,w)=2D_vL_{g,v}(p)[w]$. Here, with $s=|dv|_g$, $f=\operatorname{sech}v$, $M=v_xp_t-v_tp_x$,
$$
 D_vL_{g,v}(p)[w]=
 \int \left\{\frac{f'M}{s}w
 +\frac{f}{s}(w_xp_t-w_tp_x)
 -\frac{fM}{s^3}\langle dv,dw\rangle_g\right\}dx\,dt .
$$
Eliminating both source and test variations gives $\dot J=2\partial_gL(p)-\partial_gK(p,p)-\partial_gK(v,q)$. For each scalar $z$ let $b_z=(dX)^\top g^{-1}dz$ be its world tangent gradient, and let $\Pi=(dX)^\top g^{-1}dX$ be the orthogonal tangent projection. The matrix pairing uses ordinary Frobenius product. The full world gradient is
$$
 \dot J = \int S:DH(X)\,dx\,dt,\qquad
 S=\frac{2fM}{s^3} b_v\otimes b_v+
 a\big(2b_p\otimes b_p-|b_p|^2\Pi+
 b_v\otimes b_q+b_q\otimes b_v-(b_v\cdot b_q)\Pi\big).
$$
Indeed $\dot g_{ij}=X_i\cdot DH(X)X_j+X_j\cdot DH(X)X_i$. Variation of $s^{-1}$ yields the first term and variation of $ag^{-1}$ in the two Dirichlet forms gives the other two pairs. The formula measures the true physical derivative of the finite curved price. Symmetry kills all ambient skew work. Global dilation gives $\int{\rm tr}(S)=2J$ and provides an independent scale check. A compact, admissible test field is compared with central differences through two fresh Green and Neumann evaluations on the actual perturbed metric.

The native representation preserves each registered world position, material angular and radial coordinates, hard-piece flag and quadrature-weighted symmetric world matrix in the artifact. It also records the coordinate diagnostic for the independently recovered angular potential. Eigenvalues in that diagnostic belong to this fixed approximate material map. The continuous singular Green and the full-sphere Riesz solution still require an energy enclosure. These finite stresses do not assert that the exact metric is radial.
