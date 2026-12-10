# R1809 — The even and odd slopes of the two-step inert Frobenius on the full squared Hermite series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-even-and-odd-slopes-of-the-two-step-inert-frobenius-on-the-full-squared-hermite-series.md)。以下保留全部证明正文。

# The even and odd slopes of the two-step inert Frobenius on the full squared Hermite series

Let $p$ be a sufficiently large inert prime, $r=p+1$, and $Q(T)=\sum h_n^2T^n/n!$ the original marked squared Hermite series on the coefficient-one Néron model. Set $s^r=p$ and $g_n=s^n h_n^2/n!$. At each positive sixfold index $u$, put $b=u\bmod r$ with $0\le b<r$ and let
$$
       e_b=\operatorname{ord}_{m=-b/r}M_{p,b}(m)
$$
for the observed angular scalar of [the full residue-class interpolation](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Each active class has a nonzero $M_{p,b}$: the original $h_n$ are nonzero at all sufficiently large sixfold indices by [the nonzero jet estimate](../notes/2026-12-10-the-exact-quadratic-common-denominator-of-the-cyclotomic-inverse-in-the-original-neron-jet.md). Then
$$
       v_p(g_{p^{2j}u})
          = 2j\bigl({\bf1}_{b>0}+2e_b\bigr)+O_{p,u}(1)             \tag{1}
$$
and the bounded term is constant for every sufficiently large $j$. Moreover after this normalization the actual coefficients, including their phases, have a nonzero limit in the local coefficient field. The only even slope on the entire active support is $2e_0$, and it has value two exactly when the original usual $p$-primary group is finite. At every other angle every finite slope in (1) is odd. Thus checking for slope two in the full unprojected valuation spectrum requires no choice of a tame character.

## The two consecutive factorials

Write $n=rm+b$, and let $U=p^2\gamma^2$ in the interpolation $h_n=n!\gamma^m M_{p,b}(m)/m!$. Then
$$
   g_n=J_b(n)M_{p,b}(m)^2,\qquad
   J_b(n)=s^n\gamma^{2m} n!/(m!)^2.
$$
For the moment write $\ell(t)=G(pt)/G(t)$ using [the analytic factorial unit](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md). Thus $\ell(k)=(-1)^k(pk)!/(p^k k!)$ for nonnegative integers $k$. Put
$$
 R(t)=-\prod_{a=1}^{p-1}(pt+a).
$$
One has $\ell(t+1)=R(t)\ell(t)$ and $R(-t-1)=R(t)$. Since $\ell(0)=1$, it follows by the recursion on integers and continuity that $\ell(t)\ell(-t)=1$ throughout the integral disk. The reduction of $U$ belongs to $\mathbf F_p^\times$ by the native rationality argument in the Cartier profile, so $(U^{p-1})^t$ is also an analytic principal unit.

For $0<b<r$ on the sixfold support write $m=(t-b)/r$, $y=pm+b-1$, and use the integral analytic unit
$$
 D_b(t)=
 \frac{(U^{p-1})^t\ell(t)\ell(pt)}
 {\ell(m)^2\ell(y)^2
    \left(\prod_{i=1}^{b-1}(pm+i)\right)^2
    \left(\prod_{i=1}^{p-b}(py+i)\right)^2}.
                                                                    \tag{2}
$$
For $b=0$ put $m=t/r$ and
$$
 D_0(t)=\frac{(U^{p-1})^t\ell(t)\ell(pt)}
                       {\ell(m)^2\ell(pm)^2}.                        \tag{3}
$$
All displayed denominators are units. The change $n\mapsto p^2 n$ changes $m$ into $m'=p^2m+(p-1)b$. When $b>0$ this is $p y+(p-b)$. Removing first the multiples of $p$ in $m'!$ and then those in $y!$ gives
$$
 \frac{m'!}{m!}
  =p^{n-1}L_p(m)L_p(y)\prod_{i=1}^{b-1}(pm+i)
                              \prod_{i=1}^{p-b}(py+i),\qquad
 L_p(k)=(-1)^k\ell(k).
$$
At $b=0$ the exponent is $n$ and the remaining factor is $L_p(m)L_p(pm)$. On the other hand $(p^2n)!/n!=p^{(p+1)n}L_p(n)L_p(pn)$ and the scale and $\gamma$ contribute $p^{-(p-1)n}U^{(p-1)n}$. All signs in the factorial quotient cancel. Hence
$$
             J_b(p^2 n)=p^{2{\bf1}_{b>0}}D_b(n)J_b(n).              \tag{4}
$$

There is no residual unramified eigenvalue in (4). Indeed $D_0(0)=1$. If $b>0$, at $t=0$ put $m_*=-b/r$, so $y_*=-1-m_*$ and
$$
      \ell(m_*)\ell(y_*)=R(m_*)^{-1}.
$$
Because $py_*=-p-pm_*$, the product of the two finite products in (2) at zero is $(-1)^{p-b}\prod_{i=1}^{p-1}(pm_*+i)$. Its square cancels $R(m_*)^{-2}$ exactly. Therefore $D_b(0)=1$ for every physical angle.

## Full returns, the integral sequence and the first slope

The products $K_b(t)=\prod_{a\ge0}D_b(p^{2a}t)$ converge to integral analytic units with constant one. In fact $D_b(t)\bmod p$ is constant and equals one by evaluation at zero, and the norm of $D_b(p^{2a}t)-1$ tends to zero geometrically. If $t=p^{2j}u$, (4) yields the all-angle identity
$$
 g_t=p^{2j{\bf1}_{b>0}} J_b(u)K_b(u)\,
            \frac{M_{p,b}((t-b)/r)^2}{K_b(t)}.                       \tag{5}
$$
Taylor expansion in $t$ now proves (1) and the asserted nonzero leading limit: its value is $J_b(u)K_b(u)\,u^{2e_b}$ times the square of the leading coefficient of $M_{p,b}((t-b)/r)$ at zero. This formula keeps the initial choice of $s$. Replacing $s$ by a different $r$-th root of $p$ changes the answer by a nonzero tame phase, constant on each two-step ray.

For the fixed rational integerization $b_n=H(n)h_n^2/n!$, $H(n)=\prod_{q\notin S}q^{\lfloor n/(q-\chi_K(q))\rfloor}$, one has $v_p(b_n)=\lfloor v_p(g_n)\rfloor$. Thus (1), including its eventual exact affine valuation, holds also for the one global rational sequence with no local change in its definition. In the unscaled variable the underlying two-step substitution is $V_p f(T)=f(T^{p^2}/p^{p-1})$, since rescaling by $s$ sends it to $f(X)\mapsto f(X^{p^2})$. The parity in (1) identifies the native first slope from the whole sequence. It does not provide an upper bound on that even slope as $p$ varies.
