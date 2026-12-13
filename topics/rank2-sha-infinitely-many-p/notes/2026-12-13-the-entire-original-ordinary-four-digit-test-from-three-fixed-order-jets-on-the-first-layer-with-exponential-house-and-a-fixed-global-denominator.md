# The entire original ordinary four-digit test from three fixed-order jets on the first layer with exponential house and a fixed global denominator

On the original $A:y^2=x^3+225$ and at a sufficiently large split ordinary $p=\pi\bar\pi$, use the [explicit geometric quotient](2026-12-13-one-explicit-quotient-coordinate-separates-every-primitive-ordinary-layer-at-all-other-primes-and-clears-the-entire-critical-value-interpolant.md)
$$
    X=u(Z)=\frac{d}{x(Z)^3-8B},\qquad B=225,\quad d=12\sqrt{-3}\,B,
              \qquad m=(p-1)/6 .
$$
Let $G$ be the original conductor-ninety function. For $j=1,\ldots,p-1$ choose the positive integer $k_j\le p^4$ congruent to the Teichmüller lift of $j$ modulo $p^4$. Take the $m$ values $u_i=u(T_i)$ on the **first** kernel $A[\pi]\setminus\{O\}$ modulo the six units. At each $u_i$ take the order-three Taylor jet in $X-u_i$ of
$$
                       H(Z)=\sum_{j=1}^{p-1}G([k_j]Z).                 \tag{1}
$$
These are algebraic evaluations of orders zero to three on the first-layer points alone. In the invariant differential, the order-$r$ input before changing to $X$ is exactly $\sum_j k_j^r(\partial^rG)([j]T_i)$ for $0\le r\le3$. The zeroth value is zero by the original CM distribution.

Let $P\in K[X]$ be the polynomial of degree at most $4m$ with the prescribed jets and the single value $P(0)=0$. The entire polynomial has a fixed global denominator $D$, independent of $p$ and the place over it. All its coefficients, including the actual integer $D[X^m]P$, have house at most $\exp(C_A p)$ after clearing $D$. The original ordinary critical value satisfies
$$
             (p-1)\frac{\partial^{p-1}G(O)}{(p-1)!}
                     \equiv d^m [X^m]P\pmod{\pi^4}.                   \tag{2}
$$
In particular the valuation test below four for this genuine integer implies finiteness of the whole usual primary group of the original rank-two curve. No orbit above the first division layer is involved. With the extra multiplier $d^m$ the house still has the stated exponential bound.

## Why one simple center suffices

The function $H$ is $\mu_6$-invariant in characteristic zero. Its formal expansion in $X$ belongs to the marked integer power-series ring, since $G$ and the multiplication maps are integral at the origin, and $X$ is an order-six quotient parameter with unit initial coefficient. Let $M(X)=\prod_i(X-u_i)$; this is monic Eisenstein of degree $m$. The indicated polynomial $P$ is exactly the Weierstrass remainder of $H$ modulo $X M(X)^4$. This proves integrality at the marked prime. Most importantly, every coefficient through degree $m$ of $X M^4$ is divisible by $\pi^4$. Indeed after the initial factor $X$, the required degree is less than $m$, so the leading monomial $X^m$ of an Eisenstein factor can never be taken. It follows that $[X^m]H\equiv[X^m]P\bmod\pi^4$. This argument uses only the actual simple zero at $O$; imposing $m$ coincident zeros would introduce much larger complex interpolation weights.

To identify $[X^m]H$, use the elliptic logarithm coordinate $z$ with differential $dx/(2y)$. In degrees through $p-1$ the change of parameter between $t=-x/y$ and $z$ and its inverse has integral coefficients: formal integration needs only the denominators $1,\ldots,p-1$ in that range. Thus congruences of the truncated expansions commute with this change and with the integral order-six change to $X$, whose leading term in $z$ is $d z^6$. The $z^r$ coefficient of (1) is $\sum_j k_j^r\,\partial^rG(O)/r!$. For $1\le r<p-1$ the power sum is zero modulo $p^4$ by the Teichmüller choice, and at $r=p-1$ it equals $p-1$ modulo $p^4$. The constant vanishes exactly. This proves (2). The [CM critical-value and parity bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md) supplies the stated implication for the usual group.

