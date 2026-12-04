# R8 — Prime support of the actual Gaussian CM norm

**Status: proved intermediate result. No nontrivial original power residue at unbounded study primes is established.** Fix the weight-zero Borcherds function $\Psi$ constructed in #86 R4, including its additional Heegner components, and use the curve $C$, Gaussian point $P_*$, markings, constants and field $F\supset\mathbf Q(i)$ of #86 R7. Write
$$
 H_Q=\big((N_Q\Psi)/\Psi^{Q^2+Q}\big)|_C,\qquad A_Q=H_Q(P_*),
 \qquad V_Q=\frac{N A_Q\,(Nc_{y_*})^2}
 {N(c_{y_a}c_{y_b})\,\prod_\beta Nc_{y_\beta}}
$$
with $N=N_{F/\mathbf Q}$. Take the allowed $Q\equiv1\bmod8$ outside the fixed exceptions. The prime support discussed below is the support of the **actual fractional rational number** $V_Q$. The single-coordinate integer product in #86 R11 gives a different rational representative of its prescribed residue, with its own linear support bound. R11 already proves its exact signed expression. R10 gives the existing statement about killing fixed $S$-units.

**Theorem.** There are a fixed finite set $S$ and a constant $C_0>0$, independent of the allowed auxiliary $Q$, with the following property. After a fixed finite set $S$ is removed, each prime $\ell$ with $v_\ell(V_Q)\ne0$ satisfies $\ell\ne Q$ and there is an imaginary quadratic order discriminant $D\ne-4$ with $|D|\le C_0Q^2$ such that $\ell\mid J(-4,D)$, the Gross–Zagier product of differences of singular moduli. In particular, either
$$
 D=-4\ell^{2a}\quad(a\ge1),
 \quad\text{or}\quad
 \ell\mid m=\frac{-4D-x^2}{4}>0,\quad (-4,-m)_\ell=-1 .
 \tag{1}
$$
The second case requires $\ell\equiv3\bmod4$. Thus split primes have $\ell\ll Q$ and all primes have $\ell\ll Q^2$. A negative valuation is included. The horizontal calculation and the absence of new vertical components are proved below on the actual marked level. The latter uses the local Serre–Tate lifting locus of the particular marked component; it does not infer a marked intersection from an unmarked singular-modulus congruence.

## Fixed-level normalization

For $u\in F^\times$, replacing $\Psi$ by $u\Psi$ changes $A_Q$ by $u^{Q^3+1}$: the norm has degree $(Q+1)(Q^2+1)$. It multiplies every fixed leading constant by $u$. There are two scalar markings and $Q+1$ mixed markings counted with multiplicity. Hence
$$
                         V_Q(u\Psi)/V_Q(\Psi)=N(u)^{Q^3-Q}.
$$
Its class in $\mathbf Q^\times/(\mathbf Q^\times)^{Q-1}$ is independent of the scalar. For the support assertion include the primes of the chosen fixed scalar, the finitely many $c_y$, old levels, bad reduction and ramified fields in $S$. No fixed set of prime factors of $A_Q$ is assumed. A general semilocal rational choice having arbitrary extra divisors, as in #86 R5, is outside the Humbert support argument. R4 gives an admissible fixed choice with the required actual local divisor.

## Horizontal support and its discriminants

Work first on a fine modular cover of $C$ fully marking the fixed kernel and $Q$-torsion, and take each actual geometric $Q$-Hecke branch. Denote the universal elliptic curve by $E$. The target is a quotient
$$
          h:E^2\longrightarrow Y
$$
obtained by the fixed isogeny and then the $(Q,Q)$-isogeny. There exists a fixed integer $c$ so that $\ker h\subset E^2[cQ]$; for instance take an annihilator of the fixed kernel and use that the second kernel is killed by $Q$. There is a unique complementary isogeny $k$ with $kh=hk=[cQ]$, with the appropriate domains in these two compositions. The polarization pulled back along $h$ is a scalar multiple of the fixed form $H=\operatorname{diag}(73,1)$ on the square.

