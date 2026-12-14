# R4531 — One complex unit-disc series has the exact inert radii of the two original Fermat derivatives and split denominators in an arbitrarily thin progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-complex-unit-disc-series-has-the-exact-inert-radii-of-the-two-original-fermat-derivatives-and-split-denominators-in-an-arbitrarily-thin-progression.md)。以下保留全部证明正文。

# One complex unit-disc series has the exact inert radii of the two original Fermat derivatives and split denominators in an arbitrarily thin progression

Fix any multiple $m\ge3$ of three and any $0<\varepsilon<1$. There is one explicit $F(T)=1+\sum_{n\ge1}c_nT^n$ over $K=\mathbf Q(\sqrt{-3})$ with the following properties.

* In both complex embeddings its radius is exactly one, it has no zero in the open unit disc, and $|c_n|\ll_\varepsilon n^{-1+\varepsilon}$.
* Away from a fixed finite set, every split denominator prime of any $c_n$ is $1\bmod m$. The allowed split-prime progression can therefore have arbitrarily small density.
* At each sufficiently large inert $p$, let $s$ be the smaller of $v_p(B'_{19}(0))$ and $v_p(B'_{37}(0))$, with valuation of zero equal to infinity. These are the two [original signed definite derivatives](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) at that prime. If $s=\infty$, every $c_n$ is $p$-integral. If $s<\infty$, the first nonintegral coefficient is exactly $c_{p^{2s+2}}$, of valuation $-1$, and the $p$-adic radius of $F$ is exactly
$$
                       p^{-1/((p-1)p^{2s+1})}.                          \tag{1}
$$

Consequently an infinite set of inert denominator primes for this one fixed series suffices to give one of the two fixed rank-two Fermat cubics with finite whole usual primary group at infinitely many primes. The control of split primes is a support bound, not an upper bound on the size of their denominators.

## A rational coordinate eliminating the old external poles

Use the [two fixed norm-one products](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md) $W_q(n)\in K^1$ for $q=19,37$. Their initial values are reciprocal non-torsion elements $w_q=( (3+\omega)/(3+\bar\omega))^{\pm144}$. Let $d=\varphi(m)$, choose a large integer $h>1$, and put
$$
 P(Z)=h^d\Phi_m(Z/h),\qquad
 R(Z)=\frac{2-Z-Z^{-1}}{P(Z)P(Z^{-1})}.                                 \tag{2}
$$
At every norm-one $Z\in K$ this is a nonnegative rational number. Its complex bound is $4/(h-1)^{2d}$ since the roots of $P$ have absolute value $h$. Take $h$ large enough that $|R(z_1)\pm\sqrt{-3}\,R(z_2)|\le\varepsilon$ for all $|z_1|=|z_2|=1$. Also require $R'(w_q)\ne0$ for both $q$. This holds for every sufficiently large $h$ because after multiplication by $h^{2d}$ the derivative tends to $-1+w_q^{-2}\ne0$. We exclude the finitely many primes at which one of these derivatives fails to be a unit or a fixed denominator or scaling used below is bad.

At a split prime $l\nmid hm$, consider either place over $l$. If $v(Z)\ne0$, the pole of $Z$ or $Z^{-1}$ has order multiplied by $d\ge2$ in the denominator and by one in the numerator. The opposite polynomial factor has unit constant term. Thus $R(Z)$ is integral. If $v(Z)=0$, a denominator requires $Z/h$ or $Z^{-1}/h$ of exact order $m$ in $\mathbf F_l^\times$. In particular $l\equiv1\bmod m$. This holds even when the global product $Z$ had a split denominator of arbitrarily large order. At inert $p$, $Z$ is automatically a unit. If either factor of the denominator vanishes modulo $p\nmid hm$, taking norms from $\mathbf F_{p^2}$ shows $p\mid h^{2m}-1$, a fixed finite exception. Thus (2) is integral on all norm-one points at every remaining inert prime and preserves congruences there. On the residue class of $w_q$ it preserves the exact valuation of a difference, by its unit derivative.

## One sequence with the required Frobenius action

Let $\mathcal I$ be the inert rational primes exceeding three. Define
$$
 D(n)=\prod_{l\in\mathcal I}l^{\lfloor v_l(n)/2\rfloor},\qquad
 e(n)=(-1)^{\sum_{l\in\mathcal I}v_l(n)},\qquad \delta=\sqrt{-3}.
$$
All the arguments $D(n)^2$ are prime to $3,19,37$. No value of the norm-one comparison at a multiple of its old conductor is used. Put
$$
 b_n=R(W_{19}(D(n)^2))+\delta e(n)R(W_{37}(D(n)^2)),\qquad
 F(T)=\exp\left(\sum_{n\ge1}\frac{b_n}nT^n\right).                       \tag{3}
$$
The conjugates of $b_n$ have absolute value at most $\varepsilon$, so the expression converges and is nonzero on the complex unit disc. Coefficientwise it is majorized by $(1-T)^{-\varepsilon}$, proving the asserted estimate. For real $T\uparrow1$ the real part of the exponent tends to positive infinity. All its terms are nonnegative, and on the positive-density set of squarefree integers $D(n)=1$ with fixed $R(w_{19})>0$. Thus $|F(T)|\to\infty$ and the radius in either embedding is exactly one.

