# R1733 — The exact order of the full elementary primary group of the relative norm variety on a closed link

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-order-of-the-full-elementary-primary-group-of-the-relative-norm-variety-on-a-closed-link.md)。以下保留全部证明正文。

# The exact order of the full elementary primary group of the relative norm variety on a closed link

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, and let $D/F$ be the split bicyclic pencil with zero excess and study prime $p$ of [the sharp point-lattice theorem](../notes/2026-12-10-the-actual-common-heegner-trace-gives-the-sharp-elementary-divisors-of-the-points-in-every-direction-of-the-closed-pencil.md). Its intermediate cyclic fields are $B_s$, with $K_s=\operatorname{Gal}(D/B_s)$. Fix $t$ and write $H_s=\ker(N_{B_s/F})$, $H_{D/t}=\ker(N_{D/B_t})$ for the actual norm-zero abelian varieties. Put $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, $n=d-2>0$ and let $\nu_t$ be the dimension of the projected line of the initial Kummer class $Y_t$ in elliptic Weil–Châtelet cohomology. Then for the whole usual primary group one has
$$
             \Sha(H_{D/t}/B_t)[p^\infty]\simeq
                         (\mathbf Z/p)^{d(d-1)} .                     \tag{1}
$$
In particular its order is the same for all slopes of the closed pencil, with no assumption that $\Sha(E/F)[p^\infty]$ is finite. On a mixed, everywhere unramified link, the complete kernel of elliptic corestriction is
$$
 \ker\big(\operatorname{cor}_{D/B_t}:\Sha(E/D)[p^\infty]
              \longrightarrow\Sha(E/B_t)[p^\infty]\big)
              \simeq(\mathbf Z/p)^{d(d-2)+\nu_t}.                     \tag{2}
$$

## The integral isogenies and their duals

Work over $F$ with
$$
       A=\prod_{s\ne t}H_s,\qquad
       B=\operatorname{Res}_{B_t/F}H_{D/t}.
$$
The map $\alpha:A\to B$ adds the tuples included from their fields; its companion $\beta:B\to A$ takes the $p$ separate norms to $B_s$. The two composites are $[p]$. Indeed the norms of a different input vanish, while on $B$ the sum of the corresponding line norms is $p$: the missing line norm $N_{K_t}$ and the full $N_G$ are both zero. These identities are integral. The primary groups under discussion are finite: this holds at $A$ by the minimal split theorem, and at $B$ by isogeny. By [the relative trace calculation](../notes/2026-12-10-the-relative-norm-primary-group-in-the-closed-pencil-is-annihilated-by-every-line-norm.md) the latter is killed by $p$.

The primitive point lattices of $A$ and $B$ have rank $p(p-1)$ over $\mathbf Z_p$. The earlier sharp theorem computes the index of $\alpha$ on points as $p^K$, where
$$
                          K=(p-d)(p-d+1)/2 .
$$
There is a common dual identification under which the index for $\alpha^\vee$ equals that for $\beta$. To verify this integrally, let $\sigma$ generate $K_t$. All other cyclic fields $B_s$ admit $\sigma$ as a generator of their rotations. In the cyclic permutation lattice the dual of the sum-zero lattice is its permutation lattice modulo the diagonal. The map $w=\sigma-\sigma^{-1}$ takes the latter onto the former over $\mathbf Z_p$: the generator difference is onto with precisely diagonal kernel, and $1+\sigma$ is a unit since $p$ is odd. On $B$ use the same $w$ on each of the $K_t$-cosets. The elliptic curve has its principal polarization. In the resulting dual models the transpose of inclusion of tuples from $B_s$ is the norm to $B_s$ modulo its diagonal. Both norms commute with this same $w$. Therefore the transpose map on the $p$-completed point lattices is exactly $\beta$ after the displayed identifications. Since $\beta\alpha=p$, its point index is $p^{p(p-1)-K}$. No assumption about the Néron–Tate regulators at the different slopes is used.

## The local and global isogeny quotients