Upstairs, a noncuspidal point in the divisor of a branch function $\Psi(Y)$ lies on an actual fixed Humbert component. It has an integral trace-zero Rosati-selfadjoint mark $T$ with $T^2=[t]$, where the finite list of positive numbers $t$ is fixed by the entire R4 negative part, including its corrections. These are integral selfadjoint labels by R4. Alternatively the endomorphism has a fixed denominator annihilated by a fixed additional factor in $c$. The source term $\Psi|_C$ admits the same treatment with $Q$ replaced by 1.

A branch through such a point does not lie identically in a component of the divisor of $\Psi$. Indeed this can be tested at a lift of $P_*$. R7 proves it for the actual horizontal components at the scalar and mixed targets: for those roots of unity phases at which the branch equation vanishes at the point, its first nonzero $t$-coefficient is nonzero in characteristic zero. At the other phases it is a unit. Components from the additional fixed divisor miss all the possible reductions at $Q$ outside finitely many $Q$, since these are the fixed finite R4 markings. Thus no branch section through $P_*$ is contained in any actual zero or pole component of $\Psi$. Signed cancellations between different branches or the source after restriction can only remove points from the support under consideration. In particular use R7's **regular nonzero value of the entire ratio** at $P_*$; multiplying separately evaluated zero and pole values there would not give this conclusion.

At an elliptic point of the base write $M=kTh\in M_2(\operatorname{End}E)$. Under a complex embedding it is Hermitian for $H$, and $M^2=(cQ)^2tI$. In particular
$$
     M_{21}=73\overline{M}_{12},\qquad
     M_{11}^2+73|M_{12}|^2=(cQ)^2t .
 \tag{2}
$$
Both diagonal entries are real algebraic endomorphisms of an elliptic curve, hence integers. If $M_{12}$ is rational, it too is an integer and the entire matrix belongs to $M_2(\mathbf Z)$. This case extends the same marked endomorphism over a characteristic-zero neighborhood on the sufficiently fine modular curve. More explicitly put $D_0=cQ$, $H_0=\ker h$; the criterion that the rational conjugate $h(M/D_0)h^{-1}$ preserve the target lattice is
$$
                         M\big([D_0]^{-1}H_0\big)\subseteq H_0 .
 \tag{3}
$$
Indeed $hM$ first descends through $[D_0]$ exactly when it kills the $D_0$-torsion, and then the descended map must kill $H_0$. These are precisely (3). This is a test on $D_0^2$-torsion. Likewise the fixed old congruence labels are read on finite torsion after increasing the level by their fixed order. Such data are locally constant on the new fine cover. Integrality, selfadjointness and the marked component with this fixed endomorphism therefore persist over a neighborhood, contrary to the properness just proved. For component precision one can work in the moduli space of the **marked** endomorphism, where the chosen lift is a point of the stipulated characteristic-zero component, before forgetting the mark. Hence the elliptic curve has CM and $M_{12}$ is nonreal.

If $D<0$ is the discriminant of its actual endomorphism order, every nonreal element has imaginary part of absolute value at least $\sqrt{|D|}/2$. Equation (2) gives
$$
                            |D|\le 4c^2t Q^2/73.
 \tag{4}
$$
The maps from the fine cover of $C$ preserve the underlying elliptic curve $E$. This bound consequently holds for every noncuspidal horizontal point that can contribute to $\operatorname{div}(H_Q)$ on $C$. A fixed maximum over $t$ and the source covers every term.

## No new vertical components: the actual marked Serre–Tate locus

