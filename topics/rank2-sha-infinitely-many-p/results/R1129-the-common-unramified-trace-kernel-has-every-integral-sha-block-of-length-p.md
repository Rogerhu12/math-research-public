# R1129. The common unramified trace kernel has every integral Sha block of length p

**已证明。** 在R1128的同一真实p²平面，每个单位mixed域L上，U/L的完整迹核B_*同时是真两轴的base change。其整个通常群F满足pF=F[π]，精确F=(W[ζ_p]/π^p)^{d+2}；两轴真实corestriction联合满。原E的Sha(E/U)[p]对同一各mixed L的Sha(E/L)[p]的norm满，但该p阶源不自动可除。


Use the two even disjoint ray blocks of sizes $2,d$ in *A plane of original rays with zero usual Selmer group on the full double trace kernel*, at depth one, $p\ge5$. Put $S=\operatorname{Sel}_p(E/I)$, $r=d+2$, let $M\subset S$ be the actual two-dimensional point plane, and write $D=\Sha(E/I)_{\rm div}[p]$. The chosen Frobenius rows are jointly independent, $X_i\subset S$ is the kernel of block $i$, and $X_1\oplus X_2=S$, of respective dimensions $d,2$. Write $U=H_1H_2$, $G_i=\langle r_i\rangle$, choose $u\in\mathbf F_p^\times$, and let $K=\langle \rho\rangle=\langle r_1r_2^u\rangle,\ L=U^K$. In particular $U/L$ is unramified at finite places and split above the two blocks, $p$, and the fixed bad places (or use the stated bad-place vanishing). Indeed the entire decomposition group at an active prime in $U/I$ is contained in its single axis and has trivial intersection with $K$.

Let
$$
 B_*=\ker(\operatorname{Tr}_{U/L}:\operatorname{Res}_{U/L}E\to E),\qquad
 F=\Sha(B_*/L)[p^\infty],\qquad O=W[\zeta_p],\quad\pi=\rho-1 .
$$
This is a single finite group on a single actual abelian variety, simultaneously identified with the base changes to $L$ of $B_1$ and $B_2$; these identifications reindex the split elliptic coordinates using $K\simeq G_i$. The original rational factors in $\operatorname{Res}_{L/I}B_*$ are among the nontrivial axes and mixed constituents of $\operatorname{Res}_{U/I}E$, so $B_*(L)$ has rank zero and $F$ is finite by the even-block theorem. Then
$$
 pF=F[\pi]=\operatorname{res}_{L/I}\Sha(B_1/I)[p^\infty]\ \oplus\
             \operatorname{res}_{L/I}\Sha(B_2/I)[p^\infty],\qquad
 F\simeq (O/\pi^{p})^{d+2}.
$$
The pair of actual corestrictions $F\to\Sha(B_1/I)[p^\infty]\oplus\Sha(B_2/I)[p^\infty]$ is surjective. The two images inside $F[\pi]$ have their original residual gauges $X_i$.

## The residue group and the splitting kernel

In the unit-slope field $L$, the full trace-kernel group for $L/I$ is zero, and the finite elementary divisors of $\Sha(E/L)[p^\infty]$ are exactly the old ones enlarged by one in exponent, by the previous common-norm calculation. All points are old. Therefore $\operatorname{Sel}_p(E/L)$ has dimension $d+2$. Restriction of $S$ is injective since $E[p](L)=0$, and exhausts this group. For $B_*[\pi]$, use the true constant-tuple inclusion of $E[p]$. All ordinary residual local conditions for $B_*$ are precisely those for $E$ over $L$. The comparison is the split product at $p$ and the fixed bad places. At every other finite place of good reduction both the original representation and the angular character are unramified since $U/L$ is unramified. On the discrete unramified faithful coefficient, Frobenius minus one is surjective: its characteristic-zero eigenvalues are the elliptic Weil numbers times roots of unity, hence are distinct from one. The inverse image of the discrete zero condition is then the full unramified residual subgroup, and an image coboundary cannot kill a nonzero inertia value (inertia is trivial on the entire coefficient). As there are no global residual invariants, and $B_*(L)$ has rank zero and no $p$-torsion, this proves
$$
 F[\pi]=\operatorname{res} S.
$$
Restriction of the two actual finite axial groups sends $X_i$ to the corresponding complementary subspaces, because the constant-tuple residual frame is preserved under the coordinate reindexing up to a unit.

Let $C=\Sha(E/U)[p^\infty]$. The natural map $j:F\to C$ is induced by $B_*\subset\operatorname{Res}_{U/L}E$. The full geometric trace sequence shows its kernel is the image of $E(L)/N E(U)$ on the primary parts, which is $M\simeq k^2$. Every such class is locally trivial: at good unramified places the point norm is onto and the remaining places split. Indeed locally the norm is onto on the connected special fibre by Lang and on the successive formal quotients by unramified trace. The actual integral point lattice over $U$ is the old one. All its classes in the quotient are $G_1\times G_2$-fixed and killed by $p$. Also $\pi M=0$ since the automorphism $\rho$ induces the identity on the trace target $E$. The inclusion of this kernel in $F[\pi]=\operatorname{res}S$ is exactly its elliptic Kummer point plane up to a unit: restricting the constant-tuple representative to $U$ kills precisely that old plane, since the full elliptic $\Sha(E/I)[p^\infty]$ restricts injectively to $U$.

