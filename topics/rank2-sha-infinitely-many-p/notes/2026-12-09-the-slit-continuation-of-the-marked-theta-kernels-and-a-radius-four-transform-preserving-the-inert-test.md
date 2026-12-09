# Slit continuation of the marked theta kernels and a radius-four transform preserving the inert test

Take the two original marked germs
$$
 \mathcal H(v)=f(v)W\sqrt{A(v)}/B(v)^2,\qquad
 \mathcal J(v)=f_2(v)W A(v)^2/B(v)^3,\qquad W=(1-v)^{-1},
$$
where $v=-4t^3/27$ and
$$
 A={}_2F_1(1/12,7/12;2/3;v),\qquad B={}_2F_1(5/12,11/12;4/3;v).
$$
Use the actual degree-90 unary section of the curve with coefficient 225 and its six-term joint Hermite section. The two algebraic factors $f,f_2$ are on the branches with $f(0)=f_2(0)=1$. Define
$$
 q(w)=\frac{w}{(1+w/4)^2},\qquad
 \mathcal K(w)=(1-w/4)(1+w/4)^{-7/3}\mathcal H(q(w)).               \tag{1}
$$
The three germs $\mathcal H(q(w)),\mathcal J(q(w)),\mathcal K(w)$ are single-valued and holomorphic throughout $|w|<4$. At every sufficiently large inert prime $p$, the index $n=(p-2)/3$ satisfies
$$
 [w^n]\mathcal K(w)\equiv [v^n]\mathcal H(v)\pmod p.                \tag{2}
$$
Thus the unit test for $N_p(0)$ in [the original fixed-coefficient formula (2)](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md) uses the same index and scalar after (1).

## Continuation of the prescribed old sections

Write $D=\mathbf C\setminus[1,\infty)$. In Euler's integral for the Gauss function both triples $(a,b;c)$ above satisfy $c>b>0$ and $0<a<1/2$. The positive beta-density on $0<x<1$ is multiplied by $(1-vx)^{-a}$, taking the branch at zero. Its argument has absolute value less than $\pi a<\pi/2$ on $D$. Its real part is positive, so neither integral vanishes. Both are holomorphic throughout $D$ by compact uniform convergence. All the indicated powers have a holomorphic branch there normalized at zero.

The inverse image $D_t$ of $D$ under $t\mapsto-4t^3/27$ is the plane with three outward radial slits. It is star-shaped with respect to zero. The family $Y^2=X^3+tX+1$ is smooth there and the original ordered symplectic cycles extend throughout $D_t$. Their holomorphic period ratio has positive imaginary part everywhere. Put $Z=tB/A$, and let $u$ be the Cayley coordinate of this ratio centered at $\tau_0=(-1+\sqrt{-3})/2$. Then $\tau(u)=(\tau_0-\bar\tau_0u)/(1-u)$ lies in the upper half-plane and $|u|<1$. The period identities of the [single-angle formula (1)–(2)](2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md) and the [joint-angle formula (3a)](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) give $u=c_1 Z$ with their fixed scalar $c_1$. The equality extends from the original marking to $D_t$ by the identity theorem.

In the first formula $\sqrt A\,t^3 f(v)$ is a fixed scalar times $(1-u)^{-1/2}T(\tau(u))$, where $T$ is the sum of the 90 residue-class theta series with the original coefficients. The series converges normally on compact subsets of the upper half-plane. Nonvanishing of $A$ and $1-u$ now gives the specified holomorphic continuation of $t^3 f(v)$. In the second formula $A t^6 f_2(v)$ is a fixed scalar times the full Mehler sum. It has the factor $(1-u^2)^{-1/2}$ and the double lattice sum with quadratic exponents involving $\tau(u)$ and $\tau(-u)$. Both parameters are in the upper half-plane for every $t\in D_t$, giving Gaussian bounds on compact sets. The parity restriction on the two indices and both old theta coefficients are retained. This proves slit holomorphy of $t^6 f_2(v)$ upstairs even at smooth fibers where an auxiliary short-model rescaling in the six-term isogeny description could be singular.

