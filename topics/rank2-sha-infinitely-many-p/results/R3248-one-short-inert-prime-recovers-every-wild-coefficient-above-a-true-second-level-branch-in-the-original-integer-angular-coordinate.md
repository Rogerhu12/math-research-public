# R3248 — One short inert prime recovers every wild coefficient above a true second-level branch in the original integer angular coordinate

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-short-inert-prime-recovers-every-wild-coefficient-above-a-true-second-level-branch-in-the-original-integer-angular-coordinate.md)。以下保留全部证明正文。

# One short inert prime recovers every wild coefficient above a true second-level branch in the original integer angular coordinate

Use the fixed old point map $\Phi$ to $A=E_{225}$ and the short inert prime $q$ for a strong split study prime $p$ supplied by the [two-step estimate](../notes/2026-12-13-almost-every-ordinary-study-prime-has-a-short-inert-reduction-with-many-actual-kummer-values-in-every-large-set-of-first-directions.md). The set of such $p$ has relative density one in the fixed study ray. In particular $p^{19/10}<q\ll_M p^{25/13}$, $p\mid q+1$, and $p^2\nmid q+1$. Fix one place above $q$ on the whole ring class tower. For a graph vertex $v$ write $P(v)=\Phi(v)$ with the actual old marking, and let
$$
               F(v)=[(q+1)/p]\operatorname{red}_q P(v)\in A[p].
$$
Use a fixed point normalization of the old morphism, or a fixed rational multiple of the usual degree-one divisor normalization. Multiples used to clear old denominators are prime to $p$. The projective $p$-graphs at **all** depths still reduce over $\mathbf F_{q^2}$: the squared Frobenius at the inert rational prime is principal scalar on the CM module, which fixes every projective slope, and the old marked level is fixed by $-q\equiv1\bmod M$. In particular $F$ kills all $p$-divisible points of this tower. The elliptic $p$-torsion on which it takes its values is entirely rational over the same residue field.

For a vertex $v$ at positive depth let $v^-$ be its parent, and set
$$
            U(v)=\sum_{w^-=v} F(w).
$$
There are $p$ terms. For all but $O_M(q/p^2)$ of the **proportion** of the original directed length-two paths $x,v_1,v_2$, at least one of $U(v_1),U(v_2)$ is nonzero. There is a vertex $v$ specifically at depth two for which the following construction works simultaneously for every $j\ge1$.

Choose an $\mathbf F_p$-linear form $\ell$ on $A[p]$ nonzero on $U(v)$. The $p^j$ genuine descendants of $v$ at depth $2+j$ constitute one free transitive orbit for the original wild group $G_j=(1+p^2\mathbf Z_p)/(1+p^{2+j}\mathbf Z_p)$. Take any base descendant $z$. The $p^j$ readings
$$
               g\longmapsto \ell F(gz),\qquad g\in G_j,                         \tag{1}
$$
give an invertible convolution operator in $\mathbf F_p[G_j]$. In particular for any linear combination of these $p^j$ original points, its reductions at the conjugates of the **same rational prime $q$** recover every coefficient modulo $p$. One fixed residue linear form suffices at all depths. The descendants therefore span a copy of the regular $\mathbf F_p[G_j]$ in the infinite tower's global point group modulo $p$. The global assertion holds above **every** true depth-two parent by Galois conjugacy; the conjugate place may be used for the local assertion. This gives a horizontally short prime for whole wild coefficient lists. The [seventh marked component](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md) gives earlier global primitivity information on its specified tame character.

## Most paths and the trace down the original tree

Set $a=a_p(A)\bmod p$, a unit by ordinarity. The equality of fixed elliptic Hecke morphisms on the Jacobian gives a single additive constant $C$ on the connected component if the point normalization introduces one. We use its reduced $p$-coordinate, so that
$$
                  U(v)=aF(v)-F(v^-)+C.                                         \tag{2}
