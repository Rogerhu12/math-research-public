# R11 — Fixed-curve CM norms with exact moving denominators

**Status: proved intermediate result. The original infinite-study-prime nonvanishing remains unproved.** Fix the same Gaussian surface $A$, level, point $y_*$, and genuine weight-zero rational function $\Psi$ as in #86 R3–R7. We change the fixed algebraic **curve of restriction** through $y_*$. Its tangent is the direction $L(A_1,B_1,C_1)=5A_1+5B_1+13C_1$ of #86 R12. For clarity write $V_{Q,0}$ for #86 R7's actual positive norm on its original elliptic-square curve (over the common fixed field below), $V_{Q,L}$ for the actual positive norm on the new fixed curve, and $U_{Q,L}$ for R12's directional rational shell product. In particular the first and second characteristic-zero values are different evaluations; equality of their residues does not by itself transfer their heights.

For each sufficiently large split study prime $p$, there are $\gg_p X^2/(\log X)^4$ pairs of genuine auxiliary and rational primes
$$
 X<Q<1.01X,\qquad 130X<P<140X,\qquad
 v_P(V_{Q,L})=-2m[F:\mathbf Q].
 \tag{1}
$$
Here $m$ is R4's fixed positive divisor scale and $F$ is one fixed field of definition containing $\mathbf Q(i)$. Moreover $V_{Q,L}\bmod Q=\mathcal B_Q^{\,m[F:\mathbf Q]}$ for the same complete original 219 line. The proof gives an exact characteristic-zero quotient formula and shows $v_P(V_{Q,0})=0$ at these moving primes. This proves independence modulo $p$-th powers and fixed $S$-units for actual CM norms of one fixed curve, without making any assertion of diagonal power-residue nonvanishing for the entire product.

## A fixed algebraic marked curve

For a pure integral quaternion $v=(v_1,v_2,v_3)$ at the Hurwitz Gaussian point let $T_v=L_vR_i$, the integral trace-zero Rosati-selfadjoint endomorphism used in R4. Set
$$
     v=(1,-1,0),\qquad w=(13,13,-10),\qquad
     v\times w=2(5,5,13).
$$
Add the two **specified** endomorphisms as ordered marks at $y_*$, and take the moduli of such a pair over the original fine Siegel variety, with the same squares as $T_v,T_w$. This is an algebraic finite-type marked moduli space: the fixed Rosati norms bound the degrees of their graphs, finite fibres follow from positivity, and at good reduction homomorphisms of abelian schemes extend uniquely over DVRs. Thus the forgetful maps for these prescribed endomorphisms are finite over their images on the open abelian moduli. This construction involves fixed, $Q$-independent data. It is also possible to impose the relations between these marks that hold at $y_*$; these then persist under deformation by rigidity.

In characteristic zero near this specified marked point one can trivialize the integral local system analytically. A marked endomorphism continues precisely when it preserves the varying Hodge filtration. For a trace-zero selfadjoint endomorphism of a polarized abelian surface the condition on a Lagrangian Hodge plane is one scalar equation, vanishing of the alternating form $\langle T\cdot,\cdot\rangle$ on that two-plane. Its differential in the quaternionic Hodge frame of R7 is the row
$$
 \ell_J(S)= A_1(-2i S_{12})+
          B_1(-S_{11}-S_{22})+C_1(-i(S_{11}-S_{22})),
 \quad J=(A_1,B_1,C_1).
 \tag{2}
$$
The two rows for $v,w$ are independent, since the linear coordinate map in parentheses is an isomorphism. Hence the specified pair is on a unique smooth algebraic curve component at this point. Take this component, with its map into the Siegel variety, as $C_L$; one may normalize and take the local smooth point over $y_*$. Extend the fixed field $F$ to contain the marked component and the original R7 data. The integral closure of this fixed characteristic-zero component, its point and map can be spread out with good smooth germ at the marked section outside finitely many fixed primes. This uses the characteristic-zero algebraic component just constructed, independently of ordinary lifting at any $Q$.

An exact tangent generator in the R7 rational Gaussian frame is
$$
          S_L=\tfrac12
          \begin{pmatrix}-5+13i&5i\\5i&-5-13i\end{pmatrix},
       \qquad \ell_J(S_L)=L(J),\qquad \det S_L=219/4 .
 \tag{3}
