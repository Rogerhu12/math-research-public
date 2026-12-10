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
