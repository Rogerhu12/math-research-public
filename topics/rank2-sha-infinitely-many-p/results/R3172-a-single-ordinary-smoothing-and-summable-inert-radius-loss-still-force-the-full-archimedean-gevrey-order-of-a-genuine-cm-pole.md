# R3172 — A single ordinary smoothing and summable inert radius loss still force the full archimedean Gevrey order of a genuine CM pole

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-ordinary-smoothing-and-summable-inert-radius-loss-still-force-the-full-archimedean-gevrey-order-of-a-genuine-cm-pole.md)。以下保留全部证明正文。

# A single ordinary smoothing and summable inert radius loss still force the full archimedean Gevrey order of a genuine CM pole

Use $E_1:y^2=x^3+1$, the Néron parameter $t_E=-x/y$, the additive coordinate $z$, and $T=x^{-3}=w^6$ as in the [elliptic algebraization theorem](../notes/2026-12-13-adelic-contraction-on-the-original-cm-elliptic-quotient-forces-periodicity-and-the-sharp-complex-radius-of-an-integral-bernoulli-pole.md). The same conclusions apply in the fixed $225$ scale. Suppose a rational formal Laurent series $J(z)$ has a simple pole of residue one at zero and satisfies $J(\epsilon z)=\epsilon^{-1}J(z)$ for $\epsilon\in\mu_6$. Fix just **one** positive integer $c>1$ and write $F(z)=J(z)-cJ(cz)$. Assume the following local conditions.

* At every sufficiently large split prime the series $F$ is integral in the ordinary Igusa coordinate, where $z=\Omega_p\log(1+u)$.
* At every sufficiently large inert prime and every $n\ge0$ one has
$$
                  v_p([z^n]F)\ \ge\ -\,\frac{C(n+1)}{p^2-1}          \tag{1}
$$
with a single constant $C$. At each remaining finite prime $F$ has positive additive convergence radius.

If the regular part of $J$ is entire on the complex plane, then $J=1/z$. In particular, if it gives a nonzero native polar reading at even one ordinary prime as in [the origin and first-layer formula](../notes/2026-12-13-the-origin-and-one-primitive-torsion-value-determine-the-polar-residue-of-an-ordinary-bernoulli-kernel.md), its Hurwitz moments $a_n=(zJ(z))^{(n)}(0)$ satisfy
$$
               \limsup_{n\to\infty}
                  \frac{\log^+|a_n|}{n\log n}\ \ge\ 1.               \tag{2}
$$
When $zJ$ has positive complex radius, this limsup is exactly one and its radius is finite. This excludes every subfactorial correction under (1), even though the auxiliary smoothings can have nonintegral coefficients at infinitely many inert primes. The actual elliptic Bernoulli kernel $1/t_E$ has a nonzero polar reading, and satisfies the hypotheses: its smoothing is integral in the elliptic parameter outside fixed primes and the height-two parameter change gives (1). Its coefficient growth was computed explicitly in [the original fourth-order test](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md).

## Algebraization with infinitely many weak denominators

We give the finite-place extension needed in the proof. Suppose $f(T)\in\mathbf Q[[T]]$ has positive radius at every finite prime and its elliptic uniformization $f(T(\exp_E z))$ extends meromorphically to the whole plane. One sufficient condition for (2) of the cited algebraization theorem, namely $f(T(\exp_E rz))=R(T(\exp_E z))$ for some integer $r\ge1$ and $R\in\mathbf Q(T)$, is the following. Outside a finite set there are real $\alpha_p\ge0$ with
$$
      v_p([T^i]f)\ge-\alpha_p i,\qquad
                        \sum_p\alpha_p\log p<\infty .                 \tag{3}
$$
In fact a more general condition suffices. Let $D_m$ be the common denominator of the coefficients of $f$ through degree $m$ and write $(D_m)_{>Y}$ for its part supported above $Y$. Then it suffices that
$$
    \lim_{Y\to\infty}\limsup_{m\to\infty}
             m^{-1}\log(D_m)_{>Y}<\tfrac23\log4.                      \tag{4}
$$
In contrast to (3), condition (4) allows denominators first appearing at primes much larger than the coefficient index.

Here are the constants. Fix $Y$ containing the bad primes of the model and so large that the limsup in (4) is below some $\eta<\tfrac23\log4$. At the primes through $Y$, choose closed radii $\rho_p<1$ with product $d$ as close to one as desired. Choose one integer $r$ divisible by sufficiently high powers of those primes. The [formal multiplication contraction](../notes/2026-12-13-adelic-contraction-on-the-original-cm-elliptic-quotient-forces-periodicity-and-the-sharp-complex-radius-of-an-integral-bernoulli-pole.md) shows that $g(T)=f(L_r(T))$, $L_r(T)=T\circ[r]$, has bounds $|[T^j]g|_p\le C_p\rho_p^{-j}$ there. At every other prime $L_r$ is an integral zero-constant power series, so the prefix denominators for $g$ divide those of $f$ locally, without any dependence on $r$.

For $b_j=[T^j]g$ take the $n$-row leading Hankel determinant. At $p\le Y$ use the column and row Gauss bounds, with total exponent $n(n-1)$ per radius. Above $Y$ bound each entry in row $i$, $0\le i<n$, by the local denominator through index $n-1+i$. This gives a total logarithmic cost at the latter primes of at most
$$
       \sum_{i=0}^{n-1}\log(D_{n-1+i})_{>Y}
                  \ \le\ (\tfrac32+o(1))\eta n^2 .