$$
For a good split prime $q$, the polarized Serre–Tate coordinates at the Gaussian centre form a three-variable torus. Katz's bilinear criterion imposes precisely two characters equal to one, one for each marked endomorphism; prime-to-$q$ level lifts uniquely. Their exponent rows are primitive as a pair outside a fixed finite set. Indeed for the fixed Gaussian lattice the multiplicity plane of the split étale Tate module is the chosen eigensummand of the rational right-Gaussian lattice $O$, with the basis $1,j$ integral away from the fixed lattice indices. Its polarization pairing is integral unimodular there. The rows for $T_J$ are the matrix coefficients $(-T_{12},T_{11}-T_{22},T_{21})$ of the alternating pairing in paired coordinates. For $T_J=L_JR_i$ the right $i$ acts by a scalar Gaussian unit. In the left quaternionic basis this gives (2), up to fixed Gaussian units and an invertible fixed coordinate convention. A change of paired integral Tate bases induces a unimodular change on the symmetric parameter lattice and multiplies the alternating coordinate by a unit. Thus the two rows have rank two modulo every such split $q$: (2) has determinant a unit away from 2 and $v\times w=2(5,5,13)$ has primitive direction. Equivalently, one can deduce the rank modulo $q$ by spreading the nonzero rank-two Hodge minor at the **fixed** marked point and using the integral tangent comparison of R5. The kernel of the two characters is therefore a smooth one-dimensional formal torus. This is exactly the formal germ of the specified curve: it represents simultaneous lifting of both actual marked endomorphisms, the pair's local deformation ring is smooth and integral there, and the chosen horizontal component passes through the point.

Consequently its source parameters have the form $q_{ab}=(1+z)^{M_{ab}}$ in paired bases for a primitive matrix $M$, whose reduction in the fixed Hodge basis is a scalar unit times (3). This description works at every permitted $Q$ after excluding only a fixed finite set. For these $Q$, $(-219/Q)=-1$ makes (3) anisotropic over $\mathbf F_Q$. In particular $M_{11}$ is a unit in every mixed Smith basis. Each of R7's 48 original $J$ has three odd coordinates, so $L(J)$ is an odd nonzero integer. After another fixed exclusion their reductions are also nonzero. The scalar branch slopes are hence units. None of the old local marking, normalized $c_y$, or fixed correction divisor depends on $C_L$.

## The complete norm on the new curve

Write $H_Q=(N_Q\Psi)/\Psi^{Q^2+Q}$ on the Siegel variety. At the distinguished point of $C_L$ define
$$
       A_{Q,L}=[H_Q|_{C_L}](y_*),\qquad
 V_{Q,L}=\frac{N_{F/\mathbf Q} A_{Q,L}\,(N c_{y_*})^2}
  {N(c_{y_a}c_{y_b})\prod_\beta N c_{y_\beta}} .
 \tag{4}
$$
Use R7 and precisely its unordered scalar targets and full set of $Q+1$ mixed target markings. We give the phase check since it establishes properness for each individual local divisor and identifies which characteristic-zero marks must enter the subsequent comparison.

At a place over $Q$, for a target mark fix its character row $\lambda$. In the rank-two étale axis the $Q^3$ lifts have symmetric phases $A\in\mathrm{Sym}_2(\mathbf F_Q)$, with equations of the form $\zeta_Q^{\lambda\cdot A}(1+z)^{(\lambda\cdot M)/Q}-1$. The row is primitive. Its entire norm is $((1+z)^{\lambda\cdot M}-1)^{Q^2}$. Exactly $Q^2$ phases pass through the marked germ at the centre. Its characteristic-zero first coefficient is nonzero by the scalar-slope condition. In the mixed axis each of the $Q$ lifts has first coordinate phase $\zeta_Q^a$ in Smith bases. The coefficient $\lambda_{11}$ is a unit since $J$ has no rational eigenrow at $x_\beta$. The only phase on this divisor at the centre is $a=0$; the exact norm of its branch equation is
$$
 (1+z)^{\lambda_{11}M_{11}+Q\lambda_{12}M_{12}
                           +Q^2\lambda_{22}M_{22}}-1 .
