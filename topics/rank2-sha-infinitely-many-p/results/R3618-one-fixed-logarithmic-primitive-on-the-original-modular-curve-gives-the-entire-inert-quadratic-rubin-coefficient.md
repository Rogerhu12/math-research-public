# R3618 — One fixed logarithmic primitive on the original modular curve gives the entire inert quadratic Rubin coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-logarithmic-primitive-on-the-original-modular-curve-gives-the-entire-inert-quadratic-rubin-coefficient.md)。以下保留全部证明正文。

# One fixed logarithmic primitive on the original modular curve gives the entire inert quadratic Rubin coefficient

Fix the original cubic mark $\xi$ for $F_{19}$ or $F_{37}$, and let $\ell$ be a sufficiently large inert prime of $\mathbf Q(\sqrt{-3})$. Write $b=(\ell+1)/3$ and let $\mathcal P_\ell$ be the $b$ distinct numbers $j(E_0/L)/1728$ for cyclic subgroups of order $\ell$ of the CM elliptic curve of invariant zero. Every member has valuation $1/b$. Use the fixed old test, with the transported marking, of the [complete tables on one modular curve](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md). Put
$$
 u(x)={}_2F_1(1/12,1/12;2/3;x),\quad
 v(x)={}_2F_1(5/12,5/12;4/3;x),\quad
 C(x)=\frac{H_\xi(x)}{\sqrt{1-x}\,v(x)},\qquad
 I(P)=\int_0^P C(x)\frac{dx}{x}.
$$
These are fixed germs for each choice of the old mark. In particular $C(0)=0$. The individual first integrals and the auxiliary analytic functions used below converge on a disc strictly larger than the first CM circle, for each fixed $\ell$.

Let $d_2$ be the quadratic coefficient of the true [factorial-weight series](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md), with shift zero. Then
$$
 \boxed{\displaystyle
       d_2=b\sum_{P\in\mathcal P_\ell}\int_0^P
                   \log_\ell\!\left(x\,v(x)^3/u(x)^3\right)dI(x).}       \tag{1}
$$
The argument of the logarithm is exactly the cube of the horizontal period coordinate $s_1$. Here $s_1$ is a quotient of two horizontal periods. The formula uses its fixed analytic germ on the marked chart. Algebraicity of this quotient and an interpretation of the primitive as an abelian logarithm do not follow from the construction: even the first differential involves the reciprocal horizontal period $1/v$ (in the complex period coordinate it is proportional to $E_\xi(\tau)d\tau/(\tau-\omega)$). Its denominator in (1) vanishes at each upper endpoint. The convergent endpoint rule in the proof includes these logarithmic singularities. In particular (1) involves neither a separately chosen nonvanishing analytic factor depending on $\ell$ nor a double integral over two variable endpoints.

In the coordinates of the [original Rubin comparison, (11)–(12)](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md),
$$
 \sum_P I(P)=0,\qquad
 d_2=D_\eta(0)\log(\rho(\gamma)^{\ell+1})^2[T^2]\mathcal R_{n,\ell}.     \tag{2}
$$
Here $\eta=\xi^{-1}$ is the rank-zero companion, $D_\eta(0)$ is a unit for large $\ell$, and $\gamma$ generates the pro-$\ell$ local torus. Thus nonvanishing of the *single* complete trace in (1) implies finiteness of the whole usual primary group of the fixed cubic at $\ell$. Its scalar is evaluated on the original deformation disc, including the old marking.

## Extracting the full second coefficient

Choose $\pi^b=\ell$, use the scaled coordinate $z=x/\pi$ and set
$$
 B=(u/v)(\pi z)=1+wz^b+Z(z),\quad w=\ell[x^b]u,\quad
 X=\frac{1+Z(z)}{wz^b},\quad T=1+X .