$$
This is the ordinary parent recurrence before the tame projector. All components involved can be kept equal by $p\equiv1\bmod M$. With a Hecke-compatible divisor normalization one has $C=0$. If both of the values $U(v_1),U(v_2)$ vanish, (2) forces $F(v_2)$ to be a single vector determined by $F(x),a,C$. Its preimage on the marked supersingular norm fiber is a set $H$ of size at most $D((q+1)/p)^2$, with $D$ the fixed degree of $\Phi$.

For clarity, count all nonbacktracking paths of length two first. The full sphere at $x$ has size $p(p+1)$ and is the row of $T_p^2-(p+1)$. Its norm-character part is uniform on the target fiber of size $V\asymp_M q$; on the orthogonal complement its operator norm is $O(p)$ by the weight-two Ramanujan estimate. Explicitly the eigenvalues there before subtracting $p+1$ have absolute value at most $4p$. Pair the row with $\mathbf1_H$. The proportion of paths ending in $H$ is at most
$$
                         \frac{|H|}{V}+O_M\!\left(\frac{\sqrt{|H|}}p\right)
                            \ll_M \frac q{p^2}.                                \tag{3}
$$
Restricting to the $p(p-1)$ nonhorizontal-starting paths can only decrease the numerator, and changes the denominator by the factor $(p+1)/(p-1)$. This proves the proportion claimed in the statement.

Summing (2) over the children, in characteristic $p$ one obtains
$$
                   \sum_{w^-=v}U(w)=a U(v).                                     \tag{4}
$$
Each nonzero $U(v_1)$ thus extends to a nonzero $U(v_2)$, which gives the asserted vertex specifically at depth two. The same identity supplies an infinite nested branch with $U$ nonzero at every subsequent depth at the same place. Iterating the actual forward trace gives for every $j\ge1$
$$
                 \sum_{w:\,w^{-j}=v} F(w)=a^{j-1}U(v).                          \tag{5}
$$
Indeed the case $j=1$ is the definition, and the further cases follow from (4).

## Original affine digit and full coefficient recovery

At a vertex of depth $i$ the actual forward slopes are $a_i+p^i u$ with $u\in\mathbf F_p$ and a chosen integer lift $a_i$ of the parent unit slope. The genuine local principal units $1+p^i h$ translate $u$ by $ha_i$ modulo $p$. They preserve the original predecessor and old frame. Put
$$
                 D=\sum_{u=0}^{p-1} u\,P(a_i+p^iu).
$$
If $U(v)\ne0$, the $p$ readings of $D$ across the translations form an affine list with nonzero slope $\pm U(v)$, and at most one reading vanishes. Over the global field every one of these derivatives is nonzero modulo $p$: divisibility of one implies the same for its Galois conjugates, contradicting the readings. This uses the given integer slope and its actual Galois translations, with no arbitrary projective change. The input $U(v)$ involves the original elliptic points before weighting the different tame branches.

Finally the augmentation of the group-ring vector (1) equals $a^{j-1}\ell U(v)\ne0$ by (5). The augmentation ideal of $\mathbf F_p[G_j]$ is nilpotent since $G_j$ is cyclic of order $p^j$, so this vector is a unit. Evaluating the conjugates of $\sum_g c_gP(gz)$ amounts to convolving its coefficient list with (1), up to index inversion. All evaluations may be taken at a fixed place after Galois conjugation of the point, or at the orbit of places over $q$ with the residue-field identifications induced by Galois. The unit proves recovery, including independence in the union of the point fields, since any division point there would reduce over the same $\mathbf F_{q^2}$. A single evaluation at a single place is just a scalar reading; it is the collection of conjugate readings that gives the invertible matrix. The old CM ring class action permutes transitively the unit slopes at a fixed depth, by taking an arbitrary local $p$-unit and identity old components. This proves the stated global transport. The ordinary-primary criterion weights **all** tame branches together with its prescribed point character. Recovery above one parent leaves the cancellation between those branches to be controlled.
