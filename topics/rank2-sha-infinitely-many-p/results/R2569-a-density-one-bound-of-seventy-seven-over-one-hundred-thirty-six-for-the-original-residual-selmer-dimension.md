# R2569 — A density-one bound of seventy-seven over one hundred thirty-six for the original residual Selmer dimension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-density-one-bound-of-seventy-seven-over-one-hundred-thirty-six-for-the-original-residual-selmer-dimension.md)。以下保留全部证明正文。

# A density-one bound of seventy-seven over one hundred thirty-six for the original residual Selmer dimension

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $s_r=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. For every $\eta>0$,
$$
                s_r\le(77/136+\eta)(r-1)                            \tag{1}
$$
for a relative density-one set of rational primes $r$, including density one within each decomposition type. This concerns the original curve. The [strict quarter bound](../notes/2026-12-12-a-strict-quarter-bound-with-a-square-root-gap-for-the-actual-one-sided-period-and-the-original-selmer-dimension.md) on a positive lower logarithmic density set remains stronger there.

For split study primes the [ordinary rational-block bound](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md) already gives the stronger bound $1+(1/2+o(1))\varphi(r-1)$ for $s_r$, even without a density exception. The new scope here is the inert case and the control of the actual one-sided period orders for both types.

More precisely fix $32/17<A<2$, $X=R^A$. For all but $o(R/\log R)$ primes $R<r\le2R$ there are $\gg_A X/(R\log R)$ split primes $X<q\le2X$, $6r\mid q-1$, for which the following holds at **both** primes $(\lambda)$ over $q$. Let $d$ be the genuine one-sided marking of $E$ with just the new Euler at $\lambda$ removed. For every nontrivial character $\theta$ on the order-$r$ quotient and every place over $r$,
$$
         s_r\le u:=v_{\zeta_r-1}\theta(d)
             \le\left(\frac{4A-3}{8}+o_A(1)\right)(r-1).            \tag{2}
$$
In particular the actual first nonzero binomial moment modulo $r$ is in this range. Taking $A$ sufficiently close to $32/17$ gives (1), and the dyadic statement implies the density assertion by summing intervals.

## Ensuring nonzero one-sided orbits in the density-one range

Use the [density-one choice of auxiliaries](../notes/2026-12-12-the-full-original-prime-selmer-group-as-the-polarization-kernel-on-a-finite-usual-tate-shafarevich-group-at-density-one-primes.md), in particular [Fouvry, Lemma 7](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf) with fixed residue one and moduli $6r$. This gives the stated supply of primes before exclusions. Here we require nonvanishing for the one-sided marking, so we use its own connected Taylor coefficients.

Specifically write $F_\lambda=F_{C,\lambda}$ in (5) of [the tame reconstruction](../notes/2026-12-10-the-tame-fourier-reconstruction-and-the-fixed-index-columns-of-the-one-sided-integral-orbit.md), with $C=225$. Then $\lambda d_g=F_\lambda([g]Z_\lambda)$, with $F_\lambda$ from a fixed finite list of rational functions over a fixed number field. Each is regular at zero with value zero. For every positive multiple $j$ of six,
$$
                  b_{\lambda,j}=[z^j]F_\lambda(\exp_E z)\ne0.          \tag{3}
$$
In fact the zeta addition formula replaces the sum in (5) by the old sum of translates of $E_1^*$, since the common zeta term has coefficient zero. The unit average leaves degree $j$ unchanged. At $j\ge6$ the linear correction in $E_1^*$ contributes nothing, and the differentiated lattice sum converges absolutely. Replacing the label $b\lambda^{-1}\bmod 90$ by $a$ changes the character by the fixed nonzero factor $\bar\epsilon_E(\lambda)$. Apart from nonzero scalars the coefficient is therefore
$$
           \sum_{(w,90)=1,\ w\in\mathcal O_K}
                          \frac{\bar\epsilon_E(w)}{w^{j+1}} .
$$
The summand is unchanged by the six units, using $\epsilon_E(v)=v^{-1}$ there. After division by six this is an absolutely convergent ideal Euler product with nonvanishing factors, proving (3).

The logarithmic heights of these coefficients are $O(j\log(2j))$. To see this directly, on a fixed affine neighborhood of zero take a finitely generated coordinate algebra including the functions in the list and write the invariant derivation on its generators by fixed polynomials. The $j$-fold derivative is represented by a polynomial of degree $O(j+1)$ and coefficient sum at most $C_1^{j+1}j!$ at each embedding, with denominators dividing a fixed exponential. These assertions follow by applying the product rule to each monomial. Evaluate at zero and divide by $j!$. Hence outside fixed primes the product of the nonzero numerator norms for all list entries and $j\le 2X/R$ has logarithm $O((X/R)^2\log X)$.

Put $m=(q-1)/r$. At most $O((X/R)^2)$ candidate $q$ are lost by requiring that $b_{\lambda,m}$ be a unit at every place over $q$ for all relevant list entries. The denominators just bounded are units since $m<q$ and $q$ is large. Each $q$ belongs to at most one such $r$ as $R^2>2X$. Thus at most $O_A((X/R)\log R)=o(R/\log R)$ indices lose half their guaranteed supply. At a remaining $q$ take the order-$r$ character whose pullback in the Teichmüller coordinate of the tame reconstruction is $g\mapsto[g]^{-m}$, where brackets now mean Teichmüller lift. The parameter $U$ there satisfies $U([g]Z_\lambda)=[g]U(Z_\lambda)$, $v_\lambda U(Z_\lambda)=1/(q-1)$, and agrees with $z$ through degree $q-1$. Summing $\lambda d_g$ with this character selects exactly the degrees $m\bmod(q-1)$, with first coefficient $(q-1)b_{\lambda,m}/6$ a unit. Higher terms are integral in the $U$-coordinate and have strictly larger valuation. Thus this character gives nonzero evaluation. The coefficients lie in the compositum of a fixed field and the $\lambda$-torsion field, unramified at $r$ by good reduction. Total ramification of $\mathbf Q_r(\zeta_r)$ gives nonvanishing throughout the nontrivial orbit.

