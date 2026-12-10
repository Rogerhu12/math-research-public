# R1659 — Finite primaries at every step and the sum of higher lengths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-finite-primary-groups-at-every-step-and-a-sum-bound-for-the-heegner-flag.md)。以下保留全部证明正文。

# Finite primary groups at every step and a sum bound for the Heegner flag

**Proved.** Keep $S,d,E,F,D_r,R_r,x_r,b_r$ of [the no-loss flag](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md). Put $n=d-2=\dim\Sha(E/\mathbf Q)[p]$ and assume $n>0$. Write $\mathcal O=\mathbf Z_p[\zeta_p]$ and $z=\sigma-1$ on the cyclic component at the step in question. For every field of that flag the trace-kernel variety $H_r/F$ has completed point rank **one** over $\mathcal O$ and
$$
 C_r=\Sha(H_r/F)[p^\infty]\quad\text{is finite}.
$$
The elementary divisors of $C_r$ are as follows:
* for odd $r$, there are $d-r-1$ even lengths;
* for even $r$, there are two lengths one, and $d-r-2$ even lengths.

An empty set of even lengths is allowed. Let $e_r$ be the largest even length, setting $e_r=2$ if there are none. Then for every such flag and every $1\le r\le d-1$,
$$
                    \boxed{\quad b_r\ge n+e_r-2.\quad}               \tag{1}
$$
Moreover the successive fields can be chosen so that
$$
 b_{r+1}\le b_r+2-e_r,\qquad
 \boxed{\quad \sum_{r=1}^{d-2}(e_r-2)\le b_1-n .\quad}              \tag{2}
$$
In particular if $b_1=n$ then for **all** the no-loss flags every order is $n$ and every even length is exactly two. This includes flags with no advance restriction on the original Selmer dimension.

## A uniform cutoff for the finite lifts

For $r=1$ the [single trace-kernel theorem](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md) already proves finiteness, rank one and the elementary-divisor assertions, but not (1) for general $n$. Take $r\ge2$ in a flag. Let $\chi$ be the current character, and $u$ the negative generator if $r$ is even. For odd $r$ there is no negative residual class; for even $r$ the negative line does not lift to order two and the positive liftable subspace has codimension one by construction (the nonzero first obstruction against $u$). We claim that no positive class $t$ independent of $x_r$ can lift to
$$
                     z^m,\qquad m=b_r+2-(r-1)\ge2.                  \tag{3}
$$
Here $b_r\ge r-1$ and $b_r+2\le p-1$. Suppose such a lift exists. Project it onto the required sign and denote the second cochain by $Y(t)$, so $dY(t)=-\chi\cup t$ with the cyclic normalization of the flag. Choose a new admissible prime $j$ with
$$
              L_j(t)=0,\qquad L_j(x_r)\ne0,\qquad
              Y(t)(\operatorname{Fr}_{F,j})\ne0.                     \tag{4}
$$
One may impose primitive reduction of the negative twist point, nonzero finite reduction of $u$ when present, and splitting of the new field at the fixed bad and study places. The first two conditions in (4) concern independent residual translations. For the third, take a commutator with $\chi$-value one on the first input and the required $t$-translation on the second, killing all other first-level evaluations on the first input. This preserves the abelian prescriptions just as in the flag. In the even case the chosen lift need not be unique: fix it **before** prescribing the commutator. The negative generator when present is independent of the old negative point, since it is transverse and the old point has primitive reduction at the initial place.

Trace the full enlarged point to $D_rD_j$ and call it $U$. Already in $H_r(D_j)^\wedge_p$ one has
$$
                             U\in z^{r-1}H_r(D_j)^\wedge_p.          \tag{5}
$$
Indeed the $r-1$ kernel norms for the old coordinates can be applied with the new field left untouched. Subtract the corresponding individual coordinate norms, which kill the point. Each difference is divisible by the last old coordinate difference. The quotient remains in the kernel of that last old norm, and is fixed by the slope kernel by injectivity there, exactly as for the lower bound in the no-loss flag. This proves (5).

Set $D_1^{(j)}=\sum_{a=0}^{p-1}a\sigma_j^a$. Use the actual integral point $C=D_1^{(j)}U/z^{r-1}$ and descent correction $\phi(\sigma_j)=pU/z^{b_r+2}$. Multiplication by $z^m$ gives the required coboundary since $N_jU=0$. This is the [single-prime higher pairing](../notes/2026-12-10-strict-decrease-in-the-order-on-many-mixed-conductors-from-a-higher-elementary-divisor-of-the-single-trace-kernel.md) with no discarded slope. The difference here is that (5) provides the division before any hypothesis on the new orders.