At every other finite place all the $u_i$ are units and pairwise distinct units modulo the maximal ideal, including after passing to good reduction at the old bad places. This is the separation property of (1) in the linked geometric quotient construction. The divided Taylor jets have uniformly bounded vertical denominator there. To verify this without inverting a moving derivative, pass to the fixed good model. The quotient map is étale at the reduction of $T_i$: its six images under the units are distinct, since the $p$-torsion is étale there and the stabilizer of a nonzero $p$-label in the unit group is trivial. Thus $X-u_i$ is an integral parameter after a finite splitting extension. Every $[k_j]T_i$ reduces away from the old poles, so one fixed integer times $G\circ[k_j]$ has integral germ at $T_i$, by regularity of multiplication on the good model. The same fixed factor applies to their sum and all three divided jets. Integral Chinese remaindering at the distinct points and at $O$ proves the asserted fixed denominator for the entire interpolant. The interpolation data are equivariant over $K$.

## Archimedean interpolation cost

Each $u_i$, its inverse, every inverse nonzero spacing $|u_i-u_j|^{-1}$, and all the input jet components have size bounded by a fixed power of $p$. For the first two bounds use the fixed divisor of $u$ and the fact that a primitive kernel point on the rotated $\pi^{-1}$-lattice grid stays at flat distance $\gg_A p^{-1/2}$ from each of the fixed torsion sites outside the grid. The same argument for $\partial^rG$, the zeros and poles of $\partial u$, and the fixed derivatives for changing parameter gives the jet bound, using $k_j\le p^4$ and $r\le3$. The branch points of the unit quotient have torsion lifts: every nontrivial stabilizer lies in the kernel of $v-1$ for some $v\in\mu_6\setminus\{1\}$.

For the products of spacings one needs the sharper uniform estimates
$$
    \sum_{j\ne i}\log^-|u_i-u_j|\le C_Ap,\qquad
    \sum_{j}\log(1+|u_j|)\le C_Ap .                                  \tag{3}
$$
Here $\log^- x=\max(0,-\log x)$. On the compact complex torus the spherical distance between $u(Z),u(W)$ is bounded below by a positive constant times $\prod_{v\in\mu_6}\min(1,\operatorname{dist}(Z,[v]W))$. In fact the pullback of the diagonal section on the product of projective lines has divisor exactly the sum of the six graphs, each with generic multiplicity one. Removing their local equations leaves a nowhere vanishing function, and compactness gives the bound for any smooth metrics. Euclidean distance dominates spherical distance in the affine coordinate. Different kernel points have distance $\gg_A p^{-1/2}$, and a disk of radius $r$ contains $O_A(1+pr^2)$ grid points. Integrating the resulting negative logarithms gives the first estimate of (3) and individually the polynomial bound for each inverse spacing. Applying the same count at the fixed poles of $u$ gives the second.

For completeness set
$$
        L_i(X)=\frac{X}{u_i}\prod_{j\ne i}
                     \left(\frac{X-u_j}{u_i-u_j}\right)^4 .
$$
Multiply each $L_i$ by the degree-three Taylor truncation at $u_i$ of the desired local jet divided by $L_i$, then sum over $i$. These are precisely the $4m$-degree Hermite cardinal expressions for $P$. Estimate (3) bounds the coefficient $\ell^1$-norm of $L_i$ by $\exp(C_Ap)$. Its reciprocal Taylor coefficients through the fixed order three at $u_i$ are polynomially bounded in $p$ by the individual inverse spacings and $L_i(u_i)=1$. The same polynomial bound holds for the jet data and for converting a cubic in $X-u_i$ to $X$. The sum over $i$ proves the stated house bound at both embeddings. All constants are independent of the ordinary prime. This supplies an integral first-layer representative of controlled size for the four-digit original test. It leaves open whether its indicated coefficient has valuation below four for infinitely many primes.