$$
On a slightly exterior annulus $|z|>1$ one has $\|X\|<1$ and $\|Z\|<1$. For the annular residue use $dI=C(\pi z)dz/z$. The factorial-weight series uses the kernels
$$
 K_{k,t}(R)=
 \begin{cases}
 \binom Rt\binom{\ell R}{k-t}/\binom kt,&t\le k,\\
 \binom Rt\binom tk/\binom{\ell R+t-k}{t-k},&t>k .
 \end{cases}
$$
Their coefficients are multiplied by $w^{-t}[z^{bt}]C(\pi z)Z^k$. All terms with $t=0$ vanish here. For $t\ge1$ the second coefficient equals
$$
 [R^2]K_{k,t}(R)=
 \begin{cases}
 (-1)^{t-1}\binom tk(-H_{t-1}-\ell H_{t-k})/t,& k\le t,\\
 \ell(-1)^{k-2}/(t(k-t)\binom kt),&k>t ,
 \end{cases}
$$
where $H_j=\sum_{i=1}^j1/i$ and $H_0=0$. This follows by differentiating the products defining the binomials at zero, keeping the denominator in the $t>k$ range. To sum over $k$, the term proportional to $\ell$ is exactly $(-1)^{t-1}/t$ times the $Z^k$ coefficient of $(1+Z)^t(\log(1+Z)-H_t)$. Indeed it is obtained by differentiating $\binom sk$ at $s=t$ and subtracting $H_t\binom tk$, also for $k>t$. The remaining term gives $-H_{t-1}(1+Z)^t$. The identities $\sum H_{t-1}z^t/t=\tfrac12\log^2(1-z)$ and $\sum z^t/t^2=\operatorname{Li}_2(z)$ now give
$$
 d_2=\operatorname{Res}_{\rm ann}
       \left(\frac{\ell+1}{2}\log^2 T+
             \ell\log(1+Z)\log T+\ell\operatorname{Li}_2(-X)\right)dI . \tag{3}
$$
The polynomial factors in the denominators of these sums do not affect convergence on the chosen smaller annulus. Alternatively the exponential coefficient bound in the factorial-weight expansion gives the termwise operations at any fixed Taylor degree.

Factor $T=\tau\prod_{\beta}(1-\beta/z)$, $\beta=P/\pi$, where
$$
 \tau(x)=\frac{(u/v)(x)}{u_b\prod_{P\in\mathcal P_\ell}(x-P)},
 \qquad u_b=[x^b]u.
$$
This is an analytic unit close to one on a slightly enlarged closed CM disc: after scaling, $B$ has reduction $1+wz^b$, and its simple zeros lift precisely those of this reduction. On the chosen annulus $\log T=\log\tau+\sum_\beta\log(1-\beta/z)$. Set $J(P)=\int_0^P I(x)dx/x$. For $C=\sum_{m\ge1}C_m x^m$ put
$$
 \mathcal D(P,Q)=\sum_{i,j\ge1}C_{i+j}\frac{P^iQ^j}{ij}.
$$
This analytic kernel includes the diagonal. Equivalently it is the double primitive, zero on the two coordinate axes, of the analytic divided difference $(C(P)/P-C(Q)/Q)/(P-Q)$.

For any analytic $U$ on the enlarged disc with $I(0)=0$, the annular coefficient calculation gives
$\operatorname{Res}\log(1-\beta/z)U\,dI=-\int_0^P U\,dI$.
The square of the two external logarithms contributes $\mathcal D(P,Q)$. For the dilogarithm use $d\operatorname{Li}_2(-X)=-\log T(d\log(1+Z)-b\,dz/z)$ and integrate by parts. The terms involving $\log(1+Z)$ combine by the product rule into $-\ell\sum_P I(P)\log(1+Z(\beta))$. At $z=\beta$ one has $1+Z=-w\beta^b$; constant logarithms multiplying $\sum I(P)$ vanish by (2). All terms on this annulus are single-valued analytic series, so integration by parts has no boundary term. The result in the unscaled coordinates is
$$
 d_2=\frac{\ell+1}{2}\sum_{P,Q}\mathcal D(P,Q)
        -(\ell+1)\sum_P\int_0^P\log\tau\,dI
        +\ell b\sum_P J(P)-\ell b\sum_PI(P)\log_\ell P .               \tag{4}
