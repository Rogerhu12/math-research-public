# R1601 — Two original Heegner points on a single cubic twist line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md)。以下保留全部证明正文。

# The index between two actual Heegner points on the same cubic-twist line at an inert study prime

Let $C=E_{225}$, $R=E_{5625}$ and $K=\mathbf Q(\sqrt{-3})$. Use the arithmetic CM characters $\psi_C,\psi_R$ with the same fixed CM type. Write $\xi=\psi_C/\psi_R$, a cubic character cut out by $M=K(\sqrt[3]5)$. At every sufficiently large $p\equiv-1\bmod360$ let
$$
 b_W=[\,\psi_W^c/\psi_W\bmod p\,],\qquad
 L_p=\mathbf Q(\mu_{p+1})\supset K,\qquad W=C,R .
$$
Fix the earlier arithmetic and Betti markings, and use $L_p$ here for a **number field**. Its complex conjugation is denoted by a bar. Write $B_W$ for the finite marked usual Bloch--Kato group of $\operatorname{AI}(\psi_W b_W)$ over $\mathbf Q$. The [order theorem](../notes/2026-12-10-the-orders-at-all-conjugate-inert-companion-places-and-a-bound-for-their-sum.md) gives its exact order from the finite elliptic Fourier value $X_W$ at $j=1$. The [opposite-companion theorem](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md) identifies the other factor as the **same** rank-one character for both curves and gives $L'(\pi_{W,K}\otimes b_W,1)\ne0$.

There are fixed choices of two rational old test vectors and, at $p$, the translate of each spherical vector to one neighbor of the vertex fixed by the unramified torus. Let $P_W(p)$ denote their Gross--Zagier periods with arithmetic Galois eigencharacter $b_W$ on points, and with the same Haar normalization. They are nonzero. A fixed CM isomorphism $\iota:R_M\to C_M$ identifies their two lines and gives a unique $k_p\in L_p^\times$ such that
$$
                P_C(p)= k_p\,\iota P_R(p).
