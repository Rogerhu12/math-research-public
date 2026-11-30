# Full Weil transposition and the integral Bockstein of the linear torsion moment

**已证明。**

Use [the two complete torsion moments](R1082-two-actual-two-dimensional-miller-classes-strict-at-the-study-prime.md), with the [full Gaussian divisor calculation](R1082-the-complete-gaussian-miller-difference-and-its-actual-ramification.md) and the [torsion-translate exclusion](R1082-excluding-every-nonzero-p-torsion-translate-of-the-original-cm-packets.md).

Use the fixed translation $R=(p+1)(q+1)P^*/p$ of the two-dimensional construction. Set $D=\mathcal D_{137}$, $D'=\mathcal D_1$, $\operatorname{div}F=D$ and $A=\operatorname{AJ}(D')\in X$. For this proof one may work over $k=IK(\mu_p,X[p],\sqrt{-5q})$, with the same notation as in the two-dimensional result. Its degree over $\mathbf Q$ is prime to $p$. Every torsion label, map, translating point and divisor in the formulas below is defined over $k$. The individual points of the divisors need not be defined there. Every sum over a divisor on $X_k$ below is over its closed points with actual multiplicities and indicated corestrictions. Kummer of a point of $X$ uses the $[p]$-isogeny; Kummer of a field element uses $\mu_p$.

### An integral normalization that preserves the signs

The divisor
$$
          D^0=2D'-[A]+[-A]
$$
has trivial Abel–Jacobi image. Its Galois character is the same $\chi_{-5q}$ as that of $D'$, since $[A]-[-A]$ changes sign when $A$ does. This is the odd integral version of subtracting a representative of the Abel–Jacobi class. Take $\operatorname{div}G=D^0$. The rational origin trivializes descent of a principal divisor on the genus-one curve, and a scalar multiple of $G$ has no effect on evaluations on degree-zero divisors.

In addition to the positive-density conditions already imposed on $q$, we may exclude reductions of points of $D$ on the whole $X[p]$. For $T\ne0$ the modular elliptic curve underlying a characteristic-zero torsion label $T$ is non-CM for all sufficiently large $p$, by the $n=1$ case of Pila–Tsimerman (the finitely many exemplary torsion point-graphs). The cusps on $X$ have order a power of two. Any collision would require $(T,F_qT)\in T_{685}$ after reduction. For fixed study $p$ there are finitely many pairs of labels. After removing finitely many $q$ the particular pair must lie in $T_{685}$ in characteristic zero, since a fixed point not on this closed curve can specialize to it at only finitely many primes. The non-CM coset proof of the torsion-translate exclusion then removes a set of density zero from those $q$: the isogeny between $T$ and its Frobenius conjugate provides the characteristic-zero isogeny and one uses the open image theorem for the underlying elliptic curve. The zero torsion label is the cusp. This supplementary condition preserves the nonpower and the local Mordell–Weil test.

