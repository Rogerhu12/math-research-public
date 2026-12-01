# Integral removal of the repeated conductor factors and global polynomial identities for the original Hall classes

**已证明。** 若 $j$ 个独立的原标各取真实度 $p$ 环类圆，且每一单轴 Hecke 范数均为零，则任一满导子度 $p$ 商上的完整原 Hall 点在其范数核点格中可整除 $z^{j-1}$。除法可由旧坐标的一个固定整群环算子同时实施于每个含新辅助标的点。故通常范数核的 Howard 长度上界实际为 $r_C-(j-1)$。再加一标后，各方向的首项类在整个全局上满足一个次数有界、常数为零的向量多项式恒等式。

## Removing one factor on the full point arrays

Use the curve, original pointed parametrization and independent Hall circles over $K=\mathbf Q(\sqrt{-7})$ of [the successive complete Hall points](R1082-a-basis-of-the-original-positive-selmer-group-from-successive-complete-hall-points.md). All primes $v$ in the old conductor are inert in $K$ and $\mathbf Q(i)$, with $p\parallel v+1$ and $a_v(E_{137})=0$. The $p$-part of each circle is its true order-$p$ quotient. Use $p$-completed Mordell–Weil groups and $e=p-1$. The $p$-primary torsion vanishes on these fields and on the auxiliary ring fields in the norm-kernel system: the fields are abelian over $K$, and the absolute irreducibility and nonabelian image of $E[p]$ over $K$ rule out invariant torsion on an abelian extension. We retain all the prime-to-$p$ sums, original flags and fixed twisting labels.

Let $W$ be the full Hall point before taking a cyclic diagonal quotient. Each old order-$p$ generator $s_i$ has $N_{s_i} W=0$ by the original Hecke norm relation. This holds over every added auxiliary conductor as well. Merge two old generators $s,t$, where the desired quotient maps $s$ to the chosen generator and $t$ to its $c$-th power, $c\in k^\times$, $k=\mathbf F_p$. Use the integral operator
$$
 L_c=\prod_{a\in k^\times,\ a\ne c}(t-s^a).
$$
It removes every rational character on which the two roots of unity satisfy a different relation. A trivial root in either coordinate is already absent by its zero norm. Hence $L_c W$ is fixed by $t s^{-c}$ and is an actual point of the merged field, with all other coordinates retained. In the completed lattice, invariance gives points of the subfield: this follows from $E[p^\infty]=0$ upstairs, or directly by flatness of $\mathbf Z_p$ over $\mathbf Z$ applied to the integral invariants.

Write $B_c=N_{\langle t s^{-c}\rangle}W$. On its surviving faithful label the point $L_cW$ is
$$
 L_cW= u_c(s)\,B_c/z_s,\qquad
 z_s=s^{1/2}-s^{-1/2},\qquad
 u_c(\zeta)=\frac{(\zeta^{1/2}-\zeta^{-1/2})\prod_{a\ne0,c}(\zeta^c-\zeta^a)}p .
$$
Here $\zeta$ has order $p$, and the half exponent is taken modulo $p$. The numerator has $1+(p-2)=e$ uniformizer factors. Thus $u_c$ is a unit in $\mathcal O=\mathbf Z_p[\zeta]$. Lift its inverse through $\mathbf Z_p[\langle s\rangle]\to\mathcal O$ and multiply $L_cW$ by this lift. The resulting integral field point is precisely $B_c/z_s$; the choice of lift is immaterial on the norm-zero label. The identity follows on rational characters, and the point lattice injects into the rational span. The operator for this merge depends only on $s,t,c$. All remaining old norms still vanish.

Compose these operators, merging one old axis after another into the fixed surviving generator. If $C$ is the chosen full cyclic quotient, the result on the original point is
$$
 P_C^*=P_C/z^{j-1}.
$$
Each operator commutes with every new-prime Hecke norm, permutation and specialization on the full arrays. At an old ramified place the auxiliary extension is split and the same split descent for the actual norm-kernel points applies. The entire system over $K[m]$ used in [the integral norm-kernel bound](R1082-the-complete-original-hall-orbit-bounds-the-full-usual-group-of-the-prime-degree-norm-kernel.md) can therefore be defined by applying these fixed operators before taking any auxiliary derivatives. The remaining cyclic norm vanishes, so the new points belong to $A_C(K[m])$ for $A_C=\ker(\mathrm{Res}_{C/K}E\to E)$. In the finite–singular comparison at a fresh inert prime the underlying row Frobenius commutes with the old array identifications over the residue field. This is the equivariant full-row equality used in [the original mixed calculation](R1082-most-mixed-cyclic-fields-over-one-study-prime-have-a-nonzero-original-heegner-point.md). Thus the same neighboring finite and singular evaluations preserve exact order after applying the old operator. The signed Fricke identity on the new system acquires the known parity of $z^{j-1}$, using $czc=-z$; a remaining Artin translation is the original phase. Changing this fixed sign affects no length estimate in Howard's two-case induction. For $P_C\ne0$ set $w_C=r_C-(j-1)$. This is the same two-case induction of [Benjamin Howard, The Heegner point Kolyvagin system (2004), Lemma 1.6.4 and Theorem 1.6.1](https://arxiv.org/pdf/1202.6340), applied to the displayed integral system: its vanishing comparisons and all its actual local conditions are unchanged. The actual bound is
$$
 \operatorname{length}_{\mathcal O} J_C\le w_C,\qquad
 \Sha(A_C/K)[p^\infty]\simeq J_C\oplus J_C .