$$
At the archimedean place, continuation on the inverse elliptic integral slit plane and the monic Chebyshev Hankel estimate of the cited theorem give $n!C_a^n(a/4)^{n(n-1)}$ for any $a>1$ sufficiently close to one, perturbed if needed to miss poles on the contour. Only meromorphic continuation is needed: the finitely many exterior poles are annihilated by a fixed monic factor in the test polynomials. Choose $a,d$ so $\log(a/(4d))+\tfrac32\eta<0$. The product formula now makes all sufficiently large leading determinants zero. The monic Gram argument in the same theorem gives rationality. This proves (4); (3) implies (4) with zero on the left.

## Returning to the actual elliptic quotient

Set $G(z)=t_E(z)F(z)$. The parameter transforms by $\epsilon$ under $z\mapsto\epsilon z$, hence $G=f(T)$ with $f\in\mathbf Q[[T]]$. Under the entire regular-part hypothesis $F$ is entire, while $G$ is meromorphic, including the possible poles of $t_E$. At the large ordinary primes, the integral Igusa change to the algebraic formal parameter identifies $G$ with an integral elliptic germ, since $t_E$ is integral there. The change from $t_E$ to $w$ and its inverse are integral at $p>3$.

At an inert prime let $\varrho$ have valuation $1/(p^2-1)$. The scaled height-two logarithm $z(\varrho W)/\varrho$ in the $w$-coordinate is integral. Indeed in a strictly isomorphic Honda coordinate the logarithm is $\sum_{j\ge0} W^{p^{2j}}/(-p)^j$, for which this follows from $(p^{2j}-1)/(p^2-1)\ge j$. The integral coordinate changes preserve the assertion, as in [the inert radius calculation](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md). Take any integer $D\ge\max(C,1)$. Then $z(\varrho^D W)$ and $t_E(\varrho^D W)$ each belong to $\varrho^D\mathcal O[[W]]$ and have zero constant. By (1), $t_E(\varrho^D W)F(z(\varrho^D W))$ is integral: the first factor pays the extra $C/(p^2-1)$ at the constant index of the bound. Therefore
$$
                      v_p([T^i]f)\ge -\,\frac{6Di}{p^2-1}.
$$
At the finitely many exceptions the change of analytic coordinates preserves positive radius, passing to the sixth root $w$ before grouping the invariant powers. Now (3) holds and $G(rz)$ is a rational function of the original $T$. Since $t_E(rz)$ is periodic under the original lattice, $F(rz)$ is meromorphic and periodic under it. This entire function is constant. Its $\mu_6$ type forces the constant to be zero. The Taylor coefficients in the fixed dilation equation then give $J=1/z$. If the limsup in (2) were strictly below one, division by $n!$ would give an entire $zJ$, proving (2).

## Simultaneous lower denominators from genuine first-layer units

There is also an independent quantitative consequence requiring neither (1) nor a common smoothing multiplier. At a split prime suppose $A=zJ$ is analytic on the Igusa disk, some integer $c_p$ generates $\mathbf Z_p^\times$ topologically, $J-c_pJ(c_pz)$ is integral there, and $A(0)-A(\zeta_p-1)$ is a unit in the convention of the first-layer formula. For every positive $n$ the raw rational moment $a_n$ satisfies
$$
 \begin{cases}
            v_p(a_n)=-1,&p-1\mid n,\\
            v_p(a_n)\ge v_p(n),&p-1\nmid n .
 \end{cases}                                                          \tag{5}
$$
Indeed the smoothing identity on the test $x^n$ gives
$$
          (1-c_p^n)\Omega_p^n a_n
                   =\Omega_p n\int_{\mathbf Z_p}x^{n-1}\,d\beta_{c_p} .
$$
When $p-1\mid n$, the integral agrees modulo $p$ with the unit integral of $1/x$ on the units: the nonunit contribution vanishes and $n\ge p-1>1$. That unit assertion is exactly the [first-layer formula (1)–(2)](../notes/2026-12-13-the-origin-and-one-primitive-torsion-value-determine-the-polar-residue-of-an-ordinary-bernoulli-kernel.md). Now $v_p(1-c_p^n)=1+v_p(n)$. When $p-1\nmid n$ the denominator is a unit and the remaining integral is bounded by one.

For any set $\mathcal P$ of primes with these first-layer units, write $D_N^A$ for the ordinary common denominator of $a_n/n!$ for $0\le n\le N$. Then
$$
       \log D_N^A\ \ge\
                N\sum_{\substack{p\le N\\p\in\mathcal P}}
                       \frac{\log p}{p-1}-O(N).                       \tag{6}
$$
For each such $p$ take $n=(p-1)\lfloor N/(p-1)\rfloor$. By (5) that single index gives at least $1+v_p(n!)$ denominator digits. The gap to $N$ has length less than $p$, so contributes at most $\log_p N$ to the missing factorial valuation. Legendre's formula differs from $N/(p-1)$ by $O(1+\log_p N)$ uniformly for $p\le N$. Summation costs $O(N)$ by the elementary Chebyshev bounds. In particular positive relative prime density $\delta$ forces prefix growth at least $(\delta-o(1))N\log N$. Formula (6) concerns the additive Taylor denominators of the auxiliary and holds independently of the unknown usual primary of the original curve.

For the original question, (4) gives a sufficient input directly on any meromorphic non-periodic germ conditional on all but finitely many infinite primaries: its exterior denominator cost may be positive and still fall below the displayed absolute threshold. The conclusion about (1) instead limits a proposed auxiliary before such a primary-dependent germ has been constructed.
