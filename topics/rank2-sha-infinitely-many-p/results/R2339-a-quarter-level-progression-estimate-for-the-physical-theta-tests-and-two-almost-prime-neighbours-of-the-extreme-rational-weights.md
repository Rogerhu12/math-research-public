# R2339 — A quarter-level progression estimate for the physical theta tests and two almost-prime neighbours of the extreme rational weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md)。以下保留全部证明正文。

# A quarter-level progression estimate for the physical theta tests and two almost-prime neighbours of the extreme rational weights

Let $b_{c,n}=|u_{c,n}|^2/(n!a^n)$ be the physical energy for $c=225,5625$ in degree $90$, and let $q_n=u_{225,n}/u_{5625,n}$. For each $0<\vartheta<1/4$ there are $h,\gamma>0$ with the following property. Let $T(n)$ be any finite Fourier polynomial in the CM rotations $\eta_\ell^n=(\pi_\ell/\bar\pi_\ell)^n$. Suppose the sum of its absolute Fourier coefficients and the primitive bottom height of each of its frequencies are at most $\exp(h\sqrt{\log X})$. Put
$$
 A_c=\sum_{X<n\le2X} b_{c,n}T(n),\qquad
 A_c(d,b)=\sum_{\substack{X<n\le2X\\n\equiv b\bmod d}} b_{c,n}T(n).
$$
Then
$$
 \sum_{d\le X^\vartheta}\tau(d)^2
  \max_{b\bmod d}\left|A_c(d,b)-
       {\bf1}_{(d,6)\mid b}\frac{(d,6)}d A_c\right|
                         \ll_{C,V,\vartheta} X e^{-\gamma\sqrt{\log X}}. \tag{1}
$$
Here $\tau(d)$ is the divisor count. No positivity of the polynomial is needed for (1).

There is an absolute $\kappa>0$ such that, for each fixed $A>0$ and all large $X$, there exist $n_+,n_-\in(X,2X]$ divisible by six with
$$
 |q_{n_+}|>(\log X)^A,\qquad |q_{n_-}|<(\log X)^{-A},
 \qquad P^-\big((n_\pm-1)(n_\pm+1)\big)>X^\kappa .                  \tag{2}
$$
In particular each of the four neighbours has boundedly many prime factors counted with multiplicity. The same conclusion holds on a fixed six-divisible native progression after removing the forced factors at primes of its modulus, as specified below. The physical prime phases, the target-reference separation and the positive polynomial tests are those of [the physical eigencharacter calculation](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md).

## A determinant estimate for the two distinct sets of rational directions

The bottom rows of [the original cusp calculation](../notes/2026-12-12-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md) give directions $\eta_v=v/\bar v$ of height $q_v=|v|$, where $v=h+c\tau_*$ is primitive, $\tau_*=i/(2d_0\sqrt3)$ and $d_0=90$. Distinct directions of height $O(Q)$ have circle separation $\gg Q^{-2}$. The rational rotation parameters $x=a/d$ in lowest terms with $D\le d<2D$ have separation $\gg D^{-2}$ modulo one.

Fix a CM rotation $\eta$ of height at most $H$ (enlarge $H$ by a fixed constant to make it at least one). For $Q\le q_v<2Q$ the quotient $\eta_v/\eta$ has height $O(HQ)$: use a fixed integer multiple of $v\bar u$ if $u$ represents $\eta$. In finitely many bounded charts for the cusp line the Cayley image of $e^{2\pi i x}$ is a real function $f(x)$ given by $-y_*\cot(\pi x)$ or its negative reciprocal, $y_*=\operatorname{Im}\tau_*$. The Cayley images of $\eta_v/\eta$ are rationals $y$ of height at most $B\ll HQ$ in these charts. Passing from circle distance to $|y-f(x)|$ costs a fixed factor.

Let $N(D,Q,U)$ count pairs of reduced $x$ and primitive $v$ as above within angular distance $U$ between $e^{2\pi i x}$ and $\eta_v/\eta$, measuring distance modulo one. For $0<U\le1$ the two separate spacing bounds give
$$
 N(D,Q,U)\ll D^2 Q^2 U+\min(D^2,Q^2).                               \tag{3}
