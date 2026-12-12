# A three-halves pole threshold for the residual rank of the actual contacts

Let $J=j(E)=A/B$ in lowest terms with $B>1$ for a non-CM elliptic curve over $\mathbf Q$ and let $p$ be an actual exceptional prime tending to infinity. Put $H=h(J)$ and let $K$ be the actual Cartan field. Denote by $\mathcal V$ the rational places consisting of infinity and the primes of $B$. Use the probability weights
$$
        w_v=\frac{\log^+ |J|_v}{H},\qquad W(T)=\sum_{v\in T} w_v .
$$

From the [integral rank theorem](R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) take any $m=p^{1/2+o(1)}$ independent members of the specified family of vertical points $S_i=[2]f'(D_i)$. Each lies on its rational twist $E^{\delta_i}(\mathbf Q)$, where $\delta_i=\tau_i\rho_i\varepsilon$ is the product of the Torelli, contact and Cartan characters. Independence and the rank $d$ of their reductions modulo $p$ are both measured in the direct sum over the **distinct** characters. In particular $d$ uses the quotient of the ambient groups, allowing division of combinations of the given points by $p$.

**Theorem (proved).** Along any such sequence with $d=o(m)$, uniformly in $T\subseteq\mathcal V$,
$$
 W(T)\le p^{-1+o(1)}\sqrt{(d+1)(d+1+|T|)},\qquad
 \sum_{q\mid B,\ q\ {\rm inert\ in}\ K}w_q
                   \le (d+1)p^{-1+o(1)}.                         \tag{1}
$$
In particular, apart from a vanishing proportion of the height, the mass is on split finite poles. Every set carrying a fixed positive proportion has cardinality at least $p^{2-o(1)}/(d+1)$. Thus, for fixed $\epsilon>0$, if $\omega(B)\le p^{3/2-\epsilon}$ then $d\gg_\epsilon m$, giving $p^{1/2-o(1)}$ independent residual contact classes. The same applies if just a fixed positive fraction of the height is on at most $p^{3/2-\epsilon}$ rational places, with the constant also depending on this fraction. There is no bound assumed on the number of twists.

## 1. Moments of the local height kernel

Let $F$ be any number field and $P_1,\ldots,P_N$ distinct points of $E(F)$ with
$\widehat h(P_i-P_j)\le \Delta H$ for all $i,j$. For $u$ above $v\in\mathcal V$ put $a_u=[F_u:\mathbf Q_v] w_v/[F:\mathbf Q]$. Let $x_u$ be the additive circle coordinate on the elliptic curve, using the normalized valuation in the Tate uniformization after splitting at a pole and the normalized imaginary coordinate at infinity. We fix one choice over each completion. For $P\in E(F)$ put
$$
   C(P)=\sum_u a_u\,6B_2(x_u(P)),\qquad
   B_2(y)=\{y\}^2-\{y\}+1/6.
$$
Then $C(0)=1$ and
$$
             C(P_i-P_j)\le \eta=C_0(\Delta+H^{-1})\quad(i\ne j)
$$
for an absolute constant $C_0$, by the local height lower bounds in [the simultaneous contact argument, §1](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md). The total archimedean error is absolute also for varying $F$.

Write $\mathbf E$ for the uniform average over all ordered pairs $(i,j)$, including equal indices, and $Z=C(P_i-P_j)$. Every positive integer moment $\mathbf E Z^b$ is nonnegative. Indeed the periodic function $6B_2$ has absolutely convergent Fourier series with coefficient $3/(\pi^2 n^2)$ at $n\ne0$ and zero constant term. The series of $C^b$ therefore has nonnegative coefficients. Each frequency evaluated on the differences has average equal to a squared absolute value. In particular, for every integer $k\ge1$,
$$
  \mathbf E |Z|^{2k+1}\le 2\mathbf E(Z_+)^{2k+1}
           \le 2(\eta^{2k+1}+N^{-1}).                            \tag{2}
$$
This uses the odd moment because there is only an upper bound on $Z$ off the diagonal.

