# A logarithmic average in the common matrix size for the original Hankel numerator ideals

Let $J_m(L)$ be the original physical numerator ideal for $E_{225}/E_{5625}$ in its size-$m$ tail at fixed stride $90\mid L$. Put $e_{m,\mathfrak p}=v_{\mathfrak p}J_m(L)$, with $v_p(p)=1$ at the fixed good, unramified coefficient places. As in [the original numerator ideal, definition (2)](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md), take each numerator in lowest terms and omit its factors in the fixed set $S$ before taking the ideal sum. Throughout this note $\log {\rm N} J_m(L)=\sum_{\mathfrak p\notin S} e_{m,\mathfrak p}[F_{\mathfrak p}:\mathbf Q_p]\log p$ means this $S$-depleted log norm, with $v_p(p)=1$. Every prime used in the averaging lower bound is outside the same fixed set, apart from the finitely many primes already discarded there. There is a bound on the logarithmic average in the **same integer size $m$** at all primes. Use the [finite prime set $\mathcal P(L)$](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) and the actual physical ratio at each place. At an infinite usual-primary place define $h$ as the first depth at which a residue disk of its bounded measure has nonzero zeroth or first moment. Write $d=p^{h-1}$, $b=(d-1)/(p-1)$ and $\tau=1+v_pL$. Then
$$
 \limsup_{X\to\infty}\frac1{\log X}
     \sum_{m\le X}\frac{e_{m,\mathfrak p}}{m^3}
       \ \le\ (d\tau+b)\,\frac{p-p^{-1}}{2\log p}.                  \tag{1}
$$
At a finite whole usual-primary place the local contribution is zero. In particular the capacity $C(L)=\liminf_m \log {\rm N}J_m(L)/([F:\mathbf Q]m^2)$ satisfies
$$
 C(L)\ \le\ \frac1{[F:\mathbf Q]}
   \sum_{\substack{p\in\mathcal P(L),\,\mathfrak p\mid p\\
              \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty}}
       [F_{\mathfrak p}:\mathbf Q_p]\,(d\tau+b)\frac{p-p^{-1}}2 .     \tag{2}
$$
The sum is restricted to the same places outside the fixed normalization set. In contrast to choosing separate record sizes at different primes, (2) furnishes an upper bound for one global ideal sequence. The remaining dependence on the primes and their first active depths has not been bounded uniformly in $L$ at the [split-prime averaging threshold](2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md).

## Moments on the finite union of disks

We retain the original integer analytic subgrid from [the residue-disk bounds](2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md). Namely $\lambda$ has valuation $\tau$ and already incorporates the $p$-unit factor $(p-\chi_K(p))/\gcd(L,p-\chi_K(p))$. Write $\mu$ for the bounded measure and $\nu(f)=\int I^2f\,d\mu$, where $I^2$ takes two primitives in the variable $t$. On every disk $A=a+d\mathbf Z_p$ both lower moments vanish, so the two integration constants can be chosen independently there. The exponential coordinate and the polynomial parameter are
$$
  y(t)=\frac{\exp(\lambda t)-1}{\lambda},\qquad
  v=P(y)=\frac{\prod_{a=0}^{d-1}(y-y(a))}{d!}.
$$
On the full closed disk above $A$, the parameter $v$ is an isomorphism to the unit disk with overconvergent inverse $t=t_A(v)$, taking $v=0$ to $a$. The cited finite free algebra argument supplies some fixed integer $0\le e<d$ for which $c_n=\nu(y^e v^n)$ is unbounded in $p$-adic absolute value, and $|c_n|_p\ll(n+2)^2$.