$$
For $U\le c(DB)^{-2}$, with an absolute sufficiently small $c$ and $B\asymp HQ$ enlarged if needed, we have in addition
$$
 N(D,Q,U)\ll (DB)^{2/3}(1+D^2 U^{1/3}).                             \tag{4}
$$

Here are details. Partition each compact chart into intervals of length at most $L=c_1(DB)^{-2/3}$ with $c_1$ fixed and small. Evaluate the four columns $1,x,y,xy$ at any four admissible pairs in one interval. Each row becomes integral on multiplication by an integer at most $O(DB)$, so a nonzero determinant has magnitude $\gg(DB)^{-4}$. The determinant on the exact graph is $O(L^6)$ by the Vandermonde bound with divided differences of the four smooth functions. Its change after perturbing each $y$ by $O(U)$ is $O(UL^3+U^2 L^2)$. Indeed a term with one perturbed row has three unchanged graph rows, whose alternating product is $O(L^3)$ by subtracting their common zeroth and first Taylor terms or by divided differences of orders zero, one and two. With two perturbed rows their last two columns have determinant $O(U^2L)$, while the first two columns of the other rows have determinant $O(L)$. Three perturbed rows give zero. With the chosen $L$, and $U\le c(DB)^{-2}$, the determinant is smaller than its nonzero lower bound. All pairs in the interval therefore satisfy a single nonzero real bilinear equation. This is also true for fewer than four pairs.

