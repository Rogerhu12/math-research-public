# R3253 — Two rational Cartier extractions in the fixed algebraic parameter recover the original ordinary moment to two digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-rational-cartier-extractions-in-the-fixed-algebraic-parameter-recover-the-original-ordinary-moment-to-two-digits.md)。以下保留全部证明正文。

# Two rational Cartier extractions in the fixed algebraic parameter recover the original ordinary moment to two digits

Use the two rational series $Y(t)=Q/(3dP)$ and $V(t)=\int_0^{Y(t)}H(y)\,dy$ of the [ordinary denominator theorem](../notes/2026-12-13-every-denominator-jump-of-the-other-period-primitive-at-split-primes-and-the-two-digit-return-of-the-original-angular-moment.md). Thus
$$
     Y'=\frac1{3d LP^2},\qquad V'=\frac{A}{3d LP^{3/2}},
$$
with $A$ algebraic. For every sufficiently large split prime and every integer $b\ge1$ take the rational polynomials
$$
 \begin{split}
 D_p(t)&=\sum_{1\le n\le p-3} \frac{t^n}{n}[x^{pn-1}] Y'(x),\\
 B_{p,b}(t)&=\sum_{1\le n\le p-3}
                   \frac{t^n}{n}[x^{p^{2b}n-1}] V'(x).
 \end{split}                                                         \tag{1}
$$
Both are $p$-integral and $D_p'(0)$ is a unit. Write $B_{p,b}\circ D_p^{-1}$ using compositional inversion at zero. With $p=\pi\bar\pi$ labeled so that $[\pi]$ is the actual Frobenius on $E_1/\mathbf F_p$, $\lambda=\pi/\bar\pi$, $u=\lambda/p$ and $\eta$ as in the ordinary denominator theorem, we have
$$
        [X^k](B_{p,b}\circ D_p^{-1})
        \equiv (\eta/u^2)^b u^k\,
          \frac{u_{2k-2}}{4^{k-1}\, k!}\pmod {p^2},
                     \qquad 1\le k\le p-3.                           \tag{2}
$$
The symbol $u_n$ denotes the actual unary derivative. In particular set $k=(p+1)/2$. The coefficient in (2) is divisible by $p$ and fails to be divisible by $p^2$ exactly when the original $t_p=0$. Neither the periods, the CM generator, the unit action, nor any $p$-adic change of coordinate is needed for the rational test (1). The two extractions in (1) are the ordinary coefficient operations on **differentials**, with additive indices multiplied by $p$ and by $p^{2b}$ respectively before integration. The correction at precision two is the same at every $b$.

## A rational lift of Frobenius on the parameter

Let $S(t)=\exp(Y(t)/(4\Omega_p^2))-1$, integral with integral inverse by the cubic initial zero argument. Let $\phi$ be the arithmetic Frobenius on the completed unramified coefficient field. In the labeling just specified,
$$
                    \phi\Omega_p=\bar\pi^{-1}\Omega_p .
$$
Indeed choose a lift of Frobenius acting trivially on $p$-power roots of unity, possible by total ramification of the cyclotomic tower. On the étale Tate line the lift acts by $\bar\pi$, the unit root of the Frobenius polynomial, and on the connected line it acts by the reciprocal by the Weil pairing. Thus the ordinary parametrization $\iota:\widehat{\mathbf G}_m\to\widehat E_1$ and its Frobenius transform differ by the scalar $\bar\pi^{-1}$ on the connected line. This also determines the scalar on differentials, since an integral endomorphism of the multiplicative formal group is determined by its exponent in $\mathbf Z_p$, which is its action on the Tate module. Equivalently use the formal logarithm to write the endomorphism as $(1+S)^a-1$ and read the exponent on torsion. We use the convention $\iota^*\nu=\Omega_p\,d\log(1+S)$.

Define
$$
       \Phi(t)=Y^{-1}(\lambda Y(t))=S^{-1}([\lambda]S(t)),
          \qquad [v]Z=(1+Z)^v-1 .
