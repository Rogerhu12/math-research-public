# R1808 — The two oriented ordinary Frobenius operators on every Euler primitive of the original squared Hermite series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-oriented-ordinary-frobenius-operators-on-every-euler-primitive-of-the-original-squared-hermite-series.md)。以下保留全部证明正文。

# The two oriented ordinary Frobenius operators on every Euler primitive of the original squared Hermite series

Write $h_n=D^nC(0)$ for the derivatives of the original degree-ninety section on $E_1$, $Q(T)=\sum h_n^2T^n/n!$ and $I=(T\,d/dT)^{-1}$ with constant term zero. The sixfold support and $h_6=35\cdot6!$ will fix the integral phase. Let $p$ be a sufficiently large ordinary prime, let $\pi$ be Frobenius of the original Néron model of $E_1$ in the CM ring, and take the place with $v_p(\pi)=1$. Write $r=p-1$, $\epsilon=-\bar\pi/\pi$, and
$$
        V_\epsilon f(T)=f(\epsilon T^p),\qquad
        P_s(V)=\prod_{j=0}^{s-1}(1-p^{j-s}V).
$$
Put $c_1=0$ and $c_s=\binom{s+1}{2}$ for $s>1$. For each fixed integer $s\ge1$, both $p^{c_s}P_s(V_\epsilon)I^sQ$ at this place and the rational series
$$
     p^{c_s}\bigl(P_s(V_\epsilon)+P_s(V_{\epsilon^{-1}})-1\bigr)I^sQ
                                                                    \tag{1}
$$
at both places have integral coefficients on the closed disk of radius $p^{-1/r}$. This means integral coefficients after substitution $T=s_p X$ with $v_p(s_p)=1/r$. In (1) conjugation exchanges the two expressions and all phase coefficients are units outside $p$. The two CM phases have archimedean absolute value one. These assertions also hold with $Q(dT)$ for any fixed positive rational integer $d$ and large $p\nmid d$.

## The physical phase

Choose $s_p^{r}=-\pi/\bar\pi$. Then substitution takes $V_{\epsilon}$ to $V:f(X)\mapsto f(X^p)$. Let $g_n=s_p^n h_n^2/n!$. Use the unit moment in [the original interpolation](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). For $n>0$ on the angular class $j\bmod r$ put
$$
 A_j(t)=\int_{\mathbf Z_p^\times}\omega(x)^j\langle x\rangle^t\,d\nu(x),
 \qquad A_j(n)=(1-\kappa\alpha^n)\Omega^n h_n .
$$
Here $\Omega$ is the unit ordinary period in the completed unramified integers, $v_p(\alpha)=1$, and the fixed Euler normalization gives unit factors at the positive sixfold indices. Their deviations from one there have valuation at least $n-O(1)$.

The [original curvature recurrence](R1545-the-full-seven-adic-ordinary-theta-family-and-its-two-exact-annuli.md) gives $h_{n+p}\equiv a\,h_{n+1}\pmod p$, with $a$ the Hasse invariant in this differential. It is congruent to $\bar\pi$ at the selected place. This also follows by counting points modulo $p$ using the coefficient of $x^{p-1}$ in the $(p-1)/2$ power of the Weierstrass cubic. Six applications give $h_{6p}\equiv a^6h_6$. The actual unit moments at indices $6p$ and $6$ are congruent modulo $p$. Since $h_6$ is a unit, these two relations imply
$$
                       \Omega^{12r}\equiv\bar\pi^{-12}\pmod p .
$$
In particular $Z^6\in1+p\mathcal O$ for $Z=\bar\pi^{-2}\Omega^{-2r}$. Define $b=(Z^6)^{1/(6r)}$ in this principal unit group. Inserting $d^n$ in the squared coefficients preserves the congruence, since $d^{p-1}\equiv1\bmod p$.

Let $L_p(k)=(pk)!/(p^k k!)$ and use the analytic principal unit $G$ with $L_p(k)=(-1)^k G(pk)/G(k)$ from [the common Cartier profile](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md). For $p\nmid u$, $6\mid u$, $n=p^h u$, division of successive factorials gives the exact return
$$
 g_n = E_u\,\frac{b^n A_j(n)^2}{G(n)(1-\kappa\alpha^n)^2},\qquad
 E_u=\frac{s_p^u}{u!}\,\Omega^{-2u}G(u)b^{-u},\qquad j=u\bmod r.     \tag{2}
$$
Indeed the extra phase between $u$ and $n$ is $Z^{(n-u)/r}=b^{n-u}$ since $(n-u)/r$ is divisible by six. In particular $v_p(E_u)=s_p^{\rm dig}(u)/(p-1)\ge0$, where $s_p^{\rm dig}$ denotes digit sum. For $Q(dT)$ multiply $E_u$ by $d^u$ and insert the principal unit $(d^{p-1})^{(n-u)/(p-1)}$ in (2).

## The bounded difference

