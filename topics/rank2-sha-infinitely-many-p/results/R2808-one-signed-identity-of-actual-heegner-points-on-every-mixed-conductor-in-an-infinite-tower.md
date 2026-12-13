# R2808 — One signed identity of actual Heegner points on every mixed conductor in an infinite tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-signed-identity-of-actual-heegner-points-on-every-mixed-conductor-in-an-infinite-tower.md)。以下保留全部证明正文。

# One signed identity of actual Heegner points on every mixed conductor in an infinite tower

Let $K=\mathbf Q(\sqrt{-3})$, let $A,B,C$ be the elliptic curves of coefficients $225,2025,25$, and keep the bounded cubic and unweighted Brandt operators $T_B,T_C$ and the two actual $B$-valued Heegner traces $U,U'$. Keep the fixed $d\in K^\times$ of [the prime-order comparison](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md). There is an infinite [mixed stability tower](../notes/2026-12-12-one-infinite-mixed-ring-class-tower-with-exact-rational-point-stability-injective-weil-chatelet-restriction-and-unchanged-divisible-primary-groups.md) with distinct degree primes and the [integral single-coordinate descent](../notes/2026-12-12-the-entire-new-characteristic-selmer-group-descends-to-one-coordinate-at-every-stage-of-a-growing-mixed-ring-class-tower.md), on which one can choose **one sign** $\epsilon$ such that for every nonempty finite set $S$ of its coordinates
$$
       T_{B,S}=\epsilon d[h_S] W_S T_{C,S}\Theta_S,\qquad
       U_S=\Theta_S U'_S,\qquad h_S\in G_S                              \tag{1}
$$
in $K[G_S]$ and $B(L_S)\otimes\mathbf Q$ respectively. Here $G_S=\prod_{v\in S} C_{p_v}$ and $L_S/K$ is its actual ring class field. This compares all primitive **and** all partially ramified characters of each mixed conductor at once. The translates $h_S$ are the projections of one $h\in\operatorname{Gal}(T/K)$. There is a fixed integral clearance into equalities of true points on every such conductor, with explicit integral Euler operators below. On the simultaneous augmentation ideals the Euler correction disappears altogether.

## Comparison before making the sign uniform

Construct successive coordinates as in the integral single-coordinate descent. At each step extra exclusions of finitely many degree primes are permitted. Write $H$ for a product of earlier coordinates, $P=C_p$ for the newly appended coordinate. The choices below are made for every subset of the earlier letters, a finite family at each step. The analytic theorem used in the tower construction gives ranks zero, one, zero respectively for the primitive real factors of $A,B,C$ on every nontrivial angular character, and finiteness of their full usual groups. Every old and new conductor $v$ is chosen with $|a_v(D)|>2$ for all three curves. As the omitted Euler factors are consequently nonzero at every complex character, the full trace $U'_S$ is a basis of the rational $K[G_S]$ point module; thus the indicated $\Theta_S$ exists uniquely. Except at the trivial character $U_S$ is nonzero on each factor, again using the nonzero old Euler factors. The unweighted table $T_{C,S}$ likewise has nonzero values at all nontrivial characters by the two nonzero $C$ central values, and its empty value is nonzero. These statements hold for old subsets including imprimitive characters of their full conductors.

At $v$ let $\delta_v=\psi_A(\mathfrak v)/\psi_C(\mathfrak v)\in\mu_3$ and $z=[\rho_v]$ record its Frobenius in the other coordinates; its own label is trivial. Use the four deletion operators
$$
\begin{split}
 H_B&=a_v(B)-\delta_v^2 z-\delta_v z^{-1},&
 H_0&=a_v(C)-z-z^{-1},\\
 H_1&=a_v(C)-\delta_v z-\delta_v^2 z^{-1},&
 H_2&=a_v(A)-\delta_v^2 z-\delta_v z^{-1},\\
 J_v&=H_0H_1,\qquad R_v=H_BH_2/J_v,\qquad
 W_S=\prod_{v\in S}\big(1+N_v(R_v-1)/p_v\big),\qquad
 N_v=\sum_{a\in C_{p_v}}[a].