For detail, the corrected $z^m$-Kummer class is finite away from $j$ by splitting at the old conductors and fixed places, and unramified descent at other good places. At $j$ the old cyclic field is split, and the local $p$-primary point group on the sum-zero product upstairs reduces to $(\mathcal O/p)^2$. The new inertia acts trivially on reduction, so $D_1^{(j)}$ gives zero there. Thus $C$ is locally divisible by $z^m$ since $r-1+m=b_r+2\le p-1$. In the singular value $s_j$ of the corrected Kummer class, reducing the integral operator $p/z^{b_r+2}$ on the full set of old translates gives
$$
       s_j=-g_j\operatorname{Fr}_{\ell_j}
                     \operatorname{red}_j(p R_r/z^{b_r+2}),\qquad
       g_j=(\ell_j+1)/p.
$$
Hence $z^2s_j=0$ and $zs_j$ is a nonzero multiple of the positive value of $x_r$ at $j$, using the top Kummer formula and $\operatorname{Fr}_{\ell_j}^2-1=-p g_j$ on the target reduction. The chosen finite lift has Frobenius value $\bar z v$, $\bar z=\sigma^{-1}-1$, where the top coefficient of $v$ is the nonzero opposite value in (4). Adjointness of $z$ and $\bar z$ for the isogeny pairing therefore gives a nonzero invariant at $j$, while all other local pairings vanish by the finite conditions. This contradiction proves (3).

## Lengths and signs

The only residual line lifting to every level is the primitive point line. This proves rank one and finiteness by the Kummer sequence since $H_r(F)[z]=0$. For odd $r$ all finite bottom classes are positive and the finite group has $d-r-1$ elementary divisors. For even $r$ it has $d-r-1$ positive bottom classes and one negative. The negative one does not lift to order two and exactly one positive finite dimension fails to lift there, by the nonzero first obstruction and the fact that the point always lifts. Thus exactly one simple factor of each sign occurs in this case.

The skew isomorphism from the dual trace quotient gives equal orders on the two signs by Cassels–Tate duality, as in the single trace-kernel theorem. On each successive kernel grade the sign alternates from that of its image in the bottom grade under a power of the skew parameter. The simple pair just found contributes no difference of lengths between signs. Every remaining bottom direction is positive, so any remaining odd length would give strictly greater positive order. This proves the assertions about elementary divisors. For $r\ge2$ every actual even length is at most $b_r+2-r$ by (3).

## Simultaneous strict decreases

If there are even factors choose $t$ lifting to $z^{e_r}$ independent of $x_r$. At the first step take $t$ also outside the kernel of the first row on the rational points: if necessary add a multiple of $x_1$, since two independent vectors cannot both lie on that line. In (4) one can then impose independence of the first two rational rows: among functionals killing $t$ the additional requirements exclude at most two proper hyperplanes. For odd $r$, $Y(t)$ has nonzero finite value at $j$, exactly the nonzero coefficient of the old character in the first obstruction against the new transverse negative line. Hence at most one nonzero slope needs discarding to preserve the no-loss construction. For even $r$ we have chosen $j$ to see the old negative generator, as required.

Put $B=b_r+2-e_r\ge0$. The strict-decrease argument applies to the two cyclic factors $D_r,D_j$ without a change of exponents. Explicitly, if only $s\le p-3-b_r$ slopes have order at most $B$, take the product $P$ of their directional differences. The identity
$$
 D_1^{(j)}U=\sum_{a\ne0}R_{r+1,a}/(\sigma_j-1)
$$
shows that $P D_1^{(j)}U/z^{B+s}$ is integral: on every surviving component $P$ contributes $s$ uniformizers and the division costs one. Use this point with the correction $pPU/z^{b_r+2+s}$ for the $z^{e_r}$ descent. The same local division works since $B+s+e_r=b_r+2+s\le p-1$. At $j$ the operator $P$ becomes $z^s$ after reduction on the translates, so exactly the same $s_j$ as above pairs nontrivially with the prescribed lift. This is impossible. At least $p-2-b_r$ slopes therefore have the required smaller order, and after the possible deletion there is still a choice since $b_r<(p-1)/2$.

In the absence of an even factor just use the ordinary flag step if there is a next step. This proves the first inequality of (2) on a successive choice of fields, hence its sum by $b_{d-1}\ge n$. Crucially, from **any** given prefix one may continue in this way. Thus $b_r+2-e_r\ge n$ at every nonterminal step, and the terminal case of (1) is immediate. Equality $b_1=n$ forces the stated rigidity by monotonicity and (1).
