# The first surviving binomial derivative of the original Hall trace is a positive usual class strict at the same inert prime

**已证明。** 在原 $K=\mathbf Q(\sqrt{-7})$ 导子 $q$ 的同一正比例子族中，原 $136$ 标与完整 Hall 迹的第一个非零二项导数在 $K$ 上给出真 usual $p$-Selmer 类。它在 $q$ 的整个局部化为零，复共轭号为正，导数阶为不超过 $(p-1)/2$ 的奇数。其一阶非零仍待证明。

Use the family, original point $S=2(1-c)\sum_{u\in H}\Phi_{137}(Q_q^u)$ and integral norm-kernel lattice $M$ of [the original long Hall orbit](R1082-a-long-residual-orbit-for-the-complete-hall-trace-on-the-original-elliptic-curve.md). Thus $p>x^{0.67}$, $q\le x$, $q+1=hp$, $G=\operatorname{Gal}(L/K)=\langle s\rangle$ has order $p$, $L/K$ is totally ramified at the unique place above $q$, and $X=s-1$. Write
$$
 r=\max\{i:S\in X^i (M\otimes\mathbf Z_p)\}.
$$
That result gives $0\le r<(p-1)/2$.

We use two fixed non-torsion points $P_+\in E_{137}(\mathbf Q)$ and $P_-\in E_{137}(K)^-$, the latter corresponding to a non-torsion rational point of $E_{959}$ under the fixed quadratic twist isomorphism. Their fixed finite indices in a saturated group are immaterial here. The analytic rank of $E_{959}$ is one, so away from a finite set of $p$ its usual mod-$p$ Selmer over $\mathbf Q$ consists exactly of that rational point line by Gross–Zagier and Kolyvagin. For odd $p$ twist descent gives the identical assertion for the negative summand over $K$. These are the fixed positive and negative points used in the original minus-seven constructions.

The reductions of these points in $E_{137}(\mathbf F_{q^2})/p$ can both be required nonzero on the same family. On the rational models $E_{137}$ and $E_{959}$, reduction at $q$ has $q+1=hp$ rational points since $q$ is inert in $\mathbf Q(i)$, and $p\nmid h$. Vanishing in the rational reduction modulo $p$ forces $[h]P$ to reduce to the origin. For a fixed non-torsion rational point the sum, over $k\le 2x^{0.33}$, of the log denominators of the $x$-coordinates of $[k]P$ is $O(x^{0.99})$: the height of each is $O(k^2)$ by the canonical height. Outside fixed bad primes all such vanishing primes divide these denominators. This removes $o(x/\log x)$ primes for both points. Over $\mathbf F_{q^2}$ the rational and twisted lines inject in $E_{137}(\mathbf F_{q^2})/p$ by the degree-two projectors. Its two local Frobenius signs each have dimension one since $q+1$ has exact $p$-valuation one and $\operatorname{Fr}_q^2=-q$ on this CM curve. Hence the two specified local Kummer classes span the whole finite local condition.

All assertions involving points modulo $p$ below use their genuine Kummer image. For all sufficiently large $p$, $E_{137}(L)[p]=0$. To see this, over $I K$ the good $p$-adic CM torsion field has, for $p$ large, prime-to-$p$ Cartan residual degree and contains a central scalar different from one, by the main theorem of complex multiplication (equivalently use the openness of the CM Cartan image, excluding its fixed index). A cyclic $p$-extension over $K$ cannot remove this action over $I K$. In particular global $H^0(L,E[p])=0$ and restriction identifies
$$
 H^1(K,E[p])\simeq H^1(L,E[p])^G
$$
by inflation–restriction. Torsion in $E(L)$ is prime to $p$; one may use $E(L)\otimes\mathbf Z_p$ throughout.

For $0\le j<p$ use the actual integral binomial sum $D_j=\sum_{a=0}^{p-1}\binom{a}{j}s^a$. In $\mathbf F_p[G]$ it is
$$
 D_j=(-1)^j s^j X^{p-1-j}.
 \tag{1}
$$
Apply the $j$th divided polynomial derivative to $\sum_{a=0}^{p-1}s^a=(s-1)^{p-1}$ in characteristic $p$ before multiplication by $s^j$. The actual $S$ has norm zero. Since the quotient $M/X^r M$ is $p$-primary, one can choose $T\in M$ with $S=X^r T$ in the integral torsion-free lattice and $T\notin XM$. On $M\otimes\mathbf Z_p$, $X^{p-1}$ is $p$ times a unit of $\mathbf Z_p[\zeta_p]$. It follows that the first $j$ with $\kappa_L(D_j S)\ne0$ is exactly $j=r+1$. The class is $G$-fixed; equation (1) on its socle gives
$$
 \kappa_L(D_{r+1}S)=(-1)^r\kappa_L(D_1 T).
 \tag{2}
