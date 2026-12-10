# R1646 — Simultaneous index preservation and the third conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-top-cyclic-digit-and-simultaneous-index-preservation-on-mixed-heegner-conductors.md)。以下保留全部证明正文。

# The top cyclic digit, simultaneous index preservation, and a third Heegner conductor

Retain the shifted initial primes, the negative quadratic field $F=\mathbf Q(\sqrt{-11})$, and the fixed parametrization of $E:y^2=x^3+225$ of [the mixed trace estimate](../notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md). Write $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. For each initial prime $i$ the actual order-$p$ trace $R_i$ is nontorsion of even uniformizer order $b_i<(p-1)/2$. The finite positive localization on the two rational points is nonzero and the negative twist generator $T$ has primitive reduction at $i$.

For $d=4$ we can choose one new $j$ and an increasing number $M$ of initial primes over the same $p$ such that, for at least $M-3$ of the pairs, at least $p-1-b_i$ nonzero slopes $a$ have
$$
              R_{ij,a}\text{ nontorsion},\qquad b_{ij,a}\le b_i,
              \qquad
              \Sha(H_{ij,a}/F)[p^\infty]\simeq\mathbf F_p^2 .       \tag{1}
$$
In fact each of these orders is even. One can take any $M$ available in the shifted fiber with $M\le p^{1/5}$, for all large $p$. The available fiber has power-growing size for infinitely many $p$. If only two initial primes are used, at least one of them gives (1), by the two-anchor prescription. Each retained pair kills the entire original $\Sha(E/\mathbf Q)[p]$ after restriction to its common bicyclic field. All the new choices at each fixed $p$ occur for infinitely many $j$.

If $b_i=2$ for one of the pairs satisfying (1), then all the indicated mixed traces have order exactly two, and the **actual two cubic Heegner classes** of that pair are a basis of the original $\Sha[p]$. It is also possible to adjoin one further prime to any chosen slope in (1), retaining a nonzero trace with no increase in order and obtaining a trace kernel over $F$ whose entire usual $p$-primary Tate–Shafarevich group is zero.

## The top value is a genuine positive Selmer evaluation

More generally, let $D/F$ be a degree-$p$ ring class subextension and $R$ a nonzero trace in its norm-zero lattice $A$. Put $w=\sigma-\sigma^{-1}$, suppose $cR=-R$, and suppose $R$ has even order $b$ and $0\le b<p-1$. Let $Q=w^{-b}R$ in the completed lattice. It is primitive and has negative geometric sign. Its usual $z$-Kummer class for the trace kernel ($z=\sigma-1$) is nonzero and has positive arithmetic sign: using the exactly skew parameter $w$ makes the sign reversal literal, and replacing it by $z$ on the residual group is multiplication by a common nonzero scalar. Over $D$ this class is the ordinary Kummer class of $D_1Q$ in the diagonal $E[p]$, by the [cyclic coordinate calculation](../notes/2026-12-10-the-mixed-first-bockstein-on-the-two-cubic-heegner-classes-of-the-original-curve.md). On $A$ one has $zD_1=p$, and $p$ is an associate of $z^{p-1}$. Hence
$$
                  D_1Q\bmod p
            \ \in\ \mathbf F_p^\times\, z^{p-2-b}R\bmod p .          \tag{2}
$$
For the scalar assertion note that $z^{p-2-b}R$ generates the socle of its cyclic submodule of $E(D)/p$, which has length $p-1-b$. An arbitrary unit of the cyclic integer ring acts on this socle by its nonzero residue. These statements are independent of choices of a representative modulo prime-to-$p$ torsion.

For a single initial prime $i$ its switched positive Selmer group is $\ker L_i$ in $S=\operatorname{Sel}_p(E/\mathbf Q)$, where $L_i$ is the finite row: the relaxed image at the single place is already the full finite positive line. Thus (2) is read by a specific nonzero $x_i\in S$. Choose the positive row $L'$ at the new prime so that $L'(x_i)\ne0$ for all $i$, as well as $L'|_{E(\mathbf Q)/p}$ independent of every old rational row. These are at most $2M$ proper hyperplanes in $S^\vee$. For $2M<p$ their union does not fill the space. The complete two-step Chebotarev prescriptions preserve this row. At a compatible prime of $D_i$ over $j$ the reduction of $z_i^{p-2-b_i}R_i$ is then nonzero modulo $p$ by (2): the field $D_i/F$ splits there, and unramified Kummer evaluation agrees with the finite reduction.