Let $\sigma$ be unramified Frobenius at a good prime $p$. For an inert $p\in\mathcal I$, one has $\sigma(\delta)=-\delta$, exactly compensating $e(n/p)=-e(n)$ when $p\mid n$. At an odd exponent of $p$ the two $D$ indices agree. At an even exponent $v_p(n)=2t\ge2$, put $a=D(n/p^{2t})$. The two rational coordinates of $b_n-\sigma b_{n/p}$, up to the indicated sign of the second, are the differences
$$
             R(W_q(p^{2t}a^2))-R(W_q(p^{2t-2}a^2)),\qquad q=19,37.     \tag{4}
$$
The Hecke multiplier $a^2$ is prime to $3pq$. The norm-one theorem gives the quotient of these two $W$ arguments residue one. Its logarithm modulo $p^{2t}$ is a unit times $p^t a_{a^2}(f_0)B'_q(0)$, with the fixed units and generator stated in that theorem. Thus every difference in (4) has valuation at least $\min(2t,t+v_p(B'_q(0)))$. When $a=1$ all the arguments lie in the residue class of $w_q$, by induction using the residue-one quotients. At $a=1$ and $t>v_p(B'_q(0))$ the valuation is exactly $t+v_p(B'_q(0))$, by the unit derivative in (2). In fact all the multipliers here are themselves $p$-units, since $a_{a^2}(f_0)=(-1)^{\Omega(a)}a$ for $a$ supported on inert primes distinct from $p$. At an inert prime $1,\delta$ form an integral basis after inverting two and three and are independent over the residue field of $\mathbf Q_p$. There is no cancellation between the two rational coordinates in (4).

At split $p$ outside the indicated progression and exceptions, $b_n$ is integral for every $n$ and $b_n=b_{n/p}$ whenever $p\mid n$, since $p$ is absent from $D,e$ and $\sigma$ is the identity. The same construction with either rational coordinate alone gives a fixed rational series recording that individual target (omit the sign $e$ when retaining just the second coordinate).

## Integral coefficients and the radius at a successful prime

We give the local argument in full. In the unramified coefficient ring $O$ at $p>3$, set
$$
 d_n=\begin{cases}
    b_n/n,&p\nmid n,\\
    (b_n-\sigma b_{n/p})/n,&p\mid n.
 \end{cases}
$$
For $u\in O[1/p]$ define
$$
  E_\sigma(u;Z)=\exp\left(\sum_{j\ge0}
                         \frac{\sigma^j(u)}{p^j}Z^{p^j}\right).
$$
Then $F(T)=\prod_{n\ge1}E_\sigma(d_n;T^n)$ as a formal identity. Indeed the coefficient in its logarithm at $N$ is the telescoping sum of $\sigma^j(d_{N/p^j})/p^j$ over $p^j\mid N$.

For $u\in O$ this factor is $p$-integral by the unramified Dieudonné--Dwork lemma, since its $p$th power divided by its Frobenius conjugate at $Z^p$ is $\exp(puZ)\in1+pZO[[Z]]$. To recall the lemma, necessity of that ratio condition for integral coefficients follows by reducing modulo $p$. Conversely remove the already integral initial truncation multiplicatively and inspect the first remaining coefficient $aZ^i$. The ratio condition gives $pa\in pO$ and hence $a\in O$, proving the claim inductively. The argument applies to inverses too. At split primes away from the progression, and at inert primes where both marked derivatives vanish, all $d_n$ are integral by (4). This proves the asserted integrality of the whole series.

Suppose now that $s<\infty$. Only an even exponent $v_p(n)=2t$ with $t>s$ can give a nonintegral $d_n$, and then $v_p(d_n)\ge s-t$. At $N=p^{2(s+1)}$ equality gives $v_p(d_N)=-1$. Every smaller $d_n$ is integral. Thus $c_N$ has valuation $-1$ by the linear term of $E_\sigma(d_N;T^N)$, with all earlier coefficients integral.

For $v_p(u)=-k<0$ the radius of $E_\sigma(u;Z)$ is exactly $p^{-(k+1/(p-1))}$. The term $\exp(uZ)$ has this radius. For $j\ge1$ the individual exponentials of $\sigma^j(u)Z^{p^j}/p^j$ and their inverses converge on a common strictly larger disc, since $(k+j+1/(p-1))/p^j<k+1/(p-1)$. Their product and inverse converge on each smaller closed disc there, by exponential decay in $p^j$. Consequently they cannot remove the radius of the first factor.

In the product (3), the exponent determining the radius of a nonintegral factor is $(k+1/(p-1))/n$. It is uniquely largest at $n=N$, where it equals $(1+1/(p-1))/N$. For $t=s+1$ every other such index is at least $2N$. For $t>s+1$ the upper bound $(t-s+1/(p-1))/p^{2t}$ strictly decreases from its value at $s+1$. This gives a strict uniform gap. All remaining factors and their inverses converge together on a common strictly larger open disc. On a smaller closed disc of radius $r<1$ there, the integral factors differ from one by at most $r^n$, and for the tail of nonintegral factors $k\le\frac12\log_p n$ makes the linear exponential arguments tend uniformly to zero. The higher $p$-power arguments do also. Thus the one factor at $N$ gives (1) exactly.

The construction makes no upper estimate on the powers or heights of the remaining split denominators. The set of such primes lies in a single prescribed progression, with a different fixed series for each choice of that progression. An infinitude of inert denominator primes for even one choice is still required for the stated consequence about the usual primary groups.
