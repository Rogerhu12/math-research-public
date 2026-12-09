# R1557 — The full parent trace and successive Cartier returns of the original kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-successive-cartier-extractions-at-the-actual-marked-exterior-coefficients-and-the-first-divided-return.md)。以下保留全部证明正文。

# Two successive Cartier extractions at the actual marked exterior coefficients and the first divided return

Keep the complete exterior Laurent coefficients $r_i$ of $R=f_2WA/B^2$ beyond the first circle of zeros of $B$. Here $v=-4t^3/27$, $W=(1-v)^{-1}$, and $f_2$ is the original normalized six-term weight-one function with its entire conductor-90 marking. Write $r_i^{\rm cen}=[v^i]R$ for the Taylor coefficients at the center. Fix a sufficiently large inert prime $p$ and put
$$
 h=(p+1)/3,\quad n=h-2,\quad q=p^2,\quad M=ph,\quad
 h_3=(p^3+1)/3,\quad K=h_3+M=h(q+1).
$$
In the range strictly preceding the first heat return of order $p^3+1$, two successive complete Cartier extractions yield the fixed central functions themselves. More precisely there is a unit $\lambda_p$ independent of $d$ such that, for
$$
              i(d)=n+p(5h-2)+qd ,
$$
one has
$$
 \frac{r_{i(d)}}p=\lambda_p r_d^{\rm cen}\pmod p,\qquad 0\le d<n.
 \tag{1}
$$
At $i(n)=h_3-2$ one has $r_{i(n)}\in p\mathbf Z_p$. Below we identify the one remaining divided term at this boundary. The exterior expansion uses $R$. The physical heat coefficient at $a=p^3+1$ has the different, specified integrand $GU^a$ with $G=f_2W/B$ and $U=A/B$.

## The first two negative levels of the periods

For the two Gauss periods use the triples $(1/12,7/12;2/3)$ for $A$ and $(5/12,11/12;4/3)$ for $B$, normalized to constant one. The rising-factor threshold rule in [the period-zero calculation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) shows that $pA_i$ is integral for $i<K$, with its first possible loss of one more factor exactly at $K$. To verify the endpoint, before $h_3$ only the first level can contribute negatively. From $h_3$ to the end of the partial block of length $q$ the index modulo $q$ runs from $(2q+1)/3$ to $q-1$. Both upper thresholds and the one lower threshold at $q$ have been passed, giving $+1$ to offset the possible extra loss at $p^3$. In the following block the residue modulo $q$ runs from $0$ through $h-1$. Here the $q$-level contribution is nonnegative and the first level also has no negative contribution. At $K$ the first-level and third-level contributions are both $-1$, the second-level contribution is zero, and all larger levels contribute zero. The first possible negative level after $p^3$ is at $(p^5+1)/3$. The bound by the number of such levels, growing logarithmically thereafter, gives
$$
                v_p(pA_i)\ge-\lfloor i/K\rfloor\qquad(i\ge0).
$$
In detail, once at least three negative levels are possible for $A_i$, their number $j$ satisfies $p^{2j-1}\le3i$, and $(j-1)K\le i$ for all such $j\ge3$ and all sufficiently large $p$. Until then the preceding finite-window calculation suffices.

Separate the initial $B$-polynomial from its exterior part:
$$
  B_<(v)=\sum_{j<M} B_jv^j,\qquad
  d(v)=\sum_{j\ge0} pB_{M+j}v^j,\qquad
  pB=pB_<+v^M d(v).
$$
The polynomial is integral, and $d(0)$ is a unit. For $pB_{M+j}$ to lose an additional digit one needs at least the negative level $p^4$, hence $j\ge(p^4-1)/3-M>K$. The same level count gives $v_p(d_j)\ge-\lfloor j/K\rfloor$ for all $j$: if $i=M+j$ admits $l\ge2$ potentially negative levels, then $p^{2l}\le3i+1$ and $(l-1)K\le j$. This coefficient bound is preserved under products and inversion with unit constant. The coefficients of $f_2W$ are $p$-integral outside a fixed finite set.

On the exterior annulus one may therefore write
$$
 \frac{r_i}p=\sum_{\ell\ge0}(-p)^\ell(\ell+1)
 [v^{i+(\ell+2)M}]\,f_2 W\, (pA)\,\frac{B_<^\ell}{d^{\ell+2}}.
 \tag{2}