Recall the integral support argument. If the reduction modulo $p$ of $z_i^k R_i$ is nonzero, at least $k+1$ of the mixed slopes have $b_{ij,a}<p-k$. Otherwise take $k$ slopes covering all the exceptions, form the product of their annihilators $\sigma_i\sigma_j^a-1$, and apply it to $pU_{ij}=\sum_aR_{ij,a}$. Each surviving summand after division by $p$ belongs to the uniformizer times its own norm-zero lattice, and therefore reduces to zero at $j$. Inertia would then give zero for $z_i^kR_i$ and all its translates, since the complete lower trace specializes by the unit $g_j$ and Frobenius. At $k=p-2-b_i$ we get at least $p-1-b_i$ slopes with $b_{ij,a}\le b_i+1$.

For a pair with independent Bocksteins in dimension four, every nontorsion slope has a rank-one lattice whose sole liftable residual line is positive. Thus a primitive generator modulo the uniformizer has negative geometric sign, by the same sign reversal in the cyclic Kummer map. The point $R_{ij,a}$ has negative geometric sign as well. Division by $w^{b_{ij,a}}$ shows that $b_{ij,a}$ is even. Since $b_i$ is even, the bound just obtained is exactly the bound in (1). Its group formula and the common capitulation assertion follow from [the two-prime result](../notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md).

## One common new row at many initial conductors

We justify that the number of simultaneously independent pairs can be as asserted even when all initial rows are different. Put $A=\ker L'$ and $S_i=A\cap\ker L_i$; these spaces have dimensions three and two. Write $u_{ij}$ for the negative switched test with singular coordinates $+1,-1$, normalized using $T$. As in [the absolute and relative prescription](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md), impose $u_{i0}|_j=0$ so that $u_{ij}=u_{0j}+u_{i0}$.

For the $\chi_j$ term, solve $dy=-\chi_j\cup x$ for every $x\in A$: at $j$ the input is zero, at the old places the new field splits, and elsewhere one has unramified local solutions. Global solvability uses $\Sha^2(F,V)=0$. Fix the local lifts linearly, using zero second coordinate at all the initial places. For $x$ not strict at an initial place this prescription still defines a linear pairing by the sum of local defects with $u_{ij}$; its restriction to $S_i$ is the actual obstruction component. Write $\Gamma$ for this functional using $u_{0j}$, on all of $A$.

The governing cochain $df_{x,u_{i0}}=e(x\cup u_{i0})$ also exists for every $x\in A$. The only extra local issue is at the inert initial places $i,0$ where $x$ need not be strict. The restriction over $F$ of the cup of the positive $x$ and negative $u_{i0}$ has local invariant equal to its own negative, since the nontrivial conjugation preserves the place and acts trivially on the local Brauer invariant. Hence this invariant is zero for odd $p$. Elsewhere both classes are finite. Restriction of degree two and Brauer reciprocity give global solvability with the original twisted coefficient. The same reciprocity computation applies to these extended functionals: at each initial place $\chi_j=0$ and the local second coordinate is zero regardless of $x$. We may consequently prescribe functionals $\Delta_i$ on $A$, with $\Delta_0=0$, so that
$$
                       b_j^{ij}=(\Gamma+\Delta_i)|_{S_i}             \tag{3}
$$
for a single unknown $\Gamma\in A^\vee$. Simultaneously prescribe each absolute $b_i^{ij}$ arbitrarily on $S_i$. In the proof of the prescription theorem the commutators of the $x$ and $u_{i0}$ translations now control the entire $A$ rather than just the common strict subspace. The two kinds of commutators remain independent, the initial $u_{i0}$ being independent by their singular coordinates. The choice is compatible with the already fixed top evaluations $L'(x_i)$.

Choose any nonzero $v_i\in S_i$. Prescribe $b_i^{ij}$ nonzero with kernel $\mathbf F_p v_i$. Dependence of the two forms can occur only if $\Gamma(v_i)=-\Delta_i(v_i)$. Choose scalar offsets $d_i$ independently and uniformly in $\mathbf F_p$ for the moment. The expected number of occurrences of four distinct equations $\Gamma(v_i)=d_i$ at some $\Gamma\in A^\vee$ is at most $\binom M4 p^3/p^4$. For $M\le p^{1/5}$ it is less than one. Fix a choice for which no point satisfies four. Translate the ambient variable $\Gamma$ by a linear form taking value $d_0$ on $v_0$; the resulting offset for $i=0$ is zero, as required. Prescribe the remaining offsets by the $\Delta_i$. This proves that at most three pairs fail for the actual $\Gamma$. The sharper two-initial-prime assertion uses one common nonzero vector of $S_0\cap S_1$, as in the mixed construction.

