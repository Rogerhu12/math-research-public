# A rational Miller value at the two ramified CM divisors

**已证明（2026-11-30）。** 原两完整 ramified CM 除子给出一个真正有理 Miller 值；它在原剩余素数处为单位，其约化是固定实二次单位比的第 32 次幂（或逆）。除有限个素数外约化非 1，但该结论本身尚非所需的 $p$-初级投影非零。

Inputs are [the original ramified divisor and genus cancellation](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md), [the actual crystalline frames](R1082-the-original-crystalline-cubic-cm-coefficient.md), and [the complete Gaussian diagonal](R1082-the-full-two-packet-gaussian-diagonal.md). Source checkpoint blob: 805df5bc2a83805ab3ce0250ccd932fb5aec1284. Every divisor and cross ratio below retains all original signs, structural branches, and marked masses.

Write $D_0=-5p$, $D_1=-685p$ and choose $s_1=\sqrt{137}\,s_0$, $s_0^2=-5p$, at the physical embedding of the real quadratic field in $\mathbf Q_p$. For $l=1,137$ let
$$
 \mathcal D_l=\sum_{x,Y}w_{l,x}(Y)([P_+(Y)]-[P_-(Y)])
$$
on $X=X_0(32)$. Keep $Y$ and $-Y$, both horizontal $2$-orientations, all proper classes and the type-I $137$ test with its idele norm factor. All stabilizers are trivial modulo $\{\pm1\}$. An automorphism of order four preserving a cyclic subgroup of order $32$ would give a square root of $-1$ modulo $32$, and one of order three would give a root of $T^2+T+1$ modulo $2$. At $p>3$ these exclude larger stabilizers. The two degree-zero divisors have disjoint supports in characteristic zero.

The Gross–Zagier argument in the division-algebra packet makes the image of $\mathcal D_{137}$ torsion in $E_1$. Since the fixed parametrization induces an isogeny from the genus-one Jacobian, its Abel–Jacobi image on $X$ is torsion too. It specializes to zero at $p$ because the two sections at each marking coincide there. The Hilbert class completions are unramified of degree at most two over the ramified quadratic since the ramified ideal squares to $(p)$. Their compositum here has absolute ramification index two: $137$ is a square in $\mathbf Q_p$. The formal logarithm is injective on the maximal ideal as $2<p-1$. Consequently $\mathcal D_{137}$ is principal. Write $F$ for its function with $F(\infty)=1$.

Both divisors afford the same rational Galois character $\chi_{-5p}$. On the CM field subgroup the signed packet affords the norm genus character induced by $\chi_{137}$, and the $l=1$ packet affords the trivial character. The same inertia at $p$ swaps each pair of lifts, negating both divisors. The field group and this inertia element generate the Galois action, and the other possible extension from the signed CM field would be $\chi_{137}$, unramified at $p$. Thus $\sigma F=F^{\chi_{-5p}(\sigma)}$ by its cusp normalization, and $F(\mathcal D_1)$ is rational.

Let $U=(49+5\sqrt{137})/(49-5\sqrt{137})$. Then $F(\mathcal D_1)$ is a $p$-adic unit reducing to $U^{32}$ or $U^{-32}$ at the physical embedding. It differs from one modulo $p$ for every sufficiently large prime on this ray.

The vertical multiplicity of $F$ on the irreducible good special fiber is zero by the cusp normalization, since the cusp stays disjoint from CM sections. In the completed local ring at any supersingular vertex $F$ is a unit times the product of the linear factors associated to the sections through it, to their actual signed multiplicities. When evaluating an invertible factor at the two sections of $\mathcal D_1$ through a given vertex its ratio has residue one. We thus multiply the signed cross ratios of all actual colliding pairs.

Choose a common integral local parameter measured from an unramified lift. In the crystalline parameter $w$ its linear coefficient is a unit. Its quadratic terms do not affect the displacements modulo $s_0^2$. By the two structural Hodge eigenlines the ratio of the positive displacements for $Y$ in the $137$ packet and $Y'$ in the $1$ packet has residue
$$
 r=\sqrt{137}\,\frac{\bar E'}{\bar E}=-\frac{E\bar E'}{5\sqrt{137}},
$$
where $E\bar E=-685\bmod p$. By the contravariant crystalline product, $E\bar E'$ and its conjugate are the two residual eigenvalues of $Z=YY'/p$. Hence $\operatorname{Nm}_{k/\mathbf F_p}r=1$ and $r+r^{-1}=-2j/(5\sqrt{137})$, where $\operatorname{Trd}Z=2j$. The full diagonal intersection calculation gives $j^2-3425=-1024$, so $r\ne\pm1$. All four section differences have precisely the valuation of $s_0$. The resulting local unit reduces to
$$
     \left(\frac{r-1}{r+1}\right)^2
                    =\frac{j+5\sqrt{137}}{j-5\sqrt{137}}.
$$
This is invariant under the two Gaussian orientations $r\leftrightarrow r^{-1}$. All sixteen true placements at $j=49$ have a common total weight. At $j=-49$ the weight changes sign and the cross ratio inverts. The thirty-two terms therefore give the asserted residue. As $|U|\ne1$ in the real embedding, clearing denominators in $U^{32}-1$ leaves a nonzero algebraic integer, with only finitely many prime divisors.

The orders at $2$ in these collisions can be specified more precisely. With the basis, $u,v$ and $\Lambda_i$ of the Gaussian orbital calculation, set $k=v_2(u)+i-5$. The off-diagonal entries of $(Z-j)/32$ have valuations $k,-k$. The optimal Gaussian order at $\Lambda_i$ has conductor $2^{|k|}$. The middle vertex $k=0$ therefore has the maximal Gaussian order globally, since $32$ is invertible at every odd place. The four oriented segments in the increasing direction have endpoint conductors $(16,2),(8,4),(4,8),(2,16)$. The marked order for a full segment has Gaussian conductor $8$ or $16$, and the reverse segments account for the other orientations. In particular all the collisions arise from the single class-number-one Gaussian center with its true $2$-isogeny markings.

The nonidentity residue has prime-to-$p$ order. Its nontriviality alone does not give a $p$-primary Kummer bound or a valuation of the original period on the physical Hecke line.