For $s=1$ the unit moment difference $A_j(pn)-A_j(n)$ has valuation at least $1+v_p(n)$ by lifting powers of units. The phases and the unit factorial $(-1)^nL_p(n)$ have the same congruence to one in the consecutive ratio. For $n\ge6$ and sufficiently large $p$ the connected Euler correction also satisfies this bound. This proves
$$
 v_p(g_{pn}-g_n)\ \ge\ 1+v_p(n)+v_p(s_p^n/n!)
$$
at every occupied index, without division by an individual moment. Thus $I Q(s_pX)-p^{-1}(IQ(s_p\,\cdot))(X^p)$ is integral in every angle.

For general fixed $s$ expand $R_j(t)=b^t A_j(t)^2/G(t)=\sum_l c_{j,l}t^l$. For all $l$, $v_p(c_{j,l})\ge\min(l,s)$ once $p>2s+5$ and the fixed exceptional primes have been excluded. For $A_j(t)$ and $b^t$ this follows from the logarithm in $p\mathcal O$ and the exponential factorials. For $G$ use the product for $L_p(t)$ in the Cartier source. Its $k$-th logarithmic term includes $p^k\sum_{i=1}^{p-1}i^{-k}/k$ times the power sum of degree $k+1$ in $t$. The sum over $i$ vanishes modulo $p$ if $k<p-1$. The denominator valuations of the power-sum coefficients are at most $\lfloor\log_p(k+1)\rfloor$. Thus degrees below $s$ have the required divisibility; the terms with $k\ge p-1$ have valuation at least $s$. The linear factor from $(p-1)!$ is a principal unit to the $t$-th power. Summation at $t,p t,\ldots$ and exponentiation preserve these divisibilities, as does inversion of an analytic principal unit. For exponentiation, terms of order at least $p$ in the exponential of a series in $p\mathcal O\langle t\rangle$ are already in $p^s$.

For $h\ge s$, the contribution of degree $l$ to $[X^{p^h u}]P_s(V)I^sQ(s_p X)$, ignoring its factor $E_u$, is
$$
        c_{j,l}(p^h u)^{l-s}\prod_{k=0}^{s-1}(1-p^{k-l}).
$$
It vanishes for $l<s$. For $l\ge s$ its valuation is at least $(l-s)(h-s)-\binom{s}{2}$. If $0\le h<s$, truncate the product expansion to $0\le k\le h$ in the power of $V$. The $k$-th elementary symmetric coefficient of $1,p,\ldots,p^{s-1}$ has valuation $\binom{k}{2}$. For $l\le h$, the full product vanishes and the omitted tail has valuation $\binom{h+1}{2}-(h+1)l$, uniquely attained at $k=h+1$. For $l>h$ the retained sum has valuation $\binom h2-hl$, uniquely attained at $k=h$. After multiplication by $(p^h u)^{l-s}c_{j,l}$ both bounds are at least $\binom{h+1}{2}-sh\ge-\binom{s}{2}$. These computations apply to the non-Euler part of (2). The errors from $(1-\kappa\alpha^n)^{-2}$ obey the same bound: for the term at $n'=p^{h-k}u$ its total valuation before multiplication by $p^{\binom{s}{2}}$ is at least $-sh+\binom{k}{2}+v_p((1-\kappa\alpha^{n'})^{-2}-1)$. If $h=k$, the required remaining bound is $sh-\binom h2-\binom s2\le s$ and can reach $s$ at $h=s$. At $h=k$ and small $u$, this connected Euler term need not supply $s$ powers of $p$.

Accordingly for arbitrary $s$ include the finite initial connected Euler terms exactly. Define
$$
       Q_{\rm un}(T)=\sum_{n\ge1}(1-\kappa\alpha^n)^2h_n^2T^n/n!
$$
at the selected place. The bound with $\binom s2$ holds for $Q_{\rm un}$ for every $s$. For raw $Q$ the sharper loss $\binom s2$ holds for $s$ at most
$\inf_{6\mid u,\ u\ge6}v_p((1-\kappa\alpha^u)^{-2}-1)$, in particular $s=1$ and the first three primitives for the usual unit or inverse-$p$ Euler normalization. For every fixed $s$, without this extra restriction, the raw estimate is valid with the loss $\binom{s+1}{2}$ in place of $\binom s2$: all Euler errors are integral; if $h>k$, their valuation is at least $p^{h-k}u-O(1)\ge s(h-k)$ for sufficiently large $p$, and $sk-\binom k2\le\binom{s+1}{2}$ for $k\le s$. Equivalently one may impose $u\ge s+O(1)$ to retain the sharper estimate on those rays. The rational symmetrization (1) has the corresponding loss for the unmodified series.

For that symmetrization the conjugate powers of $V_{\epsilon^{-1}}$ with $k\ge1$ contribute an additional valuation $2n(p^k-1)/(p-1)$ relative to $g_n$ after rescaling. This pays $s v_p(n)+k$ for $p>s+1$ and $n\ge6$. Since $\binom s2-sk+\binom k2=\binom{s-k}{2}-k$, it pays their full denominators. Conjugation now proves the result at the other place. On the native class of (2) the orders below $2e_p$ vanish by the square of the genuine $A_0$, with $e_p=1$ exactly for the finite usual primary group. The Frobenius differences on the other components use the full marked moments and make no vanishing assertion about them.
