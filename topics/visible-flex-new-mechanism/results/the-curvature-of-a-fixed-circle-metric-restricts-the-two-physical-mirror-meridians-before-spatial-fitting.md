# The curvature of a fixed circle metric restricts both physical mirror meridians before spatial fitting

**Proved necessary conditions.** Fix a positive meridian interval of the material metric $ds^2+p(s)^2du^2$, $p\in C^2$, with $K=-p''/p$. The position, its registered tangent, and, when available, its curvature at each end are given in one world frame. Assume a $C^2$ isometric immersion intertwines reflection in the material axis $u=u_*$ with reflection in a specified spatial plane. Suppose its two principal curvatures have magnitude at most $B$. All statements below apply independently at each of two prescribed mirrors of one such immersion. The arclength $L$, the function $K(s)$ and all endpoint data must be used together. The planar arc and dwell construction in *The returned wide rim admits two curvature-bounded mirror meridians of the same explicit length* provides a separate test of the endpoint length.

## Signed bending on an interval of nonzero intrinsic curvature

In fixed orthonormal radial and vertical axes of the mirror plane write the unit tangent as $v(\alpha)=(\sin\alpha,\cos\alpha)$ using a continuous real lift. The physical displacement is $D=\int_0^L v(\alpha(s))\,ds$. Reflection fixes the meridional tangent and reverses the parallel tangent. It fixes the surface normal, since reflection in space and reflection in the material both reverse orientation. Hence the meridian is a planar geodesic and principal line. With $n$ and $\ell$ its meridional and parallel normal curvatures, $n=\pm\alpha'$ with a single constant choice of sign and $K=n\ell$. In particular,
$$
 |K|/B\le |\alpha'|\le B.
$$
On each connected open component of $\{K\ne0\}$ the continuous function $\alpha'$ has constant sign. At a zero of $K$ that sign may persist. If the sign changes, $\alpha'$ must vanish there. In any other positive material coordinate $t$, the endpoint derivative which fixes this sign is
$$
 \alpha'_s=\frac{X_{t,z}X_{tt,r}-X_{t,r}X_{tt,z}}{|X_t|^3}.
$$
This formula includes the factor for arclength. It may also be evaluated at either end from a differentiable hard collar. For a prescribed reach use $B=1/r$. For the general task one may use $B=10/D_{\rm lower}$ if the stated lower diameter bound is preserved by every target under comparison.

## Interval propagation and actual displacements

Let the interval be divided into finitely many cells of lengths $h_j$. On a cell with verified $|K|\ge k_j>0$, the signed rate lies in $[k_j/B,B]$ or $[-B,-k_j/B]$. The same choice must be used through any chain known to lie in one component of $\{K\ne0\}$. A cell containing a possible zero can always use $[-B,B]$. Include every allowed sign and every integer winding at the right end for which $|\alpha_L+2\pi n-\alpha_0|\le BL$. If the endpoint angle has an uncertainty interval, include a winding whenever the two intervals allow this inequality. A known nonzero signed endpoint curvature fixes the sign on its adjoining definite cell, provided definiteness extends to the endpoint. More general verified rates can replace the constant cellwise bounds.

For a fixed branch with rate box $[d_j,e_j]$ and endpoint angle intervals $I_0,I_L$, propagate angle bounds from the left by $I\mapsto I+h_j[d_j,e_j]$ and backward from the right by $I\mapsto I-h_j[d_j,e_j]$. Intersect the two bounds at each station. Every genuine angle lies in this intersection. An empty intersection excludes the branch. On the cell at distance $x$ from its left endpoint the interval must lie within both $I_j+x[d_j,e_j]$ and $I_{j+1}-(h_j-x)[d_j,e_j]$. Taking the extrema of their piecewise linear lower and upper bounds on $[0,h_j]$, or replacing $x$ and $h_j-x$ individually by $[0,h_j]$, gives a closed interval $J_j$ containing the entire lifted heading on the cell.

For a fixed spatial direction $v(\psi)$ choose $c_j\le \min_{J_j}\cos(\alpha-\psi)$ and $C_j\ge\max_{J_j}\cos(\alpha-\psi)$. Define
$$
 P_c(\alpha)=\sin(\alpha-\psi)-c\alpha,\qquad
 Q_C(\alpha)=C\alpha-\sin(\alpha-\psi).
$$
Extending $J_j$ to include $I_j,I_{j+1}$ is always allowed. For closed sets in the real line let $\operatorname{dist}(U,V)=\inf_{u\in U,v\in V}|u-v|$. Each admissible immersion must satisfy
$$
 \sum_j \left[c_jh_j+\frac{\operatorname{dist}(P_{c_j}(I_j),P_{c_j}(I_{j+1}))}{B}\right]
 \ \le v(\psi)\cdot D\le\
 \sum_j \left[C_jh_j-\frac{\operatorname{dist}(Q_{C_j}(I_j),Q_{C_j}(I_{j+1}))}{B}\right]. \tag{1}
$$
Indeed, $P_c'\ge0$ and $Q_C'\ge0$ on the enlarged interval. The change in the primitive $P_c$ has absolute value at most $\int(\cos(\alpha-\psi)-c)|\alpha'|\,ds\le B\int(\cos(\alpha-\psi)-c)\,ds$. Integrating $Q_C$ gives the other inequality. Summation gives (1). If many adjacent endpoint boxes overlap, applying the same argument to their entire union of consecutive cells can recover a positive endpoint term lost by the cellwise relaxation. The enclosure uses the minimum and maximum cosine on the containing interval for that block. A crossing of a cosine threshold between two output angles must be included when obtaining these extrema.

One strict failure in any direction or any partition excludes the selected sign and winding branch. Excluding the mirror at this $L$ requires exclusion of **every** such branch for that mirror. The other mirror can provide a separate exclusion. With uncertain hard traces use an outer interval for the observed $v(\psi)\cdot D$, and retain all possible endpoint curvatures, signs and windings. Even rigorous arithmetic on assumed boxes gives a conditional conclusion until a source proves containment of the true hard traces.

If $p$ is a Bernstein polynomial in $s/L$, cell subdivision gives rational outer bounds on $p$ and $p''$. Uniform margins obtained at every corner of a box of Hermite data also apply to the corresponding family of radius polynomials, since their coefficients depend affinely on those data. Signed ratio estimates use a strictly positive lower bound on $p$ and the factor $L^{-2}$ when differentiating in normalized arclength. These estimates can certify the sign and lower bound for $|K|$ without locating a root to high precision. All undecided cells remain free. The construction controls the Cauchy input to a symmetric spatial problem. A surviving branch by itself supplies neither an isometric surface nor its normal tube.
