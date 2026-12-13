# R3249 — Every denominator jump of the other period primitive at split primes and the two-digit return of the original angular moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-denominator-jump-of-the-other-period-primitive-at-split-primes-and-the-two-digit-return-of-the-original-angular-moment.md)。以下保留全部证明正文。

# Every denominator jump of the other period primitive at split primes and the two-digit return of the original angular moment

Use the [fixed algebraic factor](../notes/2026-12-13-cancellation-of-one-picard-fuchs-solution-in-the-original-heat-primitive-and-the-exact-two-local-radii.md) $A(t)$ of the true unary heat function $H$, with $L=1+4t^3/27$, $P,Q$ the two period solutions there, $Y=Q/(3dP)$ and $d=90$. Consider the **other** rational primitive
$$
              V(t)=\int_0^{Y(t)} H(y)\,dy
                  =\frac1{3d}\int_0^t\frac{A(x)}{L(x)P(x)^{3/2}}\,dx .
$$
Here only $P$ remains. This is a fixed series in $t^4\mathbf Q[[t^3]]$. In the [second-period primitive](../notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md) the first denominator occurs at $p(p+1)$ at inert primes. For this primitive at every sufficiently large **split** prime one can compute the entire sequence. Write
$$
          N_p(j)=\min\{n:v_p([t^n]V)\le -j\}\quad(j\ge1).
$$
For every $b\ge1$,
$$
       N_p(2b-1)=3p^{2b}+p^{2b-1},\qquad N_p(2b)=4p^{2b}.             \tag{1}
$$
In particular all these denominators are attained regardless of the original angular derivative. Nevertheless a two-digit reading repeated at each of the same scales recovers the first digit of that derivative.

## An integral multiplicative coordinate from a cubic initial zero

Use the [unit-ball comparison for the marked unary section](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), with $p=\pi\bar\pi$, $\pi$ connected. In the notation of the [ordinary measure calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), the integral measure $\mu$ on $\mathbf Z_p$ has moments $\Omega_p^n u_n$, where $\Omega_p$ is a unit. Its restriction to $p\mathbf Z_p$ equals $\eta$ times its pushforward by $\lambda=\pi/\bar\pi$, where $\eta=\eta_C(\bar\pi)/\bar\pi$ is a unit. This equality includes mass, since the genuine unary vector is an eigenvector for the old unit action and $C(0)=0$. It follows directly from the moment identity by density of polynomials, or by taking the normalized connected trace on the Amice transform. In particular $v_p(\lambda)=1$ and the mass of every shell is zero.

Put
$$
 M(S)=\int (1+S)^{x^2}\,d\mu(x),\qquad
 S(t)=\exp(Y(t)/(4\Omega_p^2))-1 .
$$
These are at first formal compositions. The rational moments of the heat function give
$$
                   M(S(t))=H(Y(t))=\sqrt P\,A(t).                    \tag{2}
$$
Now $M$ is integral, with a zero of order three at zero and unit first coefficient, since $u_0=u_2=u_4=0$ and $u_6=35\cdot6!$. Also $P$ is $p$-integral. To check the latter, at $s=p^a$ the denominator threshold for $2/3$ in its rising factorials is $(2s+1)/3$ since $s\equiv1\bmod3$. The two numerator thresholds are $1+(c s-b)/12$ with $b=1,7$, where the $c$'s permute $1,7$. At least one numerator threshold precedes the denominator threshold. Complete blocks of $s$ cancel, proving the assertion at every depth. The algebraic $A$ is integral outside a fixed finite set and its initial term is a unit times $t^3$.

Equation (2) therefore implies that $S(t)$ is integral with unit linear term and has integral compositional inverse. Indeed, on both sides divide out the leading coefficient and take the cubic root with the given linear term. The resulting outer series on the left has an integral compositional inverse. This argument avoids any assumption of integrality for the additive ratio $Q/P$ itself.

## Shell separation

In this multiplicative coordinate define
$$
 F(S)=\frac{V(t(S))}{4\Omega_p^2}
         =\int\frac{(1+S)^{x^2}-1}{x^2}\,d\mu(x),
 \qquad
 G(S)=\int_{\mathbf Z_p^\times}
          \frac{(1+S)^{x^2}-1}{x^2}\,d\mu(x).
