# A rotation-equivariant tail inside the original diameter bound and its exact acceleration constraints

Let $X(t,u)$ be a complete $C^2$ material position in the closed ball of radius $R$ about the origin. The meridian parameter increases from the protected annular collar towards a regular polar chart. Assume the horizontal half-turn symmetry and reflection in the two vertical coordinate planes used by the wide carrier. Write $e(u)=(\cos u,\sin u,0)$ and $k=(0,0,1)$. Fix any finitely many angles $u_j$ and use the whole reflection orbit of each, with equal weights within that orbit. For one orbit $O_j$ define
$$
 r_j(t)=|O_j|^{-1}\sum_{v\in O_j} X(t,v)\cdot e(v),\qquad
 z_j(t)=|O_j|^{-1}\sum_{v\in O_j} X(t,v)\cdot k,\qquad
 A_j(t,u)=r_j(t)e(u)+z_j(t)k .
 \tag{1}
$$
Equivalently $A_j$ is the average of the spatial rotations $R_{u-v}X(t,v)$ about the vertical axis. The tangential coefficient cancels by reflection. Thus $|A_j|\le R$ for every label. Formula (1) defines an exactly rotation-equivariant map even for a single finite orbit. There is no angular quadrature error relative to this definition. The values and their first two radial derivatives are sums on the same physical three traces $X,X_t,X_{tt}$. In particular the new angular derivatives are derivatives of this one map.

Take nonnegative $C^2$ weights $w_0,\ldots,w_m$ depending only on $t$ and summing to one. Set $A_0=X$ and
$$
                     Y=\sum_{j=0}^m w_j A_j.                         \tag{2}
$$
If $w_0=1$ on a collar, the whole original collar is retained. Equality of the boundary value and its two meridian derivatives also suffices for a $C^2$ join. Each $Y$ lies in the original ball, so its complete image and its reflected lower half have diameter at most $2R$. Neither a new envelope nor an enlargement of the target normal radius is needed for this diameter statement. Immersion and normal injectivity must still be checked for the same $Y$.

At an actual Cartesian pole put $s=T-t$. By the half-turn symmetry, the horizontal quadratic Taylor polynomial has only its linear term there and the vertical polynomial has only its constant and quadratic terms. Thus $r_j=a_j s+o(s^2)$ with first derivative $a_j+o(s)$ and second derivative $o(1)$ in $s$. Also $z_j=z_p+b_j s^2/2+o(s^2)$ with the corresponding differentiated remainders. The Cartesian lift is $r_j(s)(x,y)/s$ in its horizontal components and $z_j(s)$ vertically. Differentiating at $s>0$ and using these three remainder estimates shows that it extends $C^2$ through the center. Taking all weights constant on a neighborhood of the pole preserves this property in (2). An immersed rotational pole requires a nonzero radial stretch. For an old pole with positive diagonal horizontal stretches, each orbit average $a_j$ is a positive quadratic average of those stretches. Its exact polar curvatures and support may be tested there in the Cartesian chart.

On a whole subinterval where $w_0=0$, write $r=\sum_{j>0}w_jr_j$, $z=\sum_{j>0}w_jz_j$. There $Y=r e(u)+zk$. For $r>0$ and $v=(r'^2+z'^2)^{1/2}>0$, its exact Gram in $(t,u)$ is $\operatorname{diag}(v^2,r^2)$. Every angular phase has the same Gram. For the orientation $N=(z'e-r'k)/v$, the absolute meridional and parallel curvatures are
$$
 |z'r''-r'z''|/v^3,\qquad |z'|/(rv).
$$
For the transverse flow with matrix $D_\lambda=\operatorname{diag}(1,1,\lambda)$ and candidate normal radius $r_*>0$, its inward-offset support is
$$
 N\cdot D_\lambda(Y-r_*N)
 =\frac{r z'-\lambda z r'}{v}
  - r_*\frac{z'^2+\lambda r'^2}{v^2}.
$$
These formulas use only one radial variable on the rotational part. Any transition, and any original portion on which $w_0$ stays positive, retains its whole material-angle checks. A prescribed open rotational tail is an optional restriction on a candidate.

## The transition as a system of linear inequalities in the accelerations