## The actual cubic classes and a third conductor

In dimension four the original residual $\Sha[p]$ has dimension two. Thus each rational one-prime Heegner residue vanishes: a nonzero such residue forces the original whole $p$-primary group to be zero by the single-orbit result. The two-prime calculation therefore gives $b_{ij,a}\ge2$ for all slopes. When $b_i=2$, (1) gives at least $p-3$ slopes with equality. On any of them the divided point $W_a=R_{ij,a}/w^2$ is primitive. Its $z$-Kummer class is consequently nonzero. The exact cubic identity and first-obstruction identities give
$$
       a^2 x_{21}-a x_{12}\ne0,\qquad
       b_i^{ij}(x_{21})=b_j^{ij}(x_{12})=0,\qquad
       b_j^{ij}(x_{21})=-b_i^{ij}(x_{12}).
$$
In the two independent dual coordinates the two vectors are $(0,h)$ and $(-h,0)$. Hence $h\ne0$ and the actual cubics form a basis. In particular *every* nonzero slope then has order exactly two, since its cubic is nonzero.

Fix a nontorsion slope in (1) and write $D/F$ for its cyclic field. Its residual positive group is $S_i$ of dimension two and its negative group is the one line $u_{ij}$. The positive class $x_D$ of its primitive point in (2) lies in $S_i\subset S$. Choose a further auxiliary prime $k$, split in $D/F$, where the finite localizations of $x_D$ and $u_{ij}$ are both nonzero, and $p\parallel\ell_k+1$. Both choices are possible by the independent translations of the positive and negative residual modules, including for the negative class ramified at $i,j$. The residual local conditions for the cyclic characters nontrivial both on $D$ and on $D_k$ keep the two old transverse conditions and switch at the new place $k$. On each sign the previously finite image at $k$ is nonzero by construction. Its line is therefore the whole maximal isotropic relaxed image at this one place on that sign; switching removes one dimension in each sign and introduces none. The new residual dimensions are one positive and zero negative. This argument uses the switched structures at the old places in Poitou–Tate; they are self-dual.

The support calculation applies to the two cyclic factors $D,D_k$ with lower trace $R_{ij,a}$. To see the actual conductor, first trace the full three-prime point down the old slope kernel and the three prime-to-$p$ subgroups. The resulting point of $E(DD_k)$ has zero norm in either remaining factor by the old Euler relations. Its reduction at $k$ is the unit $g_k$ times Frobenius on $R_{ij,a}$, with compatible conjugates, and the top term is detected by $x_D$. Thus there are at least $p-1-b_{ij,a}$ nonzero slopes with order at most $b_{ij,a}+1$. The positive-only residual line is then filled by the genuine lattice; the entire usual $p$-primary Tate–Shafarevich group of each corresponding trace kernel is zero. Its primitive residual generator is again geometrically negative. This removes the possible extra one in the bound.

For $r$ entirely nontrivial cyclic coordinates the trace to a nonaxis slope always contains $r-1$ uniformizers in its own lattice. Indeed write the slope trace as a product of $r-1$ cyclic norms for independent kernel generators $\sigma_i\sigma_r^{a_i}$. The difference of each such norm from $N_i$ has the factor $\sigma_r-1$ in the integral group ring. All $N_i$ kill the full point and commute with these factors. Successive division leaves a vector in $\ker N_r$, on which $\sigma_r-1$ is injective; invariance of the divided vector under the slope kernel follows from that of the undivided one. In particular when the original initial order was two the indicated three-prime orders are exactly two. This geometric normalization permits a primitive divided point at three primes while the original one-prime order is positive. It does not by itself force a smaller one-prime order.

## 补证：The three-prime Kolyvagin class from finite localization

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-three-prime-kolyvagin-class-from-the-mixed-bockstein-and-a-finite-localization.md)。以下保留全部证明正文。

# The actual three-prime Kolyvagin class from a mixed Bockstein and a finite localization

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, and $V=E[p]$. Use two auxiliary conductors $i,h$ inert in $F$ and in the CM field as in [the mixed first Bockstein calculation](../notes/2026-12-10-the-mixed-first-bockstein-on-the-two-cubic-heegner-classes-of-the-original-curve.md). Their positive rational localization rows are independent, the fixed generator $T$ of the negative twist has primitive reduction at both, and the two ordinary one-prime Heegner residues vanish. All the formulas allow the unramified study-place case of [the integral trace comparison](../notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md). Take $p$ sufficiently large, in particular $p>5$.

