# R33 — simultaneous primitivity of the actual full prime-to-p Hall traces

**状态：已证明的中间结论。** 无穷多个同一研究素数上，两条原始 Robert 函数投完真实全部 prime-to-p Hall 后仍在同一素位为单位。这里研究素数可以普通或惰性；结论不是原低阶 binomial 矩非零，也不是通常 Sha 有限。

Let $K=\mathbf Q(i)$, $E=E_1=\mathbf C/\mathcal O$ after rescaling the fixed period, $F=K(\sqrt{137},\sqrt{219})$. Use the two original tame functions $f_d$, fixed integral denominator $C$ and their divisors in the [original binomial-moment construction](R25-two-original-binomial-moments-at-one-auxiliary-prime.md). Each has only simple poles at the marked points with exact Gaussian annihilator $\mathfrak f_d=d(1+i)^3$; at a fixed marked pole its negative is also a pole and the two $[i]$-rotates are not poles. The derivative $f_d$ is even. All fixed curve/coordinate constants below may depend on these two rows.

Let $\ell\equiv1\bmod4$ be prime, $(\lambda)$ a Gaussian prime over it, $m=\ell-1$, $p\mid m$ a prime with $p>X^{2/3+\epsilon}$, where $\ell\asymp X$. Fix positive $\epsilon<1/3$. Then $p\parallel m$, $h=m/p\ll X^{1/3-\epsilon}$, and there is a unique subgroup $J$ of order $h$ in $(\mathcal O/\lambda)^\times$. Since $\ell\equiv1\bmod4$ and $p$ is odd, $\mu_4\subset J$. For any generator $S$ of $E[\lambda]$ define the original Hall trace
\[
 u_{d,\lambda}(S)=C\sum_{v\in J} f_d([v]S).
\]
Except for $O_\epsilon(X^{1-\delta_\epsilon})$ rational $\ell$ in this interval, simultaneously for both $d$ and either prime over $\ell$,
\[
 u_{d,\lambda}(S)\ne0,\qquad
 u_{d,\lambda}(S)\notin p\mathcal O_{F(E[\lambda])^J}.       \tag{1}
\]
In fact the two Hall traces are units at the same prime of the indicated number field above $p$. Neither assertion requires $p$ ordinary.

## Isolating an actual pole

Fix one genuine marked pole $T_d=t_d/n\bmod\mathcal O$, with a *rational* positive integer $n$ annihilating every pole in both divisors. For each invertible residue class of $\lambda\bmod n$, select a nonzero Gaussian representative $c$ of $-\lambda t_d\bmod n$. These are chosen from a single finite set of nonzero constants. Then $S_0=T_d+c/(n\lambda)$ is a $\lambda$-division point. It is nonzero once $X$ is large, since it approaches $T_d\ne O$, and therefore generates $E[\lambda]$. The choice $v=1$ puts $S_0$ within distance $|c|/(n\sqrt{\ell})$ of the prescribed pole. It follows by its nonzero simple principal part and the finite set of $c$ that $|f_d(S_0)|\gg\sqrt\ell$. The term $v=-1$ equals it. The terms at $v=i,-i$ are $O(1)$ by the disjoint dyadic phases of the full marked divisor. Thus
\[
 \left|\sum_{v\in\mu_4} f_d([v]S_0)\right|\gg\sqrt\ell.       \tag{2}
\]