$$
Its initial coefficient reduces to the nonzero $\lambda_{11}M_{11}$. In the connected axis the single equation is $(1+z)^{Q\lambda\cdot M}-1$. The scalar factor $Q$ in its first coefficient cancels with the signed exponents, whose sum is zero. On the source the initials are nonzero as well. At every target R4's fixed correction divisor avoids the indicated special centre over $Q$ away from a fixed finite set, so supplies no additional characteristic-zero roots at these phases. Its actual contribution is included in the unit with the same leading scalar $c_y$ as R7.

These are all geometric Hecke lifts, of total number $1+(Q+1)Q+Q^3$. Applying the signed coefficients gives a regular nonzero restricted characteristic-zero value at $y_*$. Its reduction has the scalar $c_y$ exponents $1,Q^3,Q,Q+Q^2$ of R7. The scalar-angular terms at $S_L$ cancel because $1+Q^3-Q-Q^2$ is divisible by $Q-1$. The mixed terms use the original rank-one $R_{h(\beta)}(x_\beta)$ since the common unit from $M_{11}$ cancels. Thus the original residue is obtained to the same power, and the R7 field-norm argument with the two interchanged scalar places gives
$$
                     V_{Q,L}\bmod Q=\mathcal B_Q^{m[F:\mathbf Q]} .
 \tag{5}
$$
This proof uses the complete norm, including its $Q^3$ étale targets. The formal torus, integral tangent and old divisor were checked on the new curve itself.

## Transport of every actual characteristic-zero divisor label

At each characteristic-zero $Q$-isogeny $g:A\to Y$ through the point and actual marked endomorphism $T$ there, the rationally transported mark on the fixed source is $g^{-1}Tg$. Reduction at $Q$ in the isogeny category commutes with this conjugation: the quasi-inverse of $g$ is its complementary isogeny divided by $Q$. Specialization on $\operatorname{End}^0(A)$ is injective, for instance by the prime-to-$Q$ Tate module at good reduction. This allows all source-side rational marks above the same special map to be identified even when their characteristic-zero target itself does not equal $A$.

