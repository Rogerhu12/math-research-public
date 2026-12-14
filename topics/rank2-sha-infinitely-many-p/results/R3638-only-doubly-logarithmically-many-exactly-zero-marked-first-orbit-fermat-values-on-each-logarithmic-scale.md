# R3638 — Only $O((\log\log X)^2)$ inert primes up to $X$ can have a zero marked first-orbit Fermat value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-only-doubly-logarithmically-many-exactly-zero-marked-first-orbit-fermat-values-on-each-logarithmic-scale.md)。以下保留全部证明正文。

# Only $O((\log\log X)^2)$ inert primes up to $X$ can have a zero marked first-orbit Fermat value

Let $F_{19},F_{37}$ be the two original rank-two Fermat cubics. At a sufficiently large inert prime $p$ of $K=\mathbf Q(\sqrt{-3})$, let $\mathcal R_{q,p}(\rho^{-1})$ be the original Rubin quotient at the inverse horizontal character for $F_q$. Its rank-zero denominator is nonzero. Then
$$
 \#\{p\le X:\ p\equiv2\bmod3,\
            \mathcal R_{19,p}(\rho^{-1})\mathcal R_{37,p}(\rho^{-1})=0\}
                 \ \ll\ (1+\log\log X)^2.                            \tag{1}
$$
In fact every interval $[X,X^2]$ contains $O(1+\log\log X)$ such primes. For each fixed rational prime $r>3$, all sufficiently large exceptional primes satisfy $p=-1\bmod r$. More generally the latter assertion holds simultaneously for all prime divisors of each prescribed squarefree integer prime to six.

This improves the [density-one nonvanishing for the marked first orbit](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md). The additional input is the leading coefficient in every *low tame Fourier projection* at the chosen physical place. It is a fixed classical CM coefficient. Exact vanishing on one primitive label transfers over the Galois orbit. This last transfer concerns exact zeros and carries no assertion that the integral excess valuations at those labels are equal.

## Low coefficients at the actual first CM neighbors

Write $L=p+1$ and $\Delta=\mathcal O_{K,p}^\times/\mathbf Z_p^\times$ taken on its finite Teichmüller part, of order $L$. Use its character $\rho(\delta)=\delta/\bar\delta$ and the same unramified embedding, fine base coordinate $y$, and old level $N=3\cdot19\cdot37$ as in the first-orbit comparison. Scaling all old rows by fixed nonzero algebraic constants costs only finitely many primes. Put
$$
 a(y)=u(y^3),\qquad b_1(y)=yv(y^3),\qquad s_1=b_1/a,\qquad
 g_\alpha=b_1H_\alpha(y^3),
$$
where $u={}_2F_1(1/12,1/12;2/3;x)$, $v={}_2F_1(5/12,5/12;4/3;x)$. The bounded old sections $H_\alpha$ retain the old twists and frame. The coefficients $D_\alpha(h)$ of the [fixed full-level Fermat rows](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md) are characterized by the formal identities
$$
         aH_\alpha=\sum_{h\ge0}D_\alpha(h)s_1^{3h},\qquad
         g_\alpha=\sum_{h\ge0}D_\alpha(h)s_1^{3h+1}.                  \tag{2}
$$
At a genuine first neighbor $y_*$, $v_p(y_*)=1/L$ and $a(y_*)=0$. We shall use (2) only as a formal identity for coefficients of degree less than $L$.

The action on the integral base is by integral coordinate changes with tangent character $\rho$, and $s_1(\delta y)=\rho(\delta)s_1(y)$. Each action fixes zero, the point of the canonical full CM deformation. Over the unramified ring containing the old data put
$$
 t(y)=L^{-1}\sum_{\delta\in\Delta}\rho(\delta)^{-1}(\delta y).
$$
This is an integral parameter with linear coefficient one, invertible by integral power series. It has exact character $\rho$. Therefore in characteristic zero $s_1(y(t))/t$ is a formal series in $t^L$ with constant one. The coefficient of $t^k$ in $g_\alpha(y(t))$ for $k<L$ consequently equals $D_\alpha((k-1)/3)$ when $k\equiv1\bmod3$, and is zero at the remaining indices. Write $t_*=t(y_*)$, of valuation $1/L$, and
$$
 P_k g(y_*)=L^{-1}\sum_{\delta\in\Delta}\rho(\delta)^{-k}g(\delta y_*).
