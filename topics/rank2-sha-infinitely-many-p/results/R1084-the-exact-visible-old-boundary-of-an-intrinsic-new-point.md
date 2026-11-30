# The exact visible boundary of an intrinsic point of the split weak new quotient

**已证明。**

Use [the canonical split weak-new quotient and its full-Jacobian identity](R1084-the-canonical-split-weak-new-transfer-on-full-jacobian-classes.md).

Keep the objects, polarizations and prime-to-$p$ normalizations of the companion checkpoint on the canonical split weak new quotient for $E=389\mathrm{a}1$. Write $d=p^B$, $A=\operatorname{im}(d_1^*,d_2^*)\subset J=J_0(389\ell)$, $q:J\to J/A=D^\vee$, $g=e^\vee(d_{1,*}-d_{2,*})$, where $e:E\hookrightarrow J_0(389)$ is the dual optimal map. At the non-Eisenstein localization we have $i^\vee q=g$ on $J[d]$, with $i=(d_1^*-d_2^*)e$ on $E[d]$ as proved in the companion. Let $\delta_d$ denote the finite Kummer class, $\operatorname{WC}$ its image in Weil–Châtelet cohomology, and $\partial_q$ the connecting map on points for $0\to A\to J\to D^\vee\to0$, with positive coboundaries $\sigma Y-Y$. Work at $p$ throughout.

**The integral homomorphism on the old part.** The real unnormalized two-degeneracy Gram shows
$$
 g(d_1^*P+d_2^*Q)=(\ell+1-a_\ell)e^\vee(P-Q).
$$
The kernel of the old parametrization on $J_0(389)^2$ is antidiagonal Shimura by Ribet, *Congruence relations between modular forms*, Theorem 4.3. Its order is prime to $p$ here, since the Shimura subgroup is dual to a quotient of the covering group at level $389$ and $p\nmid388$. Thus on $A$ the map
$$
 u=d^{-1}g|_A\in\operatorname{Hom}(A,E)\otimes\mathbf Z_{(p)}
$$
exists integrally at $p$. On the old parametrization it is exactly $((\ell+1-a_\ell)/d)e^\vee(P-Q)$. If $v_p(\ell+1-a_\ell)=B$, the scalar is a $p$-unit. One can clear the fixed prime-to-$p$ denominator in $u$ before the following cocycle computation and invert it on $p$-primary cohomology.

**The Weil–Châtelet formula.** For every number field $U$ over which the data are defined and every $y\in D^\vee(U)$, the following equality holds in $p$-primary Weil–Châtelet cohomology:
$$
       \operatorname{WC}(i^\vee_*\delta_d y)=-u_*\partial_q y.
$$
On the right this denotes the $p$-primary component if the connecting image initially has prime-to-$p$ torsion. To verify the formula, choose $Y\in J(\bar U)$ above $y$, $W\in J(\bar U)$ above a $d$-division point of $y$, and set $Z=dW-Y\in A(\bar U)$. Then $b_\sigma=\sigma Y-Y$ is the cocycle for $\partial_q y$. For each $\sigma$ choose $h_\sigma\in A(\bar U)$ with
$$
 dh_\sigma=\sigma Z-Z+b_\sigma.
$$
Now $\sigma W-W-h_\sigma\in J[d]$ lifts the finite Kummer cocycle of $y$. Its image under the finite map is, after including in $E(\bar U)$,
$$
 \begin{aligned}
  g(\sigma W-W-h_\sigma)
     &=\sigma g(W)-g(W)-u(\sigma Z-Z+b_\sigma)\\
     &=\sigma(g(W)-u(Z))-(g(W)-u(Z))-u(b_\sigma).
 \end{aligned}
$$
This yields the claimed sign and removes all choices. In particular it works before assuming any local finiteness for the resulting $E$-class, and it remains true after restriction, corestriction or application of a group-ring polynomial. A prescribed $xy$-multiple being usual still requires the local Selmer conditions of the two-block construction.

For points lifted from $J(U)$ the connecting image is zero; the stronger finite Kummer formula on the original marked Heegner divisor remains $(1-s^{\pm1})w$ as in the companion. For intrinsic rational points the equality identifies exactly the extra datum: a visible old class, in the kernel of $H^1(U,A)\to H^1(U,J)$, together with its image under the displayed old difference. A level-raising congruence alone proves neither the existence of such a point with a specified nonzero boundary nor its two original secondary evaluations.