\end{split}                                                             \tag{2}
$$
All four $H_i$ are invertible over $K[G_S]$ by the trace inequalities. On dropping $v$ the operators $T_B,T_C,\Theta$ pick up $H_B,H_0,H_1/H_2$, respectively, evaluated in the surviving ring. A factor of $W_S$ is $1$ at a character nontrivial on its coordinate and $R_v$ otherwise. On each fully ramified character the Gross–Zagier point quotient and the two Waldspurger formulas compare the two squared absolute values with the fixed constant $d\bar d$. The local factors at all new letters cancel one by one, each giving the same normalized factor for both old test vectors. The original and exchanged point projections satisfy the same CM component conditions as on one regular split support: the product of the split conductor primes is $1\bmod3$ and every nontrivial primitive $C$ point factor vanishes. At the trivial character both operators $T_B$ and $\Theta$ vanish. Dropping missing letters therefore gives the full squared-norm identity with $W_S^2$.

The reflections for each table and each point trace are obtained from the fixed old scalars and a local torus-unit translate at each reflected split downward line. This calculation in [the single-characteristic sign proof](../notes/2026-12-12-one-sign-on-all-regular-split-supports-and-the-exact-first-coefficient-of-the-bounded-cubic-table-in-the-true-heegner-point-quotient.md) is independent of the orders of the split cyclic quotients. The unique square root of the combined translate exists since $|G_S|$ is odd. For the resulting $h_S$ put
$$
                  F_S=d^{-1}[h_S]^{-1} W_S^{-1}T_{B,S},
               \qquad M_S=T_{C,S}\Theta_S,\qquad F_S^2=M_S^2.            \tag{3}
$$
At each nontrivial character their quotient is thus a sign. The two operators in (3) are defined on the same mixed conductor and land in its common rational group ring.

## Propagation through an old nontrivial character

At the step $H\times P$ take $p$ away from the finite list of primes in the nonzero old values $M_H(\chi)$ for all $\chi\ne1$ and all old subsets, allowing all primes of the coefficient fields over $p$. Also avoid prime divisors of numerators and denominators of the values of all four old Euler factors at all old labels where used. There are only finitely many nonzero such values and primes. Include the fixed old denominators of the maps and $d$. At the new $v$ the large-factor trace count excludes residual Frobenius eigenvalues of order dividing $3|H_{\rm all}|$ for $A,B,C$. It makes all four new Euler factors units on every residual old character, since $v=1\bmod p$ and the only possible zero would require an eigenvalue equal to a cubic root times an old character value or its inverse.

Fix an old character $\chi$ and a completion $O$ above $p$ of the integers of $K(\chi)$. Because $p\nmid |H|$, specialization of the old factors gives the local group ring $O[P]$ for the remaining coordinate. The actual full exchanged trace is an integral group-ring point basis at $p$ by the integral descent construction, also for each old subset: repeat its finite old-index exclusions and its norm-basis argument for these finitely many subsets. Hence $\Theta_S$ is integral at this step. For each earlier $w$ the old factors are units over $O[P]$, since reduction at the augmentation of $P$ evaluates them at old labels and their finite prime divisors were excluded. Their $W_w$ are units as well: $p_w$ is invertible and $N_w/p_w$ is the projector onto the trivial $w$-part, with $R_w$ a unit there. At the new coordinate the identity $H_BH_2-J_v=0\bmod(v-1)$ from the Laurent factorization gives $(R_v-1)/p\in O[H]$. Its $W_v$ specializes under augmentation of $P$ to $R_v$, a unit. Thus both sides of (3) lie in $O[P]$.

Suppose $\chi\ne1$. Augmentation of $M_S$ in the new direction gives $(H_0H_1/H_2)M_H$; at $\chi$ this is a $p$-unit. Consequently $M_S$ is a unit of $O[P]$, a local ring of odd residue characteristic. There are only two square roots of one in this ring: if $a^2=1$, one of $a\pm1$ is a unit, so the other vanishes. It follows from (3) that the sign is the **same on every character above $\chi$**, including its augmentation. At that augmentation the old sign is recovered: the deletion multipliers on the centered sides coincide up to $[h_H]/[\operatorname{pr}h_S]$. At a nonzero old character this difference of translates is a root of unity of odd order; if equal to a ratio of signs it must be $1$. Hence every character in this fiber has the old sign. The proof also shows that both centered operators are units on this entire old fiber at the new characteristic.