$$
For $1\le k<L$ with $k\equiv1\bmod3$, the precise leading-term comparison is
$$
                 t_*^{-k}P_k g_\alpha(y_*)
                         \equiv D_\alpha((k-1)/3)\pmod p.             \tag{3}
$$
Here the congruence means difference of valuation at least one.

We verify the precision on the closed first circle. For the coefficients $v_j=[x^j]v$ in $b_1$, the $p$-level in the Pochhammer quotient costs no denominator. For an incomplete block modulo $p$ its upper root in $12i+5$ is $(p-5)/12$ or $(7p-5)/12$, as $p\equiv5,11\bmod12$, and occurs before the lower root $(2p-4)/3$ in $3i+4$. The end of a complete block contributes equally upstairs and downstairs. At each higher power $p^e$ at most one denominator can be lost in the final incomplete block; at the factorial and the other lower progression full blocks cancel, and the factorial has no root in its incomplete block. Such a loss requires $3j+1\ge p^e$. Thus $v_j$ is integral if $3j+1<p^2$, and the deficit at larger indices is at most $\log_p(3j+1)$. These bounds also follow from the [first-strip Pochhammer estimates](../notes/2026-12-14-the-inert-denominators-of-the-original-fermat-coefficient-test-and-a-common-congruence-between-high-and-low-central-values.md). Multiplication by the fixed integral $H_\alpha(y^3)$ and composition with the integral inverse $y(t)$ preserve the coefficientwise bounds: an input index contributing in degree $i$ is at most $i$. In particular all coefficients of $g_\alpha(y(t))$ below degree $p^2$ are integral, and the coefficient of degree $i\ge p^2$ has valuation at least $-\log_p i$. The series converges at $t_*$.

Only degrees $i=k+jL$ survive the average in (3). Beyond the leading term, integral coefficients with $i<p^2$ contribute valuation at least $1$ after division by $t_*^k$. For $i\ge p^2$ the lower bound is $(i-k)/L-\log_p i>1$ at all sufficiently large $p$; the expression increases for $i\ge p^2$. This proves (3). In particular every unit on its right gives valuation exactly $k/L$ on its left before division. This proof takes no value of the meromorphic horizontal ratio at its pole. The common scalar in the identification with the first-neighbor Fourier table and its old marking is a $p$-unit as proved in the [integral first-orbit norm comparison](../notes/2026-12-14-the-integral-galois-norm-of-the-first-cm-orbit-bounds-the-marked-inverse-rubin-valuation-by-one-quarter-of-the-totient.md).

## From the primitive orbit to fixed nonzero integers

For $\alpha=\nu_q$, the marked inverse-weight value is zero exactly when $P_1g_\alpha(y_*)=0$. For every $1\le k<L$ with $(k,L)=1$ and $k\equiv1\bmod3$, this implies $P_k g_\alpha(y_*)=0$. We recall why the *whole* such set is permitted. The line values before Fourier projection belong to the original CM division field with the fixed old frame. A Galois automorphism over $K$ acts on the $p$-division lines by a common multiplication and acts on the old test by its scalar CM eigencharacter. Its action on $\mu_L$ may be prescribed to be the $k$th power since $K\subset\mathbf Q(\mu_L)$ and $k\equiv1\bmod3$. This gives the $k$-labeled Fourier sum times a nonzero old scalar and a root of unity from permuting the lines. This is the exact scalar-action formula (3) of the integral norm comparison and does not require that the automorphism fix the selected place above $p$. The first-orbit differential normalization uses the component $b_1$, not $a$. The common old Euler deletions concern only the fixed primes. Accordingly an exceptional prime for the $q$ row satisfies
$$
      p\mid D_{\nu_q}((k-1)/3)
       \quad\text{in the chosen local ring whenever }
         1\le k<L,\quad(k,L)=1,\quad k\equiv1\bmod3.                 \tag{4}
$$

At $k\equiv1\bmod6$ put $h=(k-1)/3$ and $m=3h=k-1$. The complex number $D_{\nu_q}(h)$ is a nonzero scaling of the fixed primitive old central value $L_K(D^{2m+1}\nu_q,m+1)$ times its prescribed deleted Euler factors. The identity follows from the fixed Cayley Taylor table. For every sufficiently large such $k$ the primitive value is nonzero by the [Greenberg comparison at all sufficiently large sixfold weights](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md). A deleted unramified linear Euler factor at the primitive center has reciprocal root of absolute value $1/\sqrt{N\mathfrak l}<1$, so these deletions introduce no complex zeros. The two fixed original rows are both covered.