Normalize its coefficient vector to have maximum norm one. On the exact graph its expression is $G(x)=a+bx+(c'+d'x)f(x)$. The Wronskian of $1,x,f,xf$ is $3(f'')^2-2f'f'''$, which is $-2(f')^2$ times the Schwarzian of $f$. This Schwarzian is $2\pi^2$ for each of the tangent and cotangent charts, and $f'$ is bounded away from zero there. Compactness and uniform fourth-derivative bounds thus give a partition into $O(1)$ intervals (uniformly over all coefficient vectors) on each of which some $|G^{(j)}|$, $0\le j\le3$, is bounded below by a positive constant. One can obtain this partition by a sufficiently fine fixed mesh, choosing the derivative at each mesh center. Consequently $\{|G|\ll U\}$ is contained in $O(1)$ intervals of length $O(U^{1/3})$. For $j\ge1$, Rolle's theorem bounds the number of components of the sublevel set using the equations $G=\pm C U$, and equally spaced divided differences in an interval where $|G|\le CU$ bound its length by $O(U^{1/j})$. The case $j=0$ is empty for small $U$. The rational $x$'s have spacing $\gg D^{-2}$. For any one $x$ there is at most a bounded number of possible $y$ since their spacing is $\gg B^{-2}$ and $U\ll B^{-2}$. Multiplication by the number of intervals of length $L$ proves (4).

## Absolute errors averaged over rational angles

Write $E(\omega;X)=\sum_{n\le X}b_{c,n}\omega^n$ and $r=e^{-1/X}$. For a non-CM point $\omega=e^{2\pi i x}\eta$ we need its whole twisted sum, with no main term. The cusp expansions at finite radius give the following direct pointwise majorant:
$$
 |E(\omega;X)|\ll_C \sqrt X\log(2X)
  +\log(2X)\sum_{q_v\ll\sqrt X}
       \frac{1}{q_v\big(X^{-1}+\|\arg(\eta_v/\omega)/(2\pi)\|\big)} . \tag{5}
$$
Indeed on $|w|=r$ the generating series is $O_C(\sqrt X)$ plus individual cusp poles on disjoint cusp arcs, with residue $O_C(1/q_v)$. Cauchy's coefficient formula for the prefix includes a second factor bounded by a constant times $(X^{-1}+\|\theta\|)^{-1}$. Integrating the product of the two pole bounds even over the whole circle costs $O(\log(2X)/(X^{-1}+\|x_1-x_2\|))$ at center separation $\|x_1-x_2\|$: in each of the two regions at least one denominator is at least half this separation plus a constant times $1/X$. This proves (5).

We bound (5) over all reduced $x=a/d$, $D\le d<2D$, with $e^{2\pi i x}\notin\mu_6$, dividing the sum by $D$. Group the cusp lengths dyadically at $Q\ll\sqrt X$ and angular distances dyadically at $X^{-1}\le U\ll1$, putting smaller distances in the first group. Apart from powers of $\log(2X)$, the contribution per pair of blocks is at most
$$
                            \frac{N(D,Q,U)}{DQU}.                    \tag{6}
$$
All fixed powers of logarithms in the following bounds are harmless.

First consider $e^{s_0\sqrt{\log X}}\le D\le X^\vartheta$, with fixed small $s_0>0$. We take $H\le e^{h\sqrt{\log X}}$ with $h/s_0$ small enough below. By (3), (6) is
$$
           O\big(DQ+U^{-1}\min(D/Q,Q/D)\big).
$$
Here $DQ\ll X^{1/2+\vartheta}$. Fix a sufficiently small $\varepsilon>0$, in terms of $\vartheta$. Outside $D^{1-\varepsilon}\le Q\le D^{1+\varepsilon}$ the other term is at most $X D^{-\varepsilon}$. Inside this range arrange $H\ll D^\varepsilon$. If $U> c(DB)^{-2}$ then $U^{-1}\ll D^{4+4\varepsilon}$, a fixed power smaller than $X$ on taking $\varepsilon$ sufficiently small. For the remaining blocks (4) bounds (6) by
$$
 \ll H^{2/3}(DQ)^{-1/3}
                  \big(U^{-1}+D^2 U^{-2/3}\big).
$$
The first term is $\ll XD^{-2/3+\varepsilon}$, while the second is $\ll X^{2/3}D^{4/3+\varepsilon}$, again a fixed power smaller than $X$ because $\vartheta<1/4$. Thus in this range the reduced-angle mean divided by $D$ is at most $O(X D^{-\varepsilon'}+X^{1-\varepsilon'})$ up to powers of logarithms, for some $\varepsilon'>0$ depending on $\vartheta$. The initial $O(D\sqrt X\log X)$ in (5) also fits this estimate.

For $D\le e^{s_0\sqrt{\log X}}$ use the two-logarithm separation from [the finite Fock Gram theorem](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md). For each $x$ in question and $Q\le Q_0=\exp(b_0\sqrt{\log X})$,
$$
 \|x-\arg(\eta_v/\eta)/(2\pi)\|
     \gg \exp[-C(1+\log(Q_0H))\log(2D+2)] .
$$
Indeed $\eta_v/\eta$ is in the fixed quadratic field with logarithmic height $O(1+\log(Q_0H))$. For a nontorsion point apply the complex linear-forms bound to $d\log(\eta_v/\eta)-2k\log(-1)$ with the nearest integer $k$; its nonvanishing and $|z^d-1|\le d|z-e^{2\pi i x}|$ yield the bound. If the point is torsion, it is a sixth root and its distance from the reduced direction is $\gg1/D$. Choose, for example, $b_0=4s_0$ and then $s_0,h$ sufficiently small. The lower bound is $\gg X^{-1/4}$. In (5) the total contribution at $Q\le Q_0$ to a single angle is then $\ll X^{1/4}Q_0\log(2X)$. For $Q>Q_0$ the cusp separation $\gg Q^{-2}$ bounds the contribution from each length block by $O((X/Q+Q\log(2X))\log(2X))$, by ordering distances from that angle. Summing and then multiplying by $O(D)$ for the reduced-angle mean proves a bound $O(X\exp(-2s_0\sqrt{\log X}))$ after slightly decreasing the saved exponent if necessary.

To recover (1), Fourier-expand the residue condition modulo $d$. The roots that belong to $\mu_6$ contribute exactly the displayed main term because $b_{c,n}$ is supported on six-divisible weights. For the others group roots by their reduced denominators $d'\mid d$. Using $\tau(d'k)^2\le\tau(d')^2\tau(k)^2$ and $\sum_{k\le Y}\tau(k)^2/k\ll\log^4(2Y)$ costs a fixed logarithm and a factor $\tau(d')^2$. The latter is $D^{o(1)}$ on the block $d'\asymp D$; the stated logarithmic bound follows, for instance, from $\tau(k)^2\le\tau_4(k)$ on prime powers and multiplicativity. Apply the preceding bounds at both endpoints of the dyadic weight interval. Summing over the Fourier support of $T$ costs at most $e^{h\sqrt{\log X}}$. Choosing $h$ small relative to the savings in the two ranges proves (1).

