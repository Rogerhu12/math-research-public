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


## 补证：The complete parent trace and its true supersingular derivative weights

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-full-normalized-parent-trace-on-low-polynomials-and-its-first-derivative-formula-on-the-supersingular-roots.md)。以下保留全部证明正文。

# The full normalized parent trace on low polynomials and its first-derivative formula on the supersingular roots

For sufficiently large $p\equiv-1\bmod 6$, put $h=(p+1)/3$, $n=h-2$, $m=\lfloor p/12\rfloor$. On $E_t:y^2=x^3+tx+1$ use $v=x_0t^3$, $x_0=-4/27$. Write $J$ for the normalized degree-$m$ supersingular Jacobi polynomial, $W=(1-v)^{-1}$, and $H=W/B^2$ for the fixed period expression. Let $b$ be the coarse coordinate of a cyclic $p^2$-quotient of the CM center and $b_1$ the coordinate of its degree-$p$ parent. Set $L_2=\mathbf Q_p(b)$ and $L_1=\mathbf Q_p(b_1)$ of degrees $ph,h$, respectively. The parents are exactly the first zeros of $A$, and
$$
        \mathcal O_{L_1}/p=\mathbf F_p[v]/v^h,\qquad b_1\longmapsto v.
$$
All roots and correspondences in this note are on this same coarse disk. These identifications, the original marking, and the trace at the closed point are established in [the parent correction and the fixed moments](../notes/2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md). Here we compute the trace on the entire length-$h$ ring.

For $Q\in\mathbf Z_p[v]$ of degree $<p$ let
$$
      \mathcal L_p(Q)=\frac1p\operatorname{Tr}_{L_2/L_1}Q(b)\bmod p .
$$
The integral trace formula is
$$
 \boxed{\displaystyle
 \mathcal L_p(Q)=
 \frac{1-v}{H_h}\sum_{l\ge0}
      [x^{h+pl}]\frac{Q(x)}{(1-x)J(x)^2}\,v^l
      \pmod{v^h}.}                                                   \tag{1}
$$
Here and below functions on the right of residual identities use the reductions of their coefficients. The entire image of (1), as $Q$ varies over the stated low polynomials, is the reduction of the rational space
$$
                  J(v)^{-1}\mathbf F_p[v]_{\le m+1} .
 \tag{2}
$$
For the original complete weight the only evaluations in (1) are its value at the cusp and its first derivatives at the $m$ simple roots of $J$. Their exact multipliers are given below.

## From the full modular trace to the relative trace

Let $\Psi(X,Y)$ be the integral coarse modular polynomial of the preceding source. Its reduction is $(Y-X^p)(Y^p-X)$ and its coefficient at $X^{p+1}$ is a unit at $Y=0$. The full Hecke sum
$$
       \mathcal H_p Q(Y)=\sum_{X:\,\Psi(X,Y)=0}Q(X)
$$
uses all $p+1$ neighbors, counted with multiplicity. Newton's identities show that the coefficients of this rational function are integral at the $p$-adic disk of $Y=0$ because the leading coefficient of $\Psi$ is a unit there. Its reduction is $Q(Y^p)$ over $\mathbf F_p(Y)$: there is one root $Y^p$ and one inseparable root of multiplicity $p$. Thus $\mathcal D_p Q=(\mathcal H_p Q(Y)-Q(Y^p))/p$ is integral as a rational function regular on that disk. One sees this coefficientwise by clearing a power of the leading coefficient. For $Y=b_1$ the one back edge has coordinate zero and the remaining $p$ roots give exactly the relative conjugates of $b$. This also follows from the exact factor $X$ in $\Psi(X,b_1)$ and the orbit calculation in [the actual parent field](../notes/2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md). We obtain
$$
 \frac1p\operatorname{Tr}_{2/1}Q(b)
    =\mathcal D_p Q(b_1)+\frac{Q(b_1^p)-Q(0)}p
    \equiv \mathcal D_p Q(b_1)\pmod {p\mathcal O_{L_1}}.
 \tag{3}
$$
Indeed $v_{L_1}(b_1^p/p)=p-h\ge h$.

Over the ordinary function field the branch with $X=Y^p\bmod p$ is
$X=Y^p+pL_{\rm can}(Y)\bmod p^2$, with
$$
    L_{\rm can}(Y)=\frac{\Psi(Y,Y^p)/p}{Y-Y^{p^2}}\quad\bmod p .
$$
This follows by Taylor expansion at the simple mod-$p$ root over $\mathbf F_p(Y)$. The numerator is integral. Its residual order at $0$ is $2h$, by the exact factorization $\Psi(Y,0)=c_0 D_1(Y)^3$, $D_1(Y)=Y^h+p e(Y)$ with $e(0)$ a unit, and symmetry, as proved in [the correction formula, (2)–(4)](../notes/2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md). In particular $L_{\rm can}$ is regular there and vanishes to order $2h-1$. The difference between the full divided operator and the normalized trace from the other $p$ ordinary branches is the rational function $Q'(Y^p)L_{\rm can}(Y)\bmod p$, which vanishes on $Y^h=0$. This calculation uses the ordinary branch in the function field, followed by this explicitly regular difference on the coarse disk.

## The Cartier expression in the coarse coordinate

Write $q_T$ for the Tate parameter. At the cusp the canonical quotient uses $q_T^p$. The $p$ remaining quotients use $\zeta_p^j q_T^{1/p}$, $0\le j<p$. Their sum divided by $p$ sends any integral series $\sum a_k q_T^k$ to $\sum a_{pk}q_T^k$. Its reduction on $Q(v)$ therefore coincides with
$$
                  \frac{\mathrm{Cartier}(Q(v)\,dq_T/q_T)}{dq_T/q_T}.
$$
All the coefficients of $Q$ reduce to $\mathbf F_p$. Set $D=q_T\,dv/dq_T$. Since $1/D=D^{p-1}/D^p$, the last expression equals the coefficient of $dv$ in $\mathrm{Cartier}(QD^{p-1}\,dv)$. The standard Tate identity $q_T dj/dq_T=-j E_6/E_4$ and $v=j/(j-1728)$ give $D=v(v-1)E_6/E_4$. In the frame $\omega_t=g\,du/u$, the short Weierstrass invariants $c_4=-48t,c_6=-864$ give $E_6/E_4$ a nonzero constant times $g^2/t$. The Hasse invariant in this frame is $H_p(t)=g^{1-p}$ under the same normalization up to a nonzero constant. Its polynomial on $E_t$ is a nonzero constant times $tJ(v)$. These identities hold on the ordinary marked component by their Tate expansions. Thus $D^{p-1}$ descends to the following rational function in the coarse ordinary coordinate, up to a nonzero scalar:
$$
                  v^{p-1-h}(1-v)^{p-1}/J(v)^2 .
$$
Indeed the extra power from $t^{-(p-1)}H_p(t)^{-2}$ is $t^{-(p+1)}=x_0^h v^{-h}$. Cartier on the rational function field extracts indices congruent to $p-1$, takes inverse Frobenius on constants and divides the resulting exponents as usual. Using $(1-v)^{p-1}=(1-v^p)/(1-v)$ proves the right side of (1) up to one common unit. This represents the ordinary normalized trace on the complete function field by the cusp expansion principle. The preceding regularity argument and (3) identify its expansion at the parent with the actual relative trace after reduction. For $Q=1$ its value is identically one. Its constant term before rescaling is $[v^h]W/J^2=H_h\ne0$, since $B=J\bmod(p,v^p)$. This fixes the common unit in (1).

## Values and derivatives at the supersingular coordinates

Let $K_Q$ be the polynomial part of $Q(x)/((1-x)J(x)^2)$ at infinity. It has degree strictly below $p$. The roots $\alpha$ of $J$ are simple, and $J(0)J(1)\ne0$. Take partial fractions over their splitting field. A pair of terms with denominators $1-x/\alpha$ and $(1-x/\alpha)^2$ and numerators $a_\alpha,b_\alpha$ contributes
$$
   \frac{\alpha^{-h}\big(a_\alpha+(h+1)b_\alpha\big)}{1-v/\alpha^p}
$$
to the series in (1). When $Q=1$ this contribution vanishes at every root because the full answer is constant, and the poles $\alpha^p$ are distinct from each other and from the cusp. For general $Q$ its multiple by $Q(\alpha)$ therefore cancels. Differentiating the numerator at the root gives the remaining term, since
$$
 b_\alpha(1)=\frac{1}{\alpha^2(1-\alpha)J'(\alpha)^2}.
$$
The cusp for $Q=1$ also gives $H_h=1/J(1)^2$. We obtain the explicit rational function whose first $h$ coefficients give the normalized trace:
$$
 \mathcal L_p(Q)=
 \frac1{H_h}\left[
 \frac{Q(1)}{J(1)^2}+(1-v)
 \left([x^h]K_Q
       -\sum_{J(\alpha)=0}
       \frac{\alpha^{-h-1}Q'(\alpha)}
       {(1-\alpha)J'(\alpha)^2(1-v/\alpha^p)}
 \right)\right]\pmod{v^h}.                                      \tag{4}
$$
The polynomial $K_Q$ contributes only its coefficient at $h$ because $\deg K_Q<p$. The rational functions in (4) are defined over $\mathbf F_p$ by descent.

To prove equality in (2), first use Hermite interpolation of degree $\le2m$ over a splitting field to prescribe the $m$ derivatives $Q'(\alpha)$ and the value $Q(1)$ independently, taking the values at the $m$ roots to be zero. These polynomials have $K_Q=0$. Their images span the constant and the $m$ distinct pole contributions. The one additional polynomial $Q=x^h(1-x)J(x)^2$ has degree $h+2m+1<p$ and gives just $(1-v)/H_h$. This extra linear polynomial is independent of the preceding rational functions. The $m+2$ images remain independent after reduction modulo $v^h$: their common denominator is $J(v)$, and their numerators have degree at most $m+1<h$. Scalar extension and descent complete the dimension calculation.

## The complete marked moment

Use the fixed weight $Q_\infty(v)=v^2\mathfrak P(v)/H(v)=v^2T(v)/U(v)$, with the complete $f_2$ in $T$. Let $Q_p$ denote its truncation through degree $h$. The earlier coefficient calculation proves that this polynomial is integral, including its top coefficient. It has $[x^h]K_{Q_p}=0$. Formula (4) at $v=0$ and the original normalization yield
$$
 \boxed{\displaystyle
 \tau_p N_p(0)^2\equiv
     \frac{Q_p(1)}{J(1)^2}
       -\sum_{J(\alpha)=0}
       \frac{\alpha^{-h-1}Q_p'(\alpha)}
            {(1-\alpha)J'(\alpha)^2}\pmod p .}                  \tag{5}
$$
Moreover the full normalized trace of this $Q_p$ vanishes modulo $p\mathcal O_{L_1}$ if and only if $Q_p(1)=0$ and $J\mid Q_p'$ modulo $p$. This uses injectivity in (2). Vanishing of (5) imposes one specified sum of the cusp and root contributions.

For comparison with the original isogeny identity, the fixed untruncated function has the exact period expression
$$
       Q_\infty=x_0^2\, Z\int_0^Z Y\,dZ/Z^2,\qquad Y=A F_2,\quad Z=tB/A .
$$
This follows by the change of variable in the defining Euler integral for $T$. At a child $Z=0$, in any local primitive of $Y_C(Z)dZ/Z^2$, the coefficient of $Z^{-1}$ is $-Y_C(0)$. Multiplication by $Z$ therefore has constant term $-Y_C(0)$, independent of the integration constant and of a possible $Z\log Z$ term. The degree-$p$ sum of these constants with the common $x_0^2$ is $x_0^2Y(0)=0$, by the exact identity $\sum_CY_C=-Y$ on each parent and the order-six zero of the original $F_2$. This is a local Laurent and logarithm calculation on the separate child disks. Formula (5) retains the full Taylor cutoff from the center; replacing it by the regularized constant on each child would lose the original endpoint.


## 补证：Two fixed Euler ladders and the exact native coefficient valuation

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md)。以下保留全部证明正文。

# The two fixed Euler ladders, their ordinary parent trace, and nonzero block Hankel minors of linear size

Let $E:y^2=x^3+225$. Retain the complete degree-90 theta section $S$ on the oscillator curve $y^2=x^3+1$, and put $u_k=S^{(k)}(0)$. On $E_t:y^2=x^3+tx+1$ set $v=x_0t^3$ with $x_0=-4/27$, let $A,tB$ be the two normalized periods, and put
$$
 U=A/B,\quad W=(1-v)^{-1},\quad H=W/B^2=(1-3\theta)U,\quad
 C=H/U=1-3\theta\log U,\quad \theta=v\frac d{dv}.
$$
The argument uses the original six marked terms $F_2=t^6 f_2(v)$ from the full conductor-90 orbit, with the original cyclic three-isogeny. Write $Z=t/U$, $Y=A F_2$, and $y_k=[Z^k]Y$. The [oriented Mehler identity](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md) gives, for $6\mid k$,
$$
        y_k=\frac{(-540)^{-k}}{C_*}\frac{u_k^2}{k!},\qquad
             C_*=35^2\,6!(-540)^{-6}.
 \tag{1}
$$
Only multiples of six occur, $y_0=0$ and $y_6=1$. We work outside the fixed excluded primes for the marked model and its normalizations. The following are all fixed characteristic-zero germs.

For $\epsilon\in\{1,-1\}$ let
$$
\begin{aligned}
 H_+&=W/B^2,\qquad H_-=W/A^2,\qquad G=f_2W/B,\\
 D_\epsilon&=3\theta+6-\epsilon,\qquad
 P_{0,\epsilon}=G U^\epsilon,\qquad
 P_{s,\epsilon}=C\, D_\epsilon^{-1}P_{s-1,\epsilon}\quad(s\ge1),\\
 Q_{s,\epsilon}&=v^2P_{s,\epsilon}/H_\epsilon.
\end{aligned}                                                       \tag{2}
$$
Here $D_\epsilon^{-1}$ divides the coefficient of $v^j$ by the positive integer $3j+6-\epsilon$. In particular $P_{1,+}$ is the previously identified marked primitive $\mathfrak P$.

## The exact number of integral central steps

Use $\epsilon=1$ at an inert prime and $\epsilon=-1$ at a split prime of $\mathbf Q(\sqrt{-3})$. Then $r=p+\epsilon$ is divisible by six; put $h=r/3$ and $n=h-2$. Lagrange inversion in $Z=t/U$ and $dZ/dt=W/A^2$ gives
$$
               x_0^{-n} y_r=[v^n]G U^r=[v^n]P_{0,\epsilon}U^p.
$$
For any series $f$, take $g=D_\epsilon^{-1}f$. Moving $\theta$ across the fixed coefficient gives the exact identity
$$
 [v^n]fU^p
 =[v^n]gU^p(3n+6-\epsilon-3p\theta\log U)
 =p[v^n]\,C g\,U^p.
$$
In the inert case the integer $p$ here is $3n+5$; in the ordinary case it is $3n+7$. Iteration therefore gives
$$
  \boxed{\displaystyle
       [v^n]P_{s,\epsilon}U^p=\frac{x_0^{-n}y_r}{p^s}
       \qquad(s\ge0).}                                               \tag{3}
$$
This coefficient identity is in characteristic zero.

The coefficients of $A,B$ up to $n$ are integral at these primes. Indeed the first denominator for the inert $A$ occurs at $h$ and for the ordinary $B$ at $h$; the other period in either case has no earlier denominator, by [the two Newton-edge calculations](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). The same integrality holds for $U,H_\epsilon,C$ through $n$. The old $f_2$ is integral there. For every $j<n$ one has $0<3j+6-\epsilon<p$. Thus every $P_{s,\epsilon,j}$ with $j<n$ is integral, for every $s$, by induction. Also $U^p\equiv1\bmod(p,v^{n+1})$ since $n<p$. In (3) the difference between its left side and $P_{s,\epsilon,n}$ is always an integral multiple of $p$, even when the top coefficient is nonintegral. Consequently
$$
\begin{aligned}
 P_{s,\epsilon,n}\in\mathbf Z_p&\quad\Longleftrightarrow\quad v_p(y_r)\ge s,\\
 P_{s,\epsilon,n}\in p\mathbf Z_p&\quad\Longleftrightarrow\quad v_p(y_r)\ge s+1 .
\end{aligned}                                                       \tag{4}
$$
If $s>v_p(y_r)$ its valuation is $v_p(y_r)-s$ exactly. The statements allow $v_p(0)=+\infty$.

Consider the original usual $p$-primary group. At inert primes, $u_r/r!=N_p(1)$ is integral and congruent modulo $p$ to the signed endpoint $N_p(0)$. If the usual group is infinite that endpoint is zero. Since $v_p(r!)=1$, (1) gives $v_p(y_r)\ge1$ unconditionally and at least three in the infinite case. At ordinary primes the integral first-slot measure has zero mass on units. Thus $p\mid u_{p-1}$ unconditionally; if the usual group is infinite its logarithmic moment vanishes too, giving $p^2\mid u_{p-1}$. Here the omitted nonunit part is divisible by $p^{p-1}$. These are the [ordinary mass and logarithm calculations, (9)–(11)](../notes/2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md). Passage from the actual first-slot cutoff to $S$ is integral at $k=p-1$: the common rescaling uses fixed units, and the factor in the seven numerator is $\bar\lambda^k-\beta_7\lambda^k\equiv1-\beta_7\bmod p$ at split $p$. This is a unit outside finitely many $p$ by $|\beta_7|_{\mathbf C}=7^{-1/2}$, with the analogous factor for the opposite marking. See [the degree-90 calibration and the two seven pullbacks, (6)–(9)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Since $r!=(p-1)!$ is a unit, $v_p(y_r)\ge2$ unconditionally and at least four in the infinite ordinary case.

Thus on the inert ray $P_{0,+,n}=0\bmod p$ always; the infinite case gives additionally $P_{1,+,n}=P_{2,+,n}=0\bmod p$ and integrality of $P_{3,+,n}$. On the ordinary ray $P_{0,-,n}=P_{1,-,n}=0\bmod p$ always; the infinite case adds $P_{2,-,n}=P_{3,-,n}=0\bmod p$ and integrality of $P_{4,-,n}$. The conditions concern the displayed actual coefficient; the two square factors in (1) are essential to the second new zero at each type of prime.

## The ordinary parents and their complete trace

For a split $p$ the maximal-CM lift $E_0$ over the unramified base is canonical. Its connected and étale $p$-divisible lines split; this follows also by applying the two idempotents of $\mathcal O_K\otimes\mathbf Z_p$. In $E_0[p^a]$ consider the cyclic subgroups with a generator primitive in both coordinates. For $a=1,2$ there are $\varphi(p^a)$ such subgroups. The rotations by $\mu_6/\{\pm1\}$ act freely: the ratio of the two eigencharacters on the two lines has order three. Their coarse $j$-coordinates have orbits of size three. Indeed the target complex lattices between $\mathcal O_K$ and $p^{-a}\mathcal O_K$ all have $\mathcal O_K$-span $p^{-a}\mathcal O_K$ since both coordinates are primitive. A homothety between two targets must preserve this span and hence be in $\mu_6$. The local endomorphism order at $p$ is $\{(x,y):x\equiv y\bmod p^a\}$ in $\mathbf Z_p^2$; the two coordinates of a generator are units, which proves this formula directly. In particular targets at different positive levels and the maximal-order center are distinct.

On the framed good deformation, the Serre–Tate parameter $q_{\rm ST}$ is a formal multiplicative parameter. For an isogeny from the canonical center with such a subgroup as kernel, the special isogeny has étale degree $p^a$: projection of the kernel to the étale line is an isomorphism. Functoriality of the bilinear Serre–Tate parameter gives $q_{\rm ST}^{p^a}=1$ on its target, up to invertible changes of the étale bases. These facts follow from [Katz, Serre–Tate local moduli, Theorem 2.1 (1), (4)](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf#page=11). Its order is exactly $p^a$: the endomorphism lifting criterion in the same theorem says that $(x,y)$ lifts precisely if $q_{\rm ST}^{x-y}=1$, which gives exactly the just computed order at $p$ (equivalently compare the primitive counts at levels one and two). Thus $v_p(t)=1/\varphi(p^a)$, since both $t$ and $q_{\rm ST}-1$ are integral versal parameters with zero at the canonical center and with unit tangent. The coarse parameter has valuation $3/\varphi(p^a)$.

Write $b,b_1$ for these coordinates at levels two and one with $b_1$ the unique ascending neighbor of $b$. This is the canonical connected quotient of the child: the reverse isogeny from the parent had kernel with primitive étale projection, and hence its dual is the connected quotient in the ordinary disk. Equivariance and the degree and valuation counts give $\mathbf Q_p(b_1)\subset\mathbf Q_p(b)$, with degrees $h,ph$ over $\mathbf Q_p$, both totally ramified. Every parent has exactly $p$ children. The other neighbor, along the canonical quotient of the parent, has coordinate zero. The Serre–Tate computation can also be read directly from the CM of the target: for a fixed integral CM endomorphism with distinct eigenvalues modulo $p$, its multiple by $p^a$ lifts, and lifting its multiple by $p^{a-1}$ would contradict the target's computed characteristic-zero endomorphism order. This justifies the order argument using genuine endomorphisms.

Now let $\mathcal L_p(Q)=p^{-1}\operatorname{Tr}_{2/1}Q(b)\bmod p$, represented by a polynomial in $v=b_1$ modulo $v^h$, for $Q\in\mathbf Z_p[v]$ with $\deg Q<p$. For inert primes [the full normalized trace](../notes/2026-12-09-the-full-normalized-parent-trace-on-low-polynomials-and-its-first-derivative-formula-on-the-supersingular-roots.md) applies. In the ordinary case the integral relative sum is the full modular sum less the canonical summand evaluated at $b_1$. Division by $p$ of the remaining sum on this ordinary disk is integral. For details, use the coarse polynomial $\Psi(X,Y)$ from that trace calculation: its leading coefficient is a unit on this disk. The reduction of the complete sum $\mathcal H_pQ(Y)$ is $Q(Y^p)$ by Kronecker's congruence. The quotient $(\mathcal H_pQ(Y)-Q(Y^p))/p$ is regular there, by clearing that unit denominator. On the disk of the ordinary central point the canonical Frobenius lift is integral and specializes to the map $Y\mapsto Y^p$. Its value at $b_1$ is zero. Consequently the divided difference of its $Q$-value and $Q(Y^p)$ is integral too. Subtracting that same divided difference gives the normalized trace from the remaining $p$ branches as an integral function. At the Tate cusp the latter mod-$p$ operator on a function is the coefficient Cartier operator with differential $dq_T/q_T$, by the $p$ substitutions $\zeta_p^j q_T^{1/p}$. The identity on the ordinary locus follows from the cusp expansion and the ordinary canonical subgroup; the operator on the parent is precisely its regular restriction there. Alternatively its residual rational formula follows by solving for the canonical lift modulo $p^2$ over the ordinary function field as in the inert calculation, then extending across the ordinary central disk.

Set $J=H_p(t)/H_p(0)$ at split $p$, where $H_p(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}$. This is a degree-$m$ polynomial in $v$, $m=\lfloor p/12\rfloor$, by the multinomial formula. Its finite roots are simple and outside $0,1$. Indeed the Hasse divisor on the smooth elliptic moduli stack is reduced, the threefold quotient has ramification only at $0$ in the finite smooth chart, and the degeneration at $v=1$ is multiplicative. Equivalently its Jacobi equation and the nonzero constant and cusp values give these properties. One also has $A\equiv J\bmod(p,v^{h+1})$: applying the multinomial formula gives the $A$ Gauss recurrence and constant one, with no lower-factor zero up to $h$ (the first $2/3$ threshold at a split prime is $(2p+1)/3$). The first upper zero terminates $J$. At inert primes use instead $H_p(t)=d_p tJ(v)$ as in the first trace source.

Put $D=q_T\,dv/dq_T$. In the ordinary as in the inert calculation $D=v(v-1)E_6/E_4$ and $E_6/E_4$ is a nonzero constant times $g^2/t$ in the moving Néron frame $\omega=g\,du/u$, with $g^{p-1}\propto H_p(t)^{-1}$. For a split prime $t^{1-p}=x_0^h v^{-h}$. For an inert prime the extra $t^{-2}$ from $H_p(t)^{-2}$ gives $t^{-p-1}=x_0^h v^{-h}$. It follows at both types that
$$
            D^{p-1}\ \propto\ v^{p-1-h}(1-v)^{p-1}/J(v)^2.
$$
Applying Cartier to $QD^{p-1}\,dv$ gives the rational normalized trace
$$
 \mathcal L_p(Q)=\frac{1-v}{(H_\epsilon)_h}
           \sum_{l\ge0}[x^{h+pl}]
                    \frac{Q(x)}{(1-x)J(x)^2}v^l\pmod {v^h}.
 \tag{5}
$$
Its unit scalar follows from $\mathcal L_p(1)=1$ and $[v^h]W/J^2=(H_\epsilon)_h$. At split $p$ the latter equality uses $A\equiv J$ just proved; at inert $p$ it uses $B\equiv J$. As in the cited inert formula the normalization at the cusp yields $(H_\epsilon)_h=1/J(1)^2$. The entire image over $\mathbf F_p$ of the degree-$<p$ polynomials has dimension $m+2$, by the same partial fractions and Hermite interpolation.

Whenever $v_p(y_r)\ge s$, the truncation $Q=Q_{s,\epsilon,\le h}$ is integral and has degree $\le h$. Its polynomial part after division by $(1-x)J^2$ has degree $<h$. Applying the simple and double pole calculation of the cited trace formula gives the actual cusp and root identity
$$
 \frac{x_0^{-n}y_r}{p^s}\equiv
   \frac{Q(1)}{J(1)^2}
   -\sum_{J(\alpha)=0}
       \frac{\alpha^{-h-1}Q'(\alpha)}
            {(1-\alpha)J'(\alpha)^2}\pmod p .                     \tag{6}
$$
In fact (5) at $v=0$ is $(H_\epsilon)_h^{-1}P_{s,\epsilon,n}$, which is (3) modulo $p$ after this unit is restored. This applies to both additional reduced zero rows at each type of prime with their specified first-slot and old normalizations.

## Independence for shifted coefficient matrices

For all $s\ge1$ there is the exact identity of characteristic-zero germs
$$
      (Z\partial_Z-\epsilon)Q_{s,\epsilon}=Q_{s-1,\epsilon},
         \qquad Q_{0,\epsilon}=x_0^2Y .
 \tag{7}
$$
Indeed $Z\partial_Z=3(U/H)\theta$ and $H_\epsilon=H U^{\epsilon-1}$. Substitution in (2) proves (7), including both distinct signs. Thus $Q_{s,\epsilon}=x_0^2\sum_{6\mid k}y_k Z^k/(k-\epsilon)^s$. There is no resonance in this sum at the canonical origin.

We prove a stronger independence than separation of these denominators at individual indices. For any finite list of distinct pairs $(s,\epsilon)$ with $s>0$, its functions $P_{s,\epsilon}$ are independent over $\mathbf C(v)$ together with $1$. In particular every number of initially shifted columns of the coefficient sequences, taken simultaneously for *all* pairs in the list, is linearly independent in the infinite coefficient matrix. The coefficients are rational, so independence over $\mathbf Q(v)$ suffices; any complex linear relation between a finite set of rational columns gives a rational one by finite-dimensional linear algebra.

To prove this, use a single sufficiently large inert auxiliary prime and the meromorphic field on a disk containing both first sets of period zeros of $A$ and $B$. All the original marked functions and periods lie in this field after the cubic base change to $t$. At a first $B$ root, $Z$ is a simple parameter and the linear coefficient of $Y$ in $Z$ is nonzero. Explicitly the residue of $YdZ/Z^2$ divided by $3t^5 A^3$ reduces to $2+h$ there. At a first $A$ root, $w=1/Z$ is a simple parameter and $Y=w\,tB F_2$ has nonzero linear coefficient there, since $tB$ and $f_2$ are nonzero. The Newton polygons, simplicity and first residue are [the local period results, formula (1)](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md).

At the $B$ root, every chain (7) with sign $+$ has a nonzero term proportional to $Z(\log Z)^s$ in its $s$th solution. All other logarithms have lower degree. This follows by successive integration in (7) from the nonzero linear term of $Y$. The chain with sign $-$ has logarithmic degree at most $s-1$ there: its initial analytic forcing has no term in $Z^{-1}$, and only a homogeneous integration constant can subsequently introduce that term. At the $A$ root the roles reverse since $Z\partial_Z=-w\partial_w$ and $Y$ has a nonzero $w$ term. Multiplication by the meromorphic nonzero $H_\epsilon/v^2$ preserves the largest logarithmic degree. In a putative relation take a maximal $s$ and use the root corresponding to its sign. Its coefficient is uniquely forced to zero. Repetition and then the constant term give the claimed independence.

One can justify this local use of logarithms without transporting a Taylor branch across a $p$-adic pole. Work over the above differential field of meromorphic functions with constant field $\mathbf C_p$. The finite systems (7), augmented by the invariant constant and their homogeneous solutions, form a linear system over that field. At the canonical center their solution field is obtained in local Laurent series with an indeterminate logarithm (the particular solutions are the actual Taylor branches). At an indicated zero their fundamental solutions are obtained by formal integration in the corresponding Laurent series with an indeterminate logarithm. Each of these local fields has constant field $\mathbf C_p$; adjoining a logarithm with derivative $1/Z$ introduces no new constants, by residue or by comparison of its highest polynomial degree. The subfields generated by fundamental matrices are therefore isomorphic as Picard–Vessiot fields over the meromorphic field, by uniqueness over algebraically closed constants. The image of a chosen particular solution can differ from another local one by homogeneous integration constants only, which the logarithmic degree argument already allows. This proves the assertion for rational coefficients via the fixed embedding into $\mathbf C_p$.

Finally the rows needed to witness this independence grow linearly with the number of shifts per chain. Here are the details for a fixed finite collection of chains, with all intermediate positive $s$ included during elimination. If a nonzero linear combination of their first $N$ shifted coefficient columns vanishes in its first $L$ rows, multiplying its generating series by $v^{N-1}$ gives a nonzero combination $F$ of the $P_{s,\epsilon}$ with polynomial coefficients of degree $\le N-1$ and one polynomial of this degree, with $\operatorname{ord}_0 F\ge L+N-1$. Convert to the $Q_{s,\epsilon}$ by (2). Throughout the following fixed number of steps the coefficient field is generated by $A,tB$, their ordinary derivatives and the fixed algebraic old functions. A coefficient is a quotient of polynomials of bounded degree in these period generators and degree $O(N)$ in $t$. Products, division by a nonzero such coefficient, and one invariant differentiation preserve this type, with constants allowed to depend on the fixed collection. The Gauss–Manin equations and algebraic differentiation justify this assertion.

Divide by a nonzero coefficient of a highest $Q_{s,\epsilon}$ and apply $Z\partial_Z-\epsilon$. This removes that term and introduces only earlier members of its chain, by (7). The resulting series stays nonzero: the divided series is Laurent in $v$ at zero, while a nonzero homogeneous solution is proportional to $Z^\epsilon$, of $v$-order $\epsilon/3$. Moreover $Z\partial_Z-\epsilon$ does not change the order of a nonzero Laurent series in $v$, since $Z\partial_Z=3(1+O(v))\theta$. All coefficients in this elimination may be kept in the subfield of Laurent germs in $v$. After finitely many steps only a nonzero base-field quotient remains.

For clarity, each nonzero base-field quotient arising here has absolute order $O(N)$. Clear its denominator and take the fixed products of period entries up to the bounded degrees needed above. They belong to a fixed tensor system in the $t$-coordinate; the period system is ordinary at $t=0$ since the Weierstrass discriminant there is a unit. Adjoin the fixed algebraic old coefficients by a finite differential system ordinary at this point. One construction uses the full level-$270$ modular marking, finite étale over the smooth marked family near $t=0$, together with the finitely many algebraic unit rescalings in the three-isogeny formula. The finite local algebra has an integral basis near zero stable under differentiation, since derivations extend over an étale algebra. In the explicit quotient presentation the auxiliary sixth root has nonzero constant on every branch above zero ($\alpha=0$ or $\alpha^3=-4$ in the three-division equation). Hence one may take a rational matrix with no pole at $t=0$ for this algebraic system and tensor it with the period system. Reducing a bounded number of algebraic products or fixed derivatives in the basis has bounded rational denominator independently of $N$; equivalently clear denominators before this tensor construction. Replacing $B$ by $(tB)/t$ costs only bounded powers of $t$. Apply [the fixed ordinary-system multiplicity bound](../notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md) to each numerator and denominator. It gives the asserted $O(N)$ order because the polynomial coefficients have degree $O(N)$ and the system dimension is fixed. Adding the costs of the finitely many divisions proves $L=O(N)$. Thus the block matrix has its full column rank within $aN+b$ initial rows for constants depending on the chosen chains. This is a characteristic-zero nonzero-minor statement; the two additional bad-prime coefficient conditions at the native index do not by themselves prescribe a rank drop of such size modulo $p$.


## 补证：A quadratic saving in the denominator lattice of the same ordinary primitive minors

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-quadratic-saving-in-the-denominator-lattice-of-fixed-near-principal-hankel-minors-of-the-ordinary-marked-primitive.md)。以下保留全部证明正文。

# A quadratic saving in the denominator lattice of fixed near-principal Hankel minors of the ordinary marked primitive

Let $E:y^2=x^3+225$. Use the genuine degree-90 spherical section $S$ with the polynomial $P_{225}$ and all six old terms of its oriented Mehler formula. Write $u_k=S^{(k)}(0)$ and let $p$ range over sufficiently large split primes of $\mathbf Q(\sqrt{-3})$. The differential, frame and finite exceptional set are those of [the two fixed Euler ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). In particular all $u_k$ are $p$-integral, $u_0=0$, $u_6=35\cdot6!$, and
$$
 e_p=v_p(u_{p-1})\ge1,\qquad
 \#\Sha(E/\mathbf Q)[p^\infty]=\infty\ \Longrightarrow\ e_p\ge2.
 \tag{1}
$$
Allow $e_p=\infty$. The unit-annulus measure at seven gives (1) for this spherical section because the spherical-to-annular multiplier on the trivial tame branch is a unit. The curve studied arithmetically is $E$; the oscillator equation used for $S$ is $y^2=x^3+1$.

We compute the actual denominator elementary divisors of one rational Hankel matrix in a prime-sized range. All complex and nonarchimedean statements below use the **same selected rows and entries**. The change in the allowed denominator length in this range is at least $(3/2+o(1))m^2$ after weighting by $\log p$, if the usual primary group is infinite at all but finitely many of the primes in question. This is a saving relative to the unconditional bound. No hypothesis is made that this unconditional bound is attained at a positive proportion of primes.

## The measure behind the first circle

Use the integral ordinary measure of the first spherical slot, restricted to $\mathbf Z_p^\times$ in an Igusa frame. The construction in [the unary theta measure theorem](../notes/2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md) applies directly to the even spherical section as an integral section. On the cutoff at seven the change is a unit scalar, a unit dilation, and an operator of the form $1-\beta[\lambda/\bar\lambda]$ on the measure, with the opposite marking treated by inversion. On the trivial tame component the latter is invertible: its constant term in the group algebra of $\Gamma=1+p\mathbf Z_p$ is $1-\beta$, a unit outside a fixed set. The determinant of the unit dilation is immaterial here. Equivalently the compact classical change of variables giving the two seven terms and the equality of all integral moments give the same identity of measures by polynomial density. Hence on this component the spherical mass vanishes, and in the infinite usual-primary case the spherical logarithmic moment also vanishes.

Let $\mu$ be the trivial tame projection of the multiplicative convolution square of this unit measure. Retain the same Igusa period in each slot. The tame projector is the idempotent average of the $p-1$ rotations of the unit line and commutes with convolution. Thus $\mu$ is the product of normalized uniform measure on $\Delta=\mu_{p-1}$ and a measure on $\Gamma$. Write its series as $M(T)$ for $T=[\gamma]-1$, with a topological generator $\gamma$. It is divisible by $T^2$ unconditionally and by $T^4$ in the infinite case. Indeed on a unit-measure factor the first two augmentation coefficients are the mass and the integral of $\log_p x/\log_p\gamma$; the two factors are identical.

For $j\ge1$ the following integral, in the additive Igusa parameter $z$, is a bounded series:
$$
 I_j(z)=\int_{\mathbf Z_p^\times}x^{-j}(1+z)^x\,d\mu(x).
$$
Then $(1+z)dI_j/dz=I_{j-1}$. For a primitive $p$th root $\zeta$, $a\in\mathbf F_p^\times$, and Teichmüller lift $\omega$, there is the exact equality
$$
 I_j(\zeta^a-1)
 =\frac{\omega(a)^j}{p-1}
   \left(\sum_{b\in\mathbf F_p^\times}\omega(b)^{-j}\zeta^b\right)
           M(\gamma^{-j}-1).                                      \tag{2}
$$
It follows simply by writing $x=b u$ with $b\in\Delta$, $u\in\Gamma$. For $j=1$, the Gauss sum divided by $\zeta-1$ is a unit: expand $\zeta^b$ in $\zeta-1$ using integer representatives; the constant sum is zero and the linear coefficient reduces to $-1$. This holds also when $j=p^k$. Moreover $I_1(0)=0$ by the tame character. Consequently the actual residue of $I_1(z)\,d\log(1+z)/\log(1+z)$ at every $\zeta^a-1$ is $I_1(\zeta^a-1)$. After the Gauss factor each of these residues is divisible by $p^4$ in the infinite case. More generally (2) with $j=p^k$ is divisible by $p^{4(k+1)}$ after the same Gauss factor in that case. The trivial tame projection is essential to (2).

There is also an exact denominator calculation which dispenses with the variable projector in the determinant. For example, take the fixed unprojected Hurwitz entries $b_j=u_{6j}^2/(6j+1)^4$. On indices $0\le j\le2m-2$ with $q=(p-1)/6\le2m-2$ and $6(2m-2)<7p-1$, their only possible denominator at $p$ occurs at $j=q$. The next positive multiple of six congruent to $-1$ modulo $p$ is $7p-1$, and $u_{7p-1}\equiv a_p^7u_6\ne0\bmod p$ by the ordinary curvature relation $u_{n+p}=a_pu_{n+1}\bmod p$. Thus the interval is meaningful for the actual section. If $e_p=1$, the pole part of $(b_{i+j})_{0\le i,j<m}$ is supported on the anti-diagonal $i+j=q$, of length $\min(q+1,2m-1-q)$, and contributes precisely this many denominator factors of size $p^2$. All other entries are integral, so the complementary Schur block is integral. If $e_p\ge2$, the whole matrix is integral. We now give the fixed-$v$ result, in which both the nonlinear change of variable and the factorials remain.

## The only term above the first denominator layer

Use $v=x_0 t^3$, $x_0=-4/27$, $Z=tB/A$, $W=(1-v)^{-1}$, $H_-=W/A^2$, with the two Gauss periods $A,tB$. Put $Y=At^6 f_2$ and $y_k=[Z^k]Y$. Write $P=P_{6,-}$ for the fixed sixth step of the ordinary-sign Euler ladder and $a_j=[v^j]P$. The source above proves
$$
 \frac{v^2P}{H_-}
 =x_0^2\sum_{6\mid k,\ k\ge6}\frac{y_k Z^k}{(k+1)^6},
 \qquad
 y_k=\frac{(-540)^{-k}}{35^2\,6!(-540)^{-6}}\frac{u_k^2}{k!}.
 \tag{3}
$$
Set $h=(p-1)/3$ and $n=h-2$. For any $N$ with $n\le N$ and $N+2<2h$, the truncation at degree $N$ has the form
$$
 P\equiv \eta_p v^n V_p(v)+E_p(v)\pmod {v^{N+1}},
 \qquad v_p(\eta_p)=2e_p-6,\quad V_p(0)=1.
 \tag{4}
$$
Here $V_p\bmod v^{N-n+1}$ is integral, every coefficient of $E_p$ at degrees $\le N$ is in $p^{-1}\mathbf Z_p$, and all its coefficients below degree $n$ are integral. If $u_{p-1}=0$, take the first term to be zero. This is an assertion about the original rational coefficients of $P$; all scalars of the six-term formula are retained.

To verify it, isolate $k=p-1$ in (3). This gives $\eta_p=x_0^{2-h} y_{p-1}/p^6$ and $V_p=H_-(B/A)^{p-1}$. At split $p$ the coefficients of $A,A^{-1},H_-$ are integral on the open unit disk. This follows either from the parameter-threshold count in [the first-period Newton calculation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) or directly by counting the two upper thresholds relative to the single lower one for each $p^i\equiv1\bmod6$. Up to index $2h-1$, $B$ is integral below $h$ and has coefficients in $p^{-1}\mathbf Z_p$ throughout: the first lower threshold is $h$, and a second negative level would require index at least $(p^2-1)/3$. Since $N-n<h$, the needed $V_p$ is integral.

For $k<p-1$, both $k!$ and $k+1$ are units. In $B^k$ up to degree $N+2-k/3<2h$ at most one coefficient of index $\ge h$ occurs in any product. For $k>p-1$ that can occur in (3), one has $p<k\le3(N+2)<2p$, so $k!$ has just one factor of $p$ and $k+1$ is a unit. The index needed in $B^k$ is now $<h$, so one incurs only this one factorial denominator. At degrees below $n$ even that denominator and the first $B$ denominator cannot occur. These three cases prove (4).

Fix $d\ge0$. Take any $m$ increasing row indices $I$ in $[0,m+d-1]$ and columns $0,\ldots,m-1$. Consider the rational matrix
$$
           H_I=(a_{i+j})_{i\in I,\ 0\le j<m}.
$$
Use the band of split primes
$$
                   m+d\le n\le2m-2 .                               \tag{5}
$$
Then $N=2m+d-2$ satisfies the preceding inequalities. Put $L_I=\#\{i\in I:i\ge n-m+1\}=2m-1-n+O(d)$. If $e_p=1$, the denominator elementary divisors of $H_I$ are exactly $p^4$ with multiplicity $L_I$. If $e_p=2$, they are exactly $p^2$ with multiplicity $L_I$. If $e_p\ge3$, there are at most $L_I$ denominator elementary divisors, all of size at most $p$. By denominator elementary divisors we mean the nontrivial invariant factors of $(H_I\mathbf Z_p^m+\mathbf Z_p^m)/\mathbf Z_p^m$; the assertion applies also to singular matrices.

Indeed for $e_p=1,2$ put $\delta=6-2e_p>1$. The reduction of $p^\delta H_I$ has zero rows for $i<n-m+1$. For every remaining row $i$ its first nonzero entry occurs at the distinct column $n-i$ and is a unit by (4). Thus its rank is $L_I$. Every small row is integral even before the scaling. Permute the large rows and a set of pivot columns to the upper left. The upper left block is $p^{-\delta}$ times an integral invertible block. Elimination of its neighboring columns uses an integral unimodular operation; the small rows therefore stay integral. The residual lower left entries can then be cleared using integral row operations. This proves the exact statements. When $e_p\ge3$, the same small rows are integral and every other entry is in $p^{-1}\mathbf Z_p$, which proves the last bound.

In particular the unconditional allowed denominator length $4L_I$ in this band drops to at most $2L_I$ under (1) in the infinite case. The weighted difference of these two explicit bounds, uniformly in the selected rows, is
$$
        \sum_{\substack{p\ {\rm split}\\m+d\le(p-1)/3-2\le2m-2}}
               2 L_I\log p
                  =\bigl(\tfrac32+o(1)\bigr)m^2.                    \tag{6}
$$
This is partial summation of the prime number theorem in the fixed class $1\bmod3$: in the variable $h$ the logarithmically weighted density is $3/2$ and $\int_m^{2m}(2m-h)\,dh=m^2/2$. Bounded shifts of the ends and $O(d)$ shifts in $L_I$ give $o(m^2)$. The denominator length bounds the negative valuation of a determinant. A positive integral block may give additional divisibility; (6) measures the change of permissible pole lattice, not an asserted difference between the determinants of two curves.

## Nonzero minors of these very coefficients

For completeness there is a single fixed $d$ such that one can choose a nonsingular $H_I$ as above at **every** $m$, independently of $p$. We extend the [real-jump proof for the first primitive](../notes/2026-12-09-nonzero-near-principal-minors-of-the-complete-original-euler-primitive.md) to the six specified Euler steps. On the slit domain $\mathbf C\setminus[1,\infty)$ the periods $A,B$ are nonvanishing and the whole marked $f_2$ is holomorphic. Each inverse of $3\theta+7$ is the specified integral $\int_0^1 s^6F(s^3v)\,ds$, and multiplication by $C=W/(AB)$ is holomorphic there. The boundary values on the open banks are real analytic by ordinary continuation at smooth points and the nonvanishing period-area calculation in the linked proof. All endpoint sectors have power growth bounds, since regular-singular periods and algebraic functions have such bounds and a finite number of integrations and the indicated meromorphic period ratios preserve them.

Near either endpoint start with the differential field of real rational functions of $\log x$ with coefficients in convergent Laurent series in a fixed positive root of the local real parameter $x$. Every nonzero element has constant sign near the endpoint. This remains true after adjoining a real primitive $b$ with derivative in the field. Indeed, for a polynomial in $b$ divide by its leading coefficient and differentiate. The derivative has lower degree in $b$, so by induction it is zero as a germ or has fixed nonzero sign on a terminal interval. Rolle's theorem gives the assertion for the original polynomial, and hence for quotients. The enlarged field is closed under differentiation. On either bank use this construction successively on the real and imaginary primitives in $v^{7/3}(3\theta+7)^{-1}F$, whose derivatives belong to the preceding field. Multiplication by $C$ is allowed already in the starting field. Thus the real jump of $P$ has finitely many sign changes. It cannot vanish identically: gluing and moderate growth would then give a rational function, whereas the logarithmic-degree proof in the Euler-ladder source proves that $P_{6,-}$ is not rational.

For detail put $\ell(x^k)=a_k$. Deforming the coefficient contour gives integration against the jump on $0<x<1$ after the substitution $v=1/x$, on tests divisible by $x^b(1-x)^c$ for sufficiently large fixed $b,c$. The powers suppress both endpoint circles and any polynomial terms at infinity. Multiply this fixed test factor by the real polynomial whose simple roots are the interior sign changes of the jump, and choose its overall sign. Call the resulting polynomial $g$, of fixed degree $d$. Then $\ell(gP_0^2)>0$ for every nonzero real polynomial $P_0$. Indeed the resulting density is nonnegative and positive on some open interval. If the first $m$ columns were dependent in rows $0,\ldots,m+d-1$, their nonzero polynomial relation $P_0$ of degree $<m$ would give $\ell(BP_0)=0$ for all $\deg B\le m+d-1$, including $B=gP_0$. This proves the nonsingular selection. The real polynomial is used only to prove rank; the selected minor itself has the original rational entries. The same fixed-row-excess conformal bound in the linked real-jump proof applies to these minors, since it requires holomorphy on the slit and the fixed row excess.

Equation (6) is therefore realized on a fixed nonzero rational determinant at each size. To deduce infinitely many finite usual primary groups from this local improvement requires a global estimate on the remaining denominator and archimedean terms. In particular the first ordinary period roots and the nonnative Hurwitz coefficient $u_{7p-1}$ have not disappeared from the underlying functions.


## 补证：One fixed even Euler kernel detects both ordinary and inert pole-lattice savings

完整补证原稿见 [来源笔记](../notes/2026-12-09-one-fixed-even-euler-operator-detects-the-pole-lattice-change-at-both-reductions.md)。以下保留全部证明正文。

# One fixed even Euler operator detects the pole-lattice change at both reductions

Use the complete degree-90 section $S$ for $E_{225}$, its derivatives $u_k=S^{(k)}(0)$ and the six-term marked weight-one formula in [the two Euler ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). We keep the variable $v=-4t^3/27=x_0t^3$, $Z=tB/A$, $F_2=t^6 f_2(v)$, $Y=AF_2$ and $D_Z=Z\,d/dZ$. In particular only $6\mid k$, $k\ge6$, occur in $Y$, and
$$
 y_k=[Z^k]Y=\frac{(-540)^{-k}}{35^2\,6!(-540)^{-6}}\frac{u_k^2}{k!}.
$$
Consider the **single rational-coefficient germ**
$$
 \mathcal B(v)=v^{-2}(D_Z^2-1)^{-6}Y
       =v^{-2}\sum_{6\mid k,\ k\ge6}\frac{y_k Z^k}{(k^2-1)^6},
 \qquad c_i=[v^i]\mathcal B(v).                                   \tag{1}
$$
The inverse takes the displayed Taylor solution. Both signs in the Euler operator are fixed in characteristic zero. In particular the sequence $c_i$ and the minor selected below are the same at all primes.

There is a fixed integer $d$ such that, for every $m$, one can select $m$ increasing rows $I\subset[0,m+d-1]$ giving
$$
                      \det(c_{i+j})_{i\in I,\ 0\le j<m}\ne0.         \tag{2}
$$
Indeed the partial fraction decomposition of $(X^2-1)^{-6}$ gives a fixed rational combination of the two Euler chains of depths $1,\ldots,6$. Both highest partial-fraction coefficients are nonzero. At a first $B$-zero at an auxiliary inert prime, the positive sixth chain has a nonzero $Z(\log Z)^6$ term and all other terms have logarithmic degree $\le5$, as proved in the two-ladder source. Thus (1) is not rational. It is regular at zero since $Y$ starts in degree six in $Z$ and $Z^6$ starts in degree two in $v$. The holomorphic slit continuation, endpoint moderate growth and finite sign-change argument for an iterated chain apply to this finite sum as well. For the last point take a common nonoscillating differential field for all finitely many real and imaginary primitives, successively adjoining them in their integration order. A real primitive of an element of such a differential field can be adjoined by the leading-coefficient and Rolle induction given in [the ordinary pole-lattice proof](../notes/2026-12-09-a-quadratic-saving-in-the-denominator-lattice-of-fixed-near-principal-hankel-minors-of-the-ordinary-marked-primitive.md). Zero jump identically would make the function rational. A fixed polynomial on $[0,1]$ cancelling endpoint terms and changing sign at the interior sign changes then makes the jump a positive measure. Testing a column relation against the product of that polynomial and the relation proves (2), exactly as there. This also gives the same unscaled $\log R$ upper bound on these determinants for $R<4$.

## The simultaneous local calculation

At every sufficiently large prime $p$ set
$$
 \epsilon=\begin{cases}1&p\equiv2\bmod3,\\-1&p\equiv1\bmod3,\end{cases}
 \qquad r=p+\epsilon,\quad h=r/3,\quad n=h-2 .
$$
In the inert case put $e_p=v_p(N_p(1))$ with the original signed endpoint normalization, so $u_r=r!N_p(1)$. In the split case put $e_p=v_p(u_{p-1})-1$. Both are nonnegative, with infinity allowed. In both cases
$$
     \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty\quad\Longrightarrow\quad e_p\ge1 .
 \tag{3}
$$
For the inert case this is $N_p(1)\equiv N_p(0)\bmod p$ and the signed Bockstein comparison. For the split case it is the ordinary mass and logarithm of the genuine first slot with the unit seven multiplier. All normalizations are given before (5) in the two-ladder source. Consequently
$$
 v_p(y_r)=
   \begin{cases}
      1+2e_p &p\equiv2\bmod3,\\
      2+2e_p &p\equiv1\bmod3 .
   \end{cases}                                                      \tag{4}
$$

Use the band $m+d\le n\le2m-2$ and put $K=2m+d-2$, so $K+2<2h$. In the truncation of (1) through $v^K$ the $k=r$ term is
$$
    \eta_p v^n V_p(v),\qquad
    \eta_p=x_0^{-h}y_r/(r^2-1)^6,\qquad
    V_p=(B/A)^r\equiv1\pmod v .
$$
Here $v_p(r^2-1)=1$, and all coefficients of $V_p$ needed in the displayed window are integral. Every term in the remainder has coefficients in $p^{-1}\mathbf Z_p$ up to $K$ and integral coefficients below $n$.

We give the checks at the inert primes in particular. Up to degree $2h-1$, $A$ is integral below $h$ and has coefficients in $p^{-1}\mathbf Z_p$ throughout; $B$ is integral there. At split $p$ the same bounds hold after interchanging $A$ and $B$. These statements are the explicit Gauss parameter thresholds of [the first period calculation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). They persist for an arbitrary positive or negative integral power of $B/A$: a coefficient of degree $<2h$ can contain at most one input of index $\ge h$, and its remaining factors are integral. The leading constant is one. For $k=6j<r$, both $k!$ and $k^2-1$ are units, since $k< p-1$. For $6\mid k>r$ which can contribute, $p<k\le3(K+2)\le 2p-1$. The congruence $k=\pm1\bmod p$ in this interval has no further multiple of six (in particular $2p-1$ is odd). Thus $k!$ costs one power, and its preceding $v^{k/3}$ leaves fewer than $h$ degrees for $B/A$. The claimed bounds follow. No changes of basis depending on a choice of ordinary or supersingular projection enter this calculation.

Write $L_I=\#\{i\in I:i\ge n-m+1\}$ and $\delta_p=6-v_p(y_r)$. When $\delta_p\ge2$, the negative Smith elementary divisors of the actual matrix (2) are exactly $p^{\delta_p}$ with multiplicity $L_I$. When $\delta_p\le1$, there are at most $L_I$ negative elementary divisors and each has denominator at most $p$. To see this, when $\delta_p\ge2$ the reduction of $p^{\delta_p}(c_{i+j})$ starts in row $i$ with a unit in column $n-i$ precisely for the $L_I$ large rows. Those columns are distinct and nonnegative. The remaining rows were integral before the scaling. Invert the resulting $L_I$-square unit pivot after scaling and use integral column operations followed by integral row operations to clear it. This pays for all off-diagonal entries and leaves an integral block. When $\delta_p\le1$, only the same $L_I$ rows can have any denominator at all.

At split primes the unconditional denominator-length allowance is $4L_I$, falling to $2L_I$ under (3). At inert primes it is $5L_I$, falling to $3L_I$. Thus if the usual primary group is infinite at all but finitely many primes, the sum of the reductions in these two permissible denominator lengths on the **same** nonzero matrix is
$$
       \sum_{\substack{p\\m+d\le(p+\epsilon)/3-2\le2m-2}}
                         2L_I\log p=(3+o(1))m^2 .                   \tag{5}
$$
Here $L_I=2m-1-n+O(d)$, and partial summation of the prime number theorem gives weighted density $3/2$ in the $h$-variable for each residue class. The integral of $2m-h$ over $[m,2m]$ is $m^2/2$. As in the single-sign calculation, (5) is a difference of unconditional and conditional upper budgets for actual pole lattices. In particular it does not assert that $e_p=0$ at a positive density of primes.

## A full lower-index return for the ordinary Hurwitz pole blocks

The ordinary source in the preceding link also considered the unaltered Hurwitz sequence $b_j=u_{6j}^2/(6j+1)^s$, for a fixed positive integer $s$. There is an additional exact reduction useful when the first resonance is followed by others. With $q=(p-1)/6$, for any $l\ge0$ such that $p\nmid6l+1$,
$$
               p^s b_{q+pl}\equiv a_p^{\,2(6l+1)} b_l\pmod p .      \tag{6}
$$
Here $a_p$ is the Hasse scalar in the original differential. The identity $6(q+pl)+1=p(6l+1)$ pays the complete denominator; the ordinary curvature recurrence gives $u_{(6l+1)p-1}\equiv a_p^{6l+1}u_{6l}\bmod p$ for $l>0$. At $l=0$ one instead uses $u_0=0$ and the original vanishing of the unit mass modulo $p$. These give (6) on all the stated indices. In particular its first nonnative value $l=1$ is a unit for sufficiently large ordinary primes.

For clarity, if the full index window is below $q+pq$, sorting the rows and columns of a Hurwitz Hankel matrix by their residues modulo $p$ exhibits the whole reduction after multiplication by $p^s$. A residue block is zero unless its two residues add to $q$ modulo $p$. On a surviving block write its row and column as $i=i_0+pi'$, $j=j_0+pj'$ for least residues $i_0,j_0$. Then $l=i'+j'+(i_0+j_0-q)/p$ in (6); the shift is zero or one. Thus each such block is the corresponding lower-index Hankel matrix of the fixed $b_l$, multiplied by row and column units. This retains all later nonnative masses in that window. Formula (6) concerns the fixed Hurwitz coefficients; the full nonlinear period substitution and both factorials in (1) were treated separately in (4)–(5).

The local bound (5) supplies a quadratic gain at good ordinary and inert primes simultaneously. An upper bound for the full denominator of (2) sufficiently small to yield a contradiction to cofinite infinitude of the usual primary groups remains to be proved.

## 补证：Sharp complex size of the same rational primitive minors

完整补证原稿见 [来源笔记](../notes/2026-12-09-sharp-complex-size-of-the-same-rational-near-principal-minors.md)。以下保留全部证明正文。

# Sharp complex size of the same rational near-principal minors

Keep the original rational variable $v=-4t^3/27$. The complete first Euler primitive, the sixth ordinary-sign primitive, and the single even Euler kernel have already been proved holomorphic off $[1,\infty)$, with a nonzero real-analytic jump on the cut, finitely many sign changes, and moderate endpoint growth. See [the first-primitive proof](2026-12-09-nonzero-near-principal-minors-of-the-complete-original-euler-primitive.md), [the sixth-step pole-lattice proof](../notes/2026-12-09-a-quadratic-saving-in-the-denominator-lattice-of-fixed-near-principal-hankel-minors-of-the-ordinary-marked-primitive.md), and [the single even kernel](../notes/2026-12-09-one-fixed-even-euler-operator-detects-the-pole-lattice-change-at-both-reductions.md).

Those results produce a fixed row excess and an upper bound on the actual rational minors. Here we supply the matching quadratic lower bound for a choice of those same minors. In particular their common leading complex size can be cancelled in ratios without replacing a rational determinant by a real-weighted one. No arithmetic estimate for a quotient of determinants is asserted.

## A moment lemma with a fixed row excess

Let $f(v)=\sum_{j\ge0}a_jv^j\in\mathbf Q[[v]]$ be one of the functions just specified, and write $\ell(x^j)=a_j$. The contour proof in the cited sources supplies a real polynomial $g$, of some fixed degree $d$, for which
\[
 \ell(gP)=\int_0^1 P(x)w(x)\,dx
 \qquad(P\in\mathbf R[x]).
 \tag{1}
\]
Here $w$ is nonnegative and integrable. On $(0,1)$ it is real analytic, nonzero as a function, and has only finitely many zeros on any compact subinterval. The fixed powers in $g$ suppress all endpoint circles and polynomial terms. The sign-changing factors make the density nonnegative. Real analyticity and the nonidentity of the original jump show that its support is the whole interval; it cannot vanish on any open subinterval.

For each $m$ put
\[
 \Delta_m=\max_{\substack{I\subset\{0,\ldots,m+d-1\}\\|I|=m}}
       \left|\det(a_{i+j})_{i\in I,\ 0\le j<m}\right|,
\]
where the row indices in $I$ are increasingly ordered. Then
\[
                   \lim_{m\to\infty}\frac{\log\Delta_m}{m^2}
                                  =-\log4.                         \tag{2}
\]
In particular the maximizing minor is nonzero for every $m$. It is an actual rational minor selected from the original coefficients. The polynomial $g$ is used only to bound these minors and does not occur in their entries.

The upper bound in (2) is exactly the uniform same-minor conformal estimate already proved in the cited sources: for every $R<4$ all these minors satisfy
\[
 \log|\det(a_{i+j})_{i\in I,\,0\le j<m}|
           \le -(\log R)m^2+o_{R,d}(m^2).
\]
The fixed row excess changes only the lower-order term. Letting $R$ increase to four gives the required limit superior.

## An elementary lower bound for the positive determinant

Write $\nu_j=\ell(gx^j)$ and $D_m=\det(\nu_{i+j})_{0\le i,j<m}$. Expansion of the determinant under the integral, followed by symmetrization, gives
\[
 D_m=\frac1{m!}\int_{[0,1]^m}
       \prod_{i<j}(x_i-x_j)^2\,\prod_i w(x_i)\,dx_1\cdots dx_m.
 \tag{3}
\]
This identity follows by expanding both Vandermonde determinants: integration multiplies their entries into the moments, and the $m!$ equal permutation terms recover the determinant. Every integrand on the right is nonnegative.

Fix $0<\eta<1/2$ and put $L=1-2\eta$. On the compact interval $[\eta,1-\eta]$, the zero set of $w$ is finite, each zero has finite order, and the remaining factor is bounded below. Thus there are constants $c_\eta>0$ and an integer $K_\eta\ge0$ such that
\[
 w(x)\ge c_\eta\min(1,\operatorname{dist}(x,Z_\eta))^{K_\eta},
 \tag{4}
\]
with the zero-free case interpreted as a positive constant lower bound.

Choose the $m$ shifted Chebyshev roots in this interval. For the roots in $[0,1]$, their squared Vandermonde product is
\[
              m^m\,2^{-2m^2+3m-1}.
 \tag{5}
\]
Indeed the monic polynomial is $2^{1-2m}T_m(2x-1)$. Multiplying the absolute derivatives at its roots gives (5), using
$\prod_{j=1}^m\sin((2j-1)\pi/(2m))=2^{1-m}$; this last identity follows by evaluating the two endpoint products of the same monic polynomial. Rescaling the interval multiplies (5) by $L^{m(m-1)}$.

Perturb each node by at most $C_\eta m^{-5}$ so that its distance from every point of $Z_\eta$ is at least $2m^{-5}$. Such a choice exists: in an interval of length a fixed multiple of $m^{-5}$ only a fixed finite number of forbidden subintervals must be avoided. For all large $m$ these intervals remain inside $[\eta,1-\eta]$, since the first endpoint distance and the smallest spacing of the Chebyshev roots are of order $m^{-2}$. The perturbations therefore preserve distinctness. Take a box of radius at most $m^{-5}/4$ around each new node.

On these $m$ boxes, (4) gives $w(x_i)\ge c'_\eta m^{-5K_\eta}$. All pairwise distances differ from the original distances by a relative $O_\eta(m^{-3})$, since the original minimum distance is bounded below by a fixed multiple of $m^{-2}$. The logarithm of the entire squared Vandermonde consequently differs from that of (5), with the interval factor included, by at most $O_\eta(1)$ for large $m$. The boxes have product volume bounded below by a fixed constant to the power $m$ times $m^{-5m}$. Restricting (3) to their product proves
\[
              \log D_m\ge m^2\log(L/4)-O_\eta(m\log(m+1)).
 \tag{6}
\]
The factor $m!$, the $m^m$ in (5), and the weight lower bounds all enter the stated error. Since $\eta$ was any fixed positive number,
\[
                       \liminf_{m\to\infty}\frac{\log D_m}{m^2}
                                      \ge-\log4.                   \tag{7}
\]
No assertion about a positive lower bound for $w$ at either endpoint is needed.

## Transfer back to the original rational matrix

Write $g=\sum_{k=0}^d g_kx^k$. Let $H$ be the $(m+d)$ by $m$ matrix with entries $a_{i+j}$ and let
\[
 G_{i,k}=g_{k-i},\qquad 0\le i<m,\quad 0\le k<m+d,
\]
where coefficients outside $0,\ldots,d$ are zero. Then $GH=(\nu_{i+j})$. Cauchy–Binet gives
\[
 D_m=\sum_{|I|=m}\det G_I\,\det H_I .
\]
Every row of $G_I$ has Euclidean norm at most
$C_g=\max(1,(\sum|g_k|^2)^{1/2})$. Hadamard's inequality therefore bounds
$|\det G_I|\le C_g^m$. There are $\binom{m+d}{d}$ terms. As $D_m>0$,
\[
       \Delta_m\ge
        \frac{D_m}{\binom{m+d}{d}C_g^m}.
 \tag{8}
\]
Combining (7) and (8) gives the lower bound in (2), completing its proof.

This argument also permits a deterministic selection, for example the lexicographically first set attaining the maximum. The selected rational matrix is fixed before any study prime is considered. The pole-lattice estimates already established for every row set in this window therefore continue to apply to it at every prime.

## Comparison of the original kernels

Apply (2) separately to any two of the cited kernels, allowing their fixed row excesses to differ, and choose maximizing nonzero minors $D_m^{(1)},D_m^{(2)}$ of the same size. Then
\[
     \log|D_m^{(1)}|=-\log4\,m^2+o(m^2),\qquad
     \log\left|\frac{D_m^{(1)}}{D_m^{(2)}}\right|=o(m^2).
 \tag{9}
\]
Any fixed nonzero rational normalization of a kernel only contributes $O(m)$ to these statements. The numerator and denominator in (9) are actual rational numbers.

For the single even kernel, the conditional saving of $(3+o(1))m^2$ in the ordinary and inert prime band is consequently realized on determinants with this sharp complex size. For comparisons with a lower Euler step, (9) removes the common quadratic archimedean term. Arithmetic denominators of the ratio still involve the *positive* Smith factors of its denominator matrix. The known bounds on negative elementary divisors alone do not control those factors. Thus (9) is a quantitative analytic input to such a comparison, not a product-formula contradiction or a proof of infinitely many finite usual primary groups.


## 补证：Exact integral weighted corners and the true small Schur block

完整补证原稿见 [来源笔记](../notes/2026-12-09-exact-weighted-corners-in-integral-polynomial-bases-and-the-small-schur-complement-of-the-first-marked-euler-kernel.md)。以下保留全部证明正文。

# Exact weighted corners in integral polynomial bases and the small Schur complement of the first marked Euler kernel

Fix the original six-term $f_2$ and the full theta section $S$ in the [two Euler ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). At a sufficiently large research prime $p$ set $\epsilon=1$ if it is inert in $\mathbf Q(\sqrt{-3})$ and $\epsilon=-1$ if split. Write $h=(p+\epsilon)/3$, $n=h-2$, $r=p+\epsilon$, $x_0=-4/27$, $v=x_0t^3$, and use the actual local sign $P=P_{1,\epsilon}$. The functional $\ell$ on polynomials is specified by $\ell(X^j)=P_j=[v^j]P$. The functions used in the two cases are fixed rational-coefficient functions in characteristic zero.

With $U=A/B$, $V=U^p$, $V_j=[v^j]V$, equation (3) of the two-ladder source is the exact identity
$$
                 \sum_{a=0}^n V_a P_{n-a}
                 = x_0^{-n}y_r/p,\qquad y_r=[Z^r]AF_2,\ Z=tB/A .     \tag{1}
$$
Here $y_r$ includes both true Hermite factors $u_r$ and the factorial $r!$. Put $e_p=v_p(N_p(1))$ in the inert case and $e_p=v_p(u_{p-1})-1$ in the split case. Then (1) has valuation $2e_p$ at inert primes and $1+2e_p$ at split primes. One always has $e_p\ge0$, and an infinite usual primary group implies $e_p\ge1$ with the conventions for infinity in those assertions.

## An integral factorization propagating the exact value

For this fixed prime take the monic polynomial
$$
             E_n(X)=\sum_{a=0}^n V_a X^{n-a}.
$$
The coefficients are integral because both periods are units through degree $n$; indeed $V_0=1$ and $V_a\equiv0\bmod p$ for $1\le a\le n$. Over a finite extension write its roots with multiplicity as $\alpha_1,\ldots,\alpha_n$, in any order. They all belong to the maximal ideal. Define
$$
 A_i^*(X)=\prod_{t=1}^i(X-\alpha_t),\qquad
 B_j^*(X)=\prod_{t=n-j+1}^n(X-\alpha_t)\qquad(0\le i,j\le n).
$$
Extend either sequence at larger indices $k$ by $X^{k-n}E_n$. In any leading $m$-square matrix the rows and columns given by these polynomials are lower unitriangular integral changes of the power bases. In particular $\det(\ell(A_i^*B_j^*))_{0\le i,j<m}$ is exactly the original rational principal Hankel determinant. Passage to the splitting field permits use of these integral operations; there is no division by discriminants or averaging order. For every $i+j=n$ one has the simultaneous exact equality
$$
                    \ell(A_i^*B_j^*)=\ell(E_n)=x_0^{-n}y_r/p .       \tag{2}
$$
For $i,j\le n$ with $i+j>n$, the product is $E_n$ times the monic polynomial whose roots, with their indexed multiplicities, are the overlapping roots $\alpha_{n-j+1},\ldots,\alpha_i$. This gives the whole tail in terms of the functional $D\mapsto\ell(E_nD)$, using one and the same basis on each side.

This construction pays the boundary terms in propagating the weighted coefficient. For example, with the direct Toeplitz multiplication by $V$ on each side, at $(1,n-1)$ one gets instead $\ell(E_n)+V_1[ v^{n-1}]VP-V_nP_0$; that discrepancy need not be discarded without a proof. The root factorization gives (2) without requiring such a cancellation.

## The first simple pole and the next two anti-diagonals

For the native sign one has
$$
 P_j\in\mathbf Z_p\ (j<h),\qquad
 pP_h\in\mathbf Z_p^\times,\qquad
 pP_j\in\mathbf Z_p\ (h\le j<2h).                                  \tag{3}
$$
In the inert case the [first Newton and transverse calculation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) gives $pP_h=-c/30\bmod p$ with $c=pU_h$ a unit. For the rest, $P=C T$, $C=W/(AB)$ and $T=(3\theta+5)^{-1}(f_2WA/B^2)$. Below $2h$, $A$ and its inverse only have a possible single denominator, occurring first at index $h$, while $B$ and its inverse are integral. In this interval $3j+5$ is divisible by $p$ only at $j=n$, and there the divided coefficient of $T$ is integral by the preceding calculation (or by (1) and the integral lower terms). Thus $C,T$ are both integral below $h$ and have at most one denominator up to $2h-1$. Products cannot combine two of these denominators below $2h$.

In the split case $P=C T$, $T=(3\theta+7)^{-1}(f_2W/A)$. Now $A,A^{-1}$ and the algebraic $f_2$ are integral, and $B$ has a single denominator first at $h$. The coefficients of $T$ below $2h$ are all integral: the only possible Euler denominator occurs at $n$, where $[v^n](f_2W/A)\equiv0\bmod p$ by the actual ordinary mass and the two-ladder calculation at $s=0$. In particular $T_0=1/7$. Thus
$$
                         pP_h\equiv-(pB_h)/7\ne0\bmod p .
$$
This also proves the other bounds at split primes.

Since $h=n+2$, it follows from (3) and monicity that $\ell(XE_n)$ is integral, whereas $\ell(X^2E_n)$ has valuation exactly $-1$. More generally (in the integral splitting field)
$$
 \begin{array}{ll}
  \ell(A_i^*B_j^*)\ \text{is integral} & (i+j=n+1),\\
  v_p(\ell(A_i^*B_j^*))=-1            & (i+j=n+2).
 \end{array}                                                        \tag{4}
$$
Indeed the lower terms involve only the two integral values $\ell(XE_n)$ and $\ell(E_n)$ in the latter case; one may also use (3) directly on any monic polynomial of degree $h$. This puts the full precision in (2) and the first surviving pole (4) in the same matrix.

## The actual complementary integral block

For $m\le h\le2m-2$ put $L=2m-1-h$ and $s=m-L=h-m+1$. Write the original power-basis matrix $H_m=(P_{i+j})_{0\le i,j<m}$ in its first $s$ and remaining $L$ rows and columns. Every entry touching one of the first $s$ rows or columns is integral, since its index is at most $s+m-2=h-1$. The bottom right block $D$ lies in $p^{-1}M_L(\mathbf Z_p)$. The reduction of $pD$ has a nonzero constant anti-diagonal and is zero below total index $h$; hence $pD$ is invertible over $\mathbf Z_p$. Ordinary integral block row and column elimination gives the exact equivalence
$$
                  H_m\ \sim_{\mathbf Z_p}\ D\ \oplus\
                      (H_s-BD^{-1}B^{\rm t}),                       \tag{5}
$$
where $B$ is the original integral off-diagonal block. In particular the new small block is integral and reduces to the **actual fixed earlier Hankel matrix $H_s\bmod p$**, since $D^{-1}\in pM_L(\mathbf Z_p)$. This is the full conclusion at the first next layer; no determinant lower bound for $H_s$ is assumed.

For example, if $H_s$ is invertible modulo this prime, the entire matrix has exactly $L$ elementary divisors of valuation $-1$ and $s$ of valuation zero. If $H_s$ has nullity $b$ modulo $p$, precisely $b$ elementary divisors of the small block are nonunits (including any zero elementary divisors). Its further layers depend on the full Schur complement in (5). For $h\le2m-3$ the largest index in $H_s$ equals $2(h-m)\le h-3=n-1$, so the small block uses only coefficients strictly before the weighted center. The corner condition (2) does not by itself specify its nullity.

Finally, at split primes there is a useful genuinely low-index column identity for the corresponding undivided exterior. For $J=H_p(t)/H_p(0)$ of degree $d_p=\lfloor p/12\rfloor$, $A=J\bmod(p,v^{h+1})$. Hence $R=f_2W/A$ satisfies
$$
       \sum_{u=0}^{d_p}J_u R_{k-u}=[v^k]f_2W\bmod p\quad(0\le k\le h),  \tag{6}
$$
where a negative-index coefficient is zero. Every simultaneous shift staying within this window gives the corresponding exact column relation on the pair of fixed series $R,f_2W$. For $T=(3\theta+7)^{-1}R$ the factor $3k+7$ at $k=n$ must be retained before reduction. In particular (6) is an unconditional two-series relation, while (2) is a higher-precision scalar relation and (5) identifies the smaller matrix on which a further rank improvement must be proved. Identifying these ranks for infinitely many primes, or establishing nonvanishing of the original endpoint for infinitely many primes by another method, remains open.

## 补证：Explicit Gauss determinants and exact native first-pole lattices

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-explicit-gauss-determinants-and-the-complete-first-pole-lattices-and-residue-digits-of-the-original-euler-kernels.md)。以下保留全部证明正文。

# Two explicit Gauss determinants and the complete first-pole lattices and residue digits of the original Euler kernels

Use the marked six-term function $f_2$, $v=-4t^3/27$, $W=(1-v)^{-1}$, and the normalized periods $A=F(1/12,7/12;2/3;v)$ and $B=F(5/12,11/12;4/3;v)$, where $F$ denotes the Gauss hypergeometric series with constant one. Write $\theta=v\,d/dv$, $U=A/B$, $G=f_2W/B$, $C=W/(AB)$ and
$$
 \begin{aligned}
 T_+&=(3\theta+5)^{-1}(GU),&P_{1,+}&=CT_+,\\
 T_-&=(3\theta+7)^{-1}(G/U),&P_{1,-}&=CT_- .
 \end{aligned}
$$
The native kernel is $P_{1,+}$ for inert primes and $P_{1,-}$ for split primes of $\mathbf Q(\sqrt{-3})$. We use the fixed differential and spherical section of $E_{225}$ from [the two Euler ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). All local claims omit a fixed finite set. We construct an explicit rational comparison determinant at each of the two periods, compute its full signed valuation, and identify the actual leading and next residue digits at the first pole circle of each native kernel. The polar part alone has a complete Smith formula in every size beyond the degree of that circle.

## A comparison with known determinants at every place

For either triple $(a,b;c)$ displayed above write $F=F(a,b;c;v)$ and
$$
 M_F(v)=\frac{F(a,b+1;c+1;v)}{F(a,b;c;v)}
        =\frac{c}{b(c-a)}\left(b+(v-1)F'(v)/F(v)\right).
 \tag{1}
$$
For the second identity integrate the derivative of
$x^b(1-x)^{c-b}(1-vx)^{-a}$ over $0<x<1$. For the normalized beta average with density proportional to $x^{b-1}(1-x)^{c-b-1}$ and $H=(1-vx)^{-a}$, this gives $(c-a)\int xH=bF+(v-1)F'$. Both triples have $0<b<c$, so the boundary terms vanish. Thus the comparison sees every simple first-circle zero of $F$ through an actual logarithmic derivative. Its full moments are fixed independently of the prime.

The Stieltjes-fraction coefficients of $M_F=1/(1-g_1v/(1-g_2v/(1-\cdots)))$ are
$$
 g_{2j+1}=\frac{(a+j)(c-b+j)}{(c+2j)(c+2j+1)},\qquad
 g_{2j+2}=\frac{(b+j+1)(c-a+j+1)}{(c+2j+1)(c+2j+2)}
 \quad(j\ge0).
$$
This is [Gauss's continued fraction, DLMF 15.7.1–15.7.2](https://dlmf.nist.gov/15.7), normalizing each denominator to one and using $F$ rather than the regularized function. If $m_i=[v^i]M_F$, then
$$
 \det(m_{i+j})_{0\le i,j<m}
      =\prod_{k=1}^{m-1}(g_{2k-1}g_{2k})^{m-k}.                   \tag{2}
$$
Indeed the even contraction is the Jacobi fraction with diagonal coefficients $g_1,g_2+g_3,g_4+g_5,\ldots$ and lower recurrence coefficients $\lambda_k=g_{2k-1}g_{2k}$. One elementary proof is to form the tridiagonal matrix with this diagonal, superdiagonal one and subdiagonal $\lambda_k$. Its $(0,0)$ resolvent series is the Jacobi fraction by successive Schur complements, so its moments are the $m_i$. The monic three-term recurrence polynomials give mutually orthogonal rows with norms $1,\lambda_1,\lambda_1\lambda_2,\ldots$: the recurrence and tridiagonality show that the $k$th polynomial applied to the first basis vector has support only on the $k$th vector, with coefficient the product of the first $k$ subdiagonal entries. Applying the transposed recurrence has coefficient one. The change from powers is monic triangular; taking the product of norms proves (2). Every factor is positive. In particular the signed valuation of this comparison determinant at every prime, including any positive part, is exactly the sum of the elementary valuations in (2). The monic change need not be integral at every prime, and no global Smith assertion for the full comparison matrix is needed for (2).

## Two digits of every actual first-circle residue

At an inert prime put $h=(p+1)/3$ and let $\alpha$ range over the first $h$ zeros of $A$ in the $v$ coordinate. At a split prime put $h=(p-1)/3$ and use the first $h$ zeros of $B$. The [Newton computation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) gives $v_p(\alpha)=1/h$ in either case and the roots are simple by the Wronskian. Their Weierstrass polynomial is Eisenstein: the first edge has height one and length $h$, and a root already has degree at least $h$ by its valuation. Hence the $h$ roots form one conjugacy class; $L=\mathbf Q_p(\alpha)$ is totally tamely ramified of degree $h$, with ring of integers $\mathbf Z_p[\alpha]$.

The Wronskian gives the exact identity
$$
                     C=1-3\theta\log A+3\theta\log B .
$$
Let $\rho(\alpha)=\operatorname{Res}_{v=\alpha}P_{1,\epsilon}(v)\,dv$. Then
$$
 \frac{\rho(\alpha)}{\alpha}=
 \begin{cases}
     -3T_+(\alpha)&p\ \text{inert},\\
      3T_-(\alpha)&p\ \text{split}.
 \end{cases}                                                       \tag{3}
$$
These are exact values in $L$. Indeed $T_+$ is analytic there at inert $p$ (possible first denominator in its integrand is an outer $B$-zero) and $T_-$ is analytic there at split $p$ (the period $A$ has constant reduction on the disk). Dividing a convergent series by $3i+5$ or $3i+7$ preserves its open convergence radius.

For inert primes put $S_0=(3\theta+6)^{-1}G$. The complete transverse band calculation in the Newton source, through extra degree $h-2$, gives
$$
 T_+(\alpha)\equiv
      (T_+-US_0)_{\le h-2}(\alpha)\pmod{\alpha^{h-1}}.             \tag{4}
$$
Here the truncation is made in the original $v$ parameter; its coefficients through the stated index are integral. To see the substitution explicitly, in the scaled ring write $X=v^h/p$ and $c=pU_h\bmod p$. The two initial series, through transverse order $h-2$, are $U_{\le h-2}(v)+cX$ and $(T_+)_{\le h-2}(v)+cX(S_0)_{\le h-2}(v)$. The omitted terms have valuation at least $(h-1)/h$ on this circle. Since $U(\alpha)=0$, eliminating $cX$ gives (4), including its sign. At split primes one has
$$
             T_-(\alpha)\equiv(T_-)_{\le h-1}(\alpha)\pmod{\alpha^h}.
 \tag{5}
$$
Indeed $f_2W/A$ is integral on the open disk at ordinary $p$. For $h\le j<2h$, the denominator $3j+7$ is a unit. For $j\ge2h$, $j/h-v_p(3j+7)\ge1$ for large $p$: if the latter valuation is zero or one this is immediate, and for valuation $b\ge2$ use $3j+7\ge p^b$. The possible denominator at $h-2$ is already cancelled by the original mass congruence.

The six-term computation gives $F_2=t^6-(29/162)t^9+\cdots$, so $f_{2,1}=29/24$. Directly from the two hypergeometric triples,
$$
 A_1=7/96,\quad B_1=55/192,\quad U_1=-41/192,\quad G_1=123/64 .
$$
Consequently $(T_+)_1=(S_0)_1=41/192$ and $(T_-)_1=41/192$. Equations (4)–(5) give, uniformly at every root on the original circle,
$$
 T_+(\alpha)=1/30+(41/1152)\alpha\bmod{\alpha^2},
 \qquad
 T_-(\alpha)=1/7+(41/192)\alpha\bmod{\alpha^2}.                    \tag{6}
$$
The first constant is $1/5-1/6$. Thus subtracting $-(1/10)\theta\log A$ in the inert case, or $(3/7)\theta\log B$ in the split case, increases the valuation of the normalized residue $\rho/\alpha$ by exactly $1/h$ for $p>41$. Matching the constant leaves a genuine next digit at each of the $h$ roots. Formula (1) translates these comparisons to the Gauss functions with the full meromorphic multiplier $v/(v-1)$ and its constant term retained.

## Exact Smith invariants of the whole first pole part

The sum of the principal parts is the rational function
$$
                 S_p(v)=\sum_{\alpha}\frac{\rho(\alpha)}{v-\alpha}
                    \in\mathbf Q_p(v).
$$
Its $m$-square Hankel entries at zero are
$$
                 -\operatorname{Tr}_{L/\mathbf Q_p}
                     \big((\rho(\alpha)/\alpha)\alpha^{-i-j}\big).
$$
For any $m\ge h$, the lattice generated by $1,\alpha^{-1},\ldots,\alpha^{1-m}$ equals $\alpha^{1-m}\mathcal O_L$: the last $h$ powers give its integral basis in reverse order. The resulting surjection of free $\mathbf Z_p$-modules splits. The matrix is thus a zero block of size $m-h$ and a full trace pairing on $\mathcal O_L$ scaled by $\alpha^{2-2m}$ and the unit $-\rho/\alpha$. The inverse different of the tame extension is $\alpha^{1-h}\mathcal O_L$. Under the trace duality the image relative to the unit dual lattice is therefore $\alpha^{h+1-2m}\mathcal O_L$. Put $d=2m-h-1=qh+b$, with $0\le b<h$. Its nonzero elementary divisors have valuations
$$
        -q-1 \ \text{with multiplicity } b,\qquad
        -q   \ \text{with multiplicity } h-b.                       \tag{7}
$$
Indeed multiplication by a unit does not affect the ideal, $p^q$ removes $qh$ powers of the uniformizer and the remaining quotient has length $b$ and is killed by $p$. This proves (7) including the integral unit factors when $q=0$. It gives the same entire first-pole Smith profile for $\theta\log A$ or $\theta\log B$ on its matching circle, since there $\rho/\alpha=1$. If using $M_F$ itself instead, its residue divided by $\alpha$ has the extra factor $c(\alpha-1)/(b(c-a)\alpha)$, of valuation $-1/h$; (1) specifies the multiplier converting to the unit comparison.

More generally, replacing the normalized first-circle weight by any nonzero Galois-equivariant value of $\alpha$-valuation $d_0$ replaces $h+1-2m$ by $h+1-2m+d_0$. In particular the constant subtractions in (6) save exactly one in the total first-pole denominator length for $m\ge h$ and $h\ge2$. This is one in the sum over the $h$ dimensional trace lattice, not one for each root. The more accurate integral polynomial subtractions in (4)–(5) have their respective higher guaranteed local valuations. These statements apply to the polar part; the complementary analytic series can affect integral and positive elementary divisors of the full marked kernel. Equation (2) gives the full determinant of the explicitly identified comparison, and does not identify that determinant with the full arithmetic target.