Use a smooth good model of the fixed open marked elliptic curve and of the fixed open Siegel moduli problem. Enlarge $S$ by the fixed levels, the polarization degree, the discriminants of the finitely many norms of Humbert marks, and the vertical divisors of the **fixed** rational function $\Psi$. Work at $\ell\notin S\cup\{Q\}$, after a common strictly henselian base extension retaining the actual fields and markings. The fine covers used to label the $Q$-isogenies are prime-to-$\ell$ étale covers. Their components have nonconstant elliptic $j$.

Suppose the generic point of a component of the special Hecke curve mapped into the closure of an actual horizontal zero or pole component of $\Psi$. Pass first to the space carrying its specified endomorphism mark $T$. The forgetful morphism for marks with fixed bounded positive Rosati norm is finite: the relative Hom scheme is unramified, its bounded-norm fibers are finite, and the valuative criterion follows from the unique extension of an endomorphism of abelian schemes over a DVR. Take the reduced horizontal closure $Z$ of the **specified characteristic-zero marked component**, rather than an arbitrary point of the entire Hom space. Its finite image is precisely the closure of the specified unmarked Humbert component, because the image is closed and contains its dense characteristic-zero locus. Thus over the chosen geometric generic point one can select the mark from $Z$.

Let $k$ be the algebraic closure of that special curve's function field. The universal elliptic curve $E/k$ is ordinary and has $\operatorname{End}(E)=\mathbf Z$. Indeed its $j$ is transcendental over $\mathbf F_\ell$; supersingularity or a non-integer endomorphism would force a nontrivial constant modular-polynomial relation for $j$. The prime-to-$\ell$ isogeny $h$ identifies the rational étale Tate spaces of $E^2$ and its target. With $M=kTh\in M_2(\mathbf Z)$ as above, the action $U$ of $T$ on the target's two-dimensional étale Tate module has trace zero and $U^2=tI$.

We now use the deformation space at this $k$-valued marked point **after scalar extension to $W(k)$**. It is not the strict local ring at the original arithmetic generic point. Choose paired Tate bases for the prime-to-$\ell$ polarization. For $U=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, the condition that the selfadjoint $T$ lift is the one equation
$$
                 q_{11}^{-b}q_{12}^{a-d}q_{22}^{c}=1 .
$$
The diagonal equations follow from symmetry and the other off-diagonal equation is its inverse. This is the bilinear lifting criterion of [Katz, *Serre–Tate local moduli*, Theorem 2.1(1)–(4), pp. 149–150](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). If all three exponents were in $\ell\mathbf Z_\ell$, then $U$ modulo $\ell$ would be scalar. Trace zero and $\ell\ne2$ would make that scalar zero, contrary to $U^2=tI$ and $\ell\nmid t$. Hence the exponent row is primitive. An invertible change of formal-torus coordinates over $\mathbf Z_\ell$ takes it to a coordinate character. Its kernel is a connected smooth formal torus of dimension two. The marked polarized deformation ring is therefore $W(k)[[u,v]]$; old prime-to-$\ell$ torsion markings have unique lifts and do not change this local ring.

The characteristic-zero marked Humbert component has dimension two over the base field. Its horizontal closure, after the flat scalar extension just used, is an irreducible component of the marked lifting space through the chosen point. The displayed regular local domain has only one such component. Consequently its germ is the entire marked lifting germ, and the canonical parameters $q_{ij}=1$ lie in $Z$. This keeps the actual component, not merely an unmarked endomorphism condition.

The canonical elliptic lift $E^{\rm can}$ and the prime-to-$\ell$ kernel and level lift uniquely. The same bilinear criterion with all parameters equal to one lifts the original isogeny and polarization, so the canonical target is exactly the quotient of $(E^{\rm can})^2$ by this lifted kernel. The element $j(E^{\rm can})$ is transcendental over $\mathbf Q$: an $\ell$-integral number algebraic over $\mathbf Q$ has residue algebraic over $\mathbf F_\ell$, whereas its residue here is the transcendental generic $j(E)$. Thus the lifted marked elliptic point is a geometric generic point of a characteristic-zero fine Hecke curve, whose map to the $j$-line is finite or quasi-finite. Its target belongs to the actual Humbert component by the previous paragraph. This forces the whole characteristic-zero Hecke branch into that component.