$$
The quotient at $x=0$ means $\log(1+S)$. The first equality with the integral follows by differentiating or by integration of the moments in (2). Let $[a]S=(1+S)^a-1$ for $a\in\mathbf Z_p$. We have
$$
        F(S)=\sum_{i\ge0}\frac{\eta^i}{\lambda^{2i}}
                             G([\lambda^{2i}]S).                    \tag{3}
$$
In fact one split into units and nonunits gives $F=G+(\eta/\lambda^2)F([\lambda^2]S)$. Both $F$ and $G$ start in degree four, and $G$ is integral with unit coefficient at four. The initial three zero coefficients use the zero moments of orders zero, two and four, which hold also after restriction. At degree four the surviving moment is $(1-\eta\lambda^6)\Omega_p^6 u_6/4!$ for $G$. Iteration proves (3) coefficientwise since for each fixed $n$ the coefficients to degree $n$ of $[\lambda^{2i}]S$ have valuations at least $2i-\lfloor\log_p n\rfloor$ for large $i$. The same estimate sends the iterated remainder to zero.

Replacing a series by its composition with an integral series having integral inverse preserves all prefix denominator ideals. Thus it is enough to prove (1) for $F$.

Fix $b$ and put $D=p^{2b}$. Through degree $4D$, every term of (3) with $i<b$ has valuation at least $-2b+2$. When $i>b$, use
$$
 v_p\binom{\lambda^{2i}}{n}\ge2i-v_p(n)
$$
from the elementary binomial recursion. Every positive degree at most $4D$ costs at least $2(i-b)$ in valuation. Since $G$ starts at four, this gives at least $-2i+8(i-b)\ge -2b+6$.

In the term $i=b$, $[\lambda^{2b}]S$ has its first unit coefficient at $D$. Its first coefficient of valuation one is at $D/p$. Both follow from the same recursion, since $\binom{\lambda^{2b}-1}{n-1}$ is a unit for $n\le D$ by reduction of the top argument to $-1$ in the first $2b$ digits. Hence the first degree of valuation zero in $G([\lambda^{2b}]S)$ is $4D$. Below that degree a product with valuation at most one needs at least three unit factors and at most one nonunit factor. The minimum possible degree is $3D+D/p$. At this degree the product of the four leading choices occurs with factor four, a unit, and no other term can cancel it. This proves (1).

## A uniform return with two digits

Write $u=\lambda/p$ and $D=p^{2b}$. For each $1\le n<p^2$ one has
$$
  (\lambda^2/\eta)^b [S^{nD}] F(S)
            \equiv [S^n]G([u^{2b}]S)\pmod {p^2}.                      \tag{4}
$$
Indeed the terms $i<b$ disappear after scaling. For $i>b$ one now has $v_p(k)\le 2b+1$ for $1\le k\le nD$. The lower bound becomes $4(2(i-b)-1)-2(i-b)\ge2$ after scaling. In the surviving term use
$$
                 \binom{p x}{p n}\equiv\binom{x}{n}\pmod {p^2}
                          \qquad(x\in\mathbf Z_p).
$$
To prove it write $(1+S)^p=1+S^p+pR(S)$ where the degrees of $R$ are strictly between zero and $p$. The term linear in $pR$ has no multiple-of-$p$ degree, and all higher terms vanish modulo $p^2$. Iteration gives the assertion for $D$, also for a binomial series integrated over the units where the denominator $x^2$ is a unit. This proves (4).

In particular put $m=(p+1)/2$ and let $E_b(X)$ have zero constant and coefficients on $X^n$, $1\le n\le m$, given by the left side of (4). Then
$$
   \left.\big((1+X)\partial_X\big)^m E_b(X)\right|_{X=0}
    \equiv u^{2bm}(1-\eta\lambda^{p-1})\,\Omega_p^{p-1}u_{p-1}
               \pmod {p^2}.                                         \tag{5}
$$
The right side is the integral of $u^{2bm} x^{2m-2}$ on the unit shell. By the [two-type original comparison](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md), valuation one in (5) is equivalent to $t_p=0$, sufficient for finiteness of the entire usual primary at this prime. Thus there is a uniform distinction between the indiscriminate denominator jumps in (1) and the specific two-digit functional regained at all those scales. Equations (4)–(5) use the integral coordinate from (2), whereas the first occurrences in (1) hold in the original rational $t$ coordinate. We have no horizontal nonvanishing assertion for (5).
