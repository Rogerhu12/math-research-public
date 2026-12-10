# R1580. A spectral separation cost and a uniform missing fourth mode on the physical polar branch

**Proved.** On the complete coefficients
$$
 r=\sqrt{1-x^2}\,(1+a x^2-3x^4+2.3x^6),\quad z=Hx,\quad
 2.24\le a\le2.26,\quad H>0,\quad -1\le x\le1,
$$
no nonzero fourth angular harmonic is a regular, equator-preserving infinitesimal bending of the surface of revolution. This covers the word 5 meridians in [the four frozen developments](../notes/2026-12-10-full-static-polar-gc.md), including their entire physical parameter interval, and both of the corresponding unchanged-polynomial heights in [the angle-coordinate continuations](../notes/2026-12-10-polar-angle-coordinates.md). It concerns **the axisymmetric realization** of each metric, not the linearization at a nonround realization.

A quadratic correction driven by a genuine second harmonic can contain a forced fourth harmonic. The result excludes adding a free homogeneous fourth amplitude there, even after changing the height on this whole parameter box. Widening or reshaping the physical curvature well is a distinct operation. No rigidity conclusion for arbitrary nonlinear motions is inferred.

## General spacing of regular modes

Take a smooth positive even radial factor $U(x^2)$, $r=\sqrt{1-x^2}U(x^2)$. Set $V=r_{xx}/r$ on $0\le x<1$, with positive and negative parts $V_+,V_-$. By the full polar equations in [R1484](R1484-a-thick-analytic-sphere-with-three-regular-bending-modes.md) and [R1578](R1578-changing-the-closed-mirror-meridian-without-losing-the-first-angular-bend.md), a nonzero regular mirror mode $j\ge2$ requires a nonzero real scalar $b_j$ with
$$
 -b_j''=(j^2-1)V b_j,\qquad b_j'(0)=0,\qquad b_j(1)=0.
$$
In fact the smooth polar branch is $O((1-x^2)^{(j+1)/2})$, with derivative $O((1-x^2)^{(j-1)/2})$. These endpoint estimates also follow from regular singular exponents $(1\pm j)/2$ at $x=1$ for the analytic meridians used here. Geometry with just the regular finite-energy endpoint suffices in the estimates below. No axial scale $H$ occurs in this equation.

Use the real space $\mathcal H$ of absolutely continuous $u$ with $u(1)=0$ and norm squared $\int_0^1(u')^2$. The signed form $\int Vu^2$ is bounded: $|V|\le C/(1-x)^2$ and $\int u^2/(1-x)^2\le4\int(u')^2$. The latter follows by integrating by parts and Cauchy-Schwarz, first on functions vanishing near one and then by density. The modal identity against every test function follows by the same density. Distinct regular frequencies give mutually orthogonal vectors for the energy inner product, by subtracting their tested equations. Normalize them to energy one. On their span the matrix of $\int V u^2$ is diagonal with entries $\mu_j=1/(j^2-1)$. Only finitely many modes at a time are used.

In particular if $j_1<\cdots<j_d$ are present, for $1\le k\le d$ one has the strict tests
$$
 \sum_{i_1<\cdots<i_k}\prod_{\ell=1}^k\mu_{j_{i_\ell}}
 <
 \int_{0<x_1<\cdots<x_k<1}
 (1-x_k)\prod_{\ell=1}^{k-1}(x_{\ell+1}-x_\ell)
 \prod_{\ell=1}^k V_+(x_\ell)\,dx_1\cdots dx_k .                 \tag{1}
$$
Indeed on the normalized mode span the matrix of $V_+$ is the positive diagonal matrix above plus a positive semidefinite matrix with strictly positive diagonal (there is a negative interval near the pole, and no mode vanishes identically on that interval). Each principal determinant strictly increases. Expand each new determinant under the integral by permutation and symmetrization to obtain the integral of the squared evaluation determinant over ordered abscissae with the $V_+$ weights. Summing the squares over all $k$-subsets gives the Gram determinant of the point evaluations projected to this span, by Cauchy-Binet. Projection only decreases it. The full Gram matrix has entries $1-\max(x_i,x_j)$, since the evaluation functional is integration of $-u'$ over $[x_i,1]$. Taking successive differences of the nested indicators gives exactly the density factor in (1). This argument needs no spectral truncation or compactness hypothesis on the signed singular potential.

## A quantitative fourth-frequency inverse