$$
We write $y\in H^1(K,E[p])$ for its unique descent. Complex conjugation sends $s$ to $s^{-1}$ and $S$ to $-S$ exactly. On (1) its effect on the socle class is multiplication by $-(-1)^{p-2-r}=(-1)^r$. Thus $c y=(-1)^r y$.

At every finite $v\nmid q$, $L/K$ is unramified. At good reduction places a locally usual restriction descends to the usual condition. Indeed over a finite unramified extension the norm on the local point group is surjective. On the finite reduction this follows from Lang's theorem (the norm morphism on finite-field rational points is onto, by the Lang map and the identity $\operatorname{Fr}^d-1=(\operatorname{Fr}-1)N$ on algebraic points). Norm is onto on each graded formal group quotient by the finite-field trace, and successive approximation proves surjectivity on the whole formal group; this includes $v\mid p$. Local Tate duality then gives trivial relative Weil–Châtelet kernel. At the finitely many bad-reduction places the same proof applies to the connected Néron fiber and the formal group. The component-group orders remain bounded in unramified extensions by the geometric component-group order at the fixed place. Since $p$ avoids these fixed orders the relative kernel has no $p$-part. At complex places the condition is automatic. Therefore $y$ is usual at every $v\nmid q$.

At the place over $q$, restriction to $L_q$ is actually zero. The extension is totally ramified, so the reductions of all $s^aT$ coincide. The reduction of $D_1 T$ is $\binom p2\widetilde T$, divisible by $p$. Since multiplication by $p$ is an isomorphism on the formal group at $q$, that point is locally divisible by $p$. If replacing the chosen integral representative of $T$ changes a norm by torsion, multiply it by an integer congruent to $1\bmod p$ that kills the prime-to-$p$ torsion. This preserves (2) and ensures $N_GT=0$ as a literal point. We then have $\widetilde T\in E(\mathbf F_{q^2})[p]$. Also $E[p]$ is already constant over $K_q$ because $\operatorname{Fr}_q^2=-q\equiv1\bmod p$. Thus $\operatorname{loc}_q y$ is in the purely transverse inflation from $\operatorname{Hom}(G,E[p])$ and has zero value at a Frobenius lift fixing $L_q$.

Its precise inertia value is, with the arithmetic generator lifting $s$,
$$
 \operatorname{red}\big(y(\tau)\big)=(-1)^{r+1}\widetilde T .
 \tag{3}
$$
Indeed choose $R$ with $pR=D_1T$. The relation $X D_1=p-N_G$ gives the descent formula $\tau R-R-T$ for $D_1 T$. On all lifts of $s^k$ one subtracts $\sum_{i=0}^{k-1}s^iT$, which is a cocycle because $N_GT=0$. The first two terms have equal reduction since $\tau$ is inertia, and reduction on $E[p]$ is injective at $q$. Equation (2) gives the sign in (3). No identification of the $q$-component from the characteristic-zero logarithm at $p$ is involved here.

Pair $y$ successively with the two global point classes $P_+,P_-$. All local Tate pairings away from $q$ vanish by self-orthogonality of the usual Kummer condition. Global reciprocity therefore kills both local pairings at $q$. The two fixed point readers span the full finite plane there, and the annihilator of the finite plane is the finite plane itself. The inflation from the totally ramified cyclic $p$-extension has zero intersection with the unramified (finite) plane. Hence
$$
 \operatorname{loc}_q y=0,\qquad \widetilde T=0,\qquad
 0\ne y\in\operatorname{Sel}_p(E/K).
$$
The equality for $\widetilde T$ refers to the norm-zero representative just chosen; without the harmless prime-to-$p$ multiplier it says precisely that the $p$-part of the reduction is zero. If $r$ were odd, $y$ would lie on the negative usual Selmer line spanned by $P_-$. Its reduction at $q$ is nonzero, contradicting strictness and $y\ne0$. Thus $r$ is even and $j=r+1$ is odd. The new $\operatorname{Sel}_p(E/K)^+$ class is obtained from this complete original Heegner trace at its first surviving order. The argument gives neither $r=0$ nor a determination of its image in the usual Shafarevich–Tate group.