## A second moment using up to three oriented products

We claim, uniformly for each pair here, even without (3),
$$
       \frac1{r-1}\sum_{\theta\ne1}
                |L_K(\bar\psi_E\theta,1)|^2
               \ll_{A,\nu} X^\nu m^{3/4} X^{-1/4}                 \tag{4}
$$
for every $\nu>0$. Here $m\asymp X^{1-1/A}$, so $X^{3/7}<m<\sqrt X$ for large $X$.

Use the approximate functional equation for the absolute square as in the [one-sided calculation](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md). Both sums have norm-product length scale $cq$, opposite character arguments and weights bounded with arbitrary power decay. The root numbers in the absolute square multiply to one. Formally inserting the trivial character in both finite-weight averages costs $O(X^{1/2+o(1)}/r)$ by the absolute coefficient bound. Orthogonality imposes $a/b\bmod\lambda\in H$ on coprime ideal generators after removing their common factor, with $H\subset\mathbf F_q^\times$ of order $m$. Units lie in $H$. The common factor costs $O(\log(2X))$ times $1/|ab|$ upon truncation to $|ab|\le X^{1/2+\xi}$ for arbitrarily small fixed $\xi>0$. The tail is $O(X^{-10})$ using sufficiently rapid decay.

In a dyadic rectangle $|a|\asymp U$, $|b|\asymp V$, let $Y=UV$, and let $N$ count such coprime ordered pairs. For $k=1,2,3$,
$$
                 N^k\ll_\nu X^\nu m(1+Y^{2k}/X).                   \tag{5}
$$
Here and below a small exponent can be made arbitrarily small at each use. To prove this, independently assign each possible **prime ideal** to the numerator or denominator with equal probabilities. A coprime pair survives with probability $2^{-\omega((ab))}\gg_\nu X^{-\nu}$. Retain a choice with at least this proportion of pairs. As in the [oriented product argument](../notes/2026-12-12-simultaneous-nonvanishing-at-every-large-composite-angular-order-by-oriented-products.md), all $k$-fold products remain coprime and the multiplicity of a product is $X^{o(1)}$ by the ideal divisor bound and the finite units. For any one of the $m$ residue slopes, distinct resulting slopes $a'/b'$ are separated by $\gg\sqrt X/V^{2k}$, since their cross differences are nonzero multiples of $\lambda$. They lie in a disk of radius $O((U/V)^k)$, so their count is $O(1+Y^{2k}/X)$. Coprimality gives bounded multiplicity for each exact slope. This proves (5).

Combining (5) with $N\ll Y^2$ gives
$$
 \frac{N}{Y}\ll X^{o(1)+2\xi}
       \left(m^{1/6}+m^{5/12}X^{-1/6}+m^{3/4}X^{-1/4}\right).
$$
Indeed take the minimum of $Y$, $m^{1/3}/Y+m^{1/3}Y/X^{1/3}$, $m^{1/2}/Y+m^{1/2}Y/X^{1/2}$ and $m/Y$ after allowing the $X^{2\xi}$ loss in the last. Pair the growing term of each successive bound with the decreasing term of the next, using their geometric mean. Explicitly use $\min(a,b+c)\le\min(a,b)+c$ followed by truncation at the next bound. The first two terms displayed are dominated by the third since $m\ge X^{3/7}$. Taking $\xi$ sufficiently small and summing the rectangles proves (4).

## Taking the actual integral norm

Use the self-correlation $S=\lambda d^\iota d$ projected onto the order-$r$ quotient. Its coefficients lie on one of finitely many rational lines in $K$ with bounded denominators, as proved in the last section of the one-sided calculation. This uses $F_\lambda(0)=0$ for integrality at $\lambda$ and the primitive functional equation for the line. Thus a scalar from a fixed finite list makes the polynomial rational integral. By the unramified coefficient argument above its value at $\zeta_r$ has valuation $2u$ for the uniformizer $\zeta_r-1$, at any chosen place over $r$. Inversion of the character preserves this valuation and the scaling is a unit.

The norm to $\mathbf Q$ of the scaled value is a nonzero integer divisible by $r^{2u}$. The geometric mean of its $r-1$ conjugate absolute values is at most
$$
     O_E(\sqrt q)\frac1{r-1}\sum_{\theta\ne1}|L_K(\bar\psi_E\theta,1)|^2
                     \le X^{1/4+o(1)}m^{3/4}
                     = R^{A-3/4+o(1)}
$$
by the actual period evaluations, Cauchy and (4). The $o(1)$ on the right absorbs fixed factors. Therefore $2u\le(A-3/4+o(1))(r-1)$. The lower bound $s_r\le u$ is the [integral determinant comparison](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) as in the strict quarter bound. Indeed $q$ is regular since an eigenvalue one modulo $r$ at determinant one would make CM Frobenius the identity, forcing $r^2\mid\#E(\mathbf F_q)$ against Hasse. The residual square presentation has corank $s_r$ over the CM residue field, so its determinant specializes into $(\zeta_r-1)^{s_r}$. Finally $u<r-1$ identifies it with the first nonzero binomial moment by unramifiedness. This proves (2). Reaching $s_r=2$ infinitely often or controlling the two-dimensional characteristic-zero specialization beyond the residual dimension remains open.
