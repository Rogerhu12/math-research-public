# R2573 — A density-one half bound with a square-root gap or an integral sparse excess for the original Selmer dimension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md)。以下保留全部证明正文。

# A density-one half bound with a square-root gap or an integral sparse excess for the original Selmer dimension

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $s_r=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. For every fixed $\eta>0$, at a relative density-one set of primes of each type,
$$
                 s_r\ \le\ (r-1)/2+O_\eta(r^{31/102+\eta}).           \tag{1}
$$
We keep the many simultaneous two-sided witnesses of the [first density-one bound](../notes/2026-12-12-a-density-one-bound-of-seventy-seven-over-one-hundred-thirty-six-for-the-original-residual-selmer-dimension.md). Here two-sided means that **either** of the two separate one-sided conductors gives the conclusion.

For split study primes the [ordinary rational-block bound](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md) already gives the stronger bound $1+(1/2+o(1))\varphi(r-1)$ for $s_r$, even without a density exception. The new scope here is the inert case and the control of the actual one-sided period orders for both types.

More precisely take $R<r\le 2R$, $X=R^A$, $32/17<A<2$, $\sigma=(10A-17)/6<1/2$ and $h=(r-1)/2$. Apart from $o(R/\log R)$ primes $r$, there are $\gg_A X/(R\log R)$ primes $q\in(X,2X]$, $6r\mid q-1$, with the following dichotomy at both primes $(\lambda)$ over $q$. Use the nonzero order-$r$ marked evaluations of that bound, with $d$ the marking, $\theta$ any nontrivial character, $u=v_{\zeta_r-1}\theta(d)\ge s_r$. Multiply the projected $S=\lambda d^\iota d$ by the fixed line clearing of that proof and write $a_i\in\mathbf Z$ for the resulting coefficients on $\mathbf Z/r$.

For any fixed $\xi>0$ with $\sigma+\xi<1/2$ one of the following alternatives holds.

1. $u\le h-(1+\sqrt r)/2+O_{A,\xi}(r^{\sigma+\xi-1/2})$.
2. $u\ge h$ and there are rational integers $b_i$ satisfying
$$
         a_i=r b_i-\sum_j b_j,\qquad
         \sum_i b_i^2\ll_{A,\xi} r^{\sigma+\xi}.
                                                                    \tag{2}
$$
In this second case, if $u>h$ then $\sum b_i=0$ and
$$
         2(u-h)\le\sum_{b_i>0}b_i .
                                                                    \tag{3}
$$
Conversely any representation as in (2) forces $u\ge h$. In particular exceeding the half index forces **every** entry of the integral self-correlation to be divisible by $r$, and all but $O_{A,\xi}(r^{\sigma+\xi})$ of them to vanish over the integers.

## Combining the two moments on the density-one family

Write $m=(q-1)/r$, $\nu=\bar\psi_E/N^{1/2}$ and $L_\theta=L_K(\nu\theta,1/2)$. Average over the nontrivial characters of the order-$r$ quotient. The first density-one bound gives
$$
                 \mathbf E|L_\theta|^2\ll X^{o(1)}m^{3/4}X^{-1/4}.
$$
The [eighth moment, equation (2)](../notes/2026-12-12-a-power-saving-energy-bound-and-a-large-entry-of-the-same-integral-one-sided-self-correlation.md) sums over **all** one-sided prime ideals of norm between $X$ and $2X$ and nontrivial ray characters there, so the restriction to large prime factors in the application of that note does not enter its proof. For any $\kappa>0$ we can remove $O_\kappa(X^{1-\kappa/2})$ more primes $q$ to have simultaneously
$$
                    \mathbf E|L_\theta|^8\ll X^\kappa m.
$$
Indeed each violation costs $\gg X^{1+\kappa}$ in that estimate with allowance $\kappa/2$. Since $R^2>2X$ each $q$ belongs to at most one $r$. The number of $r$ losing half their guaranteed supply is $O_A(R\log R\, X^{-\kappa/2})=o(R/\log R)$.

By Hölder and Parseval, using $S(1)=0$ and the fixed periods,
$$
 \begin{split}
         \mathbf E |L_\theta|^4
               &\le(\mathbf E |L_\theta|^2)^{2/3}
                    (\mathbf E |L_\theta|^8)^{1/3}
                 \ll X^{\kappa/3+o(1)}m^{5/6} X^{-1/6},\\
         T:=\frac{\sum a_i^2}{r^2}
               &\ll \frac{q}{r^2}\mathbf E|L_\theta L_{\theta^{-1}}|^2
                 \le \frac{q}{r^2}\mathbf E|L_\theta|^4
                 \ll_{A,\xi} r^{\sigma+\xi}.
 \end{split}
$$
Here choose $\kappa$ sufficiently small relative to $\xi$. The exponent is $(5/6)(2A-1)-2=\sigma$.

## The two ranges

By the integral self-correlation identity $v_{\zeta_r-1}\sum a_i\zeta_r^i=2u$. If $2u<r-1$, the exact augmentation order modulo $r$ is $2u$, so the polynomial $P$ interpolating $a_i\bmod r$ at $i\in\mathbf F_r$ has degree $r-1-2u$. This follows by taking power moments, equivalent to binomial moments below $r$, and using the first nonzero power sum at exponent $r-1$. The complete additive Weil bound and the real-part inequality give
$$
       (r-2-2u)\sqrt r\ \ge\
          \left|\sum_i e^{2\pi i a_i/r}\right|\ \ge r-2\pi^2 T,
$$
giving alternative 1.

If $2u\ge r-1$, reduction in $\mathbf Z_r[\zeta_r]/(r)$ makes all $a_i$ congruent since the only relation through degree $r-1$ is the constant-coefficient norm polynomial. Subtract their common residue $c$ nearest to zero and put $b_i=(a_i-c)/r$. Since $|c|\le |a_i|$ for all $i$ and $\sum a_i=0$, (2) holds with $\sum b_i^2\le4T$ and $c=-\sum b_i$. This quotient uses division by $r$ itself, as distinct from division by the quadratic Gauss sum at half the valuation in [the halfway gap](../notes/2026-12-12-the-halfway-gap-and-a-sparse-integral-gauss-quotient-for-the-actual-tame-period.md). Evaluation at $\zeta_r$ gives the converse and
$$
                     v_{\zeta_r-1}\sum b_i\zeta_r^i=2(u-h).
$$
For $u>h$ the sum of the $b_i$ is divisible by $r$ and has absolute value at most $\sum b_i^2<r$, so it is zero. Put $k=\sum_{b_i>0}b_i$. The positive and negative multisets of indices with these integer multiplicities both have size $k<r$. If the displayed valuation exceeded $k$, the power moments of orders $1,\ldots,k$ of the multisets would agree modulo $r$. Newton identities would make their monic root polynomials equal over $\mathbf F_r$, impossible for disjoint nonempty supports. This proves (3).

Finally $\sigma$ tends to $31/102$ as $A$ decreases to $32/17$. Taking $A$ and $\xi$ accordingly proves (1). The small exceptional sets can depend on $\eta$. The sparse alternative or the lower range still allows dimensions strictly above two.
