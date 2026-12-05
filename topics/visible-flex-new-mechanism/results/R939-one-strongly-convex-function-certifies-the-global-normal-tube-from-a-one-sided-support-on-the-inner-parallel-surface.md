# A strongly convex function can certify both sides of an entire normal tube

Let $X:M\to\mathbb R^3$ be a compact connected closed oriented $C^2$ immersion with unit normal $N$. Let $r>0$ and $r\max_i|\kappa_i|<1$ everywhere. Suppose there is a $C^2$ strongly convex function $\Phi$ on $\mathbb R^3$ such that
$$
 N(p)\cdot\nabla\Phi(X(p)-rN(p))>0\qquad(p\in M).
$$
Then $Y(p,d)=X(p)+dN(p)$ is injective on $M\times[-r,r]$, and the image of $X$ is an embedded sphere of reach at least $r$.

For fixed $p$ the derivative in $d$ of $N\cdot\nabla\Phi(X+dN)$ is $N^\top D^2\Phi(X+dN)N>0$. Thus all parallel surfaces $Y_d$ are transverse to the same gradient field. The curvature hypothesis makes their differentials in $p$ nonsingular, with normal $N$. A strongly convex function has a unique minimum, is proper, and has nested strictly convex regular level spheres above its minimum. On the complement of its minimum, the field $\nabla\Phi/|\nabla\Phi|^2$ increases $\Phi$ at unit speed. Its flow identifies every such level with every other: each compact positive-level band has no critical points and ordinary continuation suffices.

Project along these flow lines to one fixed regular level sphere. Restricted to each $Y_d$, this map is a local diffeomorphism. Its domain is compact and connected, hence it is a covering of the whole sphere. Simple connectedness of the level sphere gives one sheet. Fix a flow line and let $h(d)$ be the value of $\Phi$ on its unique crossing with $Y_d$. The normal part of the velocity of this crossing is $1$: varying its material point along $Y_d$ adds only a tangent. Consequently
$$h'(d)=|\nabla\Phi|^2/(N\cdot\nabla\Phi)>0.$$
Every offset stays on its own sheet, and any two different offsets have disjoint images. A nearest point on the compact boundary is normal to the surface. Two nearest points at a distance smaller than $r$ would contradict injectivity of the tube. This proves the reach assertion.

A quadratic potential gives the previously used positive-matrix flow criterion. For variable directions one may take
$$
\Phi(y)=\tfrac12 y^\top A y-b\cdot y +\sum_j c_j F_j(v_j\cdot y),
\qquad A\succeq aI,\quad a>0,\quad c_j\ge0,\quad F_j''\ge0.
$$
All point tests are affine in $(A,b,c)$. Reflected pairs of directions give a reflection-invariant test function on a mirror-symmetric body. On a family one may use a different certificate at each time. With a fixed list of $F_j$ the coefficients may also be interpolated if the positive support is proved on every time interval. At $y=X-rN$ the exact variation of the supporting quantity under a physical shape change is
$$
 [\nabla\Phi(y)-rD^2\Phi(y)N]\cdot\delta N
       +[D^2\Phi(y)N]\cdot\delta X.
$$
If a sample enclosure gives $|\delta X|\le d_X$ and $|\delta N|\le d_N$, a Hessian bound $L$ on the containing neighborhood and a gradient bound $P$ at the sample yield a support error at most $P d_N+L(d_X+r d_N)$. This last estimate uses $|N|=1$ at the actual point. A finite positive sample margin still requires these enclosures and the separate global focal bound before proving reach.

For the horizontal-support special case see the [principal-curvature and common-axis rolling-ball criterion](R939-convex-horizontal-sections-turn-the-inward-principal-curvature-bound-into-global-rolling-balls-and-give-focal-reach-on-a-common-axis.md).