$$
The annular expansion follows by the binomial series just outside the entire first $B$ circle, where $pB_</(v^M d)$ has norm less than one. Equivalently the marks and the analytic factors are considered on the circle $v_p(v)=1/(8M)$. The coefficient bounds above imply convergence of the extracted sum. When $0\le d_0<n$ and $i=i(d_0)$, the inequality $i+3M<K$ holds even for $d_0=n-1$. Since $M<K$, the $\ell$-term for $\ell\ge1$ then has valuation at least $\ell-\lfloor(i+(\ell+2)M)/K\rfloor\ge1$. This proves integrality of $r_i/p$ and permits the reduction of just the term $\ell=0$.

## Two applications of the period recurrence

Write $J$ for the normalized Hasse–Jacobi polynomial of degree $\lfloor p/12\rfloor$. Over the finite windows used below the period recurrences give
$$
        pA(v)=v^h J(v)a(v^p),\qquad d(v)=J(v)e(v^p)\pmod p ,
 \tag{3}
$$
where $a_0e_0\ne0$. The assertion for $pA$ concerns the part beginning at $h$; its preceding coefficients reduce to zero. The recurrence after the shift is the $B$ recurrence in each residue block of $p$ indices. Its first upper zero gives the end of $J$. The segment after the second lower resonance must vanish: at the next first lower resonance the denominator is zero and the numerator is a unit, forcing the preceding terminal coefficient to vanish. Propagation backwards kills the whole intervening segment after the second lower resonance. The extra block needed for that argument is present since $i(n-1)+2M+p<K$. The same argument applies to $d$ up to the required degrees. This is the coefficient proof of [the first exterior extraction](../notes/2026-12-09-a-full-rational-column-beyond-the-first-nonzero-exterior-trace-and-its-first-return-to-a-native-heat-index.md), now justified to the longer precision by (2).

Let $s\le h+p(n-1)+p$. The ratios defining $a_s/a_0$ and $e_s/e_0$ can also be calculated without reducing a zero denominator. In each complete block of $p$ factors of each rising product, remove the single multiple of $p$. The residual $p-1$ factors contribute $-1\bmod p$ independently of the block. The exact ratios of the removed factors give respectively
$$
 B_s,\qquad
 D_s=\frac{(h+1/12)_s(h+7/12)_s}{(h+2/3)_s(h+1)_s}.
 \tag{4}
$$
For example in the first ratio one starts with $A_{h+ps}/A_h$; the first divided denominator parameters are $4/3,1$ and the two divided numerator parameters are $5/12,11/12$ in either order. In the second ratio one starts with $B_{M+ps}/B_M$, producing the displayed shift $h=M/p$. Each exact equality in (4) is up to a $p$-unit congruent to one before reduction. In particular these descriptions preserve valuations.

On this range $s<M$, the $B_s$ are integral. For $D_s$ one can either count its factors or use $D_s$ times a unit equal to $B_{M+ps}/B_M$: the index $M+ps$ is below $(p^4-1)/3$, so this ratio too is integral. Modulo $p$ both sequences of $s$ satisfy the same $B$ recurrence, since $h\equiv1/3$. The whole intervening block after the second resonance vanishes by the same backward argument. At $s=pL$ the retained first parameters in $B_{pL}$ are those of $A_L$, by blocking the two upper and lower products once again. Those for $D_{pL}$ are the parameters of $B_L$. For the latter, its two upper parameters are $p/3+5/12,\ p/3+11/12$; removing their first multiples of $p$ shifts the divided upper parameters of $B$ by $1/3$, namely $1/12+1/3,\ 7/12+1/3$. Its lower parameters are $p/3+1,\ p/3+4/3$ and yield $1+1/3,\ 2/3+1/3$. With the same harmless nonzero factors from the complete blocks, this proves
$$
 a(w)/a_0=J(w)a_2(w^p),\qquad
 e(w)/e_0=J(w)e_2(w^p)\pmod p,\qquad
 (a_2)_L=A_L,\ (e_2)_L=B_L \pmod p,\quad 0\le L<n .
 \tag{5}
$$
The equalities of series are used only through $h+p(n-1)$, with the next block used to kill the second resonance. In the actual window all the specified $A_L,B_L$ are integral.

## The marked Frobenius and the rational second extraction

In (2) at $i=i(d_0)$ the first coefficient index after removal of $v^h$ in (3) is $p(7h-2+pd_0)-2$. The complete original Cartier identity on the weight-one binary theta form gives, up to a residual unit, the coefficient at $h+pd_0$ of
$$
              f_2(w)^p\,\frac{W(w)}{J(w)}\frac{a(w)}{e(w)^2}.
