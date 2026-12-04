# The horizontal radius is determined by the material register of an isometric cylindrical graph

Fix $0<\lambda\le1$ and one regular material register $\Psi=(\phi,\eta)$ on an annulus. Let $g$ be the specified positive metric and $G=(\Psi^{-1})^*g$ its matrix in the physical coordinates $(\phi,\eta)$. The [ordered cylindrical construction](R938-two-exact-boundary-control-triples-give-a-single-wide-cylindrical-bridge-with-a-positive-area-margin.md) permits a third scalar field, the horizontal radius. For an exact realization on this fixed register the third field is already determined pointwise by the register and the target metric.

Write $Z=\eta R^\lambda$, $\rho=\log R$, $D=R^2+\lambda^2Z^2$ and $c=\lambda\eta R^{2\lambda}/D$. Completing the square in $R^2d\phi^2+dR^2+dZ^2$ gives the exact first form
$$
I=H(R,\eta)+D(d\rho+c\,d\eta)^2,
\qquad
H(R,\eta)=\mathrm{diag}\!\left(R^2,\frac{R^{2\lambda+2}}{D}\right).
$$
At fixed $\eta$, both entries of $H$ increase strictly from zero to infinity. Indeed the second entry is $R^{2\lambda}/(1+\lambda^2\eta^2R^{2\lambda-2})$, and its logarithmic derivative with respect to $\log R$ is between $2\lambda$ and $2$.

For any positive $G$, let $R(G,\eta)$ be the unique positive root of
$$
\lambda_{\max}(G^{-1/2}H(R,\eta)G^{-1/2})=1.
$$
It is also the largest $R$ for which $H(R,\eta)\preceq G$. Strict increase holds in the positive definite order, including at $\eta=0$. At an exact solution $G-H$ is a positive semidefinite matrix of rank at most one. It follows that the actual radius equals $R(G,\eta)$ at every point. Equivalently, one can use the first zero in $R$ of $\det(G-H(R,\eta))$; the positive-semidefinite condition selects the required zero. When $\lambda=1$ the root squared is the smaller generalized eigenvalue of $G$ relative to $\mathrm{diag}(1,(1+\eta^2)^{-1})$.

**Finite relative error.** Suppose $(1-\epsilon)G\preceq I\preceq(1+\epsilon)G$ with $0\le\epsilon<1$. Let $R_-=R((1-\epsilon)G,\eta)$ and $R_+=R((1+\epsilon)G,\eta)$. Then
$$
R_-\le R\le R_+ .
$$
The upper inequality follows from $H\preceq I$. For the lower inequality, choose a nonzero vector annihilated by the covector $d\rho+c\,d\eta$. In that direction $H=I\ge(1-\epsilon)G$, so $H$ cannot be strictly below $(1-\epsilon)G$. These inequalities use only the target matrix and the two coordinates of the register with their first derivatives. In particular a prescribed radius at either hard boundary must lie in this interval. Defining $R_*=R(G,\eta)$, integration of the preceding logarithmic derivative bound gives the looser closed estimate
$$
(1-\epsilon)^{1/(2\lambda)}R_*\ \le R\le\ (1+\epsilon)^{1/(2\lambda)}R_* .
$$
Thus uniformly improving metric error requires uniform convergence of horizontal radii to the root wherever $R_*$ is bounded. Changing a material register changes $G$ and requires taking a new root. A diameter bound $2A$ obtained from an origin ball also requires $R^2+\eta^2 R^{2\lambda}\le A^2$ on the carrier in question; this stronger centered-ball assumption is explicit.

At any fixed value of $R$, there is also a sharp error floor when the radius gradient is free at that single point. Let $\mu_1\le\mu_2$ be the eigenvalues of $G^{-1/2}H(R,\eta)G^{-1/2}$. Then
$$
\min_{q\in\mathbb R^2}\left\|G^{-1/2}(H+Dq q^T)G^{-1/2}-I_2\right\|_{\rm op}=|\mu_2-1|.
$$
The upper spectral bound and the direction annihilated by $q$ prove the lower estimate. To attain it, choose the whitened rank-one increment along the lower eigenvector, with eigenvalue $\max(0,1-\mu_1)$. This pointwise optimizer imposes no integrability condition on the new slopes. The radius-only floor can therefore be compared directly with the actual measured metric error.

**Complete local test.** At a simple top eigenvalue take $w$ in the kernel of $G-H(R_*,\eta)$. The actual differential of the root is
$$
\partial_j R_*=
\frac{w^T[\partial_j G-(\partial_\eta H)\partial_j\eta]w}
     {w^T(\partial_R H)w}.
$$
Here the two partials of $H$ hold its other argument fixed. The denominator is positive. If the data in the physical register are $C^1$, the root and this differential are $C^1$ and continuous, respectively. Set $M=G-H(R_*,\eta)$ and $q=d\log R_*+c\,d\eta$. For a simple root, the following two scalar equalities are necessary and sufficient for the unique radius graph to have first form $G$:
$$
q(w)=0,\qquad D(q_\phi^2+q_\eta^2)=\mathrm {tr}\,M .
$$
They give $M=Dq q^T$ by equality on the common null line and equality of traces in these fixed coordinates. At a repeated eigenvalue one has $M=0$ and the condition becomes $q=0$ whenever the root is differentiable. At any loss of differentiability an exact $C^2$ radius graph can exist only if the pointwise root itself extends with the required regularity. To obtain a $C^2$ realization on a whole annulus one must verify this regularity everywhere, match the boundary data and use a single degree-one regular register. Curvature and the normal tube remain further geometric conditions.

This reduction uses a single graph over a specified annular register. It complements the rank-one radius-leaf constraint for comparing several phases and does not assume any rotational symmetry of the physical image.
