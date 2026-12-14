# R4019 — The first tame quotient has an exact three-point Euler kernel and one Artin–Hasse coefficient gives the native central digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-tame-quotient-has-an-exact-three-point-euler-kernel-and-one-artin-hasse-coefficient-gives-the-native-central-digit.md)。以下保留全部证明正文。

# The first tame quotient has an exact three-point Euler kernel and one Artin–Hasse coefficient gives the native central digit

Use the [true first-layer double integral](../notes/2026-12-14-one-rigid-double-integral-at-any-first-connected-division-point-reads-the-original-ordinary-quadratic-moment.md) for a sufficiently large good ordinary $p$. Let $e=p-1$, $Z=\log(1+T)$, $P(T)$ the physical elliptic formal isomorphism, and use the integral normalization of the original rational $G$. We give a coordinate on the full tame quotient in which $dZ/Z$ is a rational form with three marked points. It gives the following exact digit in the original normalization:
$$
 \frac{M_2}{p^2}\equiv (p-1)[w^{3(p-1)}]\,
                  G(P(E_p(w)-1))\pmod p,                               \tag{1}
$$
where $E_p$ is the Artin–Hasse exponential. This uses the actual period in $P$ and the entire untranslated $G$. In particular, if the native central order is at least four for all sufficiently large split $p$, the coefficient on the right vanishes at all of them. We do not establish its nonvanishing infinitely often.

## A coordinate through the complete first shell

Define $w$ by $1+T=E_p(w)$, where $\log E_p(w)=\sum_{j\ge0}w^{p^j}/p^j$. Both $E_p(w)-1$ and its inverse are integral power series with linear coefficient one. Integrality follows, for instance, from the product $\prod_{p\nmid n}(1-w^n)^{-\mu(n)/n}$ by taking logarithms. Multiplication by $\delta\in\mu_e$ acts as $w\mapsto\delta w$ by the logarithm identity at the origin and equality of formal power series. Choose $a^e=-p$ and set $\xi=w/a$. On the scaled disc,
$$
 Z/a=\xi-\xi^p+\sum_{j\ge2}a^{p^j-1}p^{-j}\xi^{p^j}.
$$
Put $\theta=1-4/p$ and $R=p^{\theta/e}$. On $|\xi|\le R$ the tail has norm $\le p^{-1}$: the $j$th norm has negative logarithm $(1-\theta)p^j/e-j-1/e$, already greater than one at $j=2$ for large $p$ and increasing. There is an analytic isomorphism of this closed disc $y=\xi+v(\xi)$, $\|v\|\le p^{-1}$, such that
$$
                      Z/a=y-y^p .                                      \tag{2}
$$
Indeed insert $\xi+v$ in the polynomial and solve the resulting equation for $v$ by contraction. In $(\xi+v)^p-\xi^p$ the terms of degrees $1$ through $p-1$ in $v$ have coefficients bounded by $p^{-1}R^{p-1}<1$, and $v^p$ is strictly contracting on that ball. The change itself has analytic inverse there: a bounded series of norm $\le p^{-1}$ has Lipschitz constant at most $p^{-1}/R$ on this disc, also for substitution in its Tate algebra. Uniqueness gives $y(\delta\xi)=\delta y(\xi)$. The first possible degree in $v$ is $p^2$ by formal substitution. Here $|a|R<1$ and this closed disc in the original coordinate contains exactly the first $p$ logarithmic zeros. The quotient coordinate
$$
                  X=y^e,\qquad \frac{dZ}{Z}=\frac1e\,\frac{dX}{X}
                                             +\frac{dX}{X-1}             \tag{3}
$$
puts $O$ at zero and all nonzero first marks at one.

Write $F(X)=\sum_{n\ge1}A_n X^n$ for the true fully averaged unit-deleted source in this coordinate. It is bounded by one on $|X|\le p^\theta$, so $v_p(A_n)\ge\theta n$. If $b_m=[w^m]G^\times(P(E_p(w)-1))$ before tame averaging, then
$$
                       A_n=(-p)^n b_{en}\qquad(1\le n\le p+1).          \tag{4}
$$
Indeed averaging retains exactly the multiples of $e$. Replacing $\xi$ by $y+O(y^{p^2})$ in a nonconstant tame-invariant series changes its first possible degree $e$ only in degrees at least $e+p^2-1=e(p+2)$. The construction works with either choice of the original division mark and all choices of $a$ give the same quotient coordinates under the corresponding rescaling.

## Rational endpoint weights

Both $F(0)=F(1)=0$. Put $c=1/e$, $H_n=\sum_{j=1}^n1/j$, $H_n^{(2)}=\sum_{j=1}^n1/j^2$. For a series $f=\sum_{n\ge1}a_nX^n$ with $f(1)=0$, integration against (3) with zero initial value yields a new series with coefficient
$$
           \frac{1}{k}\left(ca_k+\sum_{n\ge k}a_n\right)\quad(k\ge1).
$$
This follows by subtracting $1$ from each $X^n$ in the numerator of $f/(X-1)$ and using the finite geometric sum. The decay above permits each integration on a disc still strictly larger than one. The actual first integral vanishes at one by the endpoint theorem. Applying the formula twice gives
$$
 \sum A_n=0,\qquad\sum W_1(n)A_n=0,\qquad
       -\frac{p}{2e}M_2=\sum W_2(n)A_n,                                \tag{5}
$$
where
$$
 W_1(n)=c/n+H_n,\qquad
 W_2(n)=c^2/n^2+cH_n/n+cH_n^{(2)}+
                                   (H_n^2+H_n^{(2)})/2 .
$$

For $n<p$ reduction modulo $p$ sends $c$ to $-1$ and the two weights to $H_{n-1}$ and $\sum_{1\le i<j<n}1/(ij)$ respectively. Subtract the unique affine function of $W_1$ from $W_2$ that cancels $n=1,2$ exactly. Its coefficients are divisible by $p$ because $W_1(2)-W_1(1)$ is a unit and $W_2(1),W_2(2)$ vanish modulo $p$. The remaining weight at $n=3$ is $1/2\bmod p$. For $4\le n<p$ the weighted terms have valuation at least four by (4); for $n\ge p$ they have valuation at least $\theta n-2\lfloor\log_p n\rfloor\ge4$ for large $p$. Equation (5) divided by $p^3$ now gives $M_2/p^2\equiv e b_{3e}$. Finally the removed part of $G$ is a unit times its pullback by $\Phi=[\pi]$. In characteristic $p$ that pullback has only powers divisible by $p$ in $w$: multiplicative exponent $\pi$ factors through exponent $p$, and the Artin–Hasse parameter change is integral. Since $p\nmid3e$, the deleted term does not affect this coefficient modulo $p$. This proves (1).