$$
Indeed its Cartier entry at index $pj-2$ is proportional to the $j-2p$ coefficient of $f_2^p W/J$, and $7h-2-2p=h$. The old character and all six summands are preserved in this identity, as proved in [the complete first wild trace](../notes/2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md). The fixed normalized series has rational coefficients. Thus by (5) the last expression is, up to a unit independent of $d_0$,
$$
            \frac{W(w)}{J(w)^2}
              \left(\frac{f_2(v)a_2(v)}{e_2(v)^2}\right)_{v=w^p}.
$$
For all $l\ge0$ one has $[w^{h+pl}]W/J^2=H_h\bmod p$. In fact $H_p(t)$, the unnormalized Hasse invariant, is a nonzero multiple of $t J(xt^3)$ with $x=-4/27$. The identity $\mathrm{Cartier}(W\,dt/H_p(t)^2)=W\,dt$ is [the global Jacobi Cartier calculation, (5a)](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md). In degrees $3(h+pl)-2=p(1+3l)-1$ in $t$ it gives a constant independent of $l$, since $x^{p}=x$ modulo $p$. For $l=0$ the constant is $H_h$, as $B\equiv J$ below degree $p$. This unit is also $-pA_h\bmod p$. Convolving the resulting constant sequence against $f_2 a_2/e_2^2$ multiplies by $(1-v)^{-1}=W$. This gives exactly $[v^{d_0}]f_2WA/B^2$ in (1).

## The first index at the boundary

At $i=i(n)=h_3-2$ rewrite (2) for $r_i$ using $p^2A$ in place of $pA$. Every $\ell\ge2$ term is divisible by $p^2$, by the coefficient estimates: $i+4M<2K$ and increasing $\ell$ by one increases the index by only $M$. Through all the indices required for $\ell=0,1$ and one further block, $p^2A$ is integral, and its first nonzero residue occurs at $K$. Its reduction starting there is $v^K J(v)\widetilde a(v^p)$. In fact $K\equiv h\bmod p$ and the same $B$ recurrence applies after the shift, including the terminal block check. For $B_<$, every block except its last has the form $J(v)$ times its initial coefficient. In its last block the first segment has the same form, but the terminal segment can survive: its next block begins with the nonintegral $B_M$. Specifically indices from $M-p+(2p-1)/3$ through $M-1$ have passed both upper thresholds at level $p$, but the threshold at $p^2$ is first reached at $(p^2-1)/3=M-p+(2p-1)/3$. At each of those indices the level-$p$ contribution $+1$ and level-$p^2$ contribution $-1$ add to zero. Thus this terminal segment consists of units in general, and is to be retained separately.

More precisely, decompose this last part as $v^{(p^2-1)/3}J_{\rm tail}(v)$, with $\deg J_{\rm tail}<h$. Its coefficients are proportional modulo $p$ to those of the $A$ recurrence through degree $h-1$: shifting the $B$ recurrence by $(p^2-1)/3\equiv-1/3\bmod p$ gives the $A$ parameters. Consequently the tail contribution at $\ell=1$, after division by its explicit $p$, has coefficient index
$$
        2M-2-(p^2-1)/3=M+h-2=M+n
$$
in $f_2W J_{\rm tail}/J^2$ times a series in $v^p$. The second extraction on this terminal segment therefore uses the other period, truncated just before its first denominator.

For $\ell=0$ the reduced index after removing $v^K$ is $M-2=ph-2$. Hence its mod-$p$ value is zero by the marked Cartier vanishing at $pj-2$ for $j<2p$. For the part of $\ell=1$ from the complete $J$ blocks the index is $2M-2=2ph-2$; these coefficients likewise vanish. We obtain $r_i\in p\mathbf Z_p$, with its first divided value consisting of the following two terms:
$$
 \frac{r_i}{p}\equiv
 \frac1p[v^{i+2M}] f_2W\frac{p^2A}{d^2}
 -
 2[v^{M+n}]\frac{f_2W J_{\rm tail}}{J^2}
             \frac{\widetilde a(v^p)}{e(v^p)^3}\pmod p .
 \tag{6}
$$
Here $J_{\rm tail}=B_{(p^2-1)/3} A_{<h}\bmod p$, including its actual initial unit. In particular the endpoint calculation does not discard that unit. The remaining combination is a divided exterior coefficient; its identification with a nonzero native endpoint at infinitely many primes is still open.
