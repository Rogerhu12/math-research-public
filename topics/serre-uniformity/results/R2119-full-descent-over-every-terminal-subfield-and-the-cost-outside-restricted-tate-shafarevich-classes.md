# Full descent over every terminal subfield and the cost outside restricted Tate–Shafarevich classes

Use [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) at $m\ge4$, and put
$$
       G=\operatorname{Gal}(H_m/H_{m-1}),\qquad
       a=p^{m-2},\qquad n=p+1,\qquad D=a^3 .
$$
Use its $V_m$, $U_m\subset V_m$, old lattice $S_{m-1}$, free external quotient $Q_m$ and additive numbers $k_C,I_C,S_C$. For a subgroup $1\ne P\subset G$ set $H(P)=H_m^P$ and $R_m(P)=\operatorname{rank} Q_m-\operatorname{rank} Q_m^P$. Keep all the specified sibling types of total weight $w_N$.

Write $\omega:V_m\to D_m$ for the map to relative Tate–Shafarevich classes, and use only the following parts of $D_m$:
$$
      D^\lambda=\omega(V_m),\qquad
      D^\lambda(P)=D^\lambda\cap
               \operatorname{res}_{H_m/H(P)}\mathrm{Sha}(H(P),J_r)[p] .
$$
The intersections and restriction images use the same localization and auxiliary types. Use $D^{\rm low}_m=\omega(U_m)$ and the space $D_m^*$ of [the axis-plane calculation](R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis.md).

**Theorem.** The following three bounds hold simultaneously.

* For the whole group,
$$
       \frac{R_m(G)}{p-1}+
           \dim\big(D^\lambda/D^\lambda(G)\big)
                     \ \ge\ \dim V_m-(2a/p+1)w_N .                          \tag{1}
$$
* For **every plane** $P\subset G$, including the kernels of the individual leaf functionals,
$$
       \frac{R_m(P)}{p-1}+
          \dim\big(D^\lambda/(D^\lambda(P)+D_m^{\rm low})\big)
                     \ \ge\ \dim V_m-\dim U_m=c_m w_N .                    \tag{2}
$$
Here $c_m=(j+O(1))a$ as in the higher rank alternative.
* For **every line** $P\subset G$, with $k_0$ of the axis-plane calculation,
$$
       \frac{R_m(P)}{p-1}+
          \dim\big(D^\lambda/(D^\lambda(P)+D_m^*)\big)
                 \ \ge\ \big(n(k_0-k_C-1)+|I_C|+|S_C|\big)w_N .           \tag{3}
$$
The right hand side is $(j+O(1))a w_N/p$. No restrictions on the denominator indices or on the auxiliary Frobenius index are required for these inequalities.

Thus the rank alternatives count only the generated relative classes outside the indicated restrictions from the tested fixed field. The planes receive the full lower multiplicative cost, and the former weakened cost persists on the individual lines.

## 1. A fixed choice of representative and restriction from subfields

For any subgroup as above let $W(P)\subset V_m$ consist of classes admitting a representative in $B_m+\bar S_{m-1}$ which is fixed by **all** of $G$ and is the restriction of a full Selmer class over $H(P)$. A representative here is taken in full residual cohomology over $H_m$. We claim
$$
      \dim\big(\omega^{-1}(D^\lambda(P))/W(P)\big)
                                 \le R_m(P)/(p-1).                          \tag{4}
$$
In particular one need not determine $\bar S_{m-1}^P$.

Every element $v\in V_m$ admits a $G$-fixed full representative $X$ by §5 of [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md). For $v\in\omega^{-1}(D^\lambda(P))$, take also a full Selmer class $z$ over $H(P)$ whose Tate–Shafarevich image restricts to $\omega(v)$. Such a class exists by the Kummer sequence, with projection to the indicated direct summands. Then $X-\operatorname{res}z$ is Kummer over $H_m$ and corresponds to an element $c$ of $(\mathcal A_m/p\mathcal A_m)^P$, where $\mathcal A_m$ is the completed free Mordell–Weil lattice as in the higher rank alternative. In these types there is no $p$-primary torsion. Choose the lifts linearly on a basis. Project $c$ to the quotient
$$
                  (Q_m/pQ_m)^P\big/(Q_m^P/pQ_m^P),
$$
of dimension at most $R_m(P)/(p-1)$ by the same coefficient-sequence and cyclotomic argument as in §3 of that alternative.

If the projected class vanishes, we may lift $c$ to a point $C_0\in\mathcal A_m$ whose image in $Q_m$ is actually fixed by $P$. Indeed choose a lift of the given invariant image first and correct modulo $p$ by $S_{m-1}$. The cocycle $g\mapsto(g-1)C_0$ lies in $pS_{m-1}$ by saturation and the invariance of $c$. Write $S=S_{m-1}$. One must retain a representative invariant under the entire $G$ while correcting the lift. We use the surjection
$$
                       H^1(G,S)\longrightarrow H^1(P,S)
$$
and the fact that both groups are killed by $p$. Indeed, the undivided final lattice $\mathcal L$ in §1 of the higher rank alternative has free trivial-action quotient $S/\mathcal L$. Thus $H^1(P,\mathcal L)$ surjects onto $H^1(P,S)$, and likewise over $G$. For each summand of $\mathcal L$ the action factors through a cyclic order-$p$ quotient of $G$. If $P$ maps trivially to that quotient its first cohomology on the summand vanishes by torsion freeness. Otherwise the two first cohomology groups identify by inflation from that same cyclic group and restriction is an isomorphism. This proves both assertions.

Divide the cocycle $g\mapsto(g-1)C_0$ on $P$ by $p$ in $S$. Lift its class to $H^1(G,S)$, then by the coefficient sequence choose $s\in S$ with $G$-invariant reduction and connecting class that lift. On $P$ the cocycles $(g-1)C_0/p$ and $(g-1)s/p$ now differ by a coboundary $(g-1)s_1$ with $s_1\in S$. Hence $C_0-s-ps_1$ is fixed by $P$ and reduces to $c-\bar s$. It descends to the completed Mordell–Weil group of $H(P)$ as in §3 of the higher rank alternative. Adding its Kummer class downstairs to $z$ exhibits $X-\kappa(\bar s)$ as a restriction of a full Selmer class. This new representative is still fixed by all of $G$ and represents the same $v$, because $\bar s$ is a $G$-invariant old marking. This proves (4), including for planes on which some leaf translation is trivial.

## 2. The full local comparison

Use a fixed $G$-invariant representative $X$ as in §1. It descends in full cohomology to $H_{m-1}$ by inflation-restriction with the independent nontrivial sibling types. Its projection modulo $\mu\bar S_{m-2}$ is the lower multiplicative class defining the injection of $V_m$ in §1 of the axis-plane calculation. If $X$ is a restriction as in the definition of $W(P)$, the class over $H(P)$ must be the restriction of this very same descent, by injectivity on the same types. We will use only this implication.

Work locally at $p$, with the usual unramified enlargement. Put $K=L_{m-1}$, $K'=L_m^P$, and $e=[K':K]$. Write
$$
       B'=B_{m-1},\quad J_*=B'+jD,\quad J_1=B'+nD
$$
for $B'$ and the two relative upper jumps as in [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). The residual splitting field over $K$ has last upper break $b_M<B_2$ as in §1 of [the high local cutoff](R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences.md). Suppose $e=p$ or $p^2$. Then every class with coefficients $M$ over $K$ satisfies the high ramification bound over $K'$ at $peD$. In fact all such classes vanish at upper indices above $pnD/(p-1)+(1-1/p)b_M$ over $K$ by reciprocity over the splitting field and formula (3) there. The first jump of $K'/K$ is at least $J_*$ by upper numbering in quotients. Since the inverse Herbrand function has slopes at most $e$,
$$
     \varphi_{K'/K}(peD)\ge pD+(1-1/e)J_*
                           >pnD/(p-1)+(1-1/p)b_M .
$$
For the final inequality use $J_*\ge jD$, $j\ge n/3-1$ and $D\ge p^6$.

Section 3 of the high local cutoff therefore applies over $K'$ with $eD$ in place of $D$. Its proof uses only the formal model, absolute index $neD$ and triviality of the residual action at the high indices. The tame degree for $\mu_p$ stays $(p-1)/2$. Consequently the restricted full class is Kummer at this place exactly when its multiplicative projection has depth $>(p+2)eD$. Denote by $b$ the upper break over $K$ of the multiplicative projection after rationalizing $\mu_p$, dividing by the tame index and taking $b=0$ for a zero class. The nonzero breaks are nonintegral since they are $pnD/(p-1)$ minus an integer, and cannot be jumps of $K'/K$. Thus the criterion is
$$
                              \psi_{K'/K}(b)<\frac{2eD}{p-1}.              \tag{5}
$$
This comparison uses the standard change of break on restriction across distinct jumps as in §1 of the high local cutoff.

## 3. Planes, lines and the whole layer

For a plane $P$, the right hand side of (5) is below $J_*$. Therefore (5) is just $b<2pD/(p-1)$, the original $h$-finite test over $K$. This holds independently of the plane. By the characterization of $U_m$ in the higher rank alternative,
$$
                                  W(P)\subset U_m .                        \tag{6}
$$
If the index condition in [the lifts away from the exceptional prime](R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths.md) holds at level $m-1$, (6) is an equality. Take the full lifts there of the $h$-finite projections giving $U_m$. They are finite away from $p$ already over $H_{m-1}$. By (5) they become full Selmer over $H(P)$ for every plane. Their restrictions represent the claimed elements of $V_m$ by the inverse projection of the higher rank alternative.

For a line $P$, the right hand side of (5) is greater than $J_*$. When $P$ is the axis, the quotient has one jump $J_*$ and order $p^2$, so the condition on $b$ is
$$
                            b<(1-1/p^2)J_*+2D/(p-1).
$$
For any other line the two quotient jumps are $J_*,J_1$, with lower second jump $J_*+p(J_1-J_*)>2p^2D/(p-1)$ for large $p$. Thus the condition is
$$
                            b<(1-1/p)J_*+2pD/(p-1).
$$
This latter bound is weaker since $2D>(p-1)J_*/p^2$. In depth units over $K$ it is exactly depth $>pD-(1-1/p)J_*$, condition (2) of the axis-plane calculation. Hence for all lines
$$
                                  W(P)\subset U_m^* .                      \tag{7}
$$

Finally for $P=G$, projection as in §2 identifies $W(G)$ with a subspace of $L^{\rm mark}$ at level $m-1$. Indeed the required lift over $H_{m-1}$ is already full Selmer and restricts to $B_m+\bar S_{m-1}$. The projection modulo $\mu\bar S_{m-2}$ is injective on $V_m$. By [the marked bound](R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes.md) we get
$$
                            \dim W(G)\le(2a/p+1)w_N .                     \tag{8}
$$

## 4. Counting the cost

Combining (4) and (8) gives (1) since $\omega(V_m)=D^\lambda$. For a plane or line use $U'=U_m$ or $U_m^*$ respectively. By (4), (6) and (7),
$$
      \dim\big(\omega^{-1}(D^\lambda(P))+U'\big)
                                 \le R_m(P)/(p-1)+\dim U'.
$$
Its codimension in $V_m$ equals that of $D^\lambda(P)+\omega(U')$ in $D^\lambda$. Substitute the dimension differences of the higher rank alternative and the axis-plane calculation to obtain (2) and (3).