We detail the local factor in the isogeny Selmer formula for $\alpha$. Its kernel and dual kernel have no rational points of $p$-power order: the lattices embed in products of the elliptic curve over the $p$-extension $D$, where $E[p](D)=0$, and the dual identifications are $p$-integral. At a place away from $p$ of good unramified reduction for $D$ and $E$, both abelian varieties have good reduction by unramified descent. The local ratio of cokernel to kernel on points is one: the map is étale on the formal group and isogenous abelian varieties over the residue field have the same point count. At a ramified conductor the curves have good reduction and residual elliptic Frobenius acts by $-1$. After any residue extension of $p$-power degree the residue group still has zero $p$-torsion. Consequently the compact local point groups of both $A$ and $B$ have zero $p$-completion by inclusion in the relevant products of $E(D_w)$, and the isogeny ratio is one. At fixed bad places for $E$, decomposition groups in $D/F$ are either trivial or lie in just one coordinate line and are unramified in this construction. If the place is split, all the varieties are powers of $E$ of the same dimension, and its local compact point group away from $p$ contributes ratio one. More generally one can use the local acyclicity of the fixed bad places in the original split construction, after excluding its fixed exceptional primes: over unramified $p$-extensions the prime-to-$p$ component groups of the fixed potentially good curve remain prime to $p$, and the additive connected special fiber has no $p$-completion in residue characteristic different from $p$. Equivalently at bad primes $2,3,5$ the inertial action of the fixed CM curve on $E[p]$ has no invariants and is unchanged in an unramified extension. Thus these places contribute no $p$ factor.

At a place over $p$ the curve is good and $D/F$ is unramified, so both varieties have good integral models. The finite-field point counts cancel. The formal-group Jacobian contributes the inverse local absolute value of the determinant of $\alpha$ on the invariant tangent lattices. One can evaluate this determinant after the unramified splitting extension: in the elliptic differential bases it is exactly the determinant of the integral map of rank-$p(p-1)$ tuple lattices. Write $m=|\det\alpha_{\rm latt}|$. Unramified base change is faithfully flat and does not change its normalized valuation. The product over the $p$-adic places therefore contributes $p^{[F:\mathbf Q]v_p(m)}$. At the single complex place $\alpha$ is onto with kernel of size $\deg\alpha=m^2$, since the integral tuple determinant acts on two real elliptic period coordinates. These two contributions cancel. This proves that the product of local isogeny quotients has $p$-valuation zero.

The Poitou–Tate isogeny Selmer ratio for the dual finite kernels now gives equal orders for $\operatorname{Sel}_{\alpha}(A/F)$ and $\operatorname{Sel}_{\alpha^\vee}(B^\vee/F)$. The two point quotients in these groups have the indices computed above. The Cassels–Tate pairing identifies the maps $\alpha$ and $\alpha^\vee$ on the finite primary groups as adjoints. Taking the two kernel orders, or equivalently canceling their equal image orders, yields
$$
 v_p\#\Sha(B/F)-v_p\#\Sha(A/F)
           =2K-p(p-1).
$$
Each of the $p$ minimal factors of $A$ has order $p^{2d-2}$. Thus
$$
 \log_p\#\Sha(B/F)[p^\infty]
    =p(2d-2)+(p-d)(p-d+1)-p(p-1)=d(d-1).
$$
Here the displayed difference of valuations always means the finite primary groups; other primes play no role. Shapiro and the verified exponent bound give (1).

On a mixed link all local point norms onto $E(B_{t,v})$ are surjective by unramified good reduction or the prescribed splitting. The norm sequence therefore gives the exact sequence
$$
 0\longrightarrow E(B_t)^\wedge/N E(D)^\wedge
   \longrightarrow \Sha(H_{D/t}/B_t)[p^\infty]
   \longrightarrow\ker(\operatorname{cor}_{D/B_t}
                               \mid\Sha(E/D)[p^\infty])\longrightarrow0 .
$$
The first group has dimension $d-\nu_t$ over $k$. For example, the cyclic Herbrand quotient of $E(D)^\wedge$ under $K_t$ is $p^2$, since its invariant rational multiplicity is $p+2$ and its nontrivial rational multiplicity is $p$. The first cohomology is the ordinary capitulation group of dimension $d-2-\nu_t$ from the sharp lattice theorem. This gives the asserted norm index. Subtract it from (1) to obtain (2).
