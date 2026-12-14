# R3927 — The linear height excess of the original top weight after full height-two inert division and the largest four-node ordinary budget

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-linear-height-excess-of-the-original-top-weight-after-full-height-two-inert-division-and-the-largest-four-node-ordinary-budget.md)。以下保留全部证明正文。

# The linear height excess of the original top weight after full height-two inert division and the largest four-node ordinary budget

Keep the original integral $K_w=cD^wJ_w$, the true adjacent columns and the finite excluded set $S$ of the [positive common test](../notes/2026-12-14-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md). Enlarge $S$ once to contain the exceptions for the sixth coefficient, all primes dividing $cD$, and all bad primes. Write $\mathcal I,\mathcal P$ for the allowed inert and split primes. Put $e_\ell=\ell^2-1$ and define
$$
 b_\ell(w)=\max\left(\lfloor w/\ell\rfloor,\ 
 \min_{t=w,w+6}\left\{v_\ell(t!)-\lfloor t/e_\ell\rfloor\right\}\right),
 \qquad L^+(w)=\prod_{\ell\in\mathcal I}\ell^{b_\ell(w)}.
$$
For $w>0$ divisible by six, $L^+(w)$ divides both $K_w$ and $K_{w+6}$. Relative to the previous $L(w)=\prod_{\ell\in\mathcal I}\ell^{\lfloor w/\ell\rfloor}$ one has
$$
 \log(L^+(w)/L(w))=C_I w+o(w),\qquad
                   C_I=\sum_{\ell\in\mathcal I}\frac{\log\ell}{\ell^3-\ell}.  \tag{1}
$$
For each fixed $\ell\in\mathcal I$, the uniform asymptotic slope furnished by this division for the first coordinate is sharp on an explicit subsequence.

Consider the comparison modulus
$$
                  \widehat M(w)=\prod_{p\in\mathcal P}
                     p^{4\lfloor w/(4(p-1))\rfloor}.
$$
It budgets $4a$ distinct **positive** weights divisible by $p-1$ up to $w$ at every place and allows them all to be used without any polynomial overhead. For either positive adjacent coordinate $Y_w=|D^6P(w)K_w|/L^+(w)$ or $|K_{w+6}|/L^+(w)$,
$$
 \log Y_w-\log\widehat M(w)=c_* w+o(w),                               \tag{2}
$$
where, for $\rho=|\Omega|/90$ in the original real marking,
$$
 c_*=\log(D/\rho)+\log2+
 \sum_{\ell\notin\mathcal P}\frac{\log\ell}{\ell(\ell-1)}
 +\sum_{\ell\in S}\frac{\log\ell}{\ell}-C_I>0.                        \tag{3}
$$
Thus the residual expense of the individual top column is genuinely linear even at this optimistic node allocation. This does not give a lower bound for every positive combination after two-coordinate lattice reduction.

## The height-two formal coordinate and an exact subsequence

Take $v=x^{-1/2}$ on the original curve and write $z=vF(v)$, with $dz=(1+225v^6)^{-1/2}dv$ up to simultaneous choice of sign. The coefficients of $F$ at degree $d=6j$ are $\binom{-1/2}{j}225^j/(6j+1)$. If $\ell^s\mid6j+1$ at an inert $\ell>7$, the lower $s$ digits produce at least $\lceil s/2\rceil$ carries in $j+j$, as in the [formal coordinate estimate](../notes/2026-12-13-the-exact-denominator-growth-of-the-original-prime-index-cubic-series-for-usual-primary-finiteness.md). Consequently $v_\ell(F_d)\ge-\lfloor s/2\rfloor\ge-d/e_\ell$. Equality in the slope bound in positive degree requires $d=e_\ell$: if the denominator has valuation $k\ge1$ then $d\ge\ell^{2k}-1$, which is strictly greater than $ke_\ell$ for $k>1$. At $d=e_\ell$ there is exactly one carry and $\ell F_{e_\ell}$ is a unit.