If all old coordinates of a nontrivial character are trivial, delete the old letters directly over $K$. All the Euler factors are nonzero, and the comparison on the surviving single $p$-coordinate has the sign $e_p$ of the single-characteristic theorem. A discrepancy of translates cannot change it, by the same odd-order argument. Induction gives the stronger description before imposing any common sign: at each nontrivial character the sign in (3) is $e_{p_i}$ for the **earliest coordinate on which that character is nontrivial**. At the trivial character both centered operators vanish. Infinitely many $p_i$ have the same one of the two signs. Retain just these coordinates. Every finite subproduct was included in the construction and retains the asserted integral descent when its coordinates are taken in order. This proves (1) on the entire resulting tower. For every projection $S\to S_0$ with $S_0\ne\varnothing$, delete the other letters in (1). The new factors on the two normalized sides cancel, and $M_{S_0}$ is nonzero at every nontrivial character. It follows that $\operatorname{pr}(h_S)/h_{S_0}$ is trivial on all such characters, hence is the identity in $G_{S_0}$. There is consequently one $h\in\prod_i C_{p_i}$ inducing every $h_S$.

One can express this compatibility in the inverse limit of rational group rings with their quotient projections. The three systems
$
 X_S=\bigg(\prod_{v\in S}H_B^{-1}\bigg)T_{B,S},\qquad
 Y_S=\bigg(\prod_{v\in S}H_2/J_v\bigg)M_S,\qquad
 Z_S=W_S\prod_{v\in S}R_v^{-1}
$
are compatible. Indeed deleting $v$ cancels the first two operators' exact Euler multipliers and specializes its factor of $Z_S$ to one. Thus $X=\epsilon d[h]ZY$ in this inverse limit. All denominators in this display are taken in finite rational group rings; no uniform local integrality of their inverses is assumed.

## Integral consequences for actual mixed point orbits

There are two ways to use the same sign without introducing a denominator depending on any degree prime. First put
$$
 \widetilde J_v=J_v+N_v(H_BH_2-J_v)/p_v .
$$
This lies in $\mathcal O_K[G_S]$ at **all** primes. In fact with $x=\psi_C(\mathfrak v)$ one has $x\bar x=v$, hence $x$ is invertible modulo $v-1$ and $\bar x=x^{-1}$ there. In the Laurent variable $z$ the two pairs of roots of the factors $H_B,H_2$ are $(x,\delta_v^2/x)$ and $(\delta_v^2x,1/x)$; the pairs for $H_0,H_1$ are $(x,1/x)$ and $(\delta_v^2x,\delta_v^2/x)$. Multiplying the explicit linear factorizations after clearing the Laurent unit gives identical products modulo $v-1$, their highest coefficients in $z$ agreeing. This is a polynomial identity over the entire residue ring, valid even at primes dividing six. As $p_v\mid v-1$, division of the difference by $p_v$ is integral coefficientwise before evaluation at the group element. Also $J_v W_v=\widetilde J_v$. Therefore
$$
 \bigg(\prod_{v\in S} J_v\bigg)T_{B,S}U'_S
   =\epsilon d[h_S]\bigg(\prod_{v\in S}\widetilde J_v\bigg)T_{C,S}U_S . \tag{4}
$$
A single integer independent of the number, the conductors, and the degree primes clears (4) into an equality of actual $B(L_S)$ points. It clears the two old point-map denominators and $d$, then kills the torsion, of exponent dividing six throughout the ring class tower.

Second choose a generator $\sigma_v$ of each coordinate and put $\nabla_S=\prod_{v\in S}([\sigma_v]-1)$. The identity $\nabla_SN_v=0$ gives $\nabla_S W_S=\nabla_S$. On the entire common true point module one has
$$
    \nabla_S T_{B,S}U'_S=\epsilon d[h_S]T_{C,S}\nabla_S U_S,\qquad
    \nabla_S T_{C,S}\Theta_S=\epsilon d^{-1}[h_S]^{-1}\nabla_S T_{B,S}. \tag{5}
$$
The same fixed integer clears the point equality. Every coefficient of the point operator on the left of the second equality belongs to the single fixed fractional lattice $d^{-1}\mathcal O_K$. At either complex embedding its absolute value is at most
$$
            C\,2^{|S|}\prod_{v\in S}(v-1)/p_v .
$$
Indeed the fixed finite old orbit and bounded cubic weights give the product bound for the coefficient of the projected table, by counting the fibers of the split angular labels onto the selected cyclic coordinates. Each generator difference multiplies the coefficient supremum by at most two. Equations (4)–(5) hold on the compositum of these actual mixed conductors, including all overlapping projections of their true Heegner points. At the empty original character the unexchanged trace still has zero augmentation; the identities do not yet force an original first coefficient at infinitely many degree primes.
