# The complete ramified test in linearly indexed coefficients of one window differential

Use the fixed $E,\varpi,t,U,A,w$ of [the two-centre note](2026-12-05-a-two-centre-rational-beta-window.md), so $t=-x/y$, $w=\log_E(t)$, $dA=Mg\varpi$, and $A=e_1\log U$ has order at least seven. The nonzero formal $\pi$-division points are denoted $[a]T$, $a\in\mathbf F_p^\times$. Let $S_p=\sum_{a\ne0}\omega_p(a)^{-1}\log_p U([a]T)$ be the complete original sum of [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md). The $\mu_6$-definition of $A$ gives exactly the same sum if $\log_p U([a]T)$ is replaced by $A([a]T)$.

For all sufficiently large $m$ use the same rational polynomial, and the same formal differential with rational Taylor coefficients expressed in its window parameter, for every good split $m<p<2m$:
$$
 \varpi=\sum_{j\ge1}b_{j-1}t^{j-1}dt,\qquad
 s=s_m(t)=\sum_{1\le j\le m}\frac{b_{j-1}}j t^j,\qquad
 H_m(s)\,ds=\frac{A(t)}{w(t)}\varpi .
$$
The linear coefficients of $w,s$ are one. All $b_j$ are integral at good primes of this model; at the fixed exceptional primes the degree-$m$ truncation incurs only a fixed exponential-in-$m$ scaling. Thus the polynomial coordinate has a common denominator of logarithmic size $O(m)$. It is the ordinary Taylor truncation of a fixed logarithm and its construction uses no CRT. The coefficient-height claim about this coordinate does not assert the same bound for $H_m$.

Put $e=p-1$. Take any integer $h_p$ prime to $p$ with
$$h_p\equiv -\big([t^p][p]t\big)^{-1}\pmod p .$$
Here $[p]t$ is the formal multiplication-by-$p$ series; its reduction starts with a unit multiple of $t^p$ by ordinarity. For $k=4,\ldots,9$ let
$$N_k=1+ke,\qquad \lambda_k=\prod_{\substack{4\le l\le9\\l\ne k}}\frac{-N_l}{N_k-N_l}.$$
All $\lambda_k$ are $p$-integral. There is an eigenuniformizer $v$ of the first-layer field with $v^e=p h_p$ such that
$$
 \sum_{k=4}^{9}\lambda_k(p h_p)^k[s^{ke}]H_m(s)
  \equiv-v^{-1}S_p\pmod{p^4}.
 \tag{1}
$$
The right hand side lies in $K_\mathfrak p=\mathbf Q_p$, with valuation $v_p(S_p)-1/e$. Thus (1) uses the same strict threshold four as the original sufficient test. The scalar $h_p$ uses only the ordinary formal-group coefficient, independently of the complete logarithmic sum. The only $p$-dependence on the left apart from explicit scalar parameters is the choice of six coefficient indices of the one window series. In fact $H_m$ is a series in $s^6$, so in that variable its largest index is $3(p-1)/2$.

**Uniform near-diagonal action at the first layer.** At each $p$ in this window $s\in t+t^2\mathbf Z_p[t]$ and its inverse in $\mathbf Z_p[[s]]$ also has linear term one. Both act isometrically and inversely on the open formal disk. For $\lambda\in\mathbf Z_p$ the series $[\lambda](t)=w^{-1}(\lambda w(t))$ is integral: each coefficient is a polynomial in $\lambda$ over $\mathbf Q_p$ and is a limit of coefficients of ordinary integer multiplication. Since $s$ agrees with $w$ through degree $m$ and $w([\lambda]t)=\lambda w(t)$, the integral difference $s([\lambda]t)-\lambda s(t)$ lies in $t^{m+1}\mathbf Z_p[[t]]$. Take $\lambda=\omega_p(a)$. Its action on $E[\pi]$ equals $[a]$. Each nonzero $t([a]T)$ has valuation $1/e$.