$$
Changing $\log_\ell\pi$ affects only the vanishing sum in (2).

## Endpoint regularization and the cancellation of the moving polynomial

For two endpoints define $A(P,Q)=\int_0^P\log_\ell(1-x/Q)dI(x)$. For $P\ne Q$ its explicit definition, valid at their common radius, is
$$
 A(P,Q)=\sum_{m\ge1}\frac{C_m}{m}
  \left[(P^m-Q^m)\log_\ell(1-P/Q)
              -\sum_{j=1}^m Q^{m-j}P^j/j\right].                       \tag{5}
$$
At $P=Q$ set the first term inside the brackets equal to zero. This is precisely the value of the regular part of the logarithmic primitive at its logarithmic endpoint. For a monomial it follows by integrating $x^m/(x-Q)$ after polynomial division. For the full series, $C_m P^m$ decays exponentially while $m,j$ in the denominators cost at most polynomial factors. Formula (5) is therefore a convergent definition for each pair, including coincident endpoints. Near zero the monomial primitive has constant zero and derivative $\log_\ell(1-x/Q)x^{m-1}dx$. The same monomial formula, using the local logarithm on the complement of $Q$, continues the primitive to the chosen endpoint.

Symmetrizing in $P,Q$ gives
$$
 \mathcal D(P,Q)=(I(P)-I(Q))\log_\ell(P/Q)-J(P)-J(Q)-A(P,Q)-A(Q,P).  \tag{6}
$$
In fact the difference of the two logarithms is $\log_\ell(-P/Q)=\log_\ell(P/Q)$. In the polynomial pieces one uses $1/(ij)=(1/i+1/j)/(i+j)$; the extra summands with $j=m$ in (5) are exactly $J(P)$ and $J(Q)$. At coincident endpoints this gives the same identity directly. Summing (6) and using (2) yields
$$
 \frac12\sum_{P,Q}\mathcal D(P,Q)
       =b\sum_P I(P)\log_\ell P-b\sum_P J(P)-\sum_{P,Q}A(P,Q).
$$
On the other hand the endpoint integral of $\log_\ell(u/v)$ is the integral of the analytic $\log\tau$, plus the sum of the regularized $A(P,Q)$, plus $\log_\ell(u_b\prod_Q(-Q)) I(P)$. This follows from the Weierstrass factorization above and provides an explicit finite prescription for any logarithms in (1). It coincides with continuation of the germ at zero with its fixed choice of local logarithm. The constant drops out on summing over $P$. Consequently all the $A(P,Q)$ and the moving analytic unit in (4) are absorbed in the fixed logarithm of $u/v$, giving
$$
 d_2=b\sum_P\big(I(P)\log_\ell P-J(P)\big)
          -(\ell+1)\sum_P\int_0^P\log_\ell(u/v)\,dI .
$$
The expression $I(P)\log_\ell P-J(P)$ is the primitive of $\log_\ell x\,dI$ with zero constant at zero. Now $\ell+1=3b$ gives (1). One can use the standard branch $\log_\ell\ell=0$. For another branch, all ratios of distinct endpoints are units and so are $1-P/Q$ for $P\ne Q$, by the simple distinct reductions after scaling. The changes in the remaining constant logarithms and in $\log_\ell P$ are constant across the CM orbit and multiply $\sum I(P)=0$. Thus the complete value is independent of that branch.

The [signed definite comparison](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) reads the order in (2) by the true integral definite first moment. Formula (1) now supplies one fixed one-variable logarithmic primitive for its quadratic test, with every moving factor in (4) accounted for. The unweighted trace of the same primitive's differential once integrated is zero by (2). An upper bound on the order, or a proof that the logarithmically weighted trace (1) is nonzero on infinitely many primes, still requires an arithmetic estimate.