At all actual integer arguments $t=a+du$ the reduction of $v$ belongs to $\mathbf F_p$. Indeed the variable $(y(a+du)-y(a))/d$ reduces to $u$, and every other factor $(y(a)-y(a'))/(a-a')$ reduces to one. The leading unit in $P$ on this disk reduces to the rational unit $d\prod_{a'\ne a}(a-a')/d!$. There are finitely many such disks. All the coordinates lie in a complete discrete valuation field with finite absolute ramification index (an unramified completion is allowed). Thus on the integer arguments with $v$ a unit, $v/\omega(\bar v)$ lies uniformly in $1+\mathfrak m$. For positive integers $j$ this implies
$$
         |v^j-\omega(\bar v)^j|_p\ll_p p^{-v_p(j)} .
$$
One can first raise a principal unit to a fixed power of $p$ to enter the exponential isometry disk and adjust the constant for the finitely many smaller valuations. On the other arguments $|v|_p$ is uniformly bounded below one. Put $\omega(0)=0$ and use only positive exponents.

In the coordinate $v$ expand on each disk
$$
 y(t_A(v))^e t_A'(v)=\sum_{\ell\ge0} a_{A,\ell}v^\ell,\qquad
 t_A(v)y(t_A(v))^e t_A'(v)=\sum_{\ell\ge0} b_{A,\ell}v^\ell .
$$
The coefficients are bounded in absolute value by $C R^{-\ell}$ for some $R>1$. Taking the double primitive based at $a$ is integration of $(t-t')y(t')^e v(t')^n\,dt'$ from $t'=a$ to $t'=t$. Termwise integration therefore gives
$$
 c_n=\sum_{\ell\ge0}\frac{1}{n+\ell+1}
       \sum_A\int_A (t\,a_{A,\ell}-b_{A,\ell})
                       v(t)^{n+\ell+1}\,d\mu(t).                      \tag{3}
$$
This equality is in the original marked measure and converges for each $n$, by the exponential coefficient decay.

For $\sigma$ a residue class modulo $p-1$ define $B_{\ell,\sigma}$ by replacing $v^{n+\ell+1}$ in the inner sum in (3) with the function on units $\omega(\bar v)^\sigma$ extended by zero. Some $B_{\ell,\sigma}$ is nonzero. Otherwise the unit estimate above, and exponential decay in $j=n+\ell+1$ on the nonunits, bound the $\ell$-term uniformly in $n$ by $C'R^{-\ell}$ after division by $j$. This would bound $c_n$. In particular it is actual nonvanishing after summation over all the marked disks that is used below.

## Newton maxima with a fixed asymptotic ratio

Fix a real $K>0$ and for each positive integer $H$ weigh the $n$-th coefficient by
$$
                    p^{-H}|c_n|_p\exp(-K n/p^H).
$$
For the $\ell$-term in (3) set $u=(n+\ell+1)/p^H$. It is a positive element of $\mathbf Z[1/p]$. After this weighting the term is bounded by
$$
              C R^{-\ell}\,p^{v_p(u)}
                  \exp(-K u)\exp(K(\ell+1)/p^H).                    \tag{4}
$$
These bounds are uniform also for $K$ in any fixed compact subinterval of $(0,\infty)$. For large $H$ the last factor absorbs at most half the exponential decay in $\ell$. Since $p^{v_p(u)}\le u$ for positive $u\in\mathbf Z[1/p]$, all terms exceeding any fixed positive threshold have bounded $\ell$ and $u$ bounded both above and away from zero. Then (4) bounds their denominators as well: $p^{v_p(u)}$ is bounded away from zero. Thus the significant pairs $(\ell,u)$ belong to a fixed finite set, independent of $H$. This controls the full infinite sum, by the ultrametric inequality.

For a fixed pair, evaluate at the integer $n=u p^H-\ell-1$ for large $H$. If $\ell'\ne\ell$ is fixed, $v_p(n+\ell'+1)$ eventually equals $v_p(\ell'-\ell)$, so its normalized contribution tends to zero. The uniform tail bound treats the remaining $\ell'$. In the designated term the exponent $u p^H$ tends to zero $p$-adically; its residue class modulo $p-1$ is fixed since $p\equiv1\bmod(p-1)$. Denote that class by $\bar u$, using the inverse of $p$ modulo $p-1$ for the denominator of $u$. The limit of the weighted absolute value at these indices is exactly
$$
                    p^{v_p(u)}|B_{\ell,\bar u}|_p\,e^{-Ku}.          \tag{5}
$$
Indeed on units the power tends uniformly to its Teichmüller value and on nonunits it tends uniformly to zero. If this limit is positive the other terms cannot cancel it. There is such a pair, by the nonzero $B$ and the availability of a positive integer in every residue class.

Choose $K$ outside the countable set where two nonzero expressions (5) with different $u$ are equal. A positive maximal limiting weight is attained, by (4), and all pairs attaining it have a single $u_*>0$. It follows that every maximizing index for the actual weights has the form $u_*p^H+O(1)$ for all sufficiently large $H$. To see this, keep a threshold strictly below the positive maximum and use the fixed finite list from (4). Each of the competitors on that list has the limit (5), and distinct $u$ have a strict gap at the maximum. If needed, perturb $K$ to $K_H\to K$ to avoid ties between distinct actual indices at each $H$. There are countably many tie values, and the same finite-list proof and strict gap remain valid. We have thus obtained a unique Newton maximum for each sufficiently large integer $H$ at $N_H=u_*p^H+O(1)$. Its absolute coefficient value satisfies $|c_{N_H}|_p\asymp p^H$.

## Using the same integer sizes at every prime

Write $m_H=N_H+1$. The exact anti-diagonal determinant calculation on the tests $(\lambda y)^e(\lambda^d d!P(y))^i$ and $(\lambda^d d!P(y))^j$ gives a valuation
$$
             (d\tau+b)m_H(m_H-1)+(e+2)\tau m_H
                              +m_H v_p(c_{N_H}).                       \tag{6}
$$
Let $E_m$ be the minimum for all size-$m$ minors of the infinite integral native analytic grid. Every test in (6) is an integral row or column combination on a finite rectangle. Hence $E_{m_H}\le(d\tau+b)m_H^2+O_{p,L,d}(m_H\log(2m_H))$. The actual $e_{m,\mathfrak p}$ is at most $E_m$: shift the analytic lists through positive integer arguments in the original tail. At ordinary primes the inner-ball error at the shifted argument $s'$ has valuation at least $L(r/\gcd(L,r))s'-2v_p(s')-O(1)$ and hence tends to zero in the coefficient field.

The analytic $E_m$ are convex, by the finite-rectangle Smith construction in [the first-layer comparison](2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md). Between $A=m_H$ and $B=m_{H+1}$ they are bounded above by the chord between the bounds for these endpoints. Thus for $A\le m\le B$,
$$
 E_m\le (d\tau+b)((A+B)m-AB)+O_{p,L,d}(A\log(2A)),
 \qquad B=p A+O_{p,L,d}(1).
$$
Summing this inequality after division by $m^3$ over one such interval gives at most
$$
                    (d\tau+b)\,\frac{p-p^{-1}}2+O_{p,L,d}(\log(2A)/A).
$$
This is obtained by integrating $((1+v)x-v)/x^3$ over $1\le x\le v$, where $v=B/A$, and bounding the Riemann sum error by $O_p(1/A)$. Up to $X$ there are $(\log X)/\log p+O_{p,L,d}(1)$ complete intervals; the last partial interval is bounded by a full interval since the exponents are nonnegative. This proves (1). The support is finite at fixed $L$ independently of $m$, so the field-normalized sum of (1) bounds the same logarithmic average of $\log {\rm N}J_m(L)/([F:\mathbf Q]m^2)$. Its lower limit is at most that average upper bound, proving (2).

Mere nonvanishing in many angular classes need not give more Newton indices in one multiplicative interval. For example take $d=1$, $y=(\exp(\lambda t)-1)/\lambda$ and $\mu=\delta_0-2\delta_1+\delta_2$, away from $p=2,3$. The coefficient with $\ell=0,\bar u=1$ in (5) is a unit: modulo $p$ the relevant first moment is $-2+4=2$. All the $B_{\ell,\sigma}$ are integral: in (3) the two factors on this disk are $1/(1+\lambda v)$ and $\log(1+\lambda v)/(\lambda(1+\lambda v))$, both integral. Thus for each fixed $v_p(u)$ the largest weight is attained at $u=p^{v_p(u)}$; every other $u$ of that valuation is larger and has no larger coefficient factor. Many of the other residues give nonzero first moments, for instance whenever $2^\sigma\not\equiv1\bmod p$. Nevertheless this test has only the one geometric family of maximizing scales. This example concerns the Newton comparison and gives no lower bound on the true gaps between good matrix sizes obtained by other tests.