Choose any $t\ge1$ of the places $u$, of total weight $W$. In the expansion of $C^k$ retain just the positive first frequencies from those places at each of the $k$ steps. The resulting coefficients have sum $(3W/\pi^2)^k$ and at most $\binom{t+k-1}{k}$ different formal frequencies, by counting multisets. In $C^{2k}$ pair them with their negatives from the other $k$ factors. These contributions to the constant term survive averaging, and all other averaged contributions are nonnegative. Consequently
$$
 \frac{(3W/\pi^2)^{2k}}{\binom{t+k-1}{k}}
       \le\mathbf E Z^{2k}
       \le \big(2(\eta^{2k+1}+N^{-1})\big)^{2k/(2k+1)} .
$$
The first inequality uses Cauchy–Schwarz, the second uses (2). No independence of the coordinate homomorphisms is needed. We obtain
$$
         W\ll \sqrt{1+t/k}\,(\eta+N^{-1/(2k+1)}).                 \tag{3}
$$
Also, the weight of **all** places where every difference has coordinate zero is at most $\eta+1/N$, by the first moment and positivity of the average separately at every place.

## 2. A small set of characters supplies enough points

Put $L=\lceil\sqrt{\log p}\rceil$. We select $g$ of the independent points such that
$$
 L\le g\le 2(d+1)L,\qquad d'\! /g=o(1),
$$
where $d'$ denotes their residual rank, and use at most $L$ characters. Indeed discard groups of equal character whose relative residual rank exceeds $\sqrt{d/m}+1/L$. Their total size is $o(m)$ by additivity. If some remaining group has size at least $L$, take it up to a cutoff of $(d+1)L$ members. If cut off, its resulting relative rank is at most $1/L$. Otherwise take whole remaining groups until their total size first reaches $L$, using at most $L$ groups and fewer than $2L$ members.

Let $F$ be the compositum for the selected characters, of degree at most $2^L=p^{o(1)}$. View the selected points in $E(F)$ by the twisting isomorphisms. This is injective on their span because distinct characters have disjoint eigenspaces after tensoring with $\mathbf Q$. Put
$$
 k=\lfloor g/L\rfloor,\qquad
 A_0=\left\lceil p^{\,d'/g+(4k+4)/g}\right\rceil=p^{o(1)} .
$$
Take integral combinations of the selected points with each coefficient in $[-A_0,A_0]$. Their average height is $O(g A_0^2 p H)$ by symmetry, quadraticity and the bound $\widehat h(S_i)\ll pH$ from the integral rank theorem. At least half satisfy the same bound with twice the constant. Among those, some one fibre of reduction **in the direct sum** contains
$$
                N\ge(2A_0+1)^g/(2p^{d'})\ge p^{2k+1}
$$
distinct combinations. Subtract one fixed combination in the fibre from each of them and divide the differences by $p$ in the direct sum. Untwist and add the resulting coordinates in $E(F)$ to give $N$ distinct points. They are distinct since multiplication by $p$ recovers the distinct translated combinations. By the parallelogram law all their pairwise differences have heights at most
$$
                  \Delta H,\qquad \Delta\ll g A_0^2/p .
$$

## 3. Applying the moment estimate

Here $H\ge p\log(2p-1)$ by the pole calculation in the integral rank theorem. In (3) take all places above $T$, so $t\le2^L |T|$ and $W=W(T)$. Since $k\ge g/(2L)$, for nonempty $T$ this gives
$$
 W(T)\ll p^{-1+o(1)}g\sqrt{1+2^{L+1}L |T|/g}
       \le p^{-1+o(1)}\sqrt{(d+1)(d+1+|T|)} .
$$
At every inert pole each selected twist has nonsplit multiplicative reduction by [the local signs of the rational line](R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md). Its rational points have coordinate killed by two since the descent involution inverts the Tate coordinate. Each $S_i$ has coordinate zero by the [first local term](R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md). The rational divisions in each summand therefore have coordinate killed by $p$ as well, hence zero. Untwisting changes coordinates at most by sign. Thus at all places over all inert poles the last observation of §1 applies. This proves (1).

Since $d\le m=p^{1/2+o(1)}$, the term $(d+1)^2$ in the squared bound is negligible compared with $p^{2-o(1)}$. The assertions follow, by passing to a subsequence with $d/m\to0$ if the claimed positive proportion fails. In the opposite case of large residual rank this argument alone yields no upper bound for the ranks of the specified twists.