For $v\in J$, choose $a_v\in\mathcal O$ of minimal norm in $c v\bmod\lambda$. For any pole $T'=t'/n\bmod\mathcal O$, lifting $v$ to a Gaussian integer shows that $n\lambda(vS_0-T')$ is a Gaussian integer congruent to $cv\bmod\lambda$. Subtracting any period preserves this congruence. Hence the distance from $[v]S_0$ to the pole set is at least $|a_v|/(n\sqrt\ell)$. The fixed poles are simple, so
\[
 |f_d([v]S_0)|\ll 1+\sqrt\ell\,N(a_v)^{-1/2}.                 \tag{3}
\]
All norms $N(a_v)$ are $O(X)$ by a fundamental square for $\lambda\mathcal O$.

## Small representatives and products

Choose $a<1/3$ with $h\le X^a$ for large $X$, and choose $a<\gamma<1-2a$. For each exceptional constant $c$ just fixed, omit the Gaussian primes $\lambda$ for which
\[
 \alpha^k\equiv c^k\bmod\lambda,\quad
 0<N\alpha\le X^\gamma,\quad 1\le k\le X^a,\quad
 \alpha/c\notin\mu_4 .
\]
There are $O(X^{\gamma+2a+o(1)})$ such primes of norm $\asymp X$. For fixed $\alpha,k,c$, $\alpha^k-c^k$ is nonzero, and its absolute norm has logarithm $O(k\log X)$. The number of its Gaussian prime divisors in the specified interval is $O(k)$, and the Gaussian disk contains $O(X^\gamma)$ possible $\alpha$. There are only a fixed number of rows, constants and complex conjugate choices. For the retained $\lambda$, every $v\in J\setminus\mu_4$ has $N(a_v)>X^\gamma$: otherwise use $k=h$, and $\alpha=c\varepsilon$ would force $v=\varepsilon$ modulo $\lambda$.

Write $L(T)=\#\{v\in J\setminus\mu_4:N(a_v)\le T\}$. Every product $a_v a_w$ has norm at most $T^2$ and residue in $c^2 J$, a set of $h$ residues. For each residue mod $\lambda$ the number of Gaussian integers in this disk is $O(1+T^2/X)$, by the square lattice of covolume $\asymp X$ and spacing $\asymp \sqrt X$. Each nonzero product of norm $O(X^2)$ has $X^{o(1)}$ ordered Gaussian factorizations, uniformly, by unique factorization and the elementary divisor bound (its Gaussian ideal divisor count is at most the square of the rational divisor count of its norm). The $a_v$ are distinct. Thus
\[
 L(T)\ll X^{o(1)}\min\{h,\sqrt{h(1+T^2/X)}\}.
\]
In dyadic ranges $X^\gamma\le T\ll X$, divide by $\sqrt T$. The term $\sqrt h/\sqrt T$ is $O(X^{(a-\gamma)/2})$. The maximum of $\min(h/\sqrt T,\sqrt{hT/X})$ is $h^{3/4}X^{-1/4}\ll X^{(3a-1)/4}$. Therefore
\[
  \sum_{v\in J\setminus\mu_4} N(a_v)^{-1/2}=o(1).
\]
Equation (3) and $h=o(\sqrt X)$ show that the total absolute contribution outside $\mu_4$ is $o(\sqrt\ell)$. Together with (2) this proves characteristic-zero nonvanishing at $S_0$. Formula (4) of the original R28 labels all points with unit residue on every prime dividing $d$ and residue $\pm1$ at the primary dyadic modulus. The bound (3) itself only used that $n$ kills all poles; it would also apply to a pole having a nonprimitive component at an odd axis. All generators are conjugate over $F$, as the full $\mathfrak l$ inertia acts as $(\mathcal O/\lambda)^\times$ and $F$ is unramified at $\mathfrak l$. This proves the first assertion of (1).

## The full norm is smaller than a rational p-multiple

The Hall output is integral by the same fixed $C$ as for the full grid. At each embedding of the fixed base $F$ the absolute values of its $p$ conjugates in the quotient extension have mean bounded by
\[
 \frac{C}{p}\sum_{v\ne0}|f_d([v]S)|\ll m/p=h .
\]
This is the fixed simple-pole, $\ell^{-1/2}$-spaced grid estimate. Conjugating the base only replaces a function by a fixed conjugate and can exchange the two ideals over $\ell$. The bound holds at every base embedding with one constant. The geometric mean in the absolute rational norm is at most this arithmetic mean. Since the integer is nonzero, rational divisibility by $p$ would imply $p\ll h$, contrary to $p>X^{2/3+\epsilon}$. More strongly, the geometric mean for the product of the two nonzero integers is at most $C_1 h^2$ by multiplicativity of the rational norm. Since $h^2=o(p)$, this product is not divisible by the rational $p$. The field $F(E[\lambda])$ is unramified at $p$, since the fixed base is unramified there and $E$ has good reduction with division level prime to $p$. Thus rational $p$ is square-free as an ideal in the Hall field, and one and the same prime above $p$ sees both rows as units. Separately for each row, when $p$ splits in $K$, divisibility by *either* fixed Gaussian prime above $p$ would already give a geometric-mean lower bound $\sqrt p$, also inconsistent with $h=o(\sqrt p)$. This proves (1).

## Infinitely many actual study primes

The progression argument in the [parent large-prime-factor proof](../../../rank2-sha-infinitely-many-p/results/R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md), §2, works with the fixed shift $+1$ as well as $-1$: take $\ell\equiv1\bmod4$, expand $\log(\ell-1)$, and apply the same fixed **positive** residue $1$ to moduli $4p$ in the almost-all-moduli Brun–Titchmarsh estimate of Konyagin–Pomerance–Shparlinski and Xi. The fixed-residue upper bounds are valid for $a=1$. More explicitly, the published Konyagin–Pomerance–Shparlinski bound is $\int_{1/2}^{0.6759}C(t)\,dt<0.49999$ (pp. 586–589, (3.7) and Lemmas 3.2–3.3). For the fixed progression modulo 4 the logarithmic mass is $(1+o(1))X/2$; prime powers with exponent at least two cost $o(X)$, small primes up to $X^{1/2}$ contribute $(1/2+o(1))X/2$ by Bombieri–Vinogradov, and the interval up to $X^{0.67}$ contributes at most $(0.49999+o(1))X/2$ by the cited mean bound at $4p$ with **fixed residue $+1$** and partial summation. Each remaining $\ell$ contributes at most $\log X$. Thus even after the power-saving exceptions one may take the conservative absolute lower bound $10^{-6}\pi(X)$ for large $X$. [Konyagin–Pomerance–Shparlinski, *Canad. J. Math.* 62 (2010), (3.7), Lemmas 3.2–3.3](https://doi.org/10.4153/CJM-2010-020-4); [Xi, *Acta Arith.* 179 (2017), Lemma 3.2 and §4.1](https://www.impan.pl/shop/en/publication/transaction/download/product/92216). These estimates give $\gg X/\log X$ primes $\ell\le X$ with $p\mid\ell-1$ and $p>X^{0.67}$. Deleting the power-saving exceptional set on dyadic intervals leaves this order of magnitude. In particular, there are infinitely many *same* study primes for which both original Hall traces are $p$-primitive. The product argument gives a common local prime for the two rows. This argument does not prescribe $p\bmod4$. The first assertion about true Hall values, including the common local prime, is independent of the ordinary finite-complex argument.

## Non-anomalous actual auxiliary Frobenius

For either original CM character and either study-prime type, the residual Frobenius at this actual auxiliary ideal is not one once $\ell$ is large. If $p$ is inert, triviality would say $\lambda\equiv u\pmod p$ for some $u\in\mu_4$; hence $p^2\mid N(\lambda-u)$, whereas $0<N(\lambda-u)\le(\sqrt\ell+1)^2<p^2$. If $p$ is ordinary and one CM coordinate were $u$, the equality $N\lambda=\ell\equiv1=Nu\pmod p$ forces the other invertible coordinate to equal the other coordinate of $u$ as well. The same norm contradiction applies. This keeps the genuine quadratic twist signs and any choice of primary generator inside $\mu_4$, and holds for both primes above $\ell$. The cyclotomic residual value at $\lambda$ is $\ell=1\pmod p$, so the dual residual character is also nontrivial there.

The common unramified residue place and the nontrivial Frobenius are useful inputs for the actual first-jet Euler-system comparison. They do not bound the augmentation order of that jet by two. In particular, characteristic-zero nonzero, absence of a rational $p$-factor, and a nonzero full Hall jet must not be identified with a nonzero original descended first or second moment. R32's forced zero concerns a different family, namely rational inert auxiliary $q$, and does not apply to the split Gaussian ideals used here.