At a fixed radial label write $b_j=w_j'$ and $a_j=w_j''$, with $\sum b_j=\sum a_j=0$. The complete Cartesian derivatives are
$$
\begin{aligned}
 Y_t&=\sum_j(w_j A_{j,t}+b_j A_j),&
 Y_u&=\sum_j w_j A_{j,u},\\
 Y_{tt}&=\sum_j(w_j A_{j,tt}+2b_j A_{j,t}+a_j A_j),&
 Y_{tu}&=\sum_j(w_j A_{j,tu}+b_j A_{j,u}),&
 Y_{uu}&=\sum_j w_j A_{j,uu}.
\end{aligned}
$$
Fix $w,b$. The full Gram $g$, a consistently oriented normal $N$ on a regular annulus, the support function above, the ordered-phase errors, and the two entries $B_{tu},B_{uu}$ of the second fundamental form are fixed. Only $B_{tt}=B^0_{tt}+\sum a_j d_j$ depends on the accelerations, where $d_j=N\cdot A_j$ and $B^0_{tt}=N\cdot\sum(w_j A_{j,tt}+2b_j A_{j,t})$.

For a desired absolute curvature limit $K$ the exact two inequalities are $Kg-\sigma B\succeq0$ for $\sigma=\pm1$. At each material angle set $h=K g_{uu}-\sigma B_{uu}$ and $m=K g_{tu}-\sigma B_{tu}$. When $h<0$ there is no allowable acceleration at this state, and when $h=0$ one must also have $m=0$. For $h>0$ the remaining condition is the affine inequality
$$
 \sigma\sum_j a_j d_j
 \le K g_{tt}-\sigma B^0_{tt}-m^2/h.                               \tag{3}
$$
For $h=m=0$ the last term is zero. This is exactly the Schur complement, including its singular case. Intersect (3) for both signs and all material angles. With one independent weight the result is an interval, possibly empty or unbounded. With more weights it is a closed convex intersection of half-spaces in the accelerations. The common-clock and ordered-phase conditions at the same station are independent tests on $w,b$. The global curvature and support test must include the protected pieces and both true poles.

A $C^2$ trajectory of the weights satisfying these conditions at every station, with compatible end jets, realizes (2) as one physical carrier. Curvature and strictly positive transverse support on the **complete regular closed sphere** then give the normal-tube conclusion under the hypotheses of [the transverse-flow theorem](R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md). A pointwise choice of accelerations without an integral trajectory is insufficient. Sampled clouds check only their sampled fibers. This construction supplies explicit distant tail positions and a lower-dimensional transition problem. It gives no existence assertion for that transition on a previously returned carrier.

## An angular test before solving for the transition

There is a cheap necessary constraint on all the curves in (2). Write $c=w_0$ and $R_a=\sum_{j>0}w_j r_j$. Then $Y=cX+R_a e+z_a k$. At a station with $c>0$ define $a=R_a/c$, $B(u)=X_u\cdot e_\theta(u)$ and $C(u)=|X_u|^2$, where $e_\theta=(-\sin u,\cos u,0)$. The angular Gram is exactly
$$
 g_{uu}(u)=c^2 Q_u(a),\qquad Q_u(a)=C(u)+2aB(u)+a^2.
 \tag{4}
$$
For specified ordered-phase tolerance $p\ge0$, a necessary test is $Q_i(a)\le(1+p)Q_j(a)$ for every ordered pair of angles. The corresponding angular-only test for a common relative error $0\le e<1$ uses $1+p=(1+e)/(1-e)$. If the $Q$'s are positive, each test is sufficient for its angular diagonal component alone. Thus every observed pair excludes precisely the region where
$$
 C_i-(1+p)C_j+2a\big(B_i-(1+p)B_j\big)-p a^2>0 .
$$
For $p>0$ this is an open interval, the empty set being allowed. A single linear inequality suffices at $p=0$. Intersect the complements with $a\in(1-c)[\min_j r_j,\max_j r_j]/c$. The test uses no radial derivatives or curvature estimates, and remains necessary on any finite sample of angles. In the exact zero-error case all the points $(B_i,C_i)$ must lie on one straight line $C+2aB=\text{constant}$.

In particular, suppose all donor radii stay strictly positive through a proposed transition that finishes at a nonpolar station. A path starting at $c=1$ and reaching $c=0$ at that station has a continuous $a$ from zero to arbitrarily large positive values before its first zero of $c$. If some fixed $a_*>0$ violates (4)'s ordered-pair test at every possible crossing station, no such fully rotational transition can finish there. Inferring an entire forbidden radial range from discrete stations needs a separate continuous enclosure. This argument does not exclude partial blending or a more general angular displacement.
