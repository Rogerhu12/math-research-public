# The complete restricted translation of the inert angular square and its negative integer values

Use the fixed spherical section $U(z)$ of the coefficient-225 curve and its Hurwitz derivatives $u_n$. At every sufficiently large good inert prime put $r=p+1$. We keep the actual constant $b\in\mathcal O^\times$, $W_p(z)=e^{-bz^r/p}U(z)=\sum w_d z^d$, and the restricted angular function $N_p(X)$ of [the original curvature and radius calculation](2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). Here $W_p$ denotes the corrected theta series. In particular $w_0=0$, all its terms have degree divisible by six, $w_6\ne0$ is a fixed unit outside finitely many primes, and
$$
 v_p(w_d)\ge-\lfloor d/(5(p-1))\rfloor,\qquad
 N_p(X)=\sum_{i\ge1}(X-1)_{i-1}(p/b)^{i-1}w_{ir}.
$$
The falling factorial is $(X)_i=X(X-1)\cdots(X-i+1)$. The marked period coefficients of [the regular-frame translation](2026-12-09-five-regular-period-derivations-at-every-first-circle-multiple-and-the-full-translation-polynomial-of-the-marked-coefficient.md) have the form $y_n=c_0 a^n u_n^2/n!$, with the same fixed scale $a=(-540)^{-1}$ and the original fixed normalization $c_0\ne0$. Take $y_n(\lambda)=\sum_{d=0}^n\binom nd\lambda^{n-d}y_d$, the translation that preserves every principal Hankel determinant. We construct a restricted two-variable interpolation for this entire marked family and compute its full norm-one angular projection.

## A convergent bivariate series

Put
$$
 D_{ij}(\lambda)=[s^{ir}t^{jr}]\,e^{\lambda st}W_p(as)W_p(t)
 \qquad(i,j\ge1)
$$
and
$$
 \begin{split}
 S_p(X,\lambda)&=
 \sum_{i,j\ge1}(X)_i(X)_j
      \left(\frac{p}{a^r b}\right)^i
      \left(\frac pb\right)^j D_{ij}(\lambda),\\
 B_p(X,\lambda)&=(b/p)^2 S_p(X,\lambda)/X^2 .
 \end{split}                                                       \tag{1}
$$
Both belong to $\mathcal O\langle X,\lambda\rangle$. For every integer $l\ge1$, $n=lr$, the exact value is specified by
$$
 \frac{n!y_n(\lambda)}{c_0}
   = \frac{(n!)^2}{(l!)^2}
         \left(\frac{a^r b^2}{p^2}\right)^l S_p(l,\lambda).        \tag{2}
$$
Indeed the left side is $(n!)^2[s^n t^n]e^{\lambda st}U(as)U(t)$. Substituting the two corrected Gaussian factors and reindexing their powers as $l-i,l-j$ gives precisely (2). Terms with $i=0$ or $j=0$ vanish because $W_p(0)=0$. At $\lambda=0$, (1) separates and gives $B_p(X,0)=N_p(X)^2$ exactly.

Here are the uniform estimates establishing the two-variable interpolation, including its value at $X=0$. A nonzero coefficient of $\lambda^e$ in $D_{ij}$ has $e\le\min(i,j)r-6$. After the two explicit powers of $p$ in the summand of $S_p$, its valuation is at least
$$
 i+j-v_p(e!)-
 \left\lfloor\frac{ir-e}{5(p-1)}\right\rfloor-
 \left\lfloor\frac{jr-e}{5(p-1)}\right\rfloor.                     \tag{3}
$$
Set $R=r/(p-1)\le 9/8$ for $p\ge17$. If $i\ge j$, using $v_p(e!)\le e/(p-1)$ and $e\le jr$ bounds (3) below by $(1-R/5)i+(1-4R/5)j$. The symmetric bound applies in the other order. This grows linearly with the larger index and exceeds two whenever the larger index is at least three. For $i,j\le2$ the $w$ coefficients in (3) are integral. If either index is one, $e<p$; if both are two, $e<2p$. Thus (3) is at least two everywhere, and at least three unless $i=j=1$. Division of the two falling factorials by $X^2$ is integral. This proves all claimed convergence. At a fixed precision $p^k$ for $S_p$ it suffices to take $\max(i,j)<2k$, so the entire interpolation at that precision is polynomial in $X$ of degree less than $4k$ and uses only derivatives of the corrected original theta series of index less than $2kr$. This conclusion holds for all $X$, including negative arguments.