In each scalar axis the reduction of the special map agrees, with the transports of R5, with one of the two actual Gaussian scalar isogenies. In the characteristic-zero Gaussian model these maps are central right multiplications by generators of the two primes over $Q$; hence they commute with $T_J=L_JR_i$. The source pullback is exactly $T_J$ at the connected branch. For every étale phase on the given marked divisor it has the same special rational pullback $T_J$, so by the above injectivity it is exactly $T_J$ in characteristic zero as well. There are $Q^2$ such phases **for each $J$**. In the mixed axis, the actual special kernel of the norm-$Q$ left quaternion isogeny $L_\beta$ is the indicated line. Its characteristic-zero Gaussian-linear isogeny between the canonical source and canonical target provides the phase $a=0$: all target Serre–Tate coordinates there are one. The other phases have nontrivial $q'_{11}$ and do not carry the marks. Equivalently uniqueness of the lifts of this special isogeny between the two canonical centres identifies the actual map with $L_\beta$ and its level with the prescribed $\eta_\beta$. Thus the source rational mark for every mixed $J$ is
$$
         L_\beta^{-1}T_J L_\beta = T_{\beta^{-1}J\beta}
                          =T_{J'/Q},\qquad J'=\bar\beta J\beta .
 \tag{6}
$$
The signed multiplicity of the scalar/source term is $m e_{0,J}$, and that of a mixed term is $m e_{h(\beta),J}$, where $e_{h,J}=4\mathbf1_{c(J)=h}-1$. This follows from the actual marked levels of R3–R5. The discussion of integral target units in (4) does not alter these divisor multiplicities. At a target presenting the same germ by the other orientation, a common sign can be dropped in the absolute norms below.

## Exact characteristic-zero directional quotient

Put $L_0(A_1,B_1,C_1)=8B_1+3C_1$, so R7 has $\gamma\ell_J(S_0)=-2L_0(J)$. For $a=L,L_0$ put
$$
 U_{*,a}=\prod_{J\in\mathcal J}|a(J)|^{e_{0,J}},\qquad
 U_{Q,a}=\prod_{\beta,J}|a(\bar\beta J\beta)|^{e_{h(\beta),J}} .
 \tag{7}
$$
All integers here are nonzero. For the mixed terms this follows even modulo $Q$: $J'$ is a nonzero isotropic vector on the primitive three-square shell, and the perpendicular plane to either direction is anisotropic there. Indeed both $-219$ and $-73$ are nonsquares on the chosen ray. For the source, $L$ is odd and $L_0$ also has odd values. #86 R9/R11's primitive-shell bijection with actual transported colours identifies $U_{Q,L}$ exactly with the positive directional number of R12. In particular no phase, sign, or multiplicative root of unity affects these rational valuations.

To compare $V_{Q,L},V_{Q,0}$, use a common fixed field $F$. If R7 originally used a smaller field, its norm here is the appropriate fixed power. Work in the ambient characteristic-zero local ring of the source. The full Hecke correspondence is étale here, so $N_Q\Psi$ is the product of its actual branch functions. A local equation for a target divisor germ carrying $T$, pulled back on that branch, has differential equal to a nonzero multiple of the covector $\ell_{g^{-1}Tg}$ at this Gaussian source, by the Hodge criterion and functoriality under isogeny. The multiplier depends on the local equation and isogeny but cancels exactly between two tangent evaluations. The unit factors and all leading corrections in (4) cancel in the ratio as well. Every indicated differential is nonzero on both tangent lines. By the preceding classification the resulting absolute product, after the field norm, is
$$
 \frac{V_{Q,L}}{V_{Q,0}}
   =
 \left[
      \frac{U_{Q,L}}{U_{Q,L_0}}\,
      \left(\frac{U_{*,L}}{U_{*,L_0}}\right)^{1-Q}
 \right]^{m[F:\mathbf Q]} .
 \tag{8}
$$
Indeed the axis multiplicity of each old label is $1+Q^2$ and the denominator contributes $-(Q^2+Q)$, giving $1-Q$. In (6) the common scalar $Q^{-1}$ cancels. The common scale in each of the two tangent vectors, including $-2/\gamma$ for $L_0$, has zero total exponent in each scalar or mixed signed collection. At the chosen characteristic-zero embedding, the remaining signed directional ratios are rational numbers: all numerator and denominator coordinates in (7) are integers, and their common Gaussian tangent scales have canceled. Thus $A_{Q,L}/A_{Q,0}$ itself is that rational product, with a possible sign removed upon taking the absolute values in (7), raised to $m$. Taking the norm over the same fixed $F$ raises its absolute value to $[F:\mathbf Q]$; this degree is even because $F$ contains $i$. The identical fixed correction factors in (4) cancel. This proves the positive equality (8), including its units, in characteristic zero without an extra assumption about individual conjugate labels.

For clarity one can also compute the true valuations directly at every other good split $\ell\ne Q$. The source and the prime-to-$\ell$ quotients of the Gaussian square are canonical ordinary lifts. Every actual marked germ at their reductions therefore passes through the characteristic-zero centre. Its primitive Serre–Tate character is an integral local generator up to a unit: the target trace-zero matrix cannot be scalar modulo $\ell$ away from $2t$, the fine marking lifts uniquely, and the fixed ambient vertical components have been excluded once. Thus the ambient function is an integral unit times its actual marked factors to their signed multiplicities. At the source the pair of marks defining $C_L$ has a primitive rank-two character lattice as above. Its tangent is (3) up to a unit in the fixed integral frame. In that frame the obstruction for $T_{J_1}=L_{J_1}R_i$ has character row given by (2) up to an integral unit, as follows directly by inserting its étale $2\times2$ matrix in the skew-pairing equation. Pullback from a different target changes this alternating-coordinate normalization only by a unit, since $g$ is prime-to-$\ell$. Using (6), with $Q$ a unit at $\ell$, the valuation of each characteristic-zero one-parameter initial is $v_\ell(|L(J)|)$ or $v_\ell(|L(J')|)$. The same assertion for $C_0$ uses its original polarized square and R7's integral tangent, or [R9](R9-signed-split-prime-valuations-of-the-actual-cm-norm.md). It follows that for $a=L,L_0$
$$
        v_\ell(V_{Q,a})=m[F:\mathbf Q]\,
          v_\ell\big(U_{Q,a}U_{*,a}^{1-Q}\big) .
 \tag{9}
$$
This calculation of actual split-prime factors uses the canonical-lift property of the target, and it is consistent with the global quotient (8). Formula (9) does not identify any single $V_{Q,a}$ with a positive integer shell product in characteristic zero at all places.

## Applying the actual prime denominators in R12/R14

In the progressions of #86 R12 the prime $P$ retains the seed $33457$ modulo $8\cdot219$, hence $P=1\bmod4$. For large $X$, all such primes are outside the finite exceptional sets and the supports of both $U_{*,a}$. R12 computes the *exact* valuation $v_P(U_{Q,L})=-2$ for each counted pair. Substituting into (9) proves (1). In fact $|L_0(J')|\le\sqrt{73\cdot219}\,Q<130X$ throughout R12's box; hence (9) gives $v_P(V_{Q,0})=0$ there. This exhibits why the directional choice matters to the actual field norm.

For each fixed sufficiently large split $p$ excluding the divisors of $2m[F:\mathbf Q]$, the reduced positive denominators of these actual $V_{Q,L}$ have summed logarithm $\gg_p X^2/(\log X)^3$, and their average over the genuine auxiliary primes in the interval is $\gg_p X/(\log X)^2$, by R12's pair count and prime number upper bound. Their rational classes span an infinite-dimensional space modulo $\mathbf Q^{\times p}$ and any fixed rational $S$-units: choose successive boxes with a new witnessing $P$ larger than all previous supports and use its nonzero valuation modulo $p$. The same independence follows for $A_{Q,L}\in F^\times$ modulo $F^{\times p}$ and fixed $S$-units, by taking norms and absorbing all fixed $c_y$ in a fixed enlarged set. Also the same admissible $Q$-dependent exceptional cosets from R14 can be deleted among these $P$'s, since (1) holds for its actual pairs. For $p$ sufficiently large there are therefore many nonzero individual same-$Q$ Kummer-symbol summands of the **true** field norm. The whole product in (5) can still cancel at that $Q$; none of the height, independence, or individual valuations proves the required horizontal nonvanishing.

### Sources

The source session is topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205. The exact inputs are its R3 (marked quaternions), R4 (actual divisor and correction), R5 (Gaussian identifications of all special Hecke maps), R7 (full phase norm with its scalar), R9/R11 (primitive shell and its actual weights), R12 (prime pairs and exact directional valuation), and R14 (same-row distribution for those prime pairs). For lifting the marked characters see [N. Katz, *Serre–Tate local moduli*, Theorem 2.1](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf).

### Exact repository dependencies

The original full CM norm and field are [#86 R7](../../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md), d461ca109b8295e8e20787b2b358d282720fe2b9; the scalar and mixed special maps, with their level transports, are [#86 R5](../../Astra-ShaPair-c9c9d1e4-20261205/results/R5-full-ordinary-hecke-norm-of-the-original-product.md). We reuse the complete shell identity from [#86 R11](../../Astra-ShaPair-c9c9d1e4-20261205/results/R11-gaussian-divisor-sums-for-the-original-219-product.md), 72a3b2fa14fb5a51bf0d52926b7970b3149821a4. The prime pairs and the exact rational directional valuation $-2$ are [#86 R12](../../Astra-ShaPair-c9c9d1e4-20261205/results/R12-exact-moving-prime-denominators-on-original-auxiliary-rays.md), 6777464e9793f9d952af7f1c0c117535a9795f26. The optional removal of prescribed diagonal cosets uses [#86 R14](../../Astra-ShaPair-c9c9d1e4-20261205/results/R14-diagonal-power-residues-of-exact-moving-denominators.md), ad4ae78706e98368cdfccd7b06c27e8ecff37312. The present new assertion is the passage to an actual norm on one fixed algebraic curve, its exact characteristic-zero comparison, and its genuine signed valuations; it does not reprove or relabel the preceding prime-counting results.