Write $S_0$ for the common strict positive group, $u$ for the one normalized negative transverse test for this pair, and $b_i,b_h$ for its first Bockstein forms on $S_0$. Write $A=x_{21}$ and $B=x_{12}$ for the two actual cyclic cubics, with the indices in the order $i,h$. At a further auxiliary prime $k$, inert in both imaginary fields and with $p\parallel \ell_k+1$, let $L_k$ be the original positive finite row in a fixed basis $v_+$ of the fixed line of the rational residual Frobenius. Let $D_k$ be the new degree-$p$ ring class subextension, split at the fixed old and study places. Let $t_k$ be the local Tate invariant of a $V$-cocycle with tame inertia value $v_+$ at the generator mapping to $\sigma_k$, paired with the unramified localization of $u$. Use the transverse cocycle inflated from the ramified local degree-$p$ extension (adding an unramified cocycle does not affect this invariant). We view all these coordinates over the prime of $F$; its Frobenius acts trivially on $V$. In particular $t_k\ne0$ exactly when $u$ has nonzero finite value at $k$.

Let $X$ be the Kummer descent of $D_1^{(i)}D_1^{(h)}D_1^{(k)}$ applied to the actual three-prime Heegner point after all prime-to-$p$ traces. It is invariant modulo $p$ and descends uniquely because the compositum has no $p$-torsion. Then $X\in S_0$, its localization at $k$ is zero, and with the stated orientations
$$
                  b_i(X)=-t_kL_k(A),\qquad
                  b_h(X)=-t_kL_k(B).                               \tag{1}
$$
This evaluates the first Bockstein on a standard three-prime Heegner class; the two auxiliary differentials are those of the old pair.

Suppose in particular $\dim S=4$, the two forms are independent and one initial trace has order two as in [the index preservation theorem](../notes/2026-12-10-the-top-cyclic-digit-and-simultaneous-index-preservation-on-mixed-heegner-conductors.md). Then $A,B$ form a basis of $S_0$ which maps isomorphically to the original $\Sha[p]$. Formula (1) shows that every projective line of this original group is generated by the image of an actual standard three-prime Kolyvagin class with the **same first two primes**. To realize a line, prescribe $L_k|_{S_0}$ with that kernel and choose $u|_k\ne0$; positive and negative residual translations are independent as in the two-anchor Chebotarev argument. One can retain $T|_k\ne0$ since $T$ and $u$ are independent by the latter's singular coordinates. There are infinitely many new primes for each such choice. This implication concerns the original finite residual group, whether or not its classes are infinitely $p$-divisible.

## A divided cocycle for the old trace kernel

For $a\in\mathbf F_p^\times$ use the old cyclic field $D=(D_iD_h)^{\langle\sigma_i\sigma_h^a\rangle}$ with generator $\sigma=\sigma_h$, $z=\sigma-1$, and $H=\ker(\operatorname{Tr}_{D/F}:\operatorname{Res} E\to E)$. Write $R_a$ for the old traced point. Both one-prime tests being zero gives $W=R_a/z^2\in H(F)\otimes\mathbf Z_p$. Its $z$-Kummer class in the diagonal $V$ is exactly
$$
                           x_a=a^2 A-aB .                            \tag{2}
$$
Indeed over $D$ it is the ordinary Kummer class of $D_1W=pR_a/z^3$. On the zero-norm component $z^3D_3/p\equiv1\bmod z$. Since $R_a/z^2$ is integral, the difference between $D_3R_a$ and $pR_a/z^3$ is divisible by $p$. Unique Kummer descent and the cubic identity give (2). Using $z$ rather than $\sigma-\sigma^{-1}$ removes the factor four in this formula.

Let $U$ be the three-prime point projected to $DD_k$, using the full old slope trace. Both remaining cyclic norms kill $U$. Moreover $U/z$ is integral in the old norm-zero lattice over $D_k$: before the slope trace its two old coordinate norms are zero, and the difference between the slope norm and the $i$-coordinate norm has the factor $\sigma_h-1$. Invariance of its quotient under the slope kernel follows by injectivity of that difference operator on the $h$-norm-zero lattice.

Define $C=D_1^{(k)}U/z\in H(D_k)\otimes\mathbf Z_p$. Then $(\sigma_k-1)C=pU/z$. The element $pU/z^3$ is integral since $p$ has order $p-1$ in the old cyclotomic coefficient ring. The cyclic cocycle $\phi$ on $\operatorname{Gal}(D_k/F)$ defined by
$$
                           \phi(\sigma_k)=pU/z^3
$$
is well-defined since $N_kU=0$, and $z^2\phi(g)=(g-1)C$. Choose a $z^2$-division point $Y$ of $C$. The formula
$$
                          gY-Y-\phi(g)