Here is a sharper rank-one test tailored to the two physical inputs. Assume $V_+$ is nonzero, lies in an interval of length $l$, and has mass $Q$. Define $t=Q^{-1}\int xV_+$. For $u(t)=0$, Cauchy-Schwarz from $t$ on either side gives
$$
 \int V u^2\le\int V_+ u^2\le M\|u\|_{\mathcal H}^2,\quad
 M=\int_0^t(t-x)V_+(x)\,dx=\int_t^1(x-t)V_+(x)\,dx
 \le Ql/4 .
$$
The last bound follows by convex interpolation of $|x-t|$ at the two endpoints of the support interval: its mean is at most twice the product of the two distances from $t$ to those endpoints divided by $l$. This bound uses the energy on each *own* half-interval. Thus the positive signed-form directions above $M$ have index at most one.

Let $A$ be the bounded self-adjoint operator on $\mathcal H$ representing the signed form. If a unit trial vector has Rayleigh quotient $\ge m_0>M$, the spectral space strictly above $M$ is exactly one dimensional (a two-dimensional subspace would intersect $u(t)=0$). Its eigenvalue is at least $m_0$; on its orthogonal complement the spectrum is at most $M$. Hence any $\mu$ strictly between these numbers is separated from the spectrum by at least $\min(\mu-M,m_0-\mu)$. This step only uses the spectral theorem for a bounded self-adjoint operator. Equivalently the signed weak scalar equation with load $F\in\mathcal H^*$ and principal left side
$$
 \int u'v'-\mu^{-1}\int Vuv=F(v)
$$
has the unique energy solution satisfying $\|u\|_{\mathcal H}\le\mu\|F\|_{\mathcal H^*}/\min(\mu-M,m_0-\mu)$ for positive $\mu$ in this gap.

## Uniform rational verification on the polynomial family

Put $y=x^2$, $v=1-y$, $U=1+ay-3y^2+2.3y^3$. Direct differentiation gives $V=-G/(v^2 U)$ with
$$
 G=U+4yvU'-v^2(2U'+4yU'')
   =1-2a+(9a+36)y-(6a+168)y^2+227.9y^3-96.6y^4 ,
$$
where primes on $U$ denote $y$-derivatives. In particular $U'=a-6y+6.9y^2>0$. For $0\le y\le.09$,
$$
 .96<v^2 U<1.025,\qquad
 3.48-56.34y\le-G\le3.52-39y .
$$
For the denominator, expand it as $1+(a-2)y-(2+2a)y^2+(a+8.3)y^3-7.6y^4+2.3y^5$ and bound below by $1+.24y-6.52y^2$, above by $1+.26y$. For the upper numerator use $56.16-181.56(.09)>39$ and the sign of the remaining cubic and quartic together. The lower numerator follows by grouping the final three terms. In fact $G(.09)>0$ by the sharper $56.16-181.56(.09)$ in that upper estimate.

For $.09\le y\le.15$ we have $G'\ge56.16-2(181.56)(.15)>0$ by grouping the last two derivative terms. On $[.15,.36]$, $2U'+4yU''\le4.52-36y+69y^2<1$ and $U\ge1$. On $[.36,1]$ we have $U\ge U(.36)>1.5$ and
$$
 (1-y)^2(4.52-36y+69y^2)<1.35 .
$$
Indeed the derivative factors as $(1-y)(-45.04+246y-276y^2)$; the maximum on this last interval lies in $[.63,.64]$, where the product is at most $.37^2(4.52-36(.64)+69(.64)^2)<1.35$. Thus $G>0$ beyond $x=.30$.

The well lies in $[0,.30]$ with
$$
 Q\le\int_0^{.30}(3.52-39x^2)\,dx/.96=.734375,\qquad M<.0551.
$$
For the opposite inequality, $V\ge3.39-59x^2$ there, dividing the positive and negative terms of the lower numerator separately. The test $u=(1-x/.30)_+$ therefore gives quotient at least
$$
 .30^2\left(\frac{3.39}{3}-\frac{59(.30)^2}{30}\right)=.08577 .
$$
For $j=4$ the required $\mu=1/15$ lies strictly in the gap. In particular the inhomogeneous fourth equation above with $\mu^{-1}=15$ has inverse norm **less than six** in energy duality, uniformly over the displayed meridian box. This is an actual missing mode, not a failure to detect one on a shooting grid. Conversely, whenever modes $2,4$ coexist on a changed meridian, the rank-one test requires $Ql\ge4/15$, and (1) requires the two-point spacing integral to exceed $1/45$.
