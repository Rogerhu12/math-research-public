# Global Selmer classes and a weighted rank bound at the bad second level

Use a sufficiently large actual exceptional pair with $E$ of good-model index $3$ or $6$ at $p$ and $v_p(j(E))=4$. Put $n=p+1$ and use the admissible auxiliary primes $r>p$, sibling cutoff $l_0$, $N\ge l_0$, multiplicity factor $w_N$, fields $H_i$ and fundamental localization of [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md). Use $B_2,T,\lambda_x$ of [the noncyclic additive calculation](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md). By [the jump calculation](R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level.md) the transverse jump is $j=2n/3-1$. Let $S_1$ be the saturated actual marking lattice through distance one, including the entire indicated sum of sibling types. Write $\mathcal A$ for the completed free Mordell–Weil module over $H_2$ in these types and the fundamental localization. Set
$$
         G=\operatorname{Gal}(H_2/H_1),\qquad Q=\mathcal A/S_1,\qquad
         R=\dim_{\mathbf Q_p}\big((Q\otimes\mathbf Q_p)/
                                           (Q\otimes\mathbf Q_p)^G\big).
$$
Here $G\simeq\mathfrak{sl}_2(\mathbf F_p)$ as additive group by the full local image and disjointness.

Let $g$ denote the projective $p$-adic Frobenius at $r$, and $a$ its order modulo $p$. Assume
$$
        g^a\not\equiv1\bmod p^2
                  \quad\text{or}\quad g^a\equiv1\bmod p^3 .                 \tag{1}
$$

**Theorem.** Every additive combination in formula (1) of the noncyclic additive calculation maps to the global $p$-Selmer group of $J_r$ over $H_2$. Together with $\bar S_1$ these give dimension
$$
                        \big(np-2+n/3-1\big)w_N.
$$
Let $D$ be the kernel of restriction from $\Sha(H_2,J_r)[p]$ to $\Sha(H_3,J_r)[p]$, taking just the indicated types and localization. Then
$$
                       \boxed{\displaystyle
                         \frac{R}{p-1}+\dim_{\mathbf F_p}D
                                    \ \ge\ (n/3-1)w_N .}                   \tag{2}
$$
The primes in (1) have relative density at least $1-1/p$ among the admissible primes for a fixed pair. The result allows arbitrary true denominator primes. It leaves open the allocation between Mordell–Weil and Tate–Shafarevich groups.

## 1. Away from the two indicated primes

On every sibling copy, the canonical additive descents are represented by the pointed formulas over $H_2$ after adjoining the initial scalar frame, as explained in §1 of [the finite comparison](R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md). They become actual Kummer classes over $H_3$ on mapping to the full residual module. The $p$-local test for the combinations in the theorem is precisely the one already proved. At archimedean places the local Weil–Châtelet group has no odd-primary part.

Let $\ell\ne p,r$ be finite. When $E$ is potentially good there, one can pass to a good model by an extension of degree prime to $p$. For instance the inertia on an auxiliary full $3$-frame, or $4$-frame at $3$, detects finite inertia since its principal congruence kernel is torsion free. The relevant group orders divide $48$ or $96$. After adjoining the initial scalar frame, still at prime-to-$p$ cost, the pointed units on the good models give unramified characters. The marked torsion sections have orders prime to $\ell$ and the distinct nonzero sections used in the differences stay distinct. Equivalently use good reduction of the supporting factor and the unramified extension $H_3/H_2$ here. A character unramified after such a base change is unramified before it.

Now let $E$ be potentially multiplicative at $\ell$. Make a quadratic extension for split Tate uniformization if necessary, and adjoin the scalar frame. We may also adjoin full auxiliary $r^N$ data since their group has order prime to $p$. Use integer valuations in this common field. The original Tate parameter has valuation divisible by $p$. The $p$-torsion is split after the initial frame, and a component point requires a $p$-th root of the parameter. Along any initial $r$-path this divisibility persists. Indeed at each step the Tate valuation is multiplied by $r$ or divided by $r$, and all auxiliary markings are defined. Transport the $p$-data through the path first.