## The leading two orders on the entire translation line

For all $1\le l<p$ the complete first translated polynomial satisfies
$$
 \frac{(lr)!\,y_{lr}(\lambda)}{p^2}
 \equiv l^2(l!)^2(a^r b^2)^{l-1}
              \frac{r!\,y_r(\lambda)}{p^2}\pmod p.                 \tag{4}
$$
This is coefficientwise, including the nonconstant characters of $\lambda$. Only $(i,j)=(1,1)$ contributes to $S_p\bmod p^3$. Also $(lr)!/p^l=(-1)^l(l!)^2\bmod p$, by partition into $l$ complete blocks of length $p$ followed by $l$ factors. Apply (2) at $l$ and at $1$. The result gives (4), whose constant term agrees with the original one-coordinate curvature recurrence.

For $S_p\bmod p^4$ just the four pairs $1\le i,j\le2$ suffice. The lower bound following (3) exceeds three when $\max(i,j)\ge4$. When the larger index is three, both corrected coefficients are integral since $3r<5(p-1)$ for the retained primes. If $m=\min(i,j)\le3$, then $e\le mr-6<mp$, giving $v_p(e!)\le m-1$ here. This yields valuation at least four. The $(2,2)$ term must genuinely be kept. Its coefficient at $e=2r-6$ in $D_{22}$ is $a^6w_6^2/(2r-6)!$, of valuation $-1$. The remaining three pairs cannot reach this $\lambda$-degree. Consequently the coefficient of $\lambda^{2r-6}$ in $B_p\bmod p^2$ is $p$ times a unit times $(X-1)^2$. This is an actual second-order direction of the translated family, and its character is nontrivial on $\mu_r$.

## The full native projection

Let $e_r$ denote the average over $\lambda\mapsto\zeta\lambda$ for $\zeta^r=1$. It is integral and simply retains the powers of $\lambda^r$. Then the following is an identity of restricted series:
$$
 (e_r B_p)(X,\lambda)
 =\sum_{d\ge0}
 \frac1{(dr)!}\left(\frac{\lambda^r p^2}{a^r b^2}\right)^d
           (X-1)_d^2\,N_p(X-d)^2 .                                \tag{5}
$$
Indeed the coefficient of $\lambda^{dr}$ in $D_{ij}$ is
$a^{(i-d)r}w_{(i-d)r}w_{(j-d)r}/(dr)!$, zero unless $i,j\ge d+1$. Shift each index down by $d$ in (1), split off $(X)_d$ twice and use $(X)_d(X-d)=X(X-1)_d$. Both residual sums are exactly the defining single angular interpolation. The preceding Gauss-norm convergence justifies the regrouping.

In particular at the original full endpoint,
$$
 (e_r B_p)(0,\lambda)=
    \sum_{d\ge0}\frac{p^{2d}(d!)^2}{(dr)!(a^r b^2)^d}
                 N_p(-d)^2\,\lambda^{dr}.                          \tag{6}
$$
If $N_p(0)=0$, the constant term vanishes. Moreover $N_p(X)\bmod p$ is constant by its defining integral estimates, so in this case $N_p(X)\in pX\mathcal O\langle X\rangle$. Every coefficient with $d\ge1$ in (6) consequently gains at least $2(1+v_p(d))$ over the valuation of the displayed explicit prefactor. The primitive function $N_p$ is not identically zero, by the full finite order theorem for [the degree-fourteen section](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) and its stated change of normalization. Its evaluations at the negative integers cannot all vanish, by restricted analyticity. Hence (6) is a nonzero series at every retained inert prime, including when its constant term vanishes.

Equations (5) and (6) keep the original angle in both slots and account for the other nonnegative powers of the averaged parameter. Infinitude of the usual primary group constrains the marked constant term; the exact translated coefficients contain the different arguments $-d$ of the same arithmetic function. To infer finiteness for infinitely many study primes one would still need a comparison forcing a nonzero translated value back to that particular constant term, or another arithmetic input. The whole translated period at nonzero $\lambda$ has not been identified with the original Hamilton specialization.
