# The real jump and a fixed row excess for the original inert kernels, with an unscaled Hankel bound

Write $F(v)=\sum_{n\ge0}a_nv^n$ for either of the two original kernels $\mathcal H,\mathcal J$ in [the slit continuation](2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md). That proof retains the degree-90 theta coefficients and all six marked Eisenstein terms, respectively. Both germs have real rational Taylor coefficients. We show that there is a fixed integer $d=d_F$ such that for **every** $m\ge1$ the first $m$ columns of the original Hankel matrix have full rank among the rows numbered $0,\ldots,m+d-1$. Any $m$-row minor there, evaluated in the original rational coefficient lattice, satisfies for fixed $1<R<4$
$$
 \log|\det(a_{i_k+j})_{1\le k\le m,\ 0\le j<m}|
       \le -m(m-1)\log R+O_{F,R,d}(m\log(m+1)).
 \tag{1}
$$
Here zero minors satisfy the upper bound as well. In particular a nonzero minor with this inequality exists at every matrix size. The earlier [linear bound](2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md) uses an ordinary differential connection. For these two real germs the boundary values give the fixed excess $d$ and the archimedean estimate on the **same rational minors**.

## Periods on both sides of the slit

On the smooth family $E_t:Y^2=X^3+tX+1$ put $v=-4t^3/27$, $K=tB$, with $A,B$ the two hypergeometric series of the slit proof. On any continued marking, the periods for initial cycles $v_0\in\Lambda_1$ are
$$
 v_0 A(t)-\bar v_0 K(t)/(6A_{\Lambda_1}),
$$
as in [the six marked Eisenstein terms](2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). Continuation transports a positively oriented symplectic basis. Thus the real-linear map in this display has strictly positive determinant, proportional to the area of the actual period lattice. In particular $|A|^2-|K/(6A_{\Lambda_1})|^2>0$. If $K=0$, the two periods are simultaneously a complex multiple of the initial equianharmonic ones. This gives $j(E_t)=0$, hence $t=0$ on the smooth finite family. Thus on every sheet over $v\notin\{0,1,\infty\}$ both $A$ and $B$ are nonzero. The old theta factors extend holomorphically along every such path, by their formulas in the periods and the normally convergent unary and joint theta sums. In particular the two boundary values $F_\pm(t)$ on the open real cut $1<t<\infty$ are real analytic as functions of $t$, with $F_-=\overline{F_+}$.

Both ends have moderate growth in a slit annulus, including the two boundary banks. At $1$, the zero-balanced Gauss equations give period solutions of the form $g+h\log u$ with $g,h$ holomorphic in $u=1-v$. At infinity, the two exponents differ by $1/2$ for both periods, so there are convergent Puiseux expansions after a fixed root substitution. These are the Frobenius expansions of the two regular-singular hypergeometric equations. The two old factors are algebraic, so likewise have convergent Puiseux expansions at both ends. Nonzero factors in a denominator have a leading power times a leading logarithmic power, bounding the inverse by a fixed power of the inverse distance. These bounds are uniform on each of the bounded argument intervals of the slit and suffice also after taking the specified square root of $A$.

More precisely the real jump $\operatorname{Im}F_+(t)$ has finitely many zeros in $1<t<\infty$ unless it vanishes identically. Locally on a bank at an endpoint take a positive small real root parameter $s$, absorbing the Puiseux denominators of all algebraic factors. After clearing denominators, the difference of the two bank values for $\mathcal J$ is a finite polynomial in $\log s$ with convergent meromorphic coefficients in $s$. Such a nonzero expression has a fixed nonzero leading term: take the smallest power of $s$ and then the largest power of $\log s$ at that order. Thus it has no zeros sufficiently close to zero. For $\mathcal H$, write the same difference after clearing denominators as $b_+\sqrt{A_+}-b_-\sqrt{A_-}$. The difference $b_+^2 A_+-b_-^2 A_-$ has the preceding finite log-polynomial description. If it is identically zero, the two nonzero terms have constant ratio $+1$ or $-1$ on a sufficiently short real interval. The factors $b_\pm$ have the same finite leading-term property, and the square-root branches are continuous there. Thus on this interval the jump either vanishes identically or has no zeros. Isolated zeros on a compact subinterval are finite by real analyticity.