Each function is invariant under $t\mapsto e^{2\pi i/3}t$ by its Taylor expansion at zero and the identity theorem on $D_t$. Dividing by $t^3$ and $t^6$, respectively, yields invariant holomorphic functions with removable singularity at zero. They descend to $D$, including the branch point of the cubic coordinate. Together with the period integrals this gives the claimed slit continuation of the two original kernels.

## The same native coefficient in the conformal chart

For $|w|<4$ the function $q$ is the conformal map onto $D$ with $q(0)=0$, $q'(0)=1$. Indeed with $z=w/4$ one has $1-q=((1-z)/(1+z))^2$, the square of a right-half-plane coordinate. This proves the holomorphy assertion for all three transformed germs. Changing $v=q(w)$ in the coefficient residue gives, for any $n\ge0$,
$$
 [v^n]\mathcal H(v)=[w^n]\mathcal H(q(w))(1-w/4)(1+w/4)^{2n-1}.
                                                                    \tag{3}
$$
For the indicated index the last exponent equals $2p/3-7/3$. The additional factor $((1+w/4)^{2/3})^p$ is congruent to one modulo $(p,w^p)$ in the integral series ring. All coefficients of $\mathcal H$ through $n$ are $p$-integral, by the period windows and good reduction of the old level in the original fixed-coefficient proof. The same is true after composition with $q$, and $n<p$. Removing this factor proves (2). The formula for the oriented square continues to use its specified deletion of a resonant coefficient and logarithmic correction.

## Nonzero minors and their complex sizes

Let $a_j$ be the coefficients of any of the three transformed series. For $0<R<4$ there is a finite $M_R$ such that $|a_j|\le M_R R^{-j}$. For increasing nonnegative row indices $i_1,\ldots,i_m$, Hadamard's inequality gives
$$
 \left|\det(a_{i_k+j})_{1\le k\le m,\,0\le j<m}\right|
 \le m^{m/2} M_R^m R^{-\sum i_k-m(m-1)/2}.                         \tag{4}
$$
There are nonzero such minors among the first $O(m)$ rows and the first $m$ columns. To check the [linear multiplicity argument](2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md) after this change, first note that composition with a finite rational map preserves transcendence over the algebraic functions, by its local algebraic inverse. The nonzero algebraic multiplier in (1) also preserves it, using the [infinite-monodromy proof](2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md). Work in the original $t$ coordinate at the ordinary point of the period differential equation. Adjoin $w$ with $q(w)=-4t^3/27$, and the fixed cube root in (1). A Padé difference of degree at most $m$ in the $w$ coordinate, after clearing the fixed period denominators and removing any period half-power by squaring, is polynomial of bounded degree in the two periods. Taking the norm over these algebraic extensions and the old level raises the polynomial coefficient degrees in $t$ only to $O(m)$. The pole order at zero of each conjugate of $w$ is bounded independently of $m$, so its degree-$m$ evaluations can cost only $O(m)$ in the order estimate. Each old conjugate multiplies the same period ratio by an algebraic function, and changes of the branch of $w$ or its radical give algebraic coefficients. Thus transcendence excludes any identically vanishing factor for a nontrivial Padé difference. The number of period monomials is bounded independently of $m$. The cited ordinary-connection lemma on fixed symmetric powers bounds the order by $O(m)$ in $t$, hence also in $w$, since $w$ has order three in $t$ on the initial branch. Applying the linear multiplicity argument to the first $m$ columns gives the stated row range.

Taking $R$ arbitrarily close to four in (4) gives exponential decay with leading constant $\log 4$ against the sum of the row and column indices. Equation (2) transfers the individual bad-prime vanishing to this chart. A determinant argument for infinitude would additionally require an arithmetic denominator estimate and a bad-prime rank estimate for the matrix.