Choose $\tau^{e_\ell}=\ell$. The integral strict change of variable $z/\tau=U F(\tau U)$, $v=\tau U$, has reduction $U+aU^{\ell^2}$ with $a\ne0$. Its formal inverse $T$ is integral over the same valuation ring, and its reduction has exactly the powers $X^{\ell^{2j}}$, all with nonzero coefficients, by the additive recursion. The original function is integral in $v$, with first term in degree six a unit outside $S$. Therefore its expansion in $z$ has coefficient valuation at least $-\lfloor w/e_\ell\rfloor$. This proves the additional factorial bound. The earlier supersingular vector field bound gives $\lfloor w/\ell\rfloor$ simultaneously on both coordinates. Rescaling by the fixed $c,D$ has no effect at allowed primes.

More precisely the reduction of $\tau^{-6}G(\tau T(X))$, where $G$ on the left is expressed in $v$, is a nonzero scalar times $\overline T(X)^6$. At $w=6\ell^{2j}$ the coefficient is nonzero: the base-$\ell^2$ digit expansion forces all six factors to have degree $\ell^{2j}$. Thus
$$
         v_\ell J_w=v_\ell(w!)-(w-6)/e_\ell .
$$
For $j\ge1$, $P(w)$ is a unit as well. Legendre's formula gives $v_\ell J_w-\lfloor w/\ell\rfloor=w/(\ell^3-\ell)+O_\ell(1)$ along this subsequence. For general $w$ the lower bound in the statement has the same limiting linear slope at each fixed $\ell$. Moreover $0\le(b_\ell(w)-\lfloor w/\ell\rfloor)/w\le1/(\ell(\ell-1))$ by retaining the $t=w$ term. Dominated convergence after multiplying by $\log\ell$ proves (1).

## Cancellation of the two Mertens constants

For either fixed prime set $T=\mathcal I,\mathcal P$, let $m_T$ be the constant in $\sum_{p\in T,\ p\le x}\log p/p=\frac12\log x+m_T+o(1)$. The prime number theorem in the fixed progression and partial summation give
$$
 \sum_{p\in T}\lfloor x/p\rfloor\log p
       =\tfrac12 x\log x+
          \big(m_T-\tfrac12(1-\gamma)\big)x+o(x).
$$
Indeed the fractional parts divided by $x$ tend after summation to $\frac12\int_1^\infty\{t\}dt/t^2=(1-\gamma)/2$. This follows first on $\delta x\le p\le x$ by bounded Riemann integration; $p<\delta x$ contributes $O(\delta x)$. Replacing the denominator $p$ by $p-1$ adds $x\sum_{p\in T}\log p/(p(p-1))+o(x)$: on each fixed upper range the fractional parts have the same limit, since their arguments differ uniformly by $O_\delta(1/x)$ away from the finitely many limiting jumps. The one extra endpoint has cost $o(x)$.

Apply the first estimate at $x=w$ to $\log L(w)$ and the second at $x=w/4$ to $\frac14\log\widehat M(w)$. The original nearest pole gives $\log|K_w|=w\log w+(\log(D/\rho)-1)w+O(\log w)$ along the occupied weights, also for $K_{w+6}$ up to $O(\log w)$. Using (1), the resulting difference has coefficient
$$
   \log(D/\rho)+\log2-\gamma-m_{\mathcal I}-m_{\mathcal P}
                -\sum_{p\in\mathcal P}\frac{\log p}{p(p-1)}-C_I .
$$
For all primes the Mertens constant with weight $\log p/p$ is $-\gamma-\sum_\ell\log\ell/(\ell(\ell-1))$, from the logarithmic derivative of the zeta function at one (or the von Mangoldt Mertens formula). Removing $S$ gives (3). The terms $\log\ell/(\ell(\ell-1))$ on the inert set strictly dominate the terms of $C_I$. In the prescribed differential the real period is at most $5\cdot225^{-1/6}$, by integrating $1/\sqrt{1+x^3}$ on $[-1,0],[0,1],[1,\infty)$ after rescaling the curve. Thus $\rho<1$ and $D\ge1$, proving strict positivity.