$$
defines the unique global descent $\widetilde X_a\in H^1(F,H[z^2])$ of the $z^2$-Kummer class of $C$. Equivalently this is the usual division-point computation in the $p$-adic completion, using the integral cyclic cocycle and reduction modulo $z^2$. Its residual class (projection by $z$) over $DD_k$ is the ordinary Kummer class of $pD_1^{(k)}U/z^2$ by the cyclic coordinate formula. It equals minus the class of $D_2^{(D)}D_1^{(k)}U$: on the old zero-norm component
$$
                     zD_2^{(D)}=-\sigma D_1^{(D)}+\binom p2,
                     \qquad D_1^{(D)}=p/z,
$$
and $D_1^{(k)}U/z$ is integral. Modulo $p$, expanding $\binom{y-a x}{2}$ before the old slope trace eliminates both pure terms by the old norms and leaves $-a xy$. Thus the residual class of $\widetilde X_a$ is $aX$.

## The single local defect

At the old ramified places the new field splits (their ideals in $F$ have rational generators). The class $\widetilde X_a$ is finite there as an actual local Kummer class. At the split study and bad places the same argument applies. Away from $k$ and these places the unramified finite lift over the unramified extension descends to an unramified class. The Frobenius correction $\phi$ is inflated from that unramified cyclic group at such places. Hence these places have zero contribution when one pairs the obstruction against the old residual test $u$. In particular an old ramified place requires only that the second-level lift be finite. If its residual cocycle is zero, two representatives of a finite lift can differ in the bottom by a local transverse class; it is killed by the transverse test $u$.

At $k$ the old field splits completely. The $p$-primary part of the local points of $H$ over $D_{k,w}$ is the sum-zero product on $E(\mathbf F_{\ell_k^2})[p]$. In fact the ramification is total, the formal kernel is pro-$\ell_k$, and the residue group has exponent $\ell_k+1$ by squared Frobenius $[-\ell_k]$. This local module is two copies of $\mathcal O/p$ over the old cyclic ring, with $z$ as uniformizer. Since inertia fixes the reduction, the point
$$
                         zC=D_1^{(k)}U
$$
has zero reduction on this $p$-primary group: the scalar sum is $p(p-1)/2$. Thus the reduction of $C$ is killed by $z$ and is divisible by $z^2$ in the local group, whose cyclic length is $p-1$. We may take $Y$ locally over $D_{k,w}$. Inertia fixes its reduction, so the restriction of $\widetilde X_a$ is transverse; its value at the generator in the displayed formula for $\phi$ is the reduction of $-pU/z^3$.

With a coherent choice of the old neighbors the specialization of $U$ at $k$ is $g_k\operatorname{Fr}_{\ell_k}R_a$, where $g_k=(\ell_k+1)/p$. This is the complete prime-to-$p$ trace of the canonical lower neighbor. Specialization is equivariant on the full vector of split old coordinates, so it commutes with the integral operator $p/z^3$. By (2) the resulting inertia value is
$$
        -g_k\operatorname{Fr}_{\ell_k}
                    \operatorname{red}_k(pR_a/z^3)
                     =\operatorname{Fr}_{\ell_k}\,x_a(\operatorname{Fr}_{F,k}).
$$
For the equality use ordinary Kummer evaluation on the primitive point in (2): on a $p$th root of the residual $p$-primary point the arithmetic Frobenius over $F$ acts as $[-\ell_k]$, so Frobenius minus identity divided by $p$ gives precisely $-g_k$. Prime-to-$p$ coordinates make no contribution. The value is in the bottom diagonal $V$, and $x_a$ is positive, so $\operatorname{Fr}_{\ell_k}$ fixes this finite coordinate. A cyclic translate of an old neighbor has the same value in that diagonal. This calculation also gives that the projected residual class has zero localization at $k$.

The residual class $aX$ has therefore the usual residual conditions for the old pair, and is positive. Thus it belongs to $S_0$. Computing the old obstruction with the particular global lift $\widetilde X_a$ gives
$$
                  a(b_h-a b_i)(X)=t_k L_k(a^2 A-aB).
$$
All the factors defining $L_k,t_k$ are at the new prime, independent of $a$. Comparison of the two coefficients proves (1). In the independent dimension-two coordinates one has $A=(0,d)$ and $B=(-d,0)$ for some $d\ne0$. Writing $L_k=l_i b_i+l_h b_h$ on $S_0$ gives $X=t_kd(-l_h,l_i)$, consistent with its vanishing local row at $k$ and proving the projective realization asserted above.