Use $q$ for the resulting Tate parameter and $q_1$ for that of the first $p$-quotient. The two last lines for the sibling ratio are fixed while comparing $\lambda_x$ with its $\tau$-translate. In these formulas the initial generator is unchanged, since the scalar effect on it is canceled by the pairing normalization. If $x$ is nonmultiplicative, $q_1^p=q$ and the reverse kernel is the multiplicative subgroup $\mu_p$. Hence the two parameters $P'_x$ on the first quotient differ by a point of $\mu_p$ and have identical component number. In the pointed unit
$$
                V_C(P')=\Delta^{1-r}
                    \prod_{U\in(C-\{0\})/\{\pm1\}}
                                   (x(P')-x(U))^{12}
$$
the valuations therefore agree for both choices, also after every diamond operation. Explicitly, as in §2 of [the pointed unit test](R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md), the valuations for nonzero components are computed by the minima of the component fractions up to sign, times $v(q_1)$. Fractions of denominator $p$ and $r$ cannot tie. A multiplicative section has unit coordinate differences from a nonmultiplicative one, and distinct multiplicative sections of these two orders cannot coincide up to sign even after reduction. These statements follow equally from the Tate expansion in any residue characteristic different from $p,r$.

If $x$ is multiplicative, $q_1=q^p$ has valuation divisible by $p^2$. The same formula has denominators dividing $pr$ in the multiple of $v(q_1)$ and thus every integral valuation is divisible by $p$, regardless of component number. This proves that all $T\lambda_x$ are unramified at every $\ell\ne p,r$. In taking the difference one evaluates the two explicit leaf labels at the same place, without requiring $\tau$ to lie in its decomposition group. The same argument applies to all translates appearing in $TB_2$, since the starting leaf was arbitrary. Prime-to-$p$ restriction does not hide an inertia character. Unramified classes map to the local Kummer subgroup by good reduction of the fundamental factor away from $p,r$.

## 2. The auxiliary prime

At $r$ the constant-kernel isogeny has zero local Kummer image over every finite extension by the split toric calculation in §§3, 6 of [the exact local isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md). The fundamental supporting factors are $r$-new with $a_r=1$, and the actual cuspidal class lies on their sum. In applying this calculation one may work on that sum. The complementary quotient has vanishing localized Tate module, hence no localized point contribution, as in §4 of [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). Equivalently a Hecke operator outside the maximal ideal killing the complementary quotient acts invertibly on the localized torsion and its cohomology. The map on cohomology from $C$ to the supporting abelian variety has kernel the constant-kernel isogeny Kummer image. Thus each $\lambda_x$, being full Kummer over $H_3$, restricts to the zero $C$-character locally there.

The extension $H_3/H_2$ at $r$ is unramified because $E$ is good at $r$ and the auxiliary field is unchanged. Hence the local characters just considered over $H_2$ are unramified. If $g^a\equiv1\bmod p^3$ the extension splits locally and all are already zero. Otherwise by (1) let $\sigma$ be a Frobenius lift raised to $a|G_N|$, where $G_N$ is the projective auxiliary group. It fixes the auxiliary data and has a nonzero first principal matrix $A$ modulo scalars. Its $p$-th power has the same leading matrix at grade two and generates the relative local group at the third level, since $|G_N|$ is prime to $p$.

If $\ell_x(A)=\det(P_x,AP_x)$ is nonzero, a power of $\sigma$ acts on the second leaves above $x$ exactly as $\tau$ does. Their normalized additive labels agree under this transport by the scalar cancellation. The unramified $C$-character over the second local field is invariant under its decomposition group over the first field, since residue Galois groups are abelian and $C$ is constant. It follows that $T\lambda_x$ is zero locally. If $\ell_x(A)=0$, the local relative group from level two to three acts trivially on the terminal projective frame of **every** second leaf above $x$. Indeed for $\sigma^p$ the last translation is $\ell_x(A)$, by the change-of-basis calculation of §1 of maximal fixed-distance rank. Thus each translated marking used for the derivative is already defined over the second completion. The pointed descent agrees with this actual derivative there. Use the universal identity with a scalar frame, then prime-to-$p$ corestriction. The same zero local isogeny condition proves vanishing. This verifies the assertion at every $r$-place and for every choice of second leaf.

For the density, the full local projective first layer gives surjectivity onto $\mathfrak{sl}_2(\mathbf F_p)$ of the global first principal matrix image. Its trace is also surjective by the cyclotomic determinant, since the residual image has order prime to $p$. This forces the full $\mathfrak{gl}_2$. Otherwise there would be a nonzero invariant linear map from the adjoint space to the scalar line. The residual nonsplit rotations have no invariants on the plane and a reflection negates the axis, so such a map cannot exist. A reflection occurs for example by complex conjugation. Taking $p$-th powers gives the full second layer too.

Fix a residual matrix with determinant different from $\pm1$. In the lifts modulo $p^3$ each successive projective digit is uniform on $\mathfrak{sl}_2$, independently of the first determinant digit condition $v_p(r^{p-1}-1)=1$ by the direct sum of scalars and trace-zero matrices. For the power $a$, variation in a digit acts by summing the first $a$ adjoint powers, which is $a$ times projection to the fixed space since $p\nmid a$. The first principal digit of $g^a$ is in this fixed space by commutation. Given its vanishing the next digit is there as well. Thus the conditional failure probability of (1) is $p^{-b}(1-p^{-b})$, $b$ the fixed-space dimension, either $1$ or $3$. The residual determinant condition occurs by cyclotomic surjectivity. Chebotarev gives the density claim, since only finitely many primes must be removed to ensure good reduction and full mod-$r$ image for the fixed non-CM curve.

## 3. The new Selmer directions

Let $F\subset TB_2$ be the finite additive space of the theorem. The preceding calculations give its Selmer condition. The actual injections into residual cohomology can be tested after restriction to a higher projective field by the elementary-divisor theorem. In particular the intersection with $\bar S_1$ has dimension $((p-1)p-1)w_N$. Indeed this is $B_2\cap\bar S_1$ by the integral lower-bound calculation of §1 of [the multiplicative descent theorem](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), which uses only the elliptic first matrix, and this intersection is finite since $S_1$ consists of actual maps over $H_2$. The dimension of $F$ is given by the noncyclic additive calculation. Hence
$$
                   V=(F+\bar S_1)/\bar S_1,\qquad
                   \dim V=(n/3-1)w_N.                                     \tag{3}
$$
The Selmer subspace before quotienting has the stated dimension since $\dim\bar S_1=(np-2)w_N$. The image of $V$ in Weil–Châtelet cohomology lies in $D$ since the derivatives become actual Kummer classes at level three.

We record two facts about the marking lattices. First
$$
                          T^2 B_2=T\overline{\mathcal L}_1 .                 \tag{4}
$$
In fact $T\overline{\mathcal L}_1$ is the space of marking differences at the first vertices by the full cyclic blocks there. It is contained in $B_2$ by [edge reversal](R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md). It is killed by $T^{p-2}$ so lies in $T^2B_2$, since $B_2$ has blocks of length $p$. The dimensions agree. The differences $(g'-1)F$ for $g'\in G$ are contained in (4) because on every initial subtree $g'$ acts by a power of $\tau$.

Second, every $G$-invariant class in $B_2+\bar S_1$ lies in $\bar S_1$. To prove this, first project to $\mu$. The boundary model of [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md), §§1–2, shows that the invariant projection lies on the first sphere. Indeed the space under consideration is fixed by the second principal subgroup, and $G$ is the full first layer. Write the projection as $\sum_x c_x\beta_{1,x}$. It lifts to $\sum c_x X'_x$ using the corrected classes of [the neighbor calculation](R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md), §1. Any difference from this lift belongs to $B_2$ by second principal invariance in the additive space. The change of $X'_x$ under a first matrix $A$ is $c\,\ell_x(A)e_x$ with
$$
                 e_x=\sum_y\det(P_y,P_x)^{p-3}\lambda_{1,y},
$$
where $\lambda_{1,y}$ denotes the first derivative, the sum of the second derivatives above $y$. The common constant $c$ is nonzero. In (5) of the neighbor calculation it is the leading degree-$p-3$ coefficient of $f$, since each homogeneous form there has its value at the reverse generator as that coefficient. Applying the child translation difference $p-3$ more times to (5) gives the nonzero first derivative, so the leading coefficient cannot vanish.

For a fixed $y$ take $A$ the infinitesimal transvection along $P_y$, so $\ell_x(A)=\det(P_x,P_y)^2$. On the $y$ subtree any additive correction in $B_2$ has zero change. Thus invariance forces $\sum_{x\ne y} c_x=0$ for every $y$. All $c_x$ are equal, so the projection is a multiple of $\beta_0$. Subtract the corresponding root marking. The remaining additive invariant is in $B_1\subset\bar S_1$, proving the second fact. This proof works on each sibling basis by linearity.

## 4. The cost of a Mordell–Weil lift

There is no $p$-primary torsion in the indicated sibling types, by the residual dimension argument in maximal fixed-distance rank. The lattice $S_1$ is saturated in $\mathcal A$ and $\mathcal L_1$ is saturated in $S_1$. Let $V_0$ be the kernel of the map $V\to D$. Kummer injectivity identifies $V_0$ with a subspace of $Q/pQ$. Its image is $G$-fixed by (4). We claim it meets the reduction of $Q^G$ trivially.

Suppose a class in the intersection is represented by $P\in\mathcal A$ whose image in $Q$ is fixed. Thus $(g'-1)P\in S_1$ defines a class in $H^1(G,S_1)$. Its restriction to $\langle\tau\rangle$ is zero. Indeed modulo $p$ the class of $P$ is $z+y$ for $z\in F$, $y\in\bar S_1$. Then $Tz$ belongs to $T\overline{\mathcal L}_1$ by (4), so $TP$ modulo $pS_1$ is a coboundary on that cyclic group. We have used saturation to compute the reduction in $S_1$. The restriction class itself vanishes since $H^1$ for the order-$p$ group is killed by $p$, and the kernel of its reduction is $pH^1$ by the coefficient sequence.

Restriction $H^1(G,S_1)\to H^1(\langle\tau\rangle,S_1)$ is injective. To check it, use the exact sequence with sublattice $\mathcal L_1$ and quotient $S_1/\mathcal L_1$, a free trivial lattice by the rational decomposition into the root and first sphere. Restriction on $H^1$ of $\mathcal L_1$ is an isomorphism. At each vertex the action factors through a cyclic quotient of order $p$ on which $\tau$ is a generator. The kernel acts trivially and has no homomorphism to the torsion-free lattice, so inflation gives the assertion separately on each direct summand. Now $H^1$ of the trivial free quotient vanishes, and its invariants for the two groups are identical. Passing to the cokernel of the connecting maps proves injectivity for $S_1$.

Consequently we can subtract an element of $S_1$ from $P$ so that it becomes $G$-invariant. Its reduction is then an invariant in $B_2+\bar S_1$ and hence belongs to $\bar S_1$ by §3. This proves the claim. The exact coefficient sequence for $Q$ therefore embeds $V_0$ into $H^1(G,Q)[p]$.

Finally a rational nontrivial irreducible of the elementary abelian $p$-group $G$ over $\mathbf Q_p$ is $\mathbf Q_p(\zeta_p)$ through a cyclic quotient and has dimension $p-1$. Any stable lattice in it is a fractional ideal of $\mathbf Z_p[\zeta_p]$, so its first cohomology has order $p$ by inflation and the cyclic formula. Trivial free factors have zero first cohomology. Intersect a rational composition series with $Q$ and apply the long exact sequences to obtain $\dim H^1(G,Q)[p]\le R/(p-1)$. Combining this with (3) gives (2).