Write $s_a=s([a]T)$ and first put $v'=e^{-1}\sum_a\omega_p(a)^{-1}s_a$. Then $v'$ has tame eigencharacter $\omega_p$ and valuation $1/e$, and
$$v_p\big(s_a/(\omega_p(a)v')-1\big)\ge m/e.$$
Also $v'^e/p$ is a unit in $\mathbf Q_p$ with residue the reduction of $t(T)^e/p$. The formal equation $[p](t(T))=0$ gives this residue as $-([t^p][p]t)^{-1}$: after division by $t(T)$, all intermediate coefficients in degrees $1,\dots,p-2$ of $[p]t/t$ vanish modulo $p$, while degrees above $e$ have valuation greater than one. Hence $p h_p/v'^e\in1+p\mathbf Z_p$. Its unique $e$-th root in that group gives $v/v'$ and $v^e=p h_p$. The units $1+x_a=s_a/(\omega_p(a)v)$ satisfy $v_p(x_a)\ge\min(m/e,1)>1/2$.

**Extraction of the pole terms.** At the nonzero first-layer points the differential $A\varpi/w$ has simple poles with residues $A([a]T)$, since $dw=\varpi$. In the $s$ coordinate subtract the corresponding functions $A([a]T)/(s-s_a)$ from $H_m(s)$; call the remainder $J_m(s)$. Choose the closed disk of radius $p^{-1/(8e)}$, allowing a finite extension for its radius. It contains no second-level zero of $w$, because $1/(8e)>1/(pe)$, and $J_m$ is regular on it. Its Gauss norm there is at most one, uniformly in this window. Indeed $v_p(t)=v_p(s)=\delta=1/(8e)$ on the boundary and $ds/dt$ and $\varpi/dt$ are units. In $w=\sum b_{j-1}t^j/j$ the term of index $j=p$ has unique minimal valuation $p\delta-1$. Its coefficient numerator $b_{p-1}$ is a unit: comparing degree $p$ in $w([p]t)=p w(t)$ gives $b_{p-1}\equiv[t^p][p]t\bmod p$. For indices $j$ prime to $p$ the valuation is at least $\delta$; for other multiples of $p$ with $v_p(j)=1$ it exceeds $p\delta-1$; and $p^a\delta-a>p\delta-1$ for all $a\ge2$ as $p>8$. On the same circle, every term of every logarithm defining $A$ has valuation strictly greater than $p\delta-1$, since $U-1$ has integral contact five and $v_p((U-1)^j/j)\ge5j\delta-v_p(j)$. Thus $A/w$ is bounded by one. The subtracted simple-pole terms are also bounded by one: $v_p(A([a]T))\ge5/e$ by the same contact and $v_p(s-s_a)=\delta$ on that circle. The bound for the analytic remainder follows by the maximum modulus principle.

The coefficient error after multiplying $[s^{ke}]J_m$ by $(p h_p)^k$ has valuation at least $k-ke\delta=7k/8>3$. It belongs to $\mathbf Q_p$ by Galois stability of the pole packet, hence has valuation at least four. The polar contribution is exactly
$$
 -(p h_p)^k\sum_{a\ne0} A([a]T)s_a^{-N_k}
  =-v^{-1}\sum_{a\ne0}\omega_p(a)^{-1}A([a]T)(1+x_a)^{-N_k}.
$$
The differences $N_k-N_l=(k-l)e$ are $p$-units. Lagrange interpolation at zero gives $\sum\lambda_k=1$ and $\sum\lambda_k\binom{-N_k}{j}=0$ for $1\le j\le5$. The remaining binomial coefficients are integral as $N_k$ are positive integers. Consequently $\sum_k\lambda_k(1+x_a)^{-N_k}=1+O(x_a^6)$, whose error has valuation strictly greater than three. The factors $A([a]T)/v$ have positive valuation. Summing over the whole stable packet, the error lies in $\mathbf Q_p$ and therefore has valuation at least four. This proves (1). On a shorter fixed window $m<p<c m$ with $1<c<4/3$, the same argument with just $k=4,5,6,7$ works since $4m/e>3$.

The reduction does not itself yield a modular rank drop for a fixed matrix: the individual sampling indices are $k(p-1)/6$ in the coordinate $s^6$ and the common coefficients still require a global height analysis.

## Sources

- [R1139, the fixed unit, its contact and the differential of its logarithmic projection](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md).
- [R1142, the complete original ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md).
- [The two-centre rational beta window and the actual first-layer poles of the origin germ](2026-12-05-a-two-centre-rational-beta-window.md).