Here are uniform heights at the classical indices. There are one fixed number field $F$, an integer $C_0>0$, and positive integers $b_h$ with $\log b_h\ll(h+1)\log(h+2)$ such that both $b_hD_{\nu_q}(h)$ belong to $\mathcal O_F$ and
$$
 \log^+\left|N_{F/\mathbf Q}\big(b_hD_{\nu_q}(h)\big)\right|
                    \ll (h+1)\log(h+2).                               \tag{5}
$$
In detail, the fixed change of variables in the full table gives
$$
 D_\alpha(h)=[x^h]\frac{A_\alpha(x)}{v(x)}
                         \left(\frac{u(x)}{v(x)}\right)^{3h},
       \qquad A_\alpha=(1-x)^{-1/2}H_\alpha .
$$
For each complex embedding choose a fixed small circle on which $v$ is nonvanishing and all these germs are holomorphic. Cauchy's estimate gives $|D_\alpha(h)|\le C^{h+1}$, uniformly over the finitely many embeddings. The fixed algebraic coefficients of $A_\alpha$ have denominators cleared coefficientwise by $C_0^{i+1}$ in degree $i$ by Eisenstein's theorem on algebraic power series, or by the smooth fixed modular chart. In each degree $i\ge1$ the Pochhammer coefficients of $u,v$ have denominators dividing $C_0^i((4i)!)^2$: the factorial and the integer lower progression with largest term at most $3i+1$ both divide $(4i)!$, and the remaining fixed bases give powers of $C_0$. Expand $v^{-3h-1}$ by the integral negative binomial formula about its constant one. In a monomial of total degree at most $h$ the product of all the factorials $(4i)!$ divides $(4h)!$ by the multinomial formula. Thus $b_h=C_0^{h+1}((4h)!)^2$ suffices after increasing $C_0$ once. This proves (5). In particular, at every sufficiently large $k\equiv1\bmod6$ there is a fixed nonzero positive rational integer
$$
 M_k=\prod_{q=19,37}\left|N_{F/\mathbf Q}\big(b_h D_{\nu_q}(h)\big)\right|,
 \qquad \log M_k\ll k\log(2k).                                        \tag{6}
$$
An exceptional prime for either row satisfying the conditions on $k$ in (4) divides $M_k$. This implication only uses integrality and the field norm. No archimedean estimate is substituted for a reduced numerator.

## Counting the exceptional study primes

First take any fixed prime $r>3$ and choose $k=r^{2j}$ beyond the common nonvanishing threshold. Then $k\equiv1\bmod6$. For every sufficiently large $p$ with $r\nmid p+1$, this $k$ belongs to the primitive orbit and $p$ does not divide the fixed nonzero $M_k$. This proves the asserted individual congruence condition.

For (1), fix large $X$ and put $Y=C_1\log X$ with a sufficiently large fixed $C_1$. Use the primes $k\in[Y,2Y]$ congruent to $1\bmod6$. Their number is asymptotic to $Y/(2\log Y)$ by the prime number theorem in this fixed progression. For $p\in[X,X^2]$, at most $\log(X^2+1)/\log Y$ of them can divide $p+1$, by multiplying distinct divisors. For $C_1$ large this leaves a fixed positive proportion of the entire set, uniformly for every $p$. Also $2Y<p+1$ and all the $M_k$ in this interval are nonzero for $X$ sufficiently large. Thus each exceptional $p$ in $[X,X^2]$ gives $\gg Y/\log Y$ pairs $(p,k)$ with $p\mid M_k$. For a fixed $k$ there are at most $\log M_k/\log X\ll\log\log X$ primes $p\ge X$ dividing $M_k$, by (6). Counting pairs gives $O(1+\log\log X)$ exceptional primes in the interval. Cover the range up to $X$ by intervals $[\exp(2^j),\exp(2^{j+1})]$. Their individual bounds are $O(1+j)$, proving (1).

The [single rational extreme period](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md) gives a separate congruence modulo $p^2$ for the marked square root. If (3) is a unit at a conjugate label, that gives an exact nonzero marked value by Galois symmetry. Its marked valuation can still exceed the threshold for finiteness of the usual primary group.