Every component of the fine Hecke cover dominates the fixed source curve and has a point over $P_*$. The last conclusion contradicts R7's properness at every such branch. Therefore no special curve component can map generically into any actual zero or pole component. Away from the already excluded fixed vertical divisors, the pullback branch functions, their norm, and the source term have no new vertical zero or pole. This proves the required uniform statement for the entire restricted ratio.

## Good-prime intersection and the singular-modulus bound

On the regular integral curve model over a good DVR, if the rational function has neither a horizontal nor a vertical divisor through the specialization of $P_*$, it is a local unit. Therefore $v_{\mathfrak l}(A_Q)\ne0$ requires a horizontal point in the **reduced support after cancellation** specializing to the same marked point. The section with underlying $j=1728$ meets no cusp at good primes. A distinct marking above the same $j=1728$ is one of finitely many fixed Gaussian level structures. They stay distinct after a fixed finite set is removed, by separatedness and spreading; $P_*$ itself is absent by R7. Thus a remaining collision gives a CM discriminant $D\ne-4$ as in (4), and the reduction of its singular modulus equals $1728$. No converse based merely on equality of the unmarked $j$-invariants is asserted.

If $v_\ell(N_{F/\mathbf Q}A_Q)\ne0$, some $\mathfrak l\mid\ell$ has nonzero valuation. The norm corrections are units outside $S$. The collision just proved implies $\ell\mid J(-4,D)$ since both singular moduli are algebraic integers and the Gross–Zagier product contains this difference. Lauter–Viray, *On singular moduli for arbitrary discriminants*, Theorem 1.1 and Corollary 1.3, yield (1), including the same-field $m=0$ case. For odd split $\ell$ the Hilbert symbol with $-4$ is trivial, forcing the first case and $\ell^a=\sqrt{|D|}/2$. In the other case $0<m\le |D|$. These estimates and (4) give the stated bounds. [Authors' text, pp. 1–2](https://sites.math.washington.edu/~bviray/papers/LV_SingularModuliArbitraryDiscriminants.pdf).

This only gives a necessary support condition and its size bound at the good primes of the actual $V_Q$. It neither computes the signed local intersection multiplicities with the specified level marking nor restricts the supports to one fixed finite set. New support in $(V_Q)$, even with its precise quadratic splitting type, has not supplied a nontrivial $p$-th power residue at the moving $Q$ for unbounded study primes $p$.

## Exact dependencies and distinction from the elementary representative

The curve, original regular value and all fixed marked constants are those of [#86 R7](../../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md), commit d461ca109b8295e8e20787b2b358d282720fe2b9. The choice of $\Psi$ is the fixed Borcherds choice in [#86 R4](../../Astra-ShaPair-c9c9d1e4-20261205/results/R4-avoiding-cm-heegner-corrections-and-borcherds-lift.md), including its additional horizontal components. This hypothesis is essential to the horizontal support argument. Its finite principal part fixes the finite list of norms used above. The source's transversality and the exact cancellation at each full Hecke branch are reused from R7; the present result does not repeat its norm identity.

[#86 R11](../../Astra-ShaPair-c9c9d1e4-20261205/results/R11-gaussian-divisor-sums-for-the-original-219-product.md), commit 72a3b2fa14fb5a51bf0d52926b7970b3149821a4, already gives a completely explicit rational representative for the residue, using bases below $\sqrt{219}Q$. That representative is not asserted to equal $V_Q$ as a rational number. We directly reuse R11, rather than register the independently found equivalent quaternion rearrangement as new. The present support theorem concerns the actual characteristic-zero CM norm, its possible denominators, and its quadratic splitting restrictions. It supplies no signed marked intersection multiplicities and no nonzero original power residue for a new study prime.