At $q$ we have $\bar A=0$ because the two branches in each difference of $D'$ have the same reduction. Thus $T+\delta R\pm J^\epsilon A$ reduces into $X[p]$, disjoint from $D$. For every $H=T+\delta R$ and $\epsilon=\pm1$ the supports required for Weil reciprocity are disjoint in characteristic zero. Reciprocity gives
$$
 F((\tau_HJ^\epsilon)_*D')^2
   =G((J^{-\epsilon}\tau_{-H})_*D)
      \frac{F(H+J^\epsilon A)}{F(H-J^\epsilon A)}.
$$
The last quotient is a $q$-unit with residue one, although its values elsewhere may contribute. This assertion holds term by term for all $p^2$ labels.

For either $w(T)=T$ or $w(T)=\lambda_T$ use the notation
$$
 Z_w(F,D';R)=\sum_{T,\epsilon,\delta}\epsilon\delta\,w(T)
 \otimes\kappa\bigl(F((\tau_{T+\delta R}J^\epsilon)_*D')\bigr).
$$
The new labels are $T'=-J^{-\epsilon}T=\epsilon JT$, $\epsilon'=-\epsilon$, $\delta'=\epsilon\delta$. In each coefficient representation $w(T)=-\epsilon Jw(T')$: for $V^*$ the action of $J$ is its contragredient and the claim also follows by evaluating $\lambda_T(S)=\operatorname{Tr}(S/T)$. Therefore the exact marked transpose reads
$$
  2Z_w(F,D';R)=J Z_w(G,D;JR)
          +2\sum_{T,\delta,\eta}\delta\eta\,w(T)
                  \otimes\kappa\bigl(F(T+\delta R+\eta JA)\bigr).
$$
The last row is the actual Abel–Jacobi correction. It vanishes at $q$. Consequently the two reciprocal principal rows have the same nonzero finite test there after their displayed factors. Taking just the complete difference given by Weil reciprocity cannot cancel the new ramification while preserving that test.

### A distinct integral computation for $w(T)=T$

Put
$$
      D_R=(\tau_R-\tau_{-R})_*(J_*-J^{-1}_*)D',
      \qquad \operatorname{div}G_R=D_R .
$$
A translation induces the identity on $\operatorname{Pic}^0X$, so this divisor is principal regardless of $A$. Define $N_pH$ to be the field norm of a rational function under the finite map $[p]:X\to X$. It satisfies $(N_pH)(p x)=\prod_{T\in V}H(x-T)$ whenever both sides are finite and nonzero, and $\operatorname{div}N_pH=[p]_*\operatorname{div}H$. All pairs $D$ and $(\tau_T)_*D_R$ have disjoint supports by the original $q$ argument. Accordingly $[p]_*D$ and $[p]_*D_R$ are disjoint too. Write $D=\sum_x n_x[x]$, $D_R=\sum_y m_y[y]$. Then $B_T=F((\tau_T)_*D_R)$.

Let $\beta_X$ be the connecting map for
$$
  0\to V(1)\longrightarrow X[p^2]\otimes\mu_{p^2}
           \longrightarrow V(1)\to0
$$
where the middle tensor product is over $\mathbf Z/p^2$ and the kernel is identified through multiplication by $p$. For $Z_{\rm lin}=\sum_T T\otimes\kappa(B_T)$ in $H^1(k,V(1))$ there is an explicit complete formula
$$
 \boxed{\displaystyle
 \beta_X Z_{\rm lin}
  =\sum_x n_x\operatorname{Cor}_{k(x)/k}
            \bigl(\kappa_X(x)\smile\kappa((N_pG_R)(p x))\bigr)
   -\sum_y m_y\operatorname{Cor}_{k(y)/k}
            \bigl(\kappa_X(y)\smile\kappa((N_pF)(p y))\bigr).}
$$
Here all the terms have coefficients $V(1)$ in degree two. Constants multiplying a norm function do not affect the result, because $\sum_x n_x x=0$ and $\sum_y m_y y=0$ in the respective Abel–Jacobi sums after corestriction. In the uncollected description of $D_R$, $y=T^0+\delta R+J^\epsilon y_0$ with $T^0=0$, and $\kappa_X(y)=J^\epsilon\kappa_X(y_0)$, as $R/p$ is $k$-rational. This is one global simplification; the norm values at $p y$ still depend on the complete shifted marks.

For the proof, the multiplication-by-$p$ torsor on $X$ defines a universal class $\eta\in H^1(X,V)$ with $\eta|_z=\kappa_X(z)$ at each closed point. For fixed $T$ apply smooth-curve localization and the proper trace to
$$
       \eta\smile\kappa(F)\smile\kappa(G_R\circ\tau_{-T})
                \in H^3(k(X),V(2)).
$$
The sum of the corestricted residues is zero: the sum of local Gysin maps follows the residue boundary in the localization sequence and the trace from the proper curve composes each local map with field corestriction. Equivalently use Rost, *Chow groups with coefficients* (1996), Remarks 1.11 and 2.5 and Proposition 2.2 (RC), with the finite coefficient module $V(-1)$: degrees three and two are exactly $V(2)$ and $V(1)$. This statement is over the actual field $k$, not only over an algebraic closure. The Gysin and projection descriptions are also in Milne, *Lectures on Étale Cohomology*, v2.21 (2013), Theorem 16.1, Corollary 16.2, Theorem 24.1 and Remark 24.2, pp. 108 and 144–145. The cup of the two field Kummers has residue the Kummer of the tame symbol, with one common sign depending on the convention for the ordered residue. As the two divisors are disjoint, these two rows have opposite signs. This gives
$$
 \sum_y m_y\,\operatorname{Cor}\bigl[
       (\kappa_X(T)+\kappa_X(y))\smile\kappa(F(T+y))\bigr]
   =\sum_x n_x\,\operatorname{Cor}\bigl[
       \kappa_X(x)\smile\kappa(G_R(x-T))\bigr].
$$
The equality is invariant under changing the common residue convention. Translation by rational $T$ preserves residue fields, and the projection formula combines the $\kappa_X(T)$ terms with $\kappa(B_T)$. Summing over $T$ gives precisely the two norms above. Finally choose $T_2\in X[p^2]$ with $pT_2=T$ and a multiplicative $p^2$-Kummer cocycle lifting $\kappa(B_T)$. The differential of their product lifts $T\otimes\kappa(B_T)$ to a cochain and gives $(gT_2-T_2)\smile\kappa(B_T)$. This is $\kappa_X(T)\smile\kappa(B_T)$, as required. This last step uses the linear label in an essential way. For the inverse label there is no equality $\lambda_{T+y}=\lambda_T+\lambda_y$ in the residue relation.

### Comparing the actual weight-four lattice

Restrict to $k$ so that the fixed finite twists in the two-dimensional construction are trivial. Take the fixed integral Galois lattice of $h_1$ at its degree-one study place, twist by $\chi_{137}$, and identify its mod-$p$ representation with the corresponding $V(1)$ as in the original construction (equivalently include the same constant twist on both terms). After lifting this residual identification to a basis modulo $p^2$, write its representation as $\rho_h$ and the reference $X[p^2](1)$ as $\rho_X$. Then
$$
              c_h(g)=\frac{\rho_h(g)\rho_X(g)^{-1}-1}{p}
                              \quad\bmod p
$$
is an $\operatorname{Ad}^0 V$ cocycle: the original $h_1=h_{p,1}$ has trivial nebentypus and weight four, so the determinants both equal the cube of the cyclotomic character on this field. The fixed quadratic twist has square one and does not change this determinant. A different basis lift changes it by a coboundary. For the connecting map of this particular physical lattice,
$$
                 \beta_h Z_{\rm lin}=\beta_X Z_{\rm lin}
                                      +c_h\smile Z_{\rm lin},
$$
where endomorphisms act on the coefficient vector. This follows by taking the difference of the two cochain differentials, so the sign here is fixed by the displayed definition of $c_h$. At the auxiliary $q$ both lattices and the test are unramified and the unramified quotient has $p$-cohomological dimension one. At the study $p$ the class restricts to zero. The possible nonzero local contributions to the difference therefore require other places. The formulas compute the precise obstruction for the genuine linear class; its vanishing, or an identification with a class in a prescribed original Euler system, does not follow from the finite test at $q$.
### The local obstruction retains every extra intersection

At a place $v$ of $k$ over a rational prime not dividing $2\cdot137p$, let $Q_v$ be the residue-field cardinality and $F_v$ arithmetic Frobenius. Both integral coefficient modules are unramified there. Since $V$ is constant over $k$, put
$$
 a_v=\sum_{T\in V}T\,v(B_T)\in V,\qquad
 D_{h,v}=\frac{Q_v^{-1}\rho_h(F_v)-1}{p}\pmod p,
 \qquad D_{X,v}=\frac{\rho_{X[p^2]}(F_v)-1}{p}\pmod p.
$$
All divisions here are of matrices already zero modulo $p$. The multiplicative Kummer residue identifies $a_v$ with the full singular coordinate of $Z_{\rm lin}$. The local obstruction for the physical lattice vanishes precisely when $D_{h,v}a_v=0$; for the reference lattice the criterion is $D_{X,v}a_v=0$. To prove this, lift the singular coordinate to a vector $\widetilde a_v$ in the middle coefficient module with Tate twist $-1$. The tame Frobenius relation requires
$$
       (Q_v^{-1}\rho_h(F_v)-1)\widetilde a_v=0\pmod {p^2}.
$$
Because the residual action is the identity, changing the lift by a multiple of $p$ does not change its obstruction divided by $p$. This is exactly $D_{h,v}a_v$. The unramified coordinate lifts independently, since unramified degree-two cohomology is zero. This also proves sufficiency. With these conventions $D_{h,v}-D_{X,v}=c_h(F_v)$, in agreement with the cochain comparison above. No individual intersection multiplicity or additional good place has been dropped.

Primary sources for the residue reciprocity used here: Markus Rost, *Chow groups with coefficients*, Documenta Mathematica 1 (1996), 319–393, [Remarks 1.11, 2.5 and Proposition 2.2 (RC)](https://emis.muni.cz/journals/DMJDMV/vol-01/16.pdf); James S. Milne, *Lectures on Étale Cohomology*, v2.21 (2013), [§§16 and 24](https://www.jmilne.org/math/CourseNotes/LEC.pdf). The remaining displayed identities are proved above on the original divisors and lattices.