$$
This has coefficients in $\mathbf Z_p$, by the first expression for rationality over $\mathbf Q_p$ and the second for integrality. Since $\phi S=[\bar\pi^2]S$, reduction of $[\lambda]S=[u]([p]S)$ gives $[u](\phi S)(t^p)=S(t^p)$. Hence
$$
      \Phi(t)\equiv t^p\pmod p,\qquad
         \Phi^{\circ j}(t)\equiv\Phi(t^{p^{j-1}})\pmod {p^2}
                                                       \quad(j\ge1).  \tag{3}
$$
For the latter equality, $\Phi'\equiv0\bmod p$, so substitution in the outer $\Phi$ depends modulo $p^2$ only on the inner series modulo $p$.

## Multiples of $p$ after a single substitution

Write $\mathcal C_p Z=\sum_{n\ge0}[t^{pn}]Z(t)\,t^n$ on functions, and put $\alpha(t)=\mathcal C_p\Phi(t)$. For any integral series $J$,
$$
                 \mathcal C_p(J\circ\Phi)\equiv J(\alpha)\pmod {p^2}.   \tag{4}
$$
In fact write $\Phi=t^p+pR$. Only the two terms $J(t^p)+pR J'(t^p)$ survive to this precision, and extracting multiples of $p$ gives the assertion.

The same conclusion holds for $J=Y$ **through degree $p-3$**. Indeed $Y'$ is integral by the split integrality of $P$, so $[t^i]Y$ has valuation at least $-v_p(i)$. For $i<p$ use (4). For $p\le i\le p(p-3)$ the valuation loss is at most one. A monomial in $\Phi^i$ of degree at most $p(p-3)$ can use at most $p-3$ factors of degree at least $p$, so at least three factors cost $p$ each. Larger $i$ are irrelevant. Thus we obtain
$$
     Y(\alpha)\equiv \lambda\,\mathcal C_pY
                       \equiv u D_p \pmod {p^2,t^{p-2}}.             \tag{5}
$$
In (5) and below the congruence is on coefficients of degrees at most $p-3$. This also gives the linear unit assertion since $\alpha\equiv t$.

## The primitive after extracting the moving indices

Let $G$ be the integral unit-shell primitive from the ordinary denominator theorem, and put $J(t)=4\Omega_p^2 G(S(t))$. This is integral of order four. Its shell decomposition gives
$$
             V(t)=\sum_{i\ge0}\frac{\eta^i}{\lambda^{2i}}
                               J(\Phi^{\circ 2i}(t)).                 \tag{6}
$$
After multiplying by $p^{2b}$ and extracting the degrees $n p^{2b}$, $1\le n\le p-3$, the terms $i<b$ vanish modulo $p^2$. The same holds for $i>b$: the coefficients of $[\lambda^{2i}]S(t)$ in the range in question have valuation at least $2i-2b$ by integrality of $S$ and the binomial estimate. There are at least four such factors, so the valuation after scaling is at least $6(i-b)$. This proves integrality of $B_{p,b}$. By (3) and (4) the term $i=b$ gives
$$
 B_{p,b}\equiv(\eta/u^2)^b \,\mathcal C_p(J\circ\Phi)
             \equiv(\eta/u^2)^b J(\alpha)\pmod {p^2,t^{p-2}} .
$$
In degrees at most $p-3$ the same bound applied to (6) at $b=0$ allows $J$ to be replaced by $V$ with no error modulo $p^2$. Consequently (5) shows
$$
       B_{p,b}\equiv(\eta/u^2)^b \int_0^{uD_p(t)} H(y)\,dy
                                                 \pmod {p^2,t^{p-2}} .
$$
The coefficients of the outer primitive through degree $p-3$ are integral since all relevant factorials are units and the Hurwitz moments are integral. This justifies the substitution at precision two and proves (2) after inversion. At the marked degree the two-type minimum-weight comparison gives the claimed criterion. One still needs valuation exactly one at infinitely many different primes.
