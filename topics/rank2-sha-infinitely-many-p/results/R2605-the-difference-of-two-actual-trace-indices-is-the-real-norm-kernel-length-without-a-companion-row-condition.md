# R2605 — The difference of two actual trace indices is the real norm kernel length without a companion row condition

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-difference-of-two-actual-trace-indices-is-the-real-norm-kernel-length-without-a-companion-row-condition.md)。以下保留全部证明正文。

# The difference of two actual trace indices is the real norm kernel length without a companion row condition

Use $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, a sufficiently large study prime $p$ and **any** prime $q\equiv-1\bmod120$ with $p\mid q+1$. Keep the degree-$p$ field $F_q/K$ and real norm kernel $V/\mathbf Q$ for $A$ of [the single-trace formula](../notes/2026-12-12-the-exact-index-of-the-original-inert-trace-and-the-whole-primary-of-the-real-norm-kernel.md). We no longer require nonzero reduction of $Q=(-9,36)$ on $B$.

For $D=A,C$ let $j_D$ be the sum of the $X=\sigma-1$ contents of the corresponding single trace $T_D$ in the completed point norm kernel on $D$ over $F_q$, counting both split CM slots or twice the inert slot. The two traces come from the distinct marked sources of [the two-index comparison](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). Put $j_D=\infty$ for a torsion trace. Define
$$
 t_*=\begin{cases}
  \operatorname{length}_{\mathbf Z_p}
       (\Sha(V/\mathbf Q)[p^\infty]/\mathrm{div}),
       &\operatorname{corank}\operatorname{Sel}_{p^\infty}(V/\mathbf Q)=p-1,\\
  \infty,&\text{otherwise}.
 \end{cases}
$$

**Theorem.** In the extended nonnegative integers
$$
                              j_A=j_C+t_* .                        \tag{1}
$$
In particular $T_A$ is nontorsion precisely when $T_C$ is nontorsion and the displayed corank is $p-1$. Whenever $T_A$ is nontorsion, $V$ has rank $p-1$, its whole usual $p$-primary is finite, and
$$
   \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[p]+2(1-\epsilon_q)
       \ \le\ \log_p|\Sha(V/\mathbf Q)[p^\infty]|=j_A-j_C,         \tag{2}
$$
where $\epsilon_q$ is the rank of the original rational residual Selmer localization at $q$.

For every sufficiently large $q$ in the range $p\ge q^\beta$, fixed $\beta>2/3$, the pure trace theorem gives a nontorsion $T_A$, with common content $\nu_A<(p-1)/2$. By (1) each individual content of $T_C$ is then below $p-1$ as well. Write $L_{D,w}$ for the saturated residual orbit lengths on $D$ in these slots. In this range the full auxiliary order is
$$
    \log_p|\Sha(V/\mathbf Q)[p^\infty]|
                 =\sum_w [k_w:\mathbf F_p](L_{C,w}-L_{A,w}).     \tag{3}
$$
Here $k_w$ is the residue field of the CM coefficient ring. The first comparison of the two traces detected equality below a cutoff. Formula (1) keeps the whole excess, including arbitrarily high contents, and (3) interprets it on actual short orbits.

## Choosing a probe when the companion point is invisible

Keep $S=\mathcal O[\zeta_p]$, $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$, and write $H_D$ for the one-inert compact transverse kernel over $S$ on $D$. The [compact kernel argument](../notes/2026-12-12-a-free-two-inert-companion-module-and-the-specialization-of-its-actual-quotient-on-one-primitive-axis.md) identifies it with the primitive compact usual norm kernel. In particular the contents can be taken in this module. For $C$ the initial residual dimension is zero, so a single transverse change gives dimension one and the minimal alternating differential is zero. Thus $H_C$ has rank one, whether or not its actual trace generates it. The reduction of a generator is nonzero in the residual transverse group at $q$. For $A$, denote the single-slot rank by $d$. When $d=1$ use a generator, and when $d>1$ and $T_A$ is nontorsion use the primitive vector obtained by dividing the trace by its content.

Choose $\ell\equiv-1\bmod120p^b$ at arbitrarily large $b$ so that the finite rows at $\ell$ are nonzero on these residual lines and also on $Q$ on $B$. No $A$ row is necessary when $d>1$ and $T_A$ is torsion. These choices are simultaneous by the argument for the single-trace formula: the three residual representations are absolutely irreducible and distinct by their CM eigenvalues at seven, and the three simple translation images are independent. The residual lines come from rational classes after taking signs as in that proof, also on $C$ since its whole residual transverse space in one slot is the line in question. The argument is independent of whether $x_q$ vanishes.

After both changes the residual dimension on $C$ is zero, since the second row detects the first transverse line. On $B$ it is one. Indeed perform the changes in the opposite order, first at $\ell$, killing the line of $Q$, and then at $q$, introducing exactly one dimension by parity and the one-dimensional quotient. Consequently the simultaneous compact kernel for $B$ is free of rank one over
$$
          R=S[G_\ell]/N_\ell,\qquad |G_\ell|=p^b,\quad Y=\tau-1 .
$$
Choose a generator $Z$ of this **compact Selmer** module, and write the two actual double traces as $U=aZ,\ U'=cZ$ for $a,c\in R$. They lie in it by the permutation embeddings. Neither coefficient is assumed to be a unit, and $Z$ need not be a point.

## Cross multiplication over the whole coefficient ring

Write $D_A,D_C$ for the two transverse determinants with both places present, and $\dagger$ for CM conjugation and label inversion. We claim
$$
                            (a a^\dagger D_C)=(c c^\dagger D_A)
                             \quad\text{over }R .                 \tag{4}
$$
Apply the comparison of [the divided central values](../notes/2026-12-12-the-divided-central-value-identity-for-the-two-inert-companion-points-in-the-entire-norm-quotient.md) before dividing by either point coefficient. Its vanishing of the opposite projection uses the residual double dimension zero for $C$, proved above; all fixed local factors are unchanged. For precision, at a full-support character let the rational primitive component of the double norm kernel on $B$ be taken over its CM character field. Its point dimension is at most one because extension to a $p$-adic embedding injects it into the corresponding compact rank-one component. If it is zero both coefficients vanish there. Otherwise choose a rational character-field basis of points on that component. The two coordinates in this basis are algebraic. Their product with their respective complex conjugates gives the ratios to the squared norm of this same basis in the two Gross–Zagier formulas. Cross multiplication thus gives the character identity even if one of the coordinates is zero. The two formulas involve the common derivative, so this operation never divides by that derivative. Changing from this rational basis to the local generator $Z$ multiplies both products by the same scalar at the chosen embedding and its dagger partner; the rational components in question are preserved by dagger, which acts by complex conjugation on their fields. This proves the character identities for the $p$-adic coefficients.

More explicitly the marked equality is $a a^\dagger Z_C=u c c^\dagger Z_A$ for the same single group-ring unit $u$ as in the divided central value comparison, with $Z_C,Z_A$ denoting the Robert arrays. The equality holds in the torsion-free norm quotient by evaluation at all its characteristic-zero components. The two array factors each contain $XY$ times their transverse determinants up to units, by the cofactor argument there. Cancellation of this regular element proves (4). The reference determinant $D_C$ is a unit by the residual dimension zero. Nothing was inverted on the two point coordinates.

## Using the same singular array twice

There is an $S/p^b$-valued singular coordinate $z_\ell$ of the compact generator after the $\ell$ derivative, in each slot. To define it, embed the compact class in the usual group over the compositum, reduce modulo $p^b$ and apply $\sum_{i=0}^{p^b-1} i\tau^i$. The result is invariant under $G_\ell$ by the norm-zero relation, hence descends uniquely over $F_q$ by absence of torsion. Take its singular evaluations at all places over $\ell$ ordered by inverse translates. The array is killed by $N_q$ because all operations commute with $G_q$ and descent is injective on restriction. Its coefficients thus sum to zero; remove the common $X$ by the augmentation ideal isomorphism, as in the free module calculation. This defines $z_\ell$. No Kummer point representative for $Z$ is used.

With the actual transports to $B$ incorporated, write $f_A,f_C$ for the divided finite arrays of $T_A,T_C$ there. The finite–singular comparison applied to the two points separately gives
$$
          f_A=a(X,0)z_\ell,\qquad f_C=c(X,0)z_\ell .
$$
Specialize (4) at $Y=0$ and multiply both sides by $z_\ell z_\ell^\dagger$. We obtain
$$
                          (f_A f_A^\dagger D_C(X,0))
                         =(f_C f_C^\dagger D_A(X,0)).             \tag{5}
$$
In particular no cancellation of $z_\ell$ is necessary.

The valuation of each product of divided finite arrays truncated at $b(p-1)$ is the truncated $j_D$ by the primitive probe choices. For $C$ this is true also if $T_C=0$ or the two contents differ, because the generator was detected on both sides. For $A$ it follows from the generator or the divided trace as appropriate. The one-border calculation in the single-trace formula gives valuation $\min(t_*,b(p-1))$ for $D_A(X,0)$. This calculation of the augmented differential involved only $A$ and the chosen probe, so it requires no condition on $Q$ at $q$. Taking truncated valuations in (5) and allowing unbounded $b$ proves (1).

If the original trace is nontorsion, the rational primitive point orbit already fills the corank in (1), giving the finiteness assertion. The residual size of the transverse $A$ matrix is $s_p+1-2\epsilon_q$ by local duality and the transverse parity change. Exactly one elementary factor is free, so $s_p-2\epsilon_q$ torsion factors contribute at least this length. This gives (2). Finally the [pure trace theorem](../notes/2026-12-12-polynomial-excess-over-half-the-residual-orbit-for-pure-prime-degree-traces-of-the-original-cm-points.md) and [reflection calculation](../notes/2026-12-12-a-real-selmer-line-gives-the-exact-alternative-between-point-norms-and-capitulation-of-the-entire-original-primary-group.md) give the stated bound for both original slots. Each index below $p-1$ gives orbit length $p-1$ minus that index by saturation in the norm kernel, proving (3). It remains to force a sufficiently small excess for infinitely many study primes.
