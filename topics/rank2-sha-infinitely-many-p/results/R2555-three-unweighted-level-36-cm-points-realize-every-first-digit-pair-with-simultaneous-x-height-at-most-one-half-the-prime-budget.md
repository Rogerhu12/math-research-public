# R2555 — Three unweighted level-36 CM points realize every first-digit pair with simultaneous x-height at most one half the prime budget

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-unweighted-level-36-cm-points-realize-every-first-digit-pair-with-simultaneous-x-height-at-most-one-half-the-prime-budget.md)。以下保留全部证明正文。

# Three unweighted level-36 CM points realize every first-digit pair with simultaneous x-height at most one half the prime budget

Let $E_1:y^2=x^3+1$ and keep the actual two-slot division differences at the fixed supersingular external place. Allow one fixed further prime-to-study refinement of the old fine level by level $36$, with a fixed lift of its marked CM point $P_0$. Enlarge the old field by the marking and work on the strong subray on which the two CM generators of the study prime preserve it. These are fixed ray conditions. The ordinary reference and numerator on the previous fine curve pull back along forgetting the added marking. Write $F_{r,1}/F$ for the pure tame orbit of one sufficiently large study prime $r$ on this subray.

Use the unbased map $f:X\to X_0(36)\simeq E_1$ taking the cusp at infinity to the elliptic origin on $X_0(36)$. Set $F_0=f(P_0)$, and let $Q_{r,a}=f(P_{\zeta_r^a})$, $a\in\mathbf F_r^\times$, with one consistent orientation. Let $S$ be any finite nonempty set of these primes, with $R=\min S$. Prescribe arbitrary first-digit pairs in $E_1[r]$ for each $r\in S$ in the actual division-difference coordinates. There is one point $P$ in the compositum of the $F_{r,1}$, a sum of at most three of the individual $Q_{r,a}$ for each $r$, having exactly those digits, zero readings at every other large strong study prime, and
$$
       \widehat h(P)\le \big(\tfrac14+o_{R\to\infty}(1)\big)
                                         \sum_{r\in S}\log r,\qquad
       h(x(P))\le\big(\tfrac12+o_{R\to\infty}(1)\big)
                                         \sum_{r\in S}\log r .          \tag{1}
$$
Here $x(O)=\infty$ in $\mathbf P^1$, of height zero. The errors are uniform over the set and all target choices. The coordinates being prescribed are arithmetic differences of actual canonical division sections in the sense of [the single-orbit theorem](../notes/2026-12-12-one-unweighted-tame-cm-orbit-realizes-all-genuine-division-digits-with-height-independent-of-the-study-prime-apart-from-its-logarithm.md).

## The individual height and the mean of its conjugates