$$

## An additional original circle

Suppose $w=w_C<e/2$. Select a new $t$ detecting the primitive $z$-Kummer class $y_C$ at its finite place, with $p\parallel t+1$. Let $s,t_0$ denote the merged old and the new circle generator. Applying the preceding old operators to the whole conductor-$nt$ point gives an actual $W^*$ over $C L_t$, with $N_sW^*=N_{t_0}W^*=0$. At $t$ it has the exact parent row $((t+1)/p)\mathrm{Fr}_t^{\mathrm{row}}\widetilde P_C^*$, by the same integral operator on the specialization before any division. The $X=s-1$ length of the $p$-part of this row is $e-w$. For each $c\in k^\times$, write $B_c=N_{\langle t_0 s^{-c}\rangle}W^*$. This time $B_c=P_{C_c}/z^{j-1}$, and its valuation in the actual mixed norm kernel is one greater than that of $P_{C_c}^*$. The bounded-order count of the successive Hall points, applied to $W^*$ and $w$, gives at least $e-w$ such directions with nonzero points and $w_{C_c}\le w$. This estimate applies at any number of marks as long as the current $w$ is below the threshold.

The sign of the primitive class of a nonzero child is $(-1)^{j+w_{C_c}}$ and the parent's is $(-1)^{j-1+w}$. Thus if a chosen low-order child has its parent's sign then $w_{C_c}<w$. Freezing all the old classes of the opposite sign at $t$ while detecting $y_C$ preserves the total residual Selmer dimension: the current-sign dimension decreases by one and the opposite dimension increases by one by Howard's switch. Purely alternating signs can leave $w$ unchanged.

## The global leading-class polynomial

On the new two-circle array fix $X=s-1$ on every full-direction field. Set $\rho=\min_{B_c\ne0}\operatorname{ord}_X(B_c)$, which satisfies $1\le\rho\le w+1<e$. Divide every $B_c$ by $X^\rho$ in its own integral norm kernel, writing the actual root as $T_c$ and taking it zero on absent directions. Let $b_c$ be its $z$-Kummer class, identified with $H^1(K,E[p])$ using the actual diagonal $A_{C_c}[z]=E[p]$. The $b_c$ lie in the common residual group with transverse conditions at all old marks and at $t$. Exactly the directions of valuation $\rho$ give nonzero $b_c$. All classes have the same sign.

For $0\le h\le D=e-1-\rho$, put $F_h=X^{D-h}(t_0-1)^h$. The integral point $F_hW^*$ satisfies $p F_hW^*=\sum_c F_h B_c$ by rational character decomposition with the two norm-zero axes. On direction $c$, $F_h B_c=X^{e-1}T_c ((s^c-1)/X)^h$. Since $X^ez/(p X)$ is a unit independent of $c$, reduction modulo $p$ of this term is a common nonzero scalar times $c^h (p/z)T_c$. In fact the multiplier $((s^c-1)/X)^h$ reduces modulo $X$ to $c^h$ and $X(p/z)T_c\in pM_{C_c}$. The split-array $p$-Kummer class of $(p/z)T_c$ is the restriction of $b_c$. Taking Kummer over $C L_t$ and using $E[p](C L_t)=0$ gives the exact global identities
$$
 \sum_{c\in k^\times} c^h b_c=0 \qquad(0\le h\le D).
$$
Finite multiplicative orthogonality now gives uniquely determined global classes $v_i$ such that
$$
 b_c=\sum_{i=1}^{\rho} c^i v_i\qquad(c\in k^\times).
$$
The constant vanishes by the $h=0$ relation and the other relations remove all exponents above $\rho$. Each $v_i$ satisfies the same global residual local conditions and sign. When $\rho=w+1$, the $t$-inertia coordinate of $v_1$ is nonzero. Indeed write $m_t(c)=\widetilde T_c$ in the order-$p$ residue subgroup. The integral full-parent polynomial calculation on $W^*$ gives $m_t(c)$ of degree at most $w$ with nonzero constant (its proof uses only the exact length $e-w$). The physical tame generator has value $-c m_t(c)$ in $b_c$. The assertion follows. This global polynomial retains the possible components in all inherited transverse classes. It gives no assertion that a prescribed slope is nonzero or that the excess order eventually drops to zero.