The jump cannot vanish identically. Otherwise the upper and lower continuations coincide along the cut and give a single-valued holomorphic function off $1$ in the finite plane. Moderate growth at $1$ and infinity gives meromorphic continuation to the sphere, hence rationality. This contradicts the [infinite-monodromy proof](2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md) for the actual marked function. In particular there is a real open subinterval where the jump has a nonzero fixed sign.

## A signed moment formula for the original coefficients

Let $\Lambda(x^n)=a_n$ and extend linearly to real polynomials. Define $\rho(x)=\operatorname{Im}F_+(1/x)/\pi$ for $0<x<1$. Choose fixed nonnegative integers $a,b$ large enough for the endpoint growth just proved, and put $g_0(x)=x^a(1-x)^b$. Then for every polynomial $Q$
$$
 \Lambda(g_0 Q)=\int_0^1 g_0(x)Q(x)\rho(x)\,\frac{dx}{x}.           \tag{2}
$$
Indeed the coefficient functional is the contour integral of $F(v)g_0(1/v)Q(1/v)\,dv/v$ around zero, divided by $2\pi i$. Deform to the two banks: the factor at $1/v=1$ kills the small-circle boundary at the finite endpoint, and its zero at $1/v=0$ kills the large-circle boundary. The powers $a,b$ are independent of $Q$, which is bounded at these endpoint arguments. The bank difference gives (2), including its sign. Thus endpoint poles or nonintegrable bank singularities of the unmodified germ introduce no unaccounted terms.

Choose a real polynomial $g_1$ whose simple roots in $(0,1)$ are precisely the sign-changing zeros of $\rho$, and choose its sign so that $g_1\rho\ge0$. Set $g=g_0g_1$, $d=\deg g$. For every nonzero real polynomial $P$ we have $\Lambda(gP^2)>0$: the integrand is nonnegative and strictly positive on some open interval. The use of this real polynomial only proves rank; the selected minors themselves still have their original rational entries. A dependence of the first $m$ columns on the first $m+d$ rows would give a nonzero polynomial $P$ of degree $<m$ orthogonal under $\Lambda(PQ)$ to every $Q$ of degree $<m+d$. Taking $Q=gP$ contradicts the strict inequality. This proves the fixed row excess.

## The same minors with no coordinate denominator

The two-variable kernel of the original Hankel matrix is
$$
 K_F(x,y)=\frac{xF(x)-yF(y)}{x-y}.
$$
Write $q(w)=w/(1+w/4)^2$. This is single-valued and injective on $|w|<4$ with image the original slit. The composed kernel $K_F(q(u),q(v))$ is holomorphic on the entire bidisk of radius four: the only possible coincidence of the two arguments is $u=v$, where the divided difference is regular. Its coefficient tensor is $L H L^{\mathsf t}$ with $H=(a_{i+j})$ and $L_{ij}=[u^i]q(u)^j$. This lower triangular matrix has diagonal one. In particular its first square determinants equal those of $H$ exactly.

For nonprincipal row sets as above let $C=LHL^{\mathsf t}$ and take the first $m$ columns. The column change has determinant one. On the row side invert $L$ and apply Cauchy–Binet within the first $m+d$ rows. Write $q^{-1}(u)=uV(u)$ with $V$ analytic and $V(0)=1$. For $j\le i<m+d$, Cauchy's inequality on a circle of radius $1/(c(m+d))$, with $c$ fixed sufficiently large, gives
$$
 |(L^{-1})_{ij}|=|[u^{i-j}]V(u)^j|\le C_0(c(m+d))^{i-j}
