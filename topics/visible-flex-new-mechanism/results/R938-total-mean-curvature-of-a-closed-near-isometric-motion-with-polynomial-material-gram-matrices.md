# Total mean curvature of a closed near-isometric motion with polynomial material Gram matrices

Let $g$ be a fixed positive metric on an oriented closed surface $M$, let $A_g=\int_M dA_g$, and write $h=X^*e$ for the actual first form. We use the shape operator $S(v)=\nabla_v n$ in ambient tangent coordinates, so a round sphere of radius $R$ with exterior orientation has principal curvatures $1/R$. Set $\mathrm{II}=h(S\,\cdot,\cdot)$, $H=\operatorname{tr}S$, $K=\det S$ and $C(X)=\int_M H\,dA_h$. A consistent reversal of the normal changes the sign of $C$ at both endpoints.

Suppose the physical path traverses $N$ full parameter intervals in order. On each interval use its own scalar parameter $s$. Assume $X$ is $C^1$ in that parameter with values in $C^2(M,\mathbb R^3)$, continuously joined as a $C^2$ spatial field across endpoints. A monotone continuous change of clock traversing the same interval is allowed. Suppose throughout that $|\kappa_i|\le1/\tau$ and
$$
 (1-\eta)g\ \preceq\ h\ \preceq\ (1+\eta)g,\qquad 0\le\eta<1 .
$$
A closed embedded candidate of reach at least $\tau$ satisfies the curvature premise. At each material point suppose the Gram form on interval $i$ is a polynomial of degree at most $d_i$ in its interval parameter. Then
$$
 \boxed{\quad |C(X_{\rm end})-C(X_{\rm start})|
 \ \le\ \frac{\pi A_g}{\tau}\frac{1+\eta}{1-\eta}\,\eta\sum_{i=1}^N d_i .\quad}                 \tag{1}
$$
The bound also applies to any subpath after retaining just the intervals it meets. The same proof allows a material-dependent degree sum under the area integral. For actual cubic Cartesian positions in a common scalar parameter on each cell, their material first derivatives are cubic in that parameter and $d_i\le6$. This gives $6\pi N$ in (1). Smoothstep reparametrization at a junction changes the polynomial in physical time. The estimate uses the original polynomial parameter on that interval.

## The closed variation identity and its regularity

The smooth Euclidean Schläfli identity is Rivin–Schlenker, Theorem 1, equation (2). The exact isometric mean-curvature integral invariant is also the subject of Almgren–Rivin. In the stated conventions the identity and the derivative of area give
$$
 2\,\frac{dC}{ds}=\int_M\langle Hh-\mathrm{II},\dot h\rangle_h\,dA_h.                         \tag{2}
$$
Indeed $\int_M(\dot H+\tfrac12\langle\dot h,\mathrm{II}\rangle_h)dA_h=0$ and $\partial_s dA_h=\tfrac12\operatorname{tr}_h(\dot h)dA_h$. For a velocity $V$, the equivalent closed normal-velocity formula is
$$
 \delta C=2\int_M K\,V\cdot n\,dA_h.                                                               \tag{3}
