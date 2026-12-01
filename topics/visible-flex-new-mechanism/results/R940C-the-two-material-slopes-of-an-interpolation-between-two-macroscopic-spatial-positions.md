# Scalar interpolation between two measured spatial surfaces on the same material

Let $g$ be a positive $C^1$ metric on a surface. At a fixed physical time let $X_0,X_1$ be two $C^2$ positions of that material in $\mathbb R^3$. On the open set where $V=X_1-X_0$ is nonzero, put $d=|V|$, $e=V/d$ and $P=I-ee^\top$. Consider a third physical position
$$
Y=X_0+wV .
$$
Here all three positions use the same material label. A motion can use the construction with time-dependent $X_0,X_1,w$. Every statement below applies to the three Gram components at each time.

## 1. The least possible error at fixed interpolation value

Write the two material tangents as the columns of $B=dX_0+w\,dV$. Choose a material frame $G$ with $G^\top gG=I$ and set $A=PBG$ and $u=G^\top(B^\top e+d\,dw)$. The exact normalized Gram matrix is $A^\top A+uu^\top$. At a point where the scalar value $w$ is fixed, the two derivatives $dw$ can give any vector $u\in\mathbb R^2$. If $a\le b$ are the eigenvalues of $A^\top A$, then
$$
\min_{dw}\big\|G^\top(dY^\top dY-g)G\big\|_{\rm op}=|b-1| .
$$
Indeed, the largest eigenvalue after adding $uu^\top$ is at least $b$. A unit vector orthogonal to $u$ has Rayleigh quotient at most $b$, so the smallest eigenvalue is at most $b$. These two inequalities give the asserted lower bound for either sign of $b-1$. If $a<1$, take $u=\sqrt{1-a}\,v_a$ along a unit eigenvector for $a$. The new eigenvalues are $1,b$. When $a\ge1$ take $u=0$.

If values are restricted to a compact interval $I$, the least error over all pointwise first jets equals the distance of $1$ to the interval
$$
\left[\min_{w\in I}\|P(dX_0+w\,dV)G\|_{\rm op}^2,\
       \max_{w\in\partial I}\|P(dX_0+w\,dV)G\|_{\rm op}^2\right].
$$
The squared norm of an affine matrix is convex, and its continuous image on an interval is an interval. The lower endpoint is a convex one-variable minimum. The formula allows a prescribed value of $w$ at a contact point. If a differentiable scalar is required to take an endpoint value while staying in $I$ on a full neighborhood, its gradient may be further restricted there. The unconstrained first-jet minimum still gives a necessary lower bound.

## 2. A quartic and the derivative of a spatial root

Use material coordinates and let
$$
R(w)=g-B^\top PB,\qquad f(p,w)=\det R(w).
$$
At a material point, $w$ allows the exact prescribed Gram tensor precisely when $f(p,w)=0$ and $R(w)\succeq0$. This is equivalent to $b=1$. Each entry of $R$ has degree at most two in $w$, so $f$ has degree at most four. The polynomial can have lower degree or vanish identically. If $R=rr^\top$ is a positive rank-one matrix, the only compatible slopes are
$$
dw=(\pm r-B^\top e)/d .
$$
For $R=0$ there is just the single choice $dw=-B^\top e/d$. These are the native material covectors, without a change in angular marking.

Suppose $w_*$ is a simple real root on an open material chart. The implicit function theorem gives a $C^1$ branch with
$$
\partial_iw_*=-f_i/f_w .
$$
The positions $X_0+w_*V$ have exactly the required Gram tensor on that chart if and only if $R(w_*)$ equals $(B^\top e+d\,dw_*)(B^\top e+d\,dw_*)^\top$ there. This avoids choosing the sign of a line field across charts. All the derivatives in the test use the two true position jets. Holding $w$ fixed, one has $\partial_i e=P\,\partial_iV/d$, $P_i=-e_i e^\top-e e_i^\top$ and
$$
R_i=g_i-B_i^\top PB-B^\top PB_i-B^\top P_i B,\qquad
R_w=-(dV)^\top PB-B^\top P\,dV .
$$
Then $f_i=\langle\operatorname{cof}R,R_i\rangle$ and $f_w=\langle\operatorname{cof}R,R_w\rangle$. When $g$ is the first form of a fixed reference, its derivative here uses the first two jets of that reference. If $V=0$, one must use $dY=dX_0+w\,dV$ at that point. At a multiple root the undivided tensor equation continues to apply. A $C^2$ physical family requires the corresponding regularity of the coefficient field in the actual final positions. Separate choices of local roots do not ensure that regularity or globally compatible values.

## 3. A physical trial on the R940C material

The two inputs are full macroscopic Cartesian positions in the same fixed reference metric. The trial fits the scalar values and two slopes to the same smooth function on the whole material sphere. Ten quadratic functions of its four tetrahedral barycentric coordinates use three common periodic time coefficients. If $\phi$ is one such scalar basis function, the actual position column for changing a parent weight is $\phi V$. Its true first derivative gives $d\phi$ through
$$
\phi=e\cdot(\phi V)/d,\qquad
\partial_i\phi=e\cdot\big(\partial_i(\phi V)-\phi\,\partial_i V\big)/d .
$$
These identities allow the fit to use the same Cartesian columns already used by the curvature and material-displacement solver. Nearby multiple roots or a vanishing chord can be omitted from this proposal. The fitted physical position remains defined everywhere. Further independent controls vary the bend profile in space and all three coordinates at both ends of the physical-time experiment.

The finite search evaluates both signs, the actual material derivative of a simple root, and the complete Gram tensor of the smooth fitted trial. It then compares its curvature, ordered balls, material alignment and whole-image chord difference using that one physical position. Roots computed with floating arithmetic and a fit at sampled material labels provide search directions. They do not certify an exact interpolant, global reach or a displacement threshold.