$$
At the chosen prime $\mathfrak P\mid p$ of $L_p$ with $v_{\mathfrak P}(p)=1$ one has
$$
    2v_{\mathfrak P}(k_p)
       = v_p(\#B_C)-v_p(\#B_R)=v_p(\#B_C).                         \tag{1}
$$
Consequently the exact power of $p$ separating these two actual points in the common local coefficient line measures half the physical companion order. The normalization allows either period to be divisible in the Mordell--Weil lattice. For the preferred inert place, $v_{\mathfrak P}(k_p)=1$ implies $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$, by the [signed-ideal comparison](../notes/2026-12-10-the-order-of-the-finite-companion-group-at-the-first-nontorsion-point-of-the-original-signed-ideal.md).

## The two points and the common line

At every $p$ in this progression $b_C=\xi b_R$, and
$$
               \psi_C b_C^{-1}=\psi_R b_R^{-1}.
$$
Choose the CM-linear isomorphism $\iota$ over $M$ and identify the geometric endomorphism ring with $\mathcal O_K$ by the chosen CM type. Its Galois descent cocycle $\iota^\sigma\iota^{-1}$ on the $\psi$-summand is $\xi(\sigma)$, as is seen by comparing the two Tate characters through $\iota$. In coordinates one may use $(x,y)\mapsto (c^2x,c^3y)$ with $c=5^{-1/3}$ for the map $R\to C$. The scalar below multiplies the coefficient factor of the rational Mordell--Weil group tensored with $L_p$.

Both characters factor through a finite abelian extension $H/K$, common to the two curves, which contains $M$; one may take the ray field of modulus $90p$. Let $G=\operatorname{Gal}(H/K)$. In $(W(H)\otimes_{\mathbf Z}L_p)^{b_W}$, where $\sigma$ acts by $b_W(\sigma)$, distinguish the two geometric CM summands of $K\otimes_{\mathbf Q}L_p$. At the marked completion the summand corresponding to $\psi_W$ injects by Kummer theory into the Bloch--Kato line of $\psi_W b_W^{-1}$. The other one injects into the Bloch--Kato space of $\psi_W^c b_W^{-1}$, which is the conjugate of the rank-zero $\psi_W b_W$ space. These injections follow by restriction to $H$, twisting by $b_W^{-1}$ and taking finite-group invariants in characteristic zero; the potentially good local conditions are compatible with restriction and descent. The induced marked abelian varieties in the opposite-companion theorem have finite Tate--Shafarevich groups, so the rational dimensions of these two Bloch--Kato spaces are one and zero respectively. It follows that any nonzero period with the indicated Galois character lies on the first CM summand, and that the $L_p$-space it spans is the entire eigenspace. The cocycle calculation now gives an isomorphism from the $R$ line to the $C$ line, since $b_C=\xi b_R$. This also fixes the choice between the two inverse character projectors. With inverse Artin reciprocity, take the inverse toric character in the integral to realize this same arithmetic eigenspace; the complex Rankin $L$-function is unchanged.

## Fixed old data and the first conductor at $p$

We describe test choices ensuring that the height comparison uses a constant independent of $p$. Use the Gross--Zagier formula of Yuan--Zhang--Zhang in the normalization displayed in [Cai--Shu--Tian, (2.4), §2.3](https://arxiv.org/pdf/1408.1733#page=18). The global product involves the toric derivative, the adjoint value of the fixed $\pi_W$, the invariant pairing of the chosen vectors, Haar constants, and the normalized local matrix coefficient integrals. Take the coefficient-dual test vector to be the complex conjugate and use the canonical principal polarization on $W$.

For each $W$ the required indefinite quaternion algebra is fixed on this inert progression. At every old place in $\{2,3,5\}$ the full local component of $b_W$ equals that of $\psi_W^c/\psi_W$ in the arithmetic $p$-adic realization. On local units the finite values are roots of unity of order prime to $p$ and the Teichmüller lift recovers them. At $2$ and $5$ the uniformizer is rational. At $3$ the square of a uniformizer is rational, so its value is a sign and the lift again recovers it. In these assertions the quotient is taken as a character of local Galois groups, or equivalently on finite ideles with a consistent reciprocity convention. The archimedean toric character is trivial; all other good places, including $p$, have a principal-series GL(2) representation and no transfer to a division algebra there. Thus the local toric dichotomy selects the same finite algebra for each fixed $W$, independently of $p$. A global embedding of $K$ and its local good integral models may be chosen once. A finite set of undesired good places in an initial choice can be corrected by fixed local conjugations before fixing these data.

At the old places take vectors on which the indicated local toric functionals are nonzero, using the defining toric-dichotomy Hom spaces. Fixed **rational** global test vectors suffice. Indeed in the fixed Jacquet--Langlands representation realized by rational maps to $W$, the space spherical away from the old places and of a sufficiently deep fixed old level has a rational form. Its complexification is the full indicated old space. The tensor product of the nonzero old functionals is nonzero there, and so it does not kill a rational basis. Fix an element of such a basis on which it is nonzero. This argument allows the fixed rational vector to be a sum of pure old tensors. The paired old factor for this vector and its conjugate is nonzero by the compact local toric projector at these nonsplit places, or by polarization and unitarity. All good spherical factors with unramified character are one with the normalized local convention of (2.4).

At $p$ the two local curves are isomorphic already over $\mathbf Q_p$: for $p\equiv2\bmod3$ the unit $5$ is a cube, by the residue field and Hensel's lemma. Thus $b_C,b_R$ have the same conductor-one component and the two unramified local representations are identical. With the same torus embedding choose the same local group translate to one neighbor of its fixed vertex. Here is a direct check that this normalized choice is a genuine test. Give the compact torus modulo scalars mass one. Its quotient of order $p+1$ acts freely transitively on the neighbors. The spherical vector moved to one neighbor has normalized inner product $1$ with itself and $-1/p$ with every distinct rotated neighbor. Indeed the radial Hecke recurrence at the central vertex has $a_p=0$, so $(p+1)$ plus the $p(p+1)$ other two-step inner products is zero. The toric integral for the nontrivial primitive local character is therefore
$$
              \frac1{p+1}\left(1+\frac1p\right)=\frac1p .
$$
The additional normalized local $L$-factors are equal for the two curves. Right translation preserves the global invariant inner product. Equivalently one may translate the $K_p^\times$ embedding and use the original finite-level parametrization instead of the translated vector; the invariant pairing in (2.4) is the volume-normalized one. The elementary test calculation works with every conjugate of the indicated character.

All Haar measures can be fixed compatibly, using the probability toric period or (2.4) on both sides. At each $p$ the period has Galois character $b_W$, by CM reciprocity, and hence is a rational point over the field cut out by $b_W$ after extending coefficients and projecting. Concretely the character projector of the finite ring class group gives this assertion even if a raw CM point for a fixed old level is initially defined over a larger ray field. The local choices and (2.4) now show that both heights are positive, and
$$
 \frac{\langle P_C(p),P_C(p)^\#\rangle_C}
      {\langle P_R(p),P_R(p)^\#\rangle_R}
     =c_1\,\frac{L'(\pi_{C,K}\otimes b_C,1)}
                     {L'(\pi_{R,K}\otimes b_R,1)} .                 \tag{2}
$$
Here $\#$ conjugates only the auxiliary coefficient field, so the pairing is the positive Hermitian one obtained from the Néron--Tate pairing. The number $c_1$ is fixed and nonzero: the old factors, both adjoint values and norms of the fixed vectors, the archimedean factors and the Haar normalizations are fixed. At $p$ the two nontrivial factors were just shown equal; at every other good place both normalized factors equal one. This proof does not use a formula for the bare Petersson norm ratio or suppose that it is independently algebraic.

## From the two heights to the exact local index

The isomorphism $\iota$ preserves the canonical polarizations on the elliptic curves. It commutes with $\#$ since the latter acts solely on scalar coefficients. The left hand side of (2) is consequently $k_p\bar k_p$. The common nonzero derivative of $\psi_C b_C^{-1}=\psi_R b_R^{-1}$ cancels from the right hand side of (2). For the fixed Betti marking the precise elliptic Fourier formula (3) of the [individual-orders theorem](../notes/2026-12-10-the-orders-at-all-conjugate-inert-companion-places-and-a-bound-for-their-sum.md) gives
$$
 \frac{L(\psi_C b_C,1)}{L(\psi_R b_R,1)}
       =\frac{\Omega_C}{\Omega_R}\frac{X_C}{X_R}.
$$
All factors $p,90$ and the rational smoothing cancel. If local torsion generators are changed, the displayed last quotient changes by a root of unity; use the fixed complex generator for the algebraic identity and allow independent local generators when taking valuations. Thus for some fixed nonzero $c$ one has
$$
                         k_p\bar k_p=c\,X_C/X_R .                   \tag{3}
$$
The constant is algebraic without a separate period conjecture: fix any one admissible $p_0$ in the progression. The left hand side at $p_0$ and the two nonzero elliptic Fourier values at $p_0$ are algebraic. Equation (3) at $p_0$ expresses $c$ as their quotient. Thus $c$ is a unit at every place over all but finitely many rational primes.

The Frobenius of $p$ in $\mathbf Q(\mu_{p+1})$ is complex conjugation. Each $\mathfrak P$ over $p$ is consequently preserved by conjugation, giving $v_{\mathfrak P}(k_p\bar k_p)=2v_{\mathfrak P}(k_p)$. By the individual-orders theorem the absolute valuations of the two physical elliptic Fourier values equal their respective group lengths plus $(p-1)/(p^2-1)$. Subtraction cancels the fractional term. Finally $B_R=0$ at this physical place, as follows by residual identification with the zero Selmer group of the original rank-zero reference. This proves (1). The same argument under each embedding fixing $K$ yields the differences of the **individual** conjugate orders on the two sides, without assuming that every reference group is zero.

Equation (1) concerns two specified points, not two chosen bases of second-order differential forms. It does not force $v_{\mathfrak P}(k_p)=1$ for infinitely many $p$. In particular, nonvanishing of the two heights or primitivity of the underlying opposite-companion *Mordell--Weil basis* does not assert primitivity of either Heegner period.


## 补证：The primitive reference point on the original neighbor orbit

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-primitive-reference-heegner-point-and-the-first-tangent-of-the-inert-conductor-one-orbit.md)。以下保留全部证明正文。

# The primitive reference Heegner point and the first tangent of the inert conductor-one orbit

Put $K=\mathbf Q(\sqrt{-3})$, $C=E_{225}$ and $R=E_{5625}$, where $E_D$ has equation $y^2=x^3+D$. For $A=C,R$ write $\psi_A$ for the original CM character, $h_A=\psi_A/\psi_A^c$, and $u_A=[h_{A,p}\bmod p]$ for the finite anticyclotomic character obtained by Teichmüller lifting in the marked embedding. Put $b_A=u_A^{-1}$. Take a sufficiently large prime $p\equiv-1\bmod360$, and use the primitive $p$-conductor and full old conductors of these characters. The coefficient ring at the marked place of $K(\mu_{p+1})$ is unramified over $\mathbf Z_p$. Valuations of scalars have $v(p)=1$.

The [opposite-companion calculation](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md) gives one common analytic rank-one factor and two nonzero complementary factors for the two actual toric derivatives. Let $P_A$ be the Gross--Zagier point for the fixed representation of $A$ and $b_A$, with spherical vector translated to a first neighbor at $p$. Use the probability toric projector or the integral toric sum. Their ratio is a $p$-unit on this conductor-one orbit. The maps to the curves and their nonzero finite old test vectors are fixed. We prove that the marked Mordell--Weil divisibility of the actual reference point is
$$
                         v_{\rm MW}(P_R)=0.                                  \tag{1}
$$
Here divisibility by $p$ is tested in the lattice of points over the toric class field, tensored with the marked coefficient ring. In fact the reduction of a local formal component in the first graded piece of the maximal ideal is nonzero. For $C$ the same first graded piece is zero. Combined with the [relative index of the two specific Heegner points](../notes/2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md), this gives the absolute formula
$$
             v_{\rm MW}(P_C)=\tfrac12\operatorname{length}_{\mathbf Z_p} B_C,  \tag{2}
$$
where $B_C$ is the marked finite Bloch--Kato group of the rank-zero weight-two companion $\theta(\psi_C b_C)$. Its $p$-torsion is identified with the usual residual Selmer group of the original $C$. All choices of fixed old denominators exclude only a fixed finite set of primes.

## The fixed differential and its angular period

Work first at conductor zero at the moving prime. Use the indefinite Shimura curve $X$ of the toric Gross--Zagier datum, with optimal elliptic map on its Jacobian to $A$. All bad finite places of its indefinite quaternion algebra are fixed. At the good inert study prime both the conductor-one test and the spherical unramified angular test use the split algebra: the former is the first neighbor in the split tree, while in the latter the unramified toric functional is nonzero on the spherical vector. At the old places the characters $u_A,h_A$ agree on units; in unitary normalization they agree on the full local projective tori at $2,3,5$. A rational uniformizer has trivial ratio at $2,5$, and the square of an imaginary uniformizer at $3$ is rational, so its ratio is of order at most two and unchanged by Teichmüller lifting. Inversion of a character conjugates the toric functional. Thus the finite local tests for the fixed characters $h_A^{\pm1}$ use the same finite algebra as the conductor-one Gross--Zagier test. At all other good places outside $p$ the local vector is spherical for either test. At the real place a holomorphic weight-two differential restricts in its extremal weight on $\mathbf C^\times/\mathbf R^\times$ to one of $z/\bar z,\bar z/z$, according to the CM type. This is a distinguished weight on the split real algebra. One can interchange both types by conjugation.

For precision, pass to a fixed neat normal old cover. At every finite place choose a maximal order containing $\mathcal O_K$ and a normal open subgroup inside its units fixing the vector. A translated old vector can be pulled to such a subgroup by intersection; no old eigenprojection is discarded. Choose the conductor-zero CM point $x$ at the identity in this description. The images $x_a$ of $x$ under $a\in\widehat{\mathcal O}_K^\times$ at the finite old places have the same underlying object with different old labels. Indeed $a$ lies in the maximal compact preserving the underlying lattice, and on the full old cover acts by precomposition of its level structure. We may work on this cover before evaluating the fixed old modular parametrization. Use the formal deformation space of the underlying object with its special fiber identified, so that all these old-labeled neighborhoods use a common deformation coordinate. Choose a nonzero algebraic tangent $v$ at the fixed underlying CM object and transport it to every $x_a$ by changing the old level. A chosen rational point on the Jacobian is immaterial for the following differential. Write $f$ for the elliptic map after clearing fixed denominators, and $\omega_A$ for the Néron differential. Use the finite old unit quotient $D$ just large enough to see all labels and characters. Repeated representatives only multiply the following sums by a fixed known index. For the coherent choice $\epsilon$ from $h_A,h_A^{-1}$ consider
$$
             J_A(\epsilon,v)=
                   \sum_{a\in D}\epsilon(a)^{-1}(f^*\omega_A)_{x_a}(v_a).
                                                                             \tag{3}
$$
This is an algebraic number. Its full toric interpretation can be seen before any reduction. The class number of $K$ is one, so rational principal scaling represents every finite idele by a unit, leaving precisely the finite old units and the archimedean torus in the compact toric integral. At every unramified finite place the unit stabilizes the input vector. The adelic tangent transported in the evaluation of the weight-two form is a common complex multiple of $v$ and uses the same level changes as in (3). The archimedean angular factor cancels its extremal character. Integration over it is a nonzero constant. The diagonal global units have finite order and the same equivariance. This proves that (3) is the usual toric period up to a nonzero common factor. Equivalently, the tangent line for the modular parameter is the homomorphism between the two CM lines in the de Rham module; the torus acts through their ratio. The opposite old projection for this CM type is zero already on the order-three units since the two ratios restrict to different characters on $\mu_6$.

The [Waldspurger formula, Cai--Shu--Tian, §3 and Theorem 1.8](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) gives the nonvanishing test for (3). Its primitive complex product for either of the matched global angular characters is
$$
            L(\pi_{A,K}\otimes h_A,1)
                   = L(A,1)\,L(\psi_A^3,2)
                   = L(A,1)\,L(\eta(3z)^8,2).                               \tag{4}
$$
This uses $L(\psi_A^c h_A,1)=L(\psi_A,1)$ and $\psi_A h_A=\psi_A^3/N$. For the inverse character the two factors are interchanged, up to conjugation. The last factor is positive by its Mellin integral on the imaginary axis. The fixed central value for the reference is nonzero and that of $C$ vanishes. Thus the matched (3) is nonzero for $R$ upon choosing finite old tests with nonzero local functionals, and zero for $C$. The existence of the finite tests also follows from the local multiplicity-one criterion and the nonzero central product for $R$: at each old slot use a vector with nonzero functional and at every good slot use a spherical vector. Starting with a prescribed nonzero old toric test in the same fixed representation gives the same conclusion. The proportionality under a change of old tests can be computed in a fixed model over a number field. In detail, the projective torus at each old nonsplit place is compact, its fixed character is finite there, and on vectors fixed by a common deep old subgroup its character projection is a finite algebraic average. The multiplicity-one line compares its nonzero projected vectors by a fixed algebraic scalar. Conjugation of an old test and character conjugates that scalar. Thus changing between such fixed admissible tests changes the primitiveness assertion at most at a fixed finite set of primes. A rational vector may be chosen by taking a member of a rational spanning set on which the nonzero functional does not vanish, and clearing its fixed elliptic-map denominator.

## Old markings in the deformation of a first neighbor

At the study prime the level on $X$ itself is hyperspecial. The $p+1$ neighboring CM objects are quotients of the original conductor-zero object by the lines of its two-dimensional local module. At inert $p$ its special fiber is supersingular. After Morita equivalence the relevant height-two group is one-dimensional; there is a unique order-$p$ subgroup on the geometric special fiber, the kernel of relative Frobenius. Consequently all the quotients have special fiber the relative Frobenius twist of the original CM object. This also specifies the old marking: the quotient map carries every prime-to-$p$ level label to its Frobenius image. For a quaternionic abelian surface one applies this assertion to the two Morita copies; the full isogeny is then the relative Frobenius on the surface. It follows in particular that these specializations, on the full old cover, are the reductions of the simultaneous Frobenius conjugates $x_a^\sigma$ of the fixed points. Here $\sigma$ acts in a fixed finite normal field containing $x,v,f$, the old maps and characters. One may take $f$ defined over $\mathbf Q$ as an elliptic correspondence, so it commutes with $\sigma$. Deck transformations of the canonical model commute with the Galois action, with its action on connected components included.

Over the integer ring of the completed maximal unramified extension the deformation ring after rigidifying the special fiber is a power series ring in one parameter. The conductor-one lift belongs to the totally tamely ramified projective class extension of degree $e=p+1$. In any integral parameter vanishing at an unramified lift of its reduction, its value is a uniformizer of that extension. This is the local quasi-canonical lifting theorem of [Gross, §5](https://doi.org/10.1007/BF01388810); the application to the hyperspecial Shimura model is stated in the proof of [Disegni, Lemma 4.3.1](https://disegni-daniel.perso.math.cnrs.fr/nonsplit.pdf). Changing an unramified lift adds a multiple of $p$, which is in $\mathfrak m^2$, and a change of integral parameter multiplies the first term by a unit. The neat auxiliary cover removes stabilizers of CM automorphisms from this parameter. Keeping the original quotient toric sum instead multiplies it by an index dividing the fixed old level index times the order of the global units. These integers are units at every sufficiently large $p$.

Choose the parameter to be dual at $x^\sigma$ to $v^\sigma$, which is primitive outside a fixed finite set; use the transported parameter at each old label. If $s$ is its value at one chosen neighbor, the value at the corresponding neighbor over every old label is the same in $\mathfrak m/\mathfrak m^2$. This follows by *first* changing only the prime-to-$p$ marking of the same underlying quotient. It avoids independently choosing generators of $p+1$ local extensions. The tangent action of the inertia group $T_p=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ on that value is the faithful character $\rho$:
$$
                t(s)=\rho(t)s \pmod{\mathfrak m^2},\qquad
                \rho(v)=v^{\pm(p-1)}.                                      \tag{5}
$$
For the exponent in this statement, use Lubin--Tate reciprocity over the unramified quadratic field. A first full LT parameter has inertia character $v$ or $v^{-1}$ in the two reciprocal conventions; conjugating the CM embedding gives its $p$-th power. Its $(p-1)$st power is a uniformizer in the degree-$p+1$ subextension after taking the scalar-unit norm, up to a unit in the leading term. Equivalently the product of the scalar conjugates of a full LT uniformizer has this leading term and lies in the fixed field of $\mathbf F_p^\times$. This gives exactly the two choices in (5), since $p\equiv-1\bmod(p+1)$. In particular $\rho$ is one of the two physical tame characters of $u_A^{\pm1}$, as is also seen on the two CM Tate characters, which have residue characters $v^{\pm1}$ and $v^{\pm p}$ in the same reciprocity convention.

## The first graded piece and the actual class-group character

Project the elliptic points first in the variable $t$ with coefficient $\rho(t)^{-1}$ and sum over all $p+1$ choices. Each center $f(x_a^\sigma)$ disappears since this character is nontrivial. For local calculation we may therefore subtract the center from each point first, obtaining points in the elliptic formal group. At an inert prime $\mathcal O_{K,p}$ acts on this group through its true CM endomorphisms, so extension of coefficients followed by this action is a homomorphism of integral modules. In $\mathfrak m/\mathfrak m^2$, this action is scalar multiplication in the chosen differential embedding. The formal group law becomes addition. Taylor expansion of $f$ at the center gives, for any old character $\epsilon'$,
$$
 \sum_{a\in D,\,t\in T_p}
       \epsilon'(a)^{-1}\rho(t)^{-1}
           \big(f(y_{a,t})-f(x_a^\sigma)\big)
       \equiv (p+1)s\sum_{a\in D}
               \epsilon'(a)^{-1}(f^*\omega_A)_{x_a^\sigma}(v^\sigma_a)
                       \pmod{\mathfrak m^2}.                               \tag{6}
$$
For $\epsilon'=\sigma\epsilon$ from (3) the last sum is $\sigma J_A(\epsilon,v)$. It is a unit for $R$ at all but finitely many rational primes, since it is a conjugate of a fixed nonzero algebraic number. The coefficient choices for $\epsilon'$ belong to the two restrictions of $h_A^{\pm1}$ on old units. Both choices give zero for $C$, by (3)--(4) and the order-three stabilizer calculation for the unmatched one.

The first nonzero projection in (6) descends to the physical global class character. Here is a way of fixing the sign which does not identify an arithmetic Artin symbol with its inverse. The old and study units modulo the specified level parametrize the CM orbit. The simultaneous diagonal global units act trivially on its labeled points after quotient by $K^\times$. Therefore a nonzero double sum on the left of (6) has character trivial on these units (the center subtraction already cancels in the full sum). The physical characters $u_A$ and $u_A^{-1}$ on these factors restrict at $p$ to $\rho$ and $\rho^{-1}$ in some order. Their old restrictions are mutual inverses and distinct on the global $\mu_6$: the study restriction there has exact order three, since $p\equiv-1\bmod6$. Consequently only one pairing of the two old restrictions with the specified $\rho$ is trivial on the diagonal $\mu_6$. This proves that $(\epsilon',\rho)$ is the restriction of the genuine $u_R$ or $u_R^{-1}$. The units exhaust the toric ideal classes here by class number one. Thus there is no unramified class-group character still to choose. The inverse projection of the same rational elliptic test is conjugate in the external character coefficients, which preserves the marked prime since $p$ acts on $\mu_{p+1}$ as inversion. Hence the nondivisibility proved using the nonzero component applies to the specified $b_R$ projector. Both marked maps retain the true old factors and the moving first neighbor at $p$.

Finally a putative division of the formal component by $p$ over the class extension must itself have trivial reduction: the supersingular special fiber of $R$ has no nonzero geometric point of order $p$. On its formal group $[p](T)\in pT+T^2\mathcal O[[T]]$, so this division would put the original component in $\mathfrak m^2$. More explicitly one may apply CM coefficients to the $p$-adic completion of the local group using its formal subgroup; the finite residue group has order prime to $p$. Thus (6) rules out global divisibility in the actual tensor lattice. Fixed old extensions and the fixed cubic isomorphism used to compare $C,R$ are unramified at these $p$ and preserve the calculation. Descent from the common comparison field of degree prime to $p$ preserves divisibility by the restriction--trace identity. This proves (1); the relative index formula now gives (2).

In the [split auxiliary conductor construction](../notes/2026-12-10-split-prime-lifts-of-the-original-gross-zagier-point-through-every-power-of-the-study-prime.md), the full regular module over $\mathbf F_p[C_{p^B}]$ consequently occurs in the reduction of the actual reference-point orbit at every depth $B$. For the original $C$ the number of possibly missing character orders is bounded by the right hand side of (2) using the same normalization. A proof that this length equals two at infinitely many study primes would give corresponding information about the usual group of $C$; the first tangent calculation gives the absolute index at each retained prime without such a distribution assertion.


## 补证：The fixed Waldspurger periods of both old differentials

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md)。以下保留全部证明正文。

# The two fixed Waldspurger values in the first differential of the actual Heegner parametrizations

Put $C=E_{225}$, $R=E_{5625}$, $K=\mathbf Q(\sqrt{-3})$, and use the arithmetic CM characters $\psi_W$ for $W=C,R$. Let $h_W=\psi_W/\psi_W^c$. For a sufficiently large inert $p\equiv-1\bmod360$, write $b_W=[h_W^{-1}\bmod p]$. Use the rational old parametrizations from [the common Heegner-line comparison](../notes/2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md). They may be fixed so that their first *old projected differential* at the maximal-order CM point is nonzero for $R$ and zero for $C$. This distinction holds over a fixed number field before reducing at any $p$.

In detail, take a fixed neat normal cover at the old places, a maximal-order CM point $x$, a nonzero algebraic tangent $v$ at $x$ and a Néron differential $\omega_W$ on $W$. Write $f_W$ for the fixed rational parametrization and let $\mathcal U$ be the finite quotient of the old compact CM units acting on the marking and on the old vector. Enlarge its fixed level if necessary so that the old character factors through it. In the class-number-one parametrization by units the finite sum is
$$
   J_\varepsilon(W)=\sum_{a\in\mathcal U}\varepsilon(a)^{-1}
       (f_W^*\omega_W)_{x\cdot a}\bigl(dR_a(v)\bigr).               \tag{1}
$$
Here $R_a$ is right translation at the old level. Common scalar units may be divided out, or included with their finite stabilizing multiplicity. The scalar used to define the tangent, this multiplicity and the finite-index normalization of the parametrization are fixed. The two possible orientations of the CM embedding and Artin convention exchange $h_W$ and its inverse. Choose the orientation in which the holomorphic differential at $x$ pairs with the archimedean character of $h_W$ or $h_W^{-1}$, and take $\varepsilon^{-1}$ to be the corresponding finite character on the old units in the integral. Then
$$
                   J_\varepsilon(R)\ne0,\qquad J_\varepsilon(C)=0.  \tag{2}
$$
The old character in (1) is the corresponding old part for the stated $W$. There is no use of a nonvanishing conjecture for a complex derivative in (2).

## The torus and the two central values

Both $h_W$ and $h_W^{-1}$ are unitary and trivial on $\mathbf A_\mathbf Q^\times$. Their archimedean characters have angular exponents $2$ and $-2$, up to reversing the initial CM type. The finite components at the old places of $h_W^{-1}$ agree with the actual ones of $b_W$. On old compact units the character has order dividing six. At a nonsplit rational uniformizer it is trivial and at the ramified uniformizer $\delta=\sqrt{-3}$ its square is one. Teichmüller lift therefore preserves all of these local values. The inverse assertion holds for $h_W$ and $b_W^{-1}$.

The coherent quaternion algebra on which the fixed holomorphic differential lives is split at infinity. At its finite old places its torus admits the $b_W$ functional by the definition of the Gross--Zagier test. The inverse local characters also occur: all the fixed representations have real rational models and the complex conjugates of the local projectors are the inverse projectors. All other finite places have unramified local representations and integral torus embeddings for the maximal-order CM point. They are split quaternionic places and the unramified character and normalized spherical vector have local toric factor one. Thus these are exactly the same finite local Hom conditions for $h_W^{\pm1}$, including the recovered unramified spherical test at the study prime. At infinity the compact CM torus fixes the CM point and its action on a complex tangent has angular exponent $2$ or $-2$. One of $h_{W,\infty}^{\pm1}$ weighs this tangent trivially in the integrand. In classical terms, differentiate the fractional-linear action at its fixed point: the derivative is the determinant divided by $(cz+d)^2$, the quotient of the two complex eigenvalues. The archimedean matrix coefficient on this minimal weight-two vector paired with the correct inverse character is constant on the torus. Its local factor is nonzero.

For the finite old test choose a rational vector on which the product of the local toric functionals is nonzero. This is compatible with the prior Heegner comparison. A sufficiently high fixed-level rational old space spans its complexification and so has a basis element outside the kernel. Its conjugate projected functional is also nonzero on this real vector. If representing the rational vector by a sum of pure tensors, the old toric functional is linear on the sum; pairing the result with its conjugate gives its absolute square. At the spherical places and infinity the factors are as above.

The infinity-integrated holomorphic toric period is precisely (1) times a nonzero scalar. To check the finite indexing, write
$\mathbf A_K^\times=K^\times K_\infty^\times\widehat{\mathcal O}_K^\times$
using the class number one of $K$. The good unit factors fix the spherical vector. The remaining old units move $x$ to $x\cdot a$ and the tangent to $dR_a(v)$. The compact real rotation transforms the differential by the tangent eigencharacter just computed and is exactly cancelled by its matching toric character. The final unit stabilizer $\mu_6$ acts on both the old marking and the tangent. The Hecke character's triviality on principal ideles makes this diagonal action preserve the full summand. In particular (1) retains the CM-unit character; it is not an unweighted average of old marks. Passing from an automorphic normalization of the tangent to the chosen algebraic tangent multiplies the period by the same nonzero scalar at all old labels.

Now apply the [Waldspurger formula, Cai--Shu--Tian (2.1) and Proposition 2.4](https://arxiv.org/pdf/1408.1733#page=17). Its normalized local factors have just been checked on the pertinent vectors. The global central factor in elliptic normalization is
$$
 L(\pi_{W,K}\otimes h_W^{\pm1},1)
     =L(\psi_W,1)\,L(\psi_W^3/N,1).                                 \tag{3}
$$
Indeed the two factors before conjugating one of the ideals are
$\psi_W h_W^{\pm1}$ and $\psi_W^c h_W^{\pm1}$. Conjugation merely interchanges the roles of the two signs. The second value on the right of (3) is the fixed $L(\eta(3z)^8,2)>0$: the two curves are cubic twists of the short model of $y^2+y=x^3$, so their cubic CM powers coincide. See [the fixed weight-four comparison](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md). The original $R$ has nonzero central value and the original $C$ has analytic rank two. Thus (3) and the toric formula give (2). Each $J_\varepsilon(W)$ is algebraic by its definition from a differential, tangent and finite set of marked algebraic points. It follows that the nonzero $R$ value is a unit at every place above almost every rational prime.

## Reduction on the same old labels

For the use of (2) in the conductor-$p$ residue disk it is important to keep the Frobenius image of the old character. For an unramified place in a fixed normal field of definition let $\sigma$ be the Frobenius on the residue of this old field. Algebraicity and right-translation compatibility give
$$
 \sigma J_\varepsilon(W)=\sum_{a\in\mathcal U}(\sigma\varepsilon)(a)^{-1}
     (f_W^*\omega_W)_{(\sigma x)\cdot a}\bigl(dR_a(\sigma v)\bigr).   \tag{4}
$$
This formula means equality for a chosen lift in the finite Galois group, followed by reduction. The morphism and invariant differential are rational, and the right level action is defined on the canonical tower over $\mathbf Q$. In particular a prime at which the old level structure is changed by Frobenius poses no integrality problem: (4) uses that changed marking. The conjugate of a nonzero fixed algebraic number is again a unit away from one fixed finite set. For this argument one does not need the extra requirement that the rational Frobenius equal a prescribed complex conjugation element in the fixed old field.

For completeness the link with the first Taylor coefficient uses the following local facts. In the good-height-two deformation at a maximal-order CM point, all $p+1$ subgroups of order $p$ specialize to the connected Frobenius kernel in the relevant height-two factor. The prime-to-$p$ marking is transported by that same Frobenius. Serre--Tate deformation with a fixed prime-to-$p$ level identifies the conductor-one lift with a level-one quasi-canonical point: in a smooth parameter based at the canonical lift, its distance has valuation $1/(p+1)$. This is the first level of [Gross, Proposition 5.3](https://doi.org/10.1007/BF01388810); the maximal-order embedding identifies the canonical lift uniquely, and passage to a fixed étale marked cover preserves the distance. Equivalently the ring class quotient of tame Lubin--Tate level one is by $\mathbf F_p^\times$ inside $\mathbf F_{p^2}^\times$. In a maximal unramified coefficient extension write its uniformizer as $\lambda$, with $v_p(\lambda)=1/(p+1)$. The tame action on $\mathfrak m/\mathfrak m^2$ is a primitive character $\rho$, given by $v^{p-1}$ or its inverse under the two reciprocity conventions. The tangent factors for the old units in these deformations are exactly the right translates of one another: only the prime-to-$p$ level was moved. Thus a single nonzero residue scalar converts their first deformation tangent to the chosen $\sigma v$ at every old label.

Let the double finite sum defining the full toric projection use the weights $(\sigma\varepsilon)^{-1}$ on the old units and $\rho^{-1}$ on the tame neighbors. The constant term of the expansion of $f_W$ at each old marking is removed by the nontrivial tame character. Its next term is the derivative with coefficient $\sigma J_\varepsilon(W)$ times a common nonzero multiple of $(p+1)\lambda$ modulo $\mathfrak m^2$. One can compute in the formal logarithm of $W$ after subtracting the old base point. In this tame extension of index $p+1$, the supersingular formal logarithm is an isometry on the maximal ideal and is the linear term modulo $\mathfrak m^2$. For example its height-two Honda logarithm has nonlinear terms of degrees $p^{2i}$ and denominators $p^i$; a strict integral coordinate change preserves this first coefficient.

For $R$ this calculation gives a nonzero first term. In particular the double projector is a genuine global character projector: a weight nontrivial on the diagonal $\mu_6$ would give the zero sum. On those units $\rho$ has order three, since $p\equiv-1\bmod6$. Among the two inverse choices $b_{R,p}$ and $b_{R,p}^{-1}$ its value on the units distinguishes the two, and $\rho$ itself is one of those two full local characters. Its old mate is accordingly the correct one of $b_{R,\rm old}^{\pm1}$, since $\sigma$ acts on the old roots of unity either trivially or by inversion. No additional globally unramified character can intervene, as $h_K=1$. The two orientations of the Heegner sum on the rational $f_R$ are conjugate by conjugating only the auxiliary coefficients. At a marked prime over the inert $p$, complex conjugation on $\mathbf Q(\mu_{p+1})$ fixes the place. Hence both coefficient orientations have the same integral primitivity. The fixed multiplicities introduced by the old quotient are units for all sufficiently large $p$; the index $p+1$ is also a unit.

The computed reference logarithm has exact valuation $1/(p+1)$. On its CM character line the possible positive valuations are $1/(p+1)+\mathbf Z_{\ge0}$ in the selected orientation: in the full Lubin--Tate level-one field with $\pi^{p^2-1}=p$, the first eigenspace is $\pi^{p-1}\mathcal O_{K_p}$ after an unramified coefficient extension. Thus this **actual chosen** reference Heegner point is locally primitive and also globally primitive in its completed rank-one lattice. For $C$ its coefficient measured in this same lattice has valuation $v_p(\#B_C)/2$ by the index-between-points theorem. In particular the failure of the original mod-$p$ usual criterion forces that coefficient into $p^2$ times the primitive lattice. The original complex rank is used in (3) only via vanishing of its central value. It does not yet exclude this second divisibility for infinitely many study primes.


## 补证：One fixed horizontal primitive and the first divided coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md)。以下保留全部证明正文。

# A fixed horizontal primitive and the divided Heegner coefficient at the original rank-two curve

Let $C:y^2=x^3+225$ and $R:y^2=x^3+5625$ with their marked CM actions by $K=\mathbf Q(\sqrt{-3})$. For sufficiently large $p\equiv-1\bmod360$ keep the character $b_A=[\psi_A^c/\psi_A\bmod p]$, the marked coefficient prime, and the fixed old test maps of the [conductor-one tangent calculation](../notes/2026-12-10-the-primitive-reference-heegner-point-and-the-first-tangent-of-the-inert-conductor-one-orbit.md). Put $e=p+1$. The local residue measures $p$-divisibility of the actual Gross--Zagier point of $C$ after dividing it once. We express it both through one Hecke polynomial and through one sequence of algebraic numbers attached to a single characteristic-zero differential. In particular the second description uses the same sequence as $p$ varies.

Take the fixed base CM point $x$ of conductor zero on the neat old Shimura curve, its algebraic tangent $v$, and the old collection of labeled points $x_a$. Choose the coherent fixed old angular character $\epsilon$ at $x$ as in the tangent comparison. Changing all data to complex conjugates is allowed provided the coefficient prime is transported too. On the framed deformation of this object, write $g_a$ for the fixed old level change and $f$ for the rational elliptic map of $C$. The differential
$$
                      \alpha=\sum_{a}\epsilon(a)^{-1}g_a^*(f^*\omega_C)       \tag{1}
$$
is algebraic on a fixed neat cover. The local primitive with constant zero will be denoted by $G$. The coefficients in (1) are roots in $\mu_6$; they also act by genuine endomorphisms on the original elliptic curve. Thus $G$ is the elliptic logarithm of the old projected morphism based at its value at $x$. Its first derivative at $x$ is zero in characteristic zero since the angular central product includes $L(C,1)=0$. The differential is not identically zero: otherwise the projected elliptic morphism would be constant in characteristic zero, and every further nontrivial tame projection giving the known nonzero Gross--Zagier point would vanish.

Use the following horizontal parameter $z$ at $x$. In characteristic zero take the two-dimensional de Rham module of the elliptic object in the split case, or its rank-two factor for the quaternionic object. For the latter choose an auxiliary finite splitting field of the fixed quaternion algebra, a matrix idempotent after splitting, and the corresponding Morita factor. This choice and its denominators are fixed, and its good-place realization is isomorphic to the height-two local factor. At the CM center the Hodge line and its complementary CM eigenline are defined over a fixed number field. Extend a basis of these lines horizontally in the formal neighborhood for Gauss--Manin, and take the projective coordinate of the moving Hodge line, vanishing at the center. Normalize $dz(v)=1$. The normalization is possible by Kodaira--Spencer for the Shimura curve: its deformation after rigidifying old level is exactly the deformation of the Hodge line in this rank-two factor. Equivalently over $\mathbf C$ it is the period parameter on the uniformizing disk with the marked CM point and its conjugate eigenline as the two origins of the projective axes. Define the fixed numbers
$$
                         G(z)=\sum_{j\ge1} H_jz^j,\qquad H_1=0.                \tag{2}
$$
They all belong to a single number field. Formal horizontal transport with algebraic initial conditions solves the algebraic connection recursively in that field, and formal integration gives (2). The same argument applies to its conjugate at $x^\sigma$, where $\sigma$ is the arithmetic Frobenius on the fixed old data.

Let $B_C$ denote the finite marked group of the rank-zero companion $\theta(\psi_C b_C)$ of the [index theorem](../notes/2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md). The following is an all-prime statement on the specified inert progression, outside the fixed finite exceptional set:
$$
     H_{p+2}\ \text{is integral at the marked place},\qquad
     \overline H_{p+2}\ne0
         \quad\Longleftrightarrow\quad
     v_{\rm MW}(P_C)=1
         \quad\Longleftrightarrow\quad \operatorname{length} B_C=2.           \tag{3}
$$
A nonzero residue gives $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$ by the comparison for the original signed ideal. Neither nonvanishing of $P_C$ in characteristic zero nor nonvanishing of $H_{p+2}$ as a number suffices in (3).

## An integral tame parameter for the entire orbit

Work over the completed unramified integer ring $W$ at the chosen place and first at $x^\sigma$, the lift of the common special fiber of the first neighbors. It is a conductor-zero canonical lift with its conjugate CM type. Use the framed deformation disk of its height-two $p$-divisible group. Its action by the Teichmüller units $\mu_{p^2-1}$ in $\mathcal O_{K,p}^\times$ fixes the canonical lift. It comes from changing the identification on the special fiber in the universal deformation functor. The scalar $\mu_{p-1}$ acts trivially because a scalar acts on every deformation.

This action gives precisely the orbit of the actual neighboring deformations. In the conductor-zero source the full $\mathcal O_{K,p}$ acts on the canonical $p$-divisible group. A Teichmüller unit $a$ carries any one of its lines of order $p$ to the corresponding rotated line. Its action induces an isomorphism of the two quotient deformations, and its change of framing on the quotient special fiber is $F a F^{-1}$ in the isocrystal, with $F$ the relative Frobenius. Thus at the target the induced $\mu_{p^2-1}$ action is transported by $a\mapsto a^p$. This exchanges the two reciprocal projective characters. It also shows why one cannot simply transport the character at the source without the Frobenius twist. The old markings are prime to $p$ and are held in the common framed deformation throughout this argument.

Write $T_p$ for the resulting projective tame group of order $e$. Its action on the tangent at the canonical lift is by a character $\rho$, with reduction given by the actual inertia action on the first graded piece. One direct proof is to evaluate any local coordinate at a chosen first neighbor and use the local uniformizer property and the transitivity just proved. The tangent at the closed point must transform by the same faithful character as that uniformizer modulo its square. Lifting this order-$e$ character to $W$ gives its unique Teichmüller lift, also the character on the generic tangent at the fixed lift. Label the group by the neighbors, with this convention for $\rho$. An integral parameter $u$ satisfying $t^*u=\rho(t)u$ exactly is obtained by starting with an integral parameter vanishing at $x^\sigma$ and averaging $\rho(t)^{-1}t^*$ over $T_p$. Its linear term is still a unit. Normalize the initial parameter to be dual to $v^\sigma$; the averaging preserves this normalization. Write $u_0$ for its value on one chosen first neighbor. All the others have values $\rho(t)u_0$, and
$$
                        u_0^e=p\eta,\qquad \eta\in W^\times.                 \tag{4}
$$
Indeed $u_0$ is a uniformizer of the tame extension of degree $e$ and its $e$th power is inertia invariant. The same parameter transports to every old marking. The [fixed Waldspurger selections](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md) give the same transported old character for the angular test and the point. The inverse convention for the arithmetic reciprocity map only exchanges the two projectors; the coefficient conjugation comparison on the marked prime is the same as for the first tangent.

The characteristic-zero horizontal parameter $z^\sigma$ is an eigenparameter for this action, too. To see this, the horizontal trivialization in the completed disk is uniquely determined by its value at the CM center. The crystal of the height-two group is its rank-two de Rham factor with Gauss--Manin connection. Changing the frame acts on the horizontal trivialization through its action on the fiber at the center and carries the Hodge filtration to the new filtration. On the two CM eigenlines this finite group acts diagonally. Their projective coordinate therefore transforms by a scalar; its differential is nonzero, so that scalar is $\rho$. This is the local germ description of the equivariant étale crystalline period map of [Gross--Hopkins, Theorem 1](https://arxiv.org/pdf/math/9401220). Identifying the crystalline and Gauss--Manin descriptions uses the Dieudonné crystal of the universal abelian scheme (or its Morita factor); evaluating at the canonical lift identifies its Hodge and complementary CM lines with the same two de Rham lines used in (2). It follows in the characteristic-zero *formal* disk that
$$
         z^\sigma(u)=c u+u^{e+1} B(u^e),\qquad c\in W^\times.                \tag{5}
$$
With the matching tangent normalization $c=1$. The coefficients of $B$ may have denominators. We will use (5) only for a Taylor coefficient, with no evaluation of the horizontal coordinate at the boundary of its integrality disk.

## Fourier projection and the second digit

Write $G^\sigma(u)=\sum d_nu^n$ in the integral coordinate. The differential in (1) extends over $W$ on this smooth disk for every retained $p$. Thus $n d_n\in W$ for all $n\ge1$. In particular the expansion converges at $u_0$, where it is the local formal elliptic logarithm. The reduction of the old angular projector is coordinated with the moving character as in the tangent comparison. Up to the fixed old unit normalization, the actual projected formal logarithm is consequently
$$
 \frac{\log_C P_C}{e u_0}
        =\sum_{j\ge0}d_{1+je}(p\eta)^j.                                    \tag{6}
$$
Here $\log_C P_C$ means the local evaluation using the CM coefficient embedding selected by the actual nonzero reference first tangent; conjugate the external coefficients simultaneously if necessary. At the marked inert prime this change preserves valuations. The isomorphism between the original curves over the fixed cubic twist field respects the local CM actions and scales the invariant differential by a unit away from $3,5$.

The constant $d_1$ in (6) is exactly zero. The $j=1$ denominator $p+2$ is a unit. For $j=2$ the denominator $2p+3$ is a unit. For every $j\ge3$ and $p>5$, $1+j(p+1)<p^{j-1}$, so $v_p(1+je)\le j-2$. Every term with $j\ge2$ is therefore in $p^2W$. In (5) only the linear and the $(e+1)$st term of (2) can contribute to the coefficient of $u^{e+1}$. The former has zero coefficient in (2), so $d_{e+1}=c^{e+1}\sigma H_{e+1}$. We obtain
$$
    \frac{\log_C P_C}{e p u_0}
           \equiv \eta c^{p+2}\,\sigma H_{p+2}\pmod p                       \tag{7}
$$
with a common old unit if probability projectors are used. All identifications involve bounded old data and the same moving prime. In particular the fixed number-field embedding selected by $\sigma$ preserves the $p$-adic valuation.

For the actual point of the reference curve (6) has unit constant term by the first tangent theorem and its remaining terms are divisible by $p$. Thus $v_p(\log_R P_R)=1/e$. There is an equality $P_C=k_p\iota P_R$ in the marked coefficient line by the index theorem; if external coefficient conjugation was used then the scalar is $\bar k_p$, of the same marked valuation. Transporting the logarithm through the fixed cubic isomorphism gives $v_p(\log_C P_C)=1/e+v_p(k_p)$. The absolute index theorem identifies $v_p(k_p)$ with both $v_{\rm MW}(P_C)$ and $\tfrac12\operatorname{length} B_C$. This proves (3) and shows why the stronger local test reads the specified Mordell--Weil index.

## Computing the same residue using the algebraic Hecke correspondence

One can also compute (7) without passing to horizontal coordinates. Take an algebraic parameter $X$ at $x^\sigma$ dual to its chosen tangent, integral at all retained primes, and write $X_t$ for its value at each first neighbor. The polynomial
$$
      \mathcal P(X)=\prod_{t\in T_p}(X-X_t)=X^e+pA(X),\qquad
                  A(X)\in W[X],\quad A(0)\in W^\times                         \tag{8}
$$
comes from the entire $T_p$ Hecke fiber at the fixed source and fixed old marking. It is Eisenstein: the $X_t$ are conjugate uniformizers and have distinct first residues after division by one of them. All non-leading coefficients have positive integral valuation and the constant term has valuation one. Put $D(X)=A(X)/A(0)$. The integral change $w=X/D(X)^{1/e}$ has derivative one and takes the first orbit to the $e$ roots of $w^e=-pA(0)$. Choosing $w_0$ at the chosen neighbor once again yields the labeled values $\rho(t)w_0$; equality follows from their first residues because all resulting ratios are $e$th roots of unity.

Let $\alpha=g(X)\,dX$ denote the differential (1) at the conjugate center, with all markings transported. Lagrange inversion in $X=wD(X)^{1/e}$ gives
$$
                   [w^n]G(X(w))
                =\frac1n[X^{n-1}]g(X)D(X)^{n/e}.                            \tag{9}
$$
In fact $g(X)=O(X^3)$. For this fixed vanishing order, act by a diagonal global unit $\zeta\in\mu_6$ on the old level. Identifying the old labels after rotation acts on the local CM deformation tangent by a character of order three. Since the matched old character of the elliptic map is the one which admits the linear term (the reference fixed angular selection), its image parameter and the input tangent transform by the same cubic character. Equivalently the fixed $\mu_3$ average defining (1) on old labels selects precisely the powers congruent to $1\bmod3$ in the horizontal coordinate. This assertion uses the coherent extremal-weight projection in (1), regardless of the vanishing of the central value for $C$. Consequently the vanishing of the linear coefficient makes the primitive start in degree at least four in every regular parameter.

In (9) for $n=p+2$, one has $n/e\equiv 2-p\bmod p^2$. Through degree $p+1$ the reduction of $D^{n/e}$ equals that of $D^2 D^{-p}$: exponents congruent modulo $p^2$ in $\mathbf Z_p$ give identical reductions through degrees $<p^2$ for an integral series of constant term one. The difference of $D^{-p}$ from one starts in degree $p$ modulo $p$. Because $g(X)$ starts in degree three, this difference does not enter the requested coefficient. Thus (3) also has the denominator-free test
$$
       v_{\rm MW}(P_C)=1
                   \quad\Longleftrightarrow\quad
                  [X^{p+1}]\,\overline{g(X)}\,\overline{D(X)}^{\,2}\ne0.     \tag{10}
$$
The factors suppressed in passing from (9) to (10) are $1/(p+2)$, the unit $-A(0)$ and the uniformizer scale. Formula (8) needs the Hecke polynomial one digit beyond its reduction $X^{p+1}$. Formula (2) instead uses one fixed modular differential and one fixed Gauss--Manin parameter. The arguments establish the equality of the tests for each sufficiently large prime in the specified progression; they do not establish the distribution of their nonzero residues.


## 补证：Horizontal congruences and a global Cartier primitive

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-all-orders-horizontal-reduction-and-a-global-cartier-primitive-for-the-heegner-differential.md)。以下保留全部证明正文。

# The all-orders horizontal reduction and a global Cartier primitive for the Heegner differential

Let $p\equiv-1\bmod360$ be sufficiently large and $e=p+1$. Keep the fixed CM point, old character, elliptic parametrization and tangent used to define
$$
                  \alpha=dG,\qquad G(z)=\sum_{n\ge1}H_n z^n,\qquad H_1=0
$$
in the [divided Heegner coefficient formula](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md). The characteristic-zero primitive is normalized by $G(0)=0$ and $z$ is the algebraic Gauss--Manin horizontal coordinate with the two CM eigenlines as axes. Its marked residue $\bar H_{e+1}$ is nonzero exactly when the finite rank-zero companion of the original coefficient-$225$ curve has length two. We give its complete horizontal coefficient system and a global integration by parts on the actual modular curve.

## One scalar in all the horizontal coefficients

Use the conjugate center $x^\sigma$ obtained by Frobenius on the full old level. In this subsection write $H_n^\sigma=\sigma H_n$. Choose the strict integral Honda parameter $u$ of the height-two deformation in the conjugate CM marking. The special formal group with its unramified quadratic embedding can be framed by the height-two Honda module with parameter $\pi=-p$: over the completed strict unramified base the two fundamental embeddings are conjugate, and one chooses the one for the target of relative Frobenius. Indeed the special fiber with that CM action is a height-one formal module over the unramified quadratic integer ring; over the algebraically closed residue field such modules of a fixed structure embedding are isomorphic. Its conductor-zero lift is the canonical CM lift. The choice fixes the signs in the next formula. Write $x=u^e/p$. In this normalization the horizontal Hodge coordinate satisfies
$$
             z^\sigma=c\,u L_1(x)/L_0(x),\qquad
             L_0,L_1\in W[[x]],\qquad
             \bar L_0=1-x,\quad\bar L_1=1 .                             \tag{1}
$$
Here $W$ is the strict unramified integer ring, and $c$ is a unit because both $du$ and the chosen $dz^\sigma$ are primitive differentials on the deformation space at the CM lift. The two CM axes agree under crystalline/de Rham comparison, so the only projective-coordinate freedom in (1) is this scalar. The coefficient proof of (1) is the even/odd Honda recurrence in [the full horizontal reduction, equation (4)](../notes/2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md). It is a statement about the framed one-dimensional deformation space; it applies to the present Morita factor independently of the weight or the elliptic map being tested. In particular it does not transfer a weight-one modular form into (1).

Write $G^\sigma(u)=\sum_{j\ge1}d_j u^j$. Since the transported $\alpha$ is integral, $j d_j\in W$. Project the formal identity to degrees congruent to $1\bmod e$, divide by $pu$, and set $y=x(L_1/L_0)^e$. The result is
$$
       \sum_{m\ge1}p^{m-1}c^{1+me}H_{1+me}^\sigma\,y^m
          =\frac{L_0(x)}{L_1(x)}
                 \sum_{m\ge1}p^{m-1}d_{1+me}\,x^m .                       \tag{2}
$$
Dividing by $pu$ is valid here because $H_1=d_1=0$ exactly. The right side is integral at all degrees. For $m=2$ the denominator $1+2e=2p+3$ is a unit; for $m\ge3$, $1+me<p^{m-1}$ shows $v_p(1+me)\le m-2$. After reduction only $m=1$ of the inner sum on the right survives. The series $y$ in $x$ has integral compositional inverse. Thus the left side of (2) has integral coefficients and reduces to
$$
          d_{e+1}\,x(1-x),\qquad y=x/(1-x)^{p+1}.                         \tag{3}
$$
Here $d_{e+1}=c^{e+1}H_{e+1}^\sigma$. This uses the vanishing linear term and the fact that $z^\sigma/u$ has only degrees divisible by $e$ in $u$.

For every $m\ge1$ we obtain
$$
 \overline{p^{m-1}c^{1+me}H_{1+me}^\sigma}
       =(-1)^{m-1}m\binom{(p+1)m}{m}\,\overline{c^{e+1}H_{e+1}^\sigma}.       \tag{4}
$$
Indeed $x(1-x)=y\,dx/dy$ in characteristic $p$. Integral Lagrange inversion for $x=y(1-x)^{p+1}$ gives coefficient $(-1)^{m-1}\binom{(p+1)m}{m-1}$ in $y\,dx/dy$. The displayed residue follows since $pm+1$ is always a unit. In particular (4) also applies at $p\mid m$. For every $1\le m<p$ the binomial residue is one. All the displayed normalized coefficients on this range are simultaneously units or simultaneously in the maximal ideal. For arbitrary $m$ the additional zero residues are exactly those forced by the factor $m$ and the base-$p$ carries in $m+pm$ when $\bar H_{e+1}\ne0$. The single scalar in (3) comes from the actual projected Heegner point and the vanishing of the *whole* first angular differential at the specified CM point. The equality is coefficientwise and does not require evaluation of the horizontal chart at the quasi-canonical lift.

## The primitive on the original elliptic curve

On the fixed neat old cover $X$, (1) of the divided coefficient paper has the form $\alpha=\Phi^*\omega_C$ for a fixed algebraic map $\Phi:X\to C$. Indeed each coefficient in the old sum is in $\mu_6\subset\mathcal O_K^\times$ and acts on $C$ by its CM automorphism. Use elliptic addition to sum these translates of $f\circ g_a$, then translate the result by a fixed point to take the CM center to the origin. Pullback of an invariant differential through elliptic addition gives the sum in (1) of that paper. The rational denominators of a fixed old test may first be cleared; doing so changes all residues only at finitely many primes. Outside finitely many places the map, the curve, and the finitely many points used below have good integral models.

Write $C:y^2=x^3+D_0$, $D_0=225$, $m=(p-1)/2$, and use bars for reductions. The Cartier operator on the differential $\bar\alpha$ is zero as a global differential. A rational primitive on the elliptic curve itself is
$$
      R_p(x,y)=\frac{1}{2y^p}\sum_{j=0}^m
              \binom{m}{j}D_0^{\,m-j}\frac{x^{3j+1}}{3j+1},
           \qquad dR_p=\frac{dx}{2y}.                                   \tag{5}
$$
Every denominator in the sum is a unit. The exponents $3j+1$ are below $2p$ and none equals $p$ since $p\equiv2\bmod3$. Differentiating (5) gives $(x^3+D_0)^m dx/(2y^p)=dx/(2y)$. The pole divisor of $R_p$ is exactly $p$ times the sum of the three nonzero points of $C[2]$. At infinity each numerator monomial divided by $y^p$ vanishes to order $3p-2(3j+1)\ge1$. At $x_0^3=-D_0$, the numerator before the factor $1/2$ is
$$
       x_0 D_0^m\sum_{j=0}^m\frac{(-1)^j\binom mj}{3j+1}
            =x_0D_0^m\frac{3^m m!}{\prod_{j=1}^m(3j+1)}\ne0.             \tag{6}
$$
The identity follows by integrating $(1-t^3)^m$ formally over $0\le t\le1$ over $\mathbf Q$, or by partial fractions, and then reducing. The local parameter $y$ at each such point vanishes simply. It follows that $R_p\circ\bar\Phi$ is a global rational primitive of $\bar\alpha$, with pole set contained in the reduction of the fixed finite set $\Phi^{-1}(C[2]\setminus\{0\})$. The order at each of those points is multiplied by its ramification index for $\bar\Phi$. This provides the primitive with its poles and normalization without solving a reduction-dependent linear system on $X$.

## Global residue formula with fixed supports

Here use $X$ for the curve and $T$ for an algebraic function providing a local parameter at the CM center $x_0$. Work first over the fixed number field of all old data, enlarging it once. Choose a point $z_0$ different from $x_0$ and outside the finite inverse image of the nonzero two-torsion. One may take $T$ to have its only pole at $z_0$, a simple zero at $x_0$, and fiber over zero reduced. For instance the complete linear system with pole bound $d[z_0]$ and prescribed first jet at $x_0$ separates values and first jets away from $x_0$ for $d>2g(X)+4$, by Riemann--Roch. A generic member then has the required property, after extension of the field if necessary. Use Riemann--Roch interpolation again to choose $I$ with its only possible pole at $z_0$, with $I(x_0)=1$ and $I=0$ at all other zeros of $T$. Apply the same fixed Galois conjugation to these data as to the CM center when placing them in characteristic $p$. All these properties persist away from a fixed finite set of primes.

At the chosen mark write $\alpha=g(T)\,dT$. Use the polynomial $D_p(T)$ of constant term one from the divided Hecke fiber (8) of the previous paper, normalized there by its constant Eisenstein coefficient. Define on the characteristic-$p$ curve
$$
                    K_p= I^{2p}\frac{\overline{D_p(T)}^2}{T^{p+2}} .
$$
Then the residue $c_p=[T^{p+1}]\bar g\,\overline{D_p}^{\,2}$ which tests $\operatorname{length}B_C=2$ satisfies the two global identities
$$
 \begin{aligned}
  c_p&=-\operatorname{Res}_{z_0}\big(K_p\,\bar\alpha\big),\\
  c_p&=\sum_{z\ne x_0}\operatorname{Res}_{z}
                   \big((R_p\circ\bar\Phi)\,dK_p\big),\\
  dK_p&=2 I^{2p}T^{-p}\frac{\overline{D_p(T)}}{T}
                            \,d\!\left(\frac{\overline{D_p(T)}}{T}\right).
 \end{aligned}                                                          \tag{7}
$$
In the second identity the only possible contributions are at $z_0$ and the fixed inverse images of the three nonzero two-torsion points. To verify this, $I^{2p}=1+O(T^p)$ at the center, and $\bar g=O(T^3)$ as in the divided coefficient calculation. Hence this factor changes no residue there. At other points of the same zero fiber $I^{2p}$ cancels the pole of order $p+2$, and $K_p$ has no other possible poles except at $z_0$. The residue theorem gives the first identity. The residue of $d((R_p\circ\bar\Phi)K_p)$ vanishes at every point, and $d(R_p\circ\bar\Phi)=\bar\alpha$. Applying the residue theorem once more gives the second identity, with the stated sign. The formula for $dK_p$ uses that both $I^{2p}$ and $T^{-p}$ are $p$th powers. Exact differentials have zero residues in every characteristic, including at the poles of order divisible by $p$ in (5).

Thus the single Heegner residue controls the all-orders reductions in (4) and is expressed by a global exact differential with a fixed set of polar marks. The degrees of $D_p$ and the pole orders of $K_p$ increase with $p$. Fixed polar support alone does not give a bound independent of $p$ on the values in (7).