$$
for a fixed $C_0$. In any nonzero Leibniz term of an $m$-row minor of this row change the sum of nonnegative index differences is at most $dm$, the difference between the largest and smallest possible sums of $m$ distinct indices in the rectangle. Thus each minor costs $\exp(O_d(m\log(m+1)))$ and there are only $\binom{m+d}{d}$ intermediate row sets. Finally Cauchy's estimate on the bidisk of radius $R<4$ and Hadamard's inequality give $|\det C_{I,J}|\le m^{m/2}M_R^m R^{-m(m-1)}$ for the first $m$ columns and any $m$ increasing rows, where $M_R$ is finite. Combining these estimates proves (1). No $2$-adic denominator from $q$ has been assigned to the original rational matrix. While the true nonzero minors now have a fixed excess of rows and a common archimedean saving, the bad-prime rank bound for these same entries is still an independent arithmetic question.


## Dividing the native sequence by the two linear factors

The conclusions about rank and the unscaled estimate (1) also hold for the rational coefficient sequence $b_n=a_n/(3n+2)^2$ of either original kernel. Let $F_0=F$ and $(3v\partial_v+2)F_j=F_{j-1}$ for $j=1,2$, taking the solution holomorphic at zero. On the slit these solutions may equivalently be defined by
$$
 F_j(v)=\int_0^1 t\,F_{j-1}(t^3v)\,dt .
$$
Compact uniform convergence gives the single-valued holomorphic solutions and the exact coefficient divisors. At any point of the open cut each bank extends holomorphically through its own neighborhood by the regular ordinary differential equation. Taking an antiderivative at $1$ or infinity preserves moderate sectorial growth, including the possible additional logarithm. On $u>1$ the real jumps $J_j(u)=\operatorname{Im}F_{j,+}(u)$ satisfy
$$
 \frac{d}{du}\big(u^{2/3}J_j(u)\big)
              =\tfrac13 u^{-1/3}J_{j-1}(u).
$$
Since $J_0$ has finitely many zeros, Rolle's theorem gives the same conclusion successively for $J_1,J_2$. Neither divided germ is rational: applying its Euler differential operator back to a rational function would make $F$ rational. Their jumps are nonzero as well. The signed moment argument now applies with fixed endpoint powers and sign polynomial appropriate to each divided germ, and the very same bidisk composition proves (1) for their rational minors.

For example, take the original $\mathcal H$ and an inert $p$, with $n_0=(p-2)/3$ and $h=n_0+1$. In $0\le n<2h-1$, the coefficients $a_n$ have at most one $p$ in their denominators. Indeed $A$ has only the denominator resonance starting at $h$ in this window, its coefficients have valuation at least $-1$, and $B$ is integral with unit constant in this window. In taking $\sqrt A$, a product with two factors of negative valuation would have degree at least $2h$, and binomial coefficients of exponent $1/2$ are $p$-integral. The other fixed factors are integral outside finitely many primes. The same argument gives integrality of $a_n$ for $n<h$. Within that range of matrix entries $p^2 b_n\bmod p$ is supported at $n=n_0$, where it equals $a_{n_0}\bmod p$. There is no second multiple of $p$ among the values $3n+2$ in this window. If $0\le i,j<m$ and $2m-2<2h-1$, the rank of the matrix $(p^2b_{i+j})\bmod p$ is therefore either zero, or exactly the number of pairs $(i,j)$ with $i+j=n_0$, according as this native coefficient vanishes or is a unit. The same statement with its actual pair count holds in any allowed rectangle. The original bad-prime hypothesis forces the zero case by the native coefficient test. This comparison saves an entire anti-diagonal of leading denominator terms of the divided matrix relative to its own unconditional bound. It gives no automatic improvement relative to the undivided matrix: the archimedean bound has the same leading constant, and at $n_0$ the divided coefficient may still have a simple denominator even when $a_{n_0}$ is divisible by $p$.