## Joint corestriction and the group-ring identity

Let $F_i=\Sha(B_i/I)[p^\infty]$. Under Shapiro, $F$ is the ordinary group over $I$ of the subvariety of $\operatorname{Res}_{U/I}E$ of arrays with zero sums along the cosets of $K$. The $G_i$ act on it and $N_K=0$ as an actual morphism. For the descent $B_*\cong B_{1,L}$, the axis $G_2$ on its arrays acts on the $L/I$ factor, trivially on the original $H_1/I$ angular coordinate. Consequently $N_2$ on $F$ is exactly restriction composed with corestriction through $F_1$. Interchanging axes gives $N_1$ through $F_2$. The two dual restriction maps jointly inject $F_1^\vee\oplus F_2^\vee$ into $F^\vee$, where these symbols denote the ordinary primary groups of the dual abelian varieties: they give the same complementary residual spaces $X_1,X_2$ in the dual. In detail use the actual symmetric isomorphisms between quotient and augmentation in R1122. For common generator $\rho$, the ratio of the two identifications attached to generators $\rho,\rho^a$ is $(\rho^a-\rho^{-a})/(\rho-\rho^{-1})\in O^\times$; it reduces to $a\in\mathbf F_p^\times$. Thus transporting either actual dual frame multiplies the corresponding residue subspace by a scalar. No dual determinant or different changes the socle dimensions. Perfect primal–dual Cassels–Tate pairings on these finite groups give the asserted simultaneous corestriction surjectivity and identify the image of $N_1+N_2$ with $F[\pi]$.

Write $T_i=r_i-1$. The earlier **integral** double-kernel vanishing gives $T_1T_2 C=0$, hence $T_1T_2F\subseteq\ker j=M$. On $M$ both $T_i$ vanish and $pM=0$. Therefore for the honest endomorphisms on $F$,
$$
 N_K-N_1-N_2+p
   =\sum_{j=0}^{p-1}(r_1^j-1)(r_2^{uj}-1)
   =u\sum_{j=0}^{p-1}j^2 T_1T_2=0.
$$
For the last equality $p\ge5$ suffices. As $N_K=0$, this proves $p=N_1+N_2$ on $F$, and hence $pF=F[\pi]$. Since $p$ is a unit times $\pi^{p-1}$, the elementary-divisor theorem over $O$ forces every summand to have exponent exactly $\pi^p$; longer summands have $p$-image of length larger than one, and shorter ones cannot contribute their own socle. There are exactly $d+2$ summands.

## Actual mixed norm on elliptic p-torsion

Every element of $\Sha(E/L)[p]$ is the restriction of some old $x\in\Sha(E/I)[p]$, since the residual dimensions agree and elliptic primary restriction is injective. Choose $z\in F[\pi]=\operatorname{res}S$ above $x$. Its image under $j$ is $\operatorname{res}_{U/I}x$, by the original constant tuple. By $pF=F[\pi]$ there is $f\in F$ with $pf=z$. The common-norm theorem on $L/I$ gives $p\Sha(E/L)[p^\infty]=\operatorname{res}_{L/I}\Sha(E/I)[p^\infty]$, so take $v\in\Sha(E/L)[p^\infty]$ with $pv=-\operatorname{res}_{L/I}x$. Then $j(f)+\operatorname{res}_{U/L}v$ lies in $\Sha(E/U)[p]$. Its corestriction to $L$ is $-\operatorname{res}_{L/I}x$, since norm kills the entire geometric $B_*$ subvariety. Thus
$$
 \operatorname{cor}_{U/L}\Sha(E/U)[p]=\Sha(E/L)[p].
$$
The preceding common-operator identity shows the same chosen element has the same target $x$, after all groups are included in $C$, simultaneously at all unit slopes. This finite-level norm surjectivity includes the old divisible socle.

Lastly $j^{-1}(C_{\rm div})$ is precisely the inverse image of $D$ under $F[\pi]=S\to\Sha(E/I)[p]$. Indeed the $U$-split coordinates of a class mapping into $C_{\rm div}=\operatorname{res}A_{\rm div}$ are repeated equal old elements, since all their conjugates are equal. Their trace vanishes, so each belongs to $\operatorname{res}D$. Subtract a matching constant-tuple socle lift; the difference lies in $M$. This also proves the other inclusion. By CT adjunction the faithful split-field norm is exactly the orthogonal of this subspace in the finite dual pairing. It does not follow that its image after descending an axis is the whole $F_i$; an axially restricted $p$-torsion element has back-corestriction zero. The result proves no bound on the old divisible corank.


## Dependencies and actual objects

The integral cross-kernel, the common norm operator and the exact finite elementary-divisor shifts used here are all [R1128](R1128-full-double-trace-kernels-and-all-depth-norms-of-the-original-usual-sha.md). The actual symmetric quotient-to-kernel isomorphism is [R1122](R1122-governing-rays-realize-the-whole-base-residual-sha-on-faithful-rank-one-quotients.md), and the residual gauges are [R1127](R1127-two-original-rays-prescribe-mixed-pairings-and-deepen-every-old-finite-sha-divisor.md). Root review checked the subgroup actions on the single Shapiro variety, the geometric splitting kernel M, the two dual residue subspaces, and the equality of actual norm operators before taking any quotient.
