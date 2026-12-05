# R1151 — Ordinary coefficient content and two inert Smith layers of the actual theta Toda matrices

Research date 2026-12-06. Use the three sections $U=S,H_3,H_5$ of $E:y^2=x^3+17$ in [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Write $h_j=j![z^j]U$ and $\epsilon=\operatorname{ord}_0 U$, equal to $6$ for $S$ and $0$ for either reference. The initial coefficient of $U/z^\epsilon$ is $1$ in all cases. In the integral Toda normalization of R1149, $7U=\sigma^{34}f(x)$ and
$$
 A_N(x)=\sigma^{-34N}\det\big((7U)^{(i+j)}\big)_{i,j<N}
       =\det(T^{i+j}f)_{i,j<N}\in\mathbf Z[x].
$$
Here $T=D+34\zeta$ acts on $\mathbf Z[x,y,\zeta]/(y^2-x^3-17)$ with $Dx=2y$, $Dy=3x^2$, $D\zeta=-x$. Indices begin at zero.

## 1. An ordinary divisor of all coefficients

Fix a good split prime $q>17$. In the ordinary multiplicative formal parameter $w=1+t$, the three sources of [R307](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) and [R308](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) are integral, and $d/dz$ is a unit multiple of $\delta=w\,d/dt$. Replace $\delta^i$ in rows and columns by its monic falling factorial $(\delta)_{\underline i}$. These are integral unit triangular transformations. Since $(\delta)_{\underline i}/i!=w^i\partial_t^{[i]}$ preserves integral series, the Wronskian divided by $\prod_{i<N}(i!)^2$ is integral. The series $H_3=\sigma^{34}P_3(x)$ has constant one and $P_3(x(t))$ has pole order $34$ with a unit leading coefficient, so $\sigma^{34}$ is $t^{34}$ times a unit. Dividing by its $N$-th power preserves integral Laurent series. As $x(t)$ is $t^{-2}$ times a unit, the lowest Laurent term successively detects each leading polynomial coefficient. Thus
$$
 v_q(\operatorname{cont}A_N)\ \ge\ 2\sum_{i<N}v_q(i!).
$$

## 2. Exact first inert degeneration over the elliptic function field

Let $q>17$ be inert, so $q\equiv5\bmod6$, and put $K=\mathbf F_q(E)$. On $E$, $D^q$ is again a regular translation-invariant vector field, hence a scalar multiple of $D$. Over the algebraic closure, the pullback action of a sixth-order CM unit gives the two vector fields weights $q$ and $1$. These differ modulo $6$, so $D^q|_K=0$. Consequently
$$
 D^q=\eta\,\partial_\zeta\quad\text{on }K(\zeta),
 \qquad \eta=-D^{q-1}x\in\mathbf F_q^\times. \tag{1}
$$
Indeed $D\eta=0$ on $K$. Here $\ker D=K^q$ because $[K:K^q]=q$ and $D\ne0$. The only possible pole of $\eta$ is $O$, of order at most $q+1$. A nonconstant $q$-th root would have at most one simple pole, contrary to the genus-one degree-one Riemann–Roch space. This proves constancy. To see it is nonzero, put $s=(q+1)/6$ and use
$$
 x(z)=z^{-2}+\cdots+17^s X_s z^{q-1}+\cdots ,
$$
where $X_s$ denotes the coefficient on $E_1$ in [R301, (4), (10), (13)](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md). The Laurent expansion needed through this degree is $q$-integral. Only the indicated term contributes a constant to $D^{q-1}x$. Its coefficient is $(q-1)!17^sX_s$, a unit by R301, (13). This gives (1).

The characteristic-$q$ identity $(D+g)^q=D^q+D^{q-1}g+g^q$ for multiplication by $g$ gives
$$
 T^q=\eta\partial_\zeta+B,\qquad
 B=34(\zeta^q-D^{q-2}x),\qquad DB=C=34\eta\in\mathbf F_q^\times.
$$
Write $v_j=T^j f$. The relations $[\partial_\zeta,T]=34$ and $\partial_\zeta f=0$ yield $v_{j+q}=Bv_j+jC v_{j-1}$, with second summand zero for $j=0$. The $K(\zeta)$-linear functional $\lambda(Y^j)=v_j$ therefore satisfies
$$
 \lambda((Y^q-B)g)=C\lambda(g'),\qquad g\in K(\zeta)[Y],
$$
where the prime is differentiation in $Y$. In the monic degree-ordered basis $Y^bQ^k$, $Q=Y^q-B$, $0\le b,k<q$, the Gram pairing with $Y^eQ^\ell$ equals $C^{k+\ell}\lambda((Y^{b+e})^{(k+\ell)})$. It vanishes for $k+\ell\ge q$. On $k+\ell=q-1$, only $b+e=q-1$ survives, since a higher sum gives a falling factorial crossing $q$ and a lower sum differentiates to zero. The surviving value is $C^{q-1}(q-1)!f=-f$. The full double reversal has sign $(-1)^{q^2(q^2-1)/2}=1$. Thus
$$
 A_{q^2}\equiv-f^{q^2}\pmod q. \tag{2}
$$
For $N\le q^2$, the first $N$ functions $f,Tf,\ldots,T^{N-1}f$ are independent over $\ker D$: any dependence would make the $q^2$-column determinant zero, as $T$ is linear over $\ker D$. Their Wronskian for $D$ equals that for $T$ by unit triangular row operations. The differential-field Wronskian criterion gives $A_N\not\equiv0\bmod q$. For $N\ge q^2$, $\lambda(Q^qg)=0$ for every $g$ by $q$ differentiations in $Y$, so $v_{j+q^2}=B^qv_j$ for every $j$. Along with (2) this gives generic rank exactly $q^2$ for each such $N$, and hence $v_q(\operatorname{cont} A_N)\ge N-q^2$ at the Gauss valuation.

## 3. The last nonzero sixth moments modulo $q$ and $q^2$

From this section onward $q$ may be any inert prime $q\ge11$, $q\ne17$, including $11$. Put $d=q+1$. Equations (5), (16)–(18) of [R301](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md), after the fixed unit change to $E_{17}$, give
$$
 U=e^{a z^d}G,\qquad qa\in\mathbf Z_q^\times,\qquad
 G=\sum_jg_jz^j,\qquad g_j=0\ (j<\epsilon),\quad g_\epsilon=1,
 \quad v_q(g_j)\ge-\left\lfloor\frac{j-\epsilon}{2q}\right\rfloor
 \ (j\ge\epsilon). \tag{3}
$$
For $H_3,H_5$ the $\epsilon=0$ bound follows by writing their actual degree-$34$ sections as polynomials in $W=z^2x$ and $z^6$ times the same bounded exponential from R301, (17). All three series have only degrees divisible by six.

Write $m=tq+r$ with $0\le r<q$. Index the exponential coefficient in the convolution for $h_m$ by $k=t-D$. Necessarily $D\ge0$ since $(t+1)d>m$. Its residual index $j=r-t+dD$ must be at least $\epsilon$. Since $v_q(m!)=t+v_q(t!)$, the valuation of the term is at least
$$
 D+v_q\big((t)_{\underline D}\big)
 -\left\lfloor\frac{r-t+dD-\epsilon}{2q}\right\rfloor. \tag{4}
$$
Every $D\ge1$ term vanishes modulo $q$. For $r<t$ this follows from $r-t<0$ and $d<2q$. If $r\ge t$, then $D\le t$ implies $r-t\le q-2$ when $D\ge1$. For $D=1$ the floor is zero, and for $D\ge2$ it is at most $D-1$. For $D=0$ the surviving residual index $r-t$ is below $q$, and $g_{r-t}=h_{r-t}/(r-t)!$ as the removed exponential starts in degree $q+1$. Wilson's formula gives $m!/(q^t t!)\equiv(-1)^t r!\bmod q$. Therefore for every $m$,
$$
 h_{tq+r}\equiv
 \begin{cases}
 (-qa)^t(r)_{\underline t}h_{r-t}&r\ge t,\\
 0&r<t
 \end{cases} \pmod q . \tag{5}
$$
In particular all $m\ge q^2$ vanish modulo $q$. For $h_{6j}$ the last nonzero position modulo $q$ is
$$
 J_1=\begin{cases}(q^2-1)/6-q&S,\\ (q^2-1)/6&H_3,H_5.\end{cases}
$$
One needs $t\le r-\epsilon$, and the last allowed pair $(t,r)=(q-1-\epsilon,q-1)$ gives $j=\epsilon$, a unit, with $6\mid m$.

The corresponding last positions modulo $q^2$ are
$$
 J_2=\begin{cases}(2q^2-5q-1)/6&S,\\ (2q^2-2)/6&H_3,H_5.\end{cases} \tag{6}
$$
Indeed in the upper tail $t\ge2q-6$ for $S$ and $t\ge2q-1$ for the references, $D=0$ is absent. Each $D\ge2$ has valuation at least two by (4), because $r-t-\epsilon+2q<2(q-1)\le D(q-1)$. For $D=1$ one needs $j=r-t+d\ge\epsilon$. For $S$ this forces $t\le2q-6$, and the endpoint has $r=q-1$, $j=6$, and $t$ a unit. Its unique surviving term has valuation one. For each reference the only possibility at $t=2q$ is $r=q-1$, $j=0$, but the factor $t$ in (4) forces valuation at least two. At $t=2q-1$ one has $j\le1$ and needs $j=0$, or $r=q-2$, giving valuation one. These bounds apply to every $m$ beyond the endpoints, including $m>2q^2$.

## 4. The first two Smith layers of the actual Hankel square

Let $H_N=(h_{6(i+j)})_{i,j<N}$, and $e=J_1+1$. For $N\ge e$ the reduced leading $e$-square is reverse triangular with a unit antidiagonal and all rows indexed $i\ge e$ vanish modulo $q$. Thus exactly $e$ Smith factors are units. Split off this block over $\mathbf Z_q$. The two off-diagonal rectangles were both divisible by $q$, so their Schur correction is zero modulo $q^2$. After division by $q$ the remaining square modulo $q$ has last nonzero anti-index $J_2-2e$, giving a reverse triangular leading block when this index is nonnegative.

For $S$, put $r=(7q-5)/6$. Then $J_2-2e=r-1$. For every $N\ge e+r=(q^2+q)/6$ there are exactly $e$ unit Smith factors and exactly $r$ of valuation one, while all further factors are divisible by $q^2$. For $N=e+r$ the determinant thus has exact valuation $r$. For either reference $J_2-2e=-2$, so all factors after the $e$ unit factors have valuation at least two, for every $N\ge e$. For $N\ge(q^2-1)/6+1$, the ranks modulo $q$ of the original and reference squares differ by exactly $q$. These Smith layers persist in the short integral polynomial basis of R1149: the monic basis changes are unimodular and its diagonal clearings use only split primes. These two layers use only the sections.

## 5. A moving contiguous minor retaining the actual first central coefficient

This section uses $S$ and $s_d=[z^d]S$. For $\ell\ge0$ set
$$
 L=1+\ell(q+1),\qquad M=Lq^2-1,\qquad t_0=Lq-1,\qquad
 D_0=1+\ell q,\qquad k_0=t_0-D_0,\qquad
 w_0=D_0+v_q((t_0)_{\underline{D_0}}).
$$
Use the contiguous sixth-subsequence square
$$
 C_b=\big(h_{M+6(i+j-b+1)}\big)_{i,j<b},
 \qquad 1\le b\le d/6+1.
$$
Each entry is divisible by $q^{w_0}$. After division the antidiagonal is a fixed unit times $s_d$ modulo $q$, and entries strictly after it vanish modulo $q$. For $b=d/6+1$ the last corner vanishes modulo $q^2$.

In fact $k_0=(L-\ell)q-2$ and $M=dk_0+d$. In entry $M+u$, write the exponential index $k=k_0-j$. The residual index is $d(j+1)+u$, with $|u|\le d$, $6\mid u$. At $j=0,u=0$ the scalar $M!a^{k_0}/k_0!$ has valuation $w_0$, and $g_d=s_d$ since $S(0)=0$. Relative to this scalar, set $\Delta=v_q((M+u)!/M!)$. For $j\ge0$ and residual index at least $6$, the valuation is bounded below by
$$
 \Delta+j+v_q((k_0)_{\underline j})
          -\left\lfloor\frac{d(j+1)+u-6}{2q}\right\rfloor. \tag{7}
$$
For $-d<u\le0$ one has $\Delta=0$, and for $j\ge1$ the expression $j-\lfloor(d(j+1)-6)/(2q)\rfloor$ is at least one. At $u=-d$ one has $\Delta=-1$, $j=0$ is absent, and $j-1-\lfloor(dj-6)/(2q)\rfloor\ge0$ for $j\ge1$. For $0<u\le d$, the factorial numerator crosses $Lq^2$, giving $\Delta\ge2$, and $\Delta\ge3$ when $u=d$. Here $j-\lfloor(d(j+1)+u-6)/(2q)\rfloor\ge0$ for $j\ge0$. Among $j<0$ the only possible term has $j=-1$, $u>0$. Its relative bound is $\Delta-1$ since $k_0+1\equiv-1\bmod q$. This proves the asserted pattern at both endpoints.

If $s_d$ is a unit, then $v_q(\det C_b)=bw_0$. If $s_d\equiv0\bmod q$, then $v_q(\det C_b)\ge bw_0+1$, with lower bound $bw_0+2$ at $b=d/6+1$. For the last statement, a permutation term with just one $q$-divisible residual entry needs its other $b-1$ offsets strictly negative. The offsets sum to zero, so the sole nonnegative one must be the extreme $+6(b-1)$ entry, already divisible by $q^2$. The original inert whole-Selmer comparison of [R303](R303-jzero-inert-full-selmer-period-comparison-and-central-criterion.md) and [R301, (24)–(25)](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md) gives $s_d\equiv0\bmod q$ under whole failure. The basic choice $\ell=0$ has $M=q^2-1$ and $w_0=1$.

For a finite set $\mathcal Q$ of such primes satisfying $\gcd(\prod_{q\in\mathcal Q}q,\operatorname{lcm}_{q\in\mathcal Q}(q+1))=1$, the Chinese remainder theorem gives arbitrarily large $X$ divisible by $\prod_{q\in\mathcal Q}q^2$ and congruent to $1$ modulo each $q+1$. At each $q$, $L=X/q^2\equiv1\bmod(q+1)$. Thus the square centered at $M=X-1$ is the same scalar square at all these places for a common allowed $b$. One may include $11$ as an anchor when the same compatibility holds: the preceding local $S$ proof applies there. On $E_1$, the Weierstrass equation gives $[z^6](z^2x)=-1/7$, so $[z^6]\log(\sigma/z)=1/210$. R301, (1) thus gives $[z^{12}]A=14(-1/7)+34/210-53/7=-988/105$ on $E_1$. The corresponding coefficient of $S$ on $E_{17}$ is $-17\cdot988/105$, a unit at $11$. This proves nonvanishing of the aligned integer minor for $b\le3$. The center has $X\ge\prod_{q\in\mathcal Q}q^2$, a cost still present in its global height.

For example take the large primes in a dyadic interval $(Y,2Y)$ with $q\equiv5\bmod66$, $Y>17$, and adjoin the anchor $11$. Distinct large primes from the interval cannot divide each other's successor because they are odd and the ratio is less than two. The residue class also prevents $11\mid q+1$, and no large prime divides $12$. Thus the displayed coprimality condition holds. Taking $b=2$ gives the same nonzero determinant for the entire window, with an additional factor $q$ at every actual whole failure beyond its stated local baseline.

## Public verification of the finite examples

The independent [Abel-jet and Smith check](../scripts/check-inert-theta-smith.py) ran with `--primes 23 29`. It verified the support endpoints, both Smith layers, and the central windows. At $q=29$ it found $v_{29}(h_{30})=2$ and valuation $8$ for the maximal central determinant at $M=29^2-1$. The [public run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/47559172980/job/145796195756) succeeded. The standard-output SHA-256 is `757e6fec9cff4b5b14388bef80094b2a2ee6a389a41111678dd016b3f9ba5f4d`.
