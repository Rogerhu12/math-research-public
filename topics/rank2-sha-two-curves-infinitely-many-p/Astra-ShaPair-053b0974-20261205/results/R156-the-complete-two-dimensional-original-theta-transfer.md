# R156 — The complete theta transfer at a single auxiliary angle

**Status: proved.** This constructs the full rigidified section on the fixed product $E^2$, for a specified odd Gaussian lift of each original angle, and proves that these actual sections belong to one finite set. Its value at the origin is the original Hamilton table. It does not assert that a new evaluation point obeys the original usual Selmer condition.

Use the markings and exact opposite-prime tables of [R133](R133-a-finite-field-resultant-and-the-absolute-original-hamilton-normalization.md) and [R135](R135-the-absolute-219-by-3-comparison-and-its-finite-field-resultant.md). Write $A=E[\bar\pi]$, $C=E[\pi]$, $E:y^2=x^3-x$. The chosen named residue still has $i_0=i\bmod\bar\pi$. The [R151 common-mark supplement's](R151-supplement-the-two-original-tables-at-a-common-mark-and-their-weil-product.md) odd Gaussian pair $\alpha,\beta$ for $u\in G_Q$ satisfies $N\alpha+N\beta=2Q$ and $\beta_0/\alpha_0=i_0/u$. Fix one such pair. Denote by $V=U$ in the $d=137$ row and $V=P_3$ in the $d=219$ row. Write $\delta=11-4i$ or $3-8i$, respectively. On $E^2$ the original two-variable theta section before change of arguments is
$$
   S(z_1,z_2)=P_d(z_1)V(\bar\delta z_2).
$$
The two line degrees are both $d$. The first section is even, as is the second. The dyadic semicharacters on the two axes coincide: the $U$-character is preserved by an odd Gaussian multiplier, and the extra $t$-character in $P_{219}$ also occurs in $P_3(\bar\delta z)$.

Set
$$
 M=\begin{pmatrix}\alpha&-\bar\beta\\\beta&\bar\alpha\end{pmatrix},
 \qquad D=\operatorname{diag}(\bar\pi,\bar\pi),\qquad
 \mathcal L=\mathscr O_E(T_0),
 \qquad\mathcal N=\mathcal L^{2d}\boxtimes\mathcal L^{2d}.
$$
Use the rigidifications at the origin. There is an identification of rigidified lines $M^*\mathcal L_S=D^*\mathcal N$, where $\mathcal L_S$ denotes the line of $S$. Indeed $M^\dagger M=2Q\,I$, with zero Hermitian off-diagonal. In each column the two odd entries preserve the same semicharacter, giving its square. The target has even powers. These are precisely the Appell–Humbert datum and the rigidification. The identification is defined over $K=\mathbf Q(i)$: equivalently its quotient section is a rational function on $E^2$ whose divisor is defined over $K$; its leading Taylor coefficients at $(O,O)$ are in $K$ from the original normalized unaries.

There is an exact section $S_{d,Q,u}$ of $\mathcal N$ characterized by
$$
 D^*S_{d,Q,u}
       =\bar\pi^{-1}\sum_{t\in A} T_{(t,0)}M^*S.                 \tag{1}
$$
The translations on the right use the deck linearization of $D^*\mathcal N$. To verify descent in the second variable, the reduction of $M$ on $A^2$ has rank one and its first column is nonzero. Consequently $L=\ker M\cap A^2$ is a line complementary to $A\times\{0\}$. On $L$ the two deck linearizations (from $M,D$) differ by a character. Both splittings commute with inversion, which sends lifts to their inverses; since $S$ is even, that character equals its inverse on $L$. As $Q$ is odd the character is trivial. Thus $M^*S$ is invariant under this $L$ in the $D$-linearization, and the sum in (1) is invariant under all $A^2$. Rational Galois invariance and descent give the asserted section over $K$.

In the chart with denominator $U(Y_1)^{2d}U(Y_2)^{2d}$, the restriction at $Y_2=O$ is the one-variable rational function
$$
 F_{d,Q,u}(Y_1)
 =\bar\pi^{-1}\operatorname{Tr}_{[\bar\pi]}
       \frac{\Psi_d(z)}{B_{\bar\pi}(X(z))^{2d}}(Y_1)
 =\bar\pi^{-1}\operatorname{Tr}_{[\bar\pi]}
       \frac{P_d(\alpha z)V(\bar\delta\beta z)}
            {U(\bar\pi z)^{2d}}(Y_1),                           \tag{2}
$$
where $\Psi_d$ is the corresponding true normalized row of the common-conormal formula. The restrictions have only a possible pole of order $2d$ at $T_0$; $[i]$-invariance gives polynomials in $X(Y_1)$ of degrees at most $68,109$.

At $Y_1=O$, the original opposite-prime calibration gives
$$
 H_{137}(u)=-e_{137}s_{137}F_{137,Q,u}(O),\qquad
 H_{219}(u)=-2e_{219}s_{219}F_{219,Q,u}(O).                     \tag{3}
$$
Here the equalities are in characteristic zero. To check the torsion evaluation, use the normalized multiplication ratio on the odd kernel: for $T\in A$, $B_{\bar\pi}(T) U_{\rm ar}(T)^Q=U_{\rm ar}(\bar\pi T)=1$. This is the rigidified identity of R138 (1), used only for this kernel with its own multiplier. The odd-kernel identification on the doubled model preserves the normalized section ratios. The evaluations of the remaining ratio in (2) are therefore precisely $P_{d,\rm ar}(\alpha T)V_{\rm ar}(\bar\delta\beta T)$. Since $\alpha$ permutes $A$, the second argument after reindexing is $(\bar\delta\,i_0/u)(\alpha T)$. This is the original R133 or R135 opposite-prime argument, with both lifts retained in the latter row. The fixed scalar $-1$ or $-2$ comes from the two absolute calibrations. The rule does not conjugate either table.

The sections in (1) range over a finite set in a fixed complex and arithmetic space for each original row. For the archimedean assertion, take normalized Haar probability and the canonical Gaussian metric on the rigidified positive lines. Both $M,D$ preserve the pullback norms of sections, and the identification of equal curvatures and equal metric at the origin is an isometry. The $Q$ summands of (1) are mutually orthogonal. Indeed the $C^2$-line in $\ker M$ contains the nonzero vector $(\bar\beta,\alpha)$, with first coordinate a unit on $C$. The polarization commutator on $A^2\times C^2$ is the product of the perfect $Q$-Weil pairings to power $2d$ (or its inverse, depending on the order of the two entries). Exclude $Q\mid2d$. The $Q$ translates by $(t,0)$ have distinct eigencharacters for this $C$-line in the theta group of the pullback line; the $M$-deck lifts fix $M^*S$. Therefore the norm of the right side is exactly the norm of $S$, since $|\bar\pi|^2=Q$.

For finite places, after one fixed finite extension $E$ has an abelian scheme at all places of the selected integral model; outside the finitely many original bad places it already has good reduction. Extend the fixed symmetric lines with their rigidifications, taking the closure of a horizontal divisor and tensoring a line from the base to normalize the zero section. The rigidified generic identification $M^*\mathcal L_S=D^*\mathcal N$ extends over each good abelian scheme: a vertical divisor on its regular total space with geometrically integral fibres is a multiple of the whole fibre, and its scalar is determined by the rigidification at zero. Multiplying the fixed input $S$ by a fixed integer once suffices to extend it over the integral models. The possible division by $\bar\pi$ in (1) is covered on the entire first factor. For $u_1=[\bar\pi]\times1$, the duality trace on relative top differentials is integral; $u_1^*(\omega\boxtimes\omega)=\bar\pi(\omega\boxtimes\omega)$ in Néron frames. Thus the integral trace on forms identifies in the generic fibre with $\bar\pi^{-1}\operatorname{Tr}_{u_1}$ on functions, including after tensoring by a target line and applying the projection formula. The descended generic section in the second coordinate is integral because $1\times[\bar\pi]$ is faithfully flat. Intersecting with $K$ leaves a fixed integral lattice in the fixed $K$-space $H^0(E^2,\mathcal N)$. At the two embeddings of $K$ the exact norm bound just proved applies to the original data and their conjugates. Discreteness of the lattice now gives finiteness of the actual sections. This proves finiteness simultaneously at every evaluation point; it does not transfer the usual Selmer condition at $(O,O)$ to an arbitrary new evaluation.

## Relation to the registered finite tables

The earlier finite-alphabet results already control the original readings at the origin. The construction here preserves a single actual section of a fixed line on $E^2$, with its full arithmetic lattice and the specified lift, so its values at every fixed algebraic mark are determined simultaneously. Varying the lift can change this section away from the origin. No equality of these extra values with a Mordell–Weil Kummer class is used or proved here. The original normalization on the odd kernel is [R138](R138-the-original-angular-trace-and-the-frobenius-minus-one-division-function.md), with the same multiplier as in (2).
