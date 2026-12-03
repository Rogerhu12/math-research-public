# A convex position step for one ordered-angle short-chord constraint

**Proved for the fixed registration and one specified necessary distance constraint. This is an inner approximation, not an existence or exclusion theorem for all candidates.**

Fix a radius $r>0$, an error target $0\le\epsilon<1$, and $q=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Choose the far pair and the finite chain of near pairs as in the [ordered-angle distance bound](R938-ordered-material-angles-bound-the-distance-between-and-along-complete-latitudes.md). The required angular-capacity inequality uses the horizontal registration of one common invariant metric. The material labels, common registration and comparisons are fixed during this step, or enclosed uniformly so that the same angle inequality holds for every trial. In particular a change of latitude or angular clock requires checking the registration again.

Let $z_f$ be the far chord vector and $z_i$ the near chord vectors, with either consistent orientation for each pair. A necessary condition on an exact candidate having the stated metric error and reach is
$$
 \mathcal R=\|z_f\|-q\sum_i F_r(\|z_i\|)\le0,\qquad
 F_r(d)=2r\arcsin(d/(2r)),
 \tag{1}
$$
while all near chords have length less than $2r$. The statement below gives an inner approximation for this particular inequality in the vertex positions.

## A computable cone at an observed position

Write $z_i^0$ for the anchor near chords, $d_i^0=\|z_i^0\|<2r$. For $d_i^0>0$ set
$$
 b_i=\frac{z_i^0/d_i^0}{\sqrt{1-(d_i^0/(2r))^2}},\qquad
 l_i(z)=F_r(d_i^0)+b_i\cdot(z-z_i^0).
$$
For $d_i^0=0$ any $|b_i|\le1$ gives a supporting $l_i(z)=b_i\cdot z$. The following constraints suffice to retain (1):
$$
 \|z_f\|\le q\sum_i l_i(z_i),\qquad
 \|z_i\|\le d_{i,+}<2r\quad\text{for each near edge.}
 \tag{2}
$$
At fixed labels of an additive Cartesian control net the evaluated positions, and hence their chord vectors, are affine in the control coefficients. Equations (2) are then second-order cone constraints. For a nonlinear position parametrization the same test is valid on its actual chord vectors, and an affine approximation to those vectors requires its own error bound. A numerical ray separation or a finite set of directional tests is a solution method; satisfying only an arbitrary finite selection of far directions does not by itself imply the norm constraint.

Indeed $F'_r(d)=(1-d^2/(4r^2))^{-1/2}>0$ and $F''_r(d)=d(1-d^2/(4r^2))^{-3/2}/(4r^2)\ge0$. Thus $z\mapsto F_r(\|z\|)$ is convex on the open ball of radius $2r$. Its affine support is $l_i$ at nonzero anchors; at zero $F_r(\|z\|)\ge\|z\|\ge b_i\cdot z$. This proves (2) implies (1). A negative right-hand side of the first cone simply gives an empty section. The original necessary inequality may hold outside these cones. In particular inability to solve the restricted step does not exclude other valid candidates. If a trial near chord has length at least $2r$, this particular distance witness no longer applies; a retained upper bound $d_{i,+}$ is a choice to keep that witness available.

Let $\widehat{\mathcal R}=\|z_f\|-q\sum l_i(z_i)$. At the anchor $\widehat{\mathcal R}=\mathcal R$. On line segments from the anchor on which $0<d_{i,-}\le\|z_i\|\le d_{i,+}<2r$, put
$$
 L_i=\max\left\{
 \frac{d_{i,+}}{4r^2(1-d_{i,+}^2/(4r^2))^{3/2}},
 \frac{1}{d_{i,-}\sqrt{1-d_{i,+}^2/(4r^2)}}\right\}.
$$
The radial and tangential eigenvalues of the chord cost Hessian are $F''_r(d)$ and $F'_r(d)/d$, respectively. Consequently
$$
 0\le\widehat{\mathcal R}-\mathcal R
 \le \tfrac{q}{2}\sum_i L_i\|z_i-z_i^0\|^2 .
 \tag{3}
$$
For nonzero interior near anchors this proves equality of all first directional derivatives there. Even a zero far chord causes no difference in those derivatives, since the same norm is retained on both sides of (3). A zero near anchor generally gives only a one-sided support; it has no single affine function agreeing to first order in all directions. The approximation becomes poorly conditioned as a near anchor approaches $2r$.

## Position enclosures

Suppose $\bar z_f,\bar z_i$ are evaluated chords and the true vectors differ from them by at most $\eta_f,\eta_i$ in Euclidean norm. The following stronger cones suffice uniformly over those enclosures:
$$
 \|\bar z_f\|+\eta_f\le q\sum_i\bigl(l_i(\bar z_i)-\|b_i\|\eta_i\bigr),\qquad
 \|\bar z_i\|+\eta_i\le d_{i,+}<2r.
$$
The triangle inequality handles the far chord and every near upper bound; Cauchy–Schwarz bounds each supporting affine function from below. For this constructive sufficient step the far length is bounded above and the near support is bounded below. To certify a violation of the original necessary inequality one instead bounds the far length below and all the near costs above. Neither test supplies a full normal-tube proof, existence of a common metric, or any conclusion about vertices outside the declared registration and position enclosures.