The degree-one modular identification and its normalization are those of [Cai, Shu and Tian, §1 and Proposition 2.2](https://arxiv.org/pdf/1412.1950). The group $\Gamma_0(36)$ has no elliptic stabilizers modulo the center: the order-two condition fails at $4$ and the order-three condition fails at $9$. Thus the forgetting map from the common fine modular cover is unramified at the noncuspidal marked point. Its degree ratio to the $j$-map is $1/72$, because $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(36)]=36(1+1/2)(1+1/3)=72$. Applying the unweighted-point theorem to $f-F_0$, and recalling that the fixed point $F_0$ itself has zero division-difference coordinates at every large study prime, gives for the unbased $Q_{r,a}$:
$$
       \mathfrak d_r(Q_{r,a})\bmod r=(a x_r,a^{-1}y_r),
                    \qquad x_r y_r\ne0\bmod r .
$$
The individual height for the unbased map is
$$
                      h_r=\widehat h(Q_{r,a})=
                            \tfrac1{12}\log r+O(\sqrt{\log r}).          \tag{2}
$$
This uses the same pullback of a degree-one divisor; translating a fixed map does not change its degree. Every such point has pure $r$ support on the strong study primes.

Taking the unbased map also gives its exact rational orbit mean in the real Mordell–Weil space:
$$
        \bar Q_r=\frac1{r-1}\sum_a Q_{r,a}
                     =\frac{a_r(E_1)-2}{r-1}\,F_0.                    \tag{3}
$$
Indeed the modular Hecke correspondence sums the $r+1$ cyclic neighbors and acts by $a_r(E_1)$ on the elliptic curve based at its cusp; the finite map to the genus-one modular curve is the level-forgetting map. Both horizontal cyclic neighbors give $F_0$ on this strong ray and the other $r-1$ neighbors are precisely the displayed full mixed orbit. This also follows directly from $T_r$ on the point divisor minus the cusp, with $T_r[\infty]=(r+1)[\infty]$. Hence $\sqrt{\widehat h(\bar Q_r)}\ll r^{-1/2}$ by the Hasse bound.

## Three terms and uniform character cancellation

Normalize the desired pair by $(x_r,y_r)$ and denote it by $(u,v)\in\mathbf F_r^2$. For zero take the elliptic origin, and for $uv=1$ take the single point with label $u$. Otherwise use ordered triples satisfying
$$
              a+b+c=u,\qquad a^{-1}+b^{-1}+c^{-1}=v .
$$
For all these remaining targets the following bound is uniform over nontrivial complex multiplicative characters $\nu$:
$$
              \big|\mathbf E(\nu(b/a)\mid (u,v))\big|\ll r^{-1/2}.       \tag{4}
$$
The expectation is for the uniform ordered triples, which exist for all sufficiently large $r$.

Write $s=b/a$, $t=uv$, and put $k=s+s^{-1}+2$. The case $s=-1$ is impossible since then the remaining point would give $uv=1$. For fixed $s\ne0,-1$ the first two entries sum to $(z,k/z)$ with $z=a(1+s)\ne0$. The third is determined by
$$
                           (u-z)(v-k/z)=1.                              \tag{5}
$$
If exactly one of $u,v$ is zero, there is precisely one solution for each $s$ except those with $k=1$ (at most two additional exceptions). This proves (4) on both axes, with error $O(1/r)$.

Suppose $t\ne0,1$. The count for each $s$ is $1+\chi((t+k-1)^2-4tk)$, with $\chi$ quadratic extended by zero. Both roots of the corresponding quadratic in $z$ are nonzero when counted with multiplicity, and (5) prevents the third entry from vanishing. After multiplying by $s^2$ the discriminant is
$$
                        F_t(s)=(s^2+(1-t)s+1)^2-4ts^2 .
$$
This polynomial has a simple nonzero root over the algebraic closure. The two distinct values of $k$ defining its zero are $(\sqrt t+1)^2$ and $(\sqrt t-1)^2$. The map $s\mapsto s+s^{-1}+2$ has only $0,4$ as finite branch values; for the two distinct values to both be branch values one would have $t=1$. Hence at least one gives simple nonzero preimages. For every $\nu$, including the trivial character, the multiplicative Weil bound now gives
$$
                         \Big|\sum_{s\ne0,-1}\nu(s)\chi(F_t(s))\Big|
                                   \ll\sqrt r
$$
with an absolute constant. Indeed combine the characters into one primitive character of $\mathbf F_r^\times$: the polynomial inside it is $s^j F_t(s)^{(r-1)/2}$ for some $j$. A simple nonzero root has multiplicity $(r-1)/2$, so this polynomial is not an $(r-1)$st power and it has at most five distinct roots. Deleting the two exceptional labels only changes the bound by a constant. Thus the total number of triples is $r+O(\sqrt r)$ and the nontrivial twisted count is $O(\sqrt r)$, which proves (4).

The kernel $B(s)=\langle Q_{r,1},Q_{r,s}\rangle_{\rm NT}$ is positive definite on the finite cyclic group. Its expansion in characters has nonnegative real coefficients, with total $B(1)=h_r$ and trivial coefficient $\widehat h(\bar Q_r)$. To see this, complexify the Euclidean Mordell–Weil space and project the orbit generator orthogonally onto the character lines (or their isotypic spaces). The coefficients are the squared norms of those projections. By (4), the average cross term for a prescribed target triple is at most $\widehat h(\bar Q_r)+O(r^{-1/2}h_r)$. All three pairs have the same bound by permutation symmetry. Some actual triple therefore gives a point $P_r$ of the desired two digits with
$$
                \widehat h(P_r)\le3h_r+6\widehat h(\bar Q_r)
                                                    +O(r^{-1/2}h_r).     \tag{6}
$$
The zero and one-term choices satisfy this upper bound with the same uniform error. Equation (2) gives the first constant $1/4$ at one prime.

## Cross terms in a simultaneous actual point

For distinct study primes $r,s$ the extensions $F_{r,1}$ and $F_{s,1}$ are linearly disjoint over $F$: the first is totally ramified at the chosen $r$ place and the second is unramified there. Both are abelian. Galois invariance of the Néron–Tate pairing therefore identifies the pairing of $P_r,P_s$ exactly with that of their two separate orbit means, by averaging independently over the two Galois groups. Each mean is $k_r\bar Q_r$ with $k_r=0,1$ or $3$. Consequently the total absolute off-diagonal cost for $P=\sum P_r$ is
$$
        O\!\left(\left(\sum_{r\in S}r^{-1/2}\right)^2\right)
     \ \le\ O\!\left(\sum_{r\in S}\log r\right)
                             \sum_{\text{prime }\ell\ge R}\frac1{\ell\log\ell}
     \ =\ o\!\left(\sum_{r\in S}\log r\right).
$$
Convergence of the prime sum follows by partial summation from the elementary Chebyshev bound. Summing (6) now proves the first assertion of (1). The second follows from $h(x(P))=2\widehat h(P)+O_{E_1}(1)$. Pure support prevents interference among the prescribed arithmetic digits. The theorem controls the height of a point realizing even the true numerator's assigned first digit, but a Kummer target of this sort is not by itself a congruence of its $x$-coordinate with a fixed algebraic number. Obtaining infinitely many nonzero true central derivatives requires an additional input.