## The genuine rational quotient after sieving both neighbours

Use the positive block test $T$ of the physical eigencharacter calculation, with its top prime cutoff $Y=\exp(h_1\sqrt{\log X})$ in place of $X^\Delta$. For each fixed real $t$ choose $h_1>0$ sufficiently small. The degree budget $L_j=L_0+j$, the independent block estimates and the two norm bounds on the polynomial are exactly those of [the logarithmic moment bounds](../notes/2026-12-12-finite-order-split-prime-phases-and-logarithmic-moment-bounds-for-the-original-theta-energy.md): $\sum_j L_j\log P_j\ll\log Y$ and the remaining coefficient factor is $\exp(O((\log\log X)^2))$. Thus both norms in (1) are at most $\exp(h\sqrt{\log X})$. We have
$$
 A_{225}/A_{5625}\asymp_{C,V,t}\exp(t S(Y)),\qquad
 S(Y)=\tfrac12\log\log X+O(1),
$$
and both $A_c/X$ lie between fixed powers of $\log X$. These statements also hold on any fixed compatible progression, up to its fixed density factor.

For the sieve use squarefree $d$ prime to six. The residue classes with $d\mid(n-1)(n+1)$ number $2^{\omega(d)}$. Their weighted sum has main term $A_c\,2^{\omega(d)}/d$ and total remainder in absolute value summed to $X^\vartheta$ is $O(Xe^{-\gamma\sqrt{\log X}})$ by (1). Sieve the primes $5\le p\le z=X^\kappa$. The multiplicative density $g(p)=2/p$ has dimension two, with $V(z)=\prod_{5\le p\le z}(1-2/p)\asymp(\log z)^{-2}$ and the standard dimension bound for partial products from Mertens' theorem. Use upper and lower beta-sieve weights of level $X^\vartheta$ and $s=\vartheta/\kappa$ fixed sufficiently large that their respective model sums are bounded above and below by positive multiples of $V(z)$. The weights have modulus at most one. This is the fundamental lemma in Friedlander and Iwaniec, *Opera de Cribro*, Lemma 6.11, also stated with the dimension condition and bounded weights in [Kurlberg, Lester and Rosenzweig, Theorem 2.2](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/superscars-for-arithmetic-point-scatters-ii/3CCB969E058792C1803466AE0EF29136). Positivity of $b_{c,n}T(n)$ allows both bounds. The summed remainder is negligible compared to $A_cV(z)$. Each physical weighted sum on the sifted set is therefore bounded above and below by fixed positive multiples of $A_cV(z)$. On taking their ratio the common sieve density cancels. Taking $t>4A$ or $t<-4A$ proves the two inequalities in (2), since the reference is nonzero at every sufficiently large six-divisible weight. Primes two and three divide neither neighbour.

On a fixed six-divisible progression $b\bmod M$ sieve primes outside $6M$ and apply (1) at moduli $Md$ by the Chinese remainder theorem, slightly lowering $\vartheta$ to absorb $M$. The main term uses the density of the progression and the same independent local sieve densities. If factors at primes dividing $M$ are forced, pick a positive representative $b_0>1$ on the row and refine $M$ at those primes so that $v_p(n-1)$ and $v_p(n+1)$ stay equal to the valuations at $b_0$. This preserves the original row and introduces no new prime divisors in the modulus. Hence each neighbour has only its fixed old part and at most $O_\kappa(1)$ other prime factors. In (2) a large prime factor of a neighbour need not have $p-\chi_{-3}(p)\mid n$; additional selection is necessary to address the principal interpolation at that prime.