$$
To see (3), the normal speed $f$ gives $\dot h=2f\,\mathrm{II}$ and $H^2-\operatorname{tr}(S^2)=2K$. Tangential velocities give zero by change of variables on the closed surface. [Rivin and Schlenker, 1999, §1, Theorem 1](https://people.math.harvard.edu/~ctm/home/text/others/rivin/schlafli/schlafli.pdf) · [Almgren and Rivin, 1998](https://arxiv.org/abs/math/9810183)

The integrated identities hold at the stated regularity. On a closed material manifold take smooth spatial approximations in a finite atlas with a fixed smooth partition of unity. They can be chosen to converge in $C^1_s C^2_p$ by applying the same linear smoothing to the whole curve and its continuous velocity, with uniform convergence on these compact sets of $C^2$ functions. Smooth time approximation on the interval is available after $C^1$ extension. Compactness and immersion give a positive lower bound for the first-form eigenvalues with respect to a background metric, also valid for the approximants. In (2) integrated between any two times, both endpoint integrands require at most two spatial derivatives; the bulk integrand requires those derivatives and one spatial derivative of the velocity. All converge uniformly in coordinate charts. Equation (3) follows by the same argument for a variation in a second parameter. The approximants need preserve neither exact isometry nor the numerical curvature margin to justify the identities at the limiting fields. On an interval the integrated right hand side in (2) is continuous in its parameter, giving (2) pointwise there.

## Variation budget in each material tangent plane

In an $h$-orthonormal basis the eigenvalues of $Hh-\mathrm{II}$ are the two principal curvatures in opposite order. Thus the absolute integrand in (2) is bounded by $\tau^{-1}\|h^{-1/2}\dot h h^{-1/2}\|_*$ in orthonormal coordinates, with $\|\cdot\|_*$ the sum of the singular values. In a $g$-orthonormal basis write $B=\dot h$. Multiplication on the left and right by the two change-of-metric factors costs at most $(1-\eta)^{-1}$, and $dA_h/dA_g\le1+\eta$.

For a real symmetric $2$ by $2$ matrix,
$$
 \|B\|_*\le\pi\int_{S^1}|v^\top Bv|\,\frac{dv}{2\pi}.                                          \tag{4}
$$
For a semidefinite matrix the right hand average without $\pi$ equals half the trace norm. For opposite signs write the directional quadratic as $a+b\cos(2\theta)$, where $b\ge0$ and $2b=\|B\|_*$. The average of its absolute value is minimized at $a=0$ by convexity and symmetry, giving $2b/\pi$. This proves (4), including the zero matrix.

Fix the material point and direction $v$. The real scalar $v^\top(h-g)v$ lies in $[-\eta,\eta]$ and has degree at most $d_i$. A nonconstant polynomial of that degree has at most $d_i$ monotone pieces on a closed interval; its total variation is at most $2d_i\eta$. A constant contributes zero. Integrate (4) first in the polynomial parameter and in the directions, then integrate over $M$. Substitution into (2) proves (1). This is an endpoint necessary bound for the indicated finite-time representation. A path for which no finite oscillation or variation bound has been supplied requires using (2) with its own actual total variation. The estimate charges all intervals when temporal complexity increases.

## Endpoint rows on the full Cartesian surface

In a chart with material coordinates $x^1,x^2$ write $T_i=X_i$, $Z=T_1\times T_2$, $h_{ij}=T_i\cdot T_j$, $T_{ij}=X_{ij}$ and choose $o=\pm1$ so $n=oZ/|Z|$. The true signed curvature integral in this chart has density
$$
 c=-o\sum_{ij}h^{ij} Z\cdot T_{ij}.
$$
For a genuine position variation $V$, its integrand derivative is
$$
 \delta c=
 o\sum_{ij}(h^{-1}\delta h h^{-1})_{ij} Z\cdot T_{ij}
 -o\sum_{ij}h^{ij}\big[(V_1\times T_2+T_1\times V_2)\cdot T_{ij}+Z\cdot V_{ij}\big],\qquad
 \delta h_{ij}=T_i\cdot V_j+V_i\cdot T_j.                                                       \tag{5}
$$
Thus a finite material cubature can differentiate its own observable exactly using (5) and the same six position jets as the physical observer. Formula (3) gives another integral for the continuous derivative, using only the position variation. Its cubature need not agree exactly with cubature of (5). Both ends enter with opposite signs when free. Endpoint location labels, quadrature differences and the per-interval degree belong to the same actual body and common metric. To turn a nonzero observed endpoint difference into a rigorous exclusion by (1) requires enclosures of both complete surface integrals and of $A_g$, in addition to the hypotheses of (1). The curvature of a convex hull or a value from a finite grid supplies a different quantity.
