# R1953 — Exchange symmetry, Fricke parity, and the exact test on isolated residual blocks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exchange-symmetry-fricke-parity-and-the-exact-test-on-isolated-residual-blocks.md)。以下保留全部证明正文。

# Exchange symmetry, Fricke parity, and the exact test on isolated residual blocks

This note records three exact constraints on the arithmetic trace construction. They distinguish the ordinary triple-product factorization from the actual angular cycle, and isolate the additional hypothesis needed to use matrix density. They do not prove that the final arithmetic trace is nonzero.

## 1. The angular primitive is skew-adjoint

Use one auxiliary prime $q\equiv-1\pmod{120p}$. Choose the trace-zero parameter
$$
                       i\in\mathbf F_{q^2},\qquad i^2=-1 .
$$
This is available because $q\equiv3\pmod4$. It is one of the allowed parameters in R1926. Put $G=\mathrm{GL}_2(\mathbf F_q)$ and write $*$ for inversion in $k[G]$. The original angular operator satisfies
$$
                        R_i(U,W)^*=-R_i(U,W).                       \tag{1}
$$
Indeed the conjugacy class of $i$ consists of matrices $h$ with $h^2=-1$. Inversion sends $h$ to $-h$, and the ordered two eigendirections are interchanged. Consequently the logarithm coefficient changes sign.

Let $\tau$ be the coefficient of the identity in the group algebra, and use the regular symmetric pairing
$$
                              (a,b)=\tau(ab^*).
$$
The derivation from R1926 is
$$
                        \partial[g]=R_i(gU_0,U_0)[g].
$$
It commutes with $*$. To see this, combine (1) with the derivation identity
$$
             \partial[g^{-1}]=-[g^{-1}]\,\partial[g]\,[g^{-1}].
$$
Furthermore
$$
                                \tau\partial=0.                    \tag{2}
$$
On a basis element $[g]$ a nonzero identity coefficient could occur only when $g^{-1}$ belongs to the class of $i$. Such a $g$ has projective order two. Its displacement in the nonsplit torus has logarithm $\ell(-1)=0$, since $p$ is odd. Thus that coefficient also vanishes.

Using (2), the derivation rule, and commutation with $*$ gives
$$
                 (\partial a,b)=-(a,\partial b),\qquad
                              \partial^\dagger=-\partial .        \tag{3}
$$
The coefficient primitives used for the explicit cycle in R1937 are
$$
                       B_{U_0}=-\partial,\qquad
                        B_{gU_0}=gB_{U_0}g^{-1}.
$$
Left multiplication by $g$ preserves the regular pairing. Hence every $B_U$ is skew-adjoint. This is an identity on the full regular group-algebra module, before passing to the retained coefficient column.

## 2. Exchange of the two curve factors

Use the full auxiliary-level curve in the cycle construction of R1937, and write $b_{h,j,U}$ for the matrix entries of $B_U$. The cycle before its two coefficient-column projectors is
$$
             Z_q=\sum_{t,U} b_{1,t,U}
                       [\,z\longmapsto(z,zt,Y_U(z))\,].
$$
Equivariance and (3) give
$$
       b_{sh,sj,sU}=b_{h,j,U},\qquad b_{h,j,U}=-b_{j,h,U}.
$$
On interchanging the first two curve factors and replacing $z$ by $zt$, the term $(t,U)$ becomes $(t^{-1},t^{-1}U)$. Its coefficient is
$$
               b_{1,t,U}=b_{t^{-1},1,t^{-1}U}
                                  =-b_{1,t^{-1},t^{-1}U}.
$$
Therefore, with $\iota$ denoting that exchange,
$$
                                  \iota Z_q=-Z_q .                 \tag{4}
$$
This equality also holds after the three $h^1$ projectors. After the coefficient-column projectors it must be read with the two projectors interchanged and dualized. It does not identify distinct dual center factors.

For the genuine linear two-auxiliary construction of R1950, the primitive coefficient is $B_{q,U}\otimes B_{r,W}$. Its difference formula recovers $\Phi_q\otimes\Phi_r$ because the Kummer matrix has both row and column sums zero. It is symmetric under transpose, so the corresponding full cycle satisfies
$$
                                  \iota Z_{q,r}=Z_{q,r}.           \tag{5}
$$
More generally a product of $n$ angular primitives has exchange sign $(-1)^n$.

If a diagonal old operator $D$ is inserted on the first curve factor, it preserves $Y$ and commutes with the auxiliary basis actions. Reparametrizing the first factor gives the exact identity
$$
                         \iota Z_{n,D}=(-1)^n Z_{n,D^{-1}} .        \tag{6}
$$
Thus symmetrizing or antisymmetrizing the old operator changes the exchange character in the specified way.

There is a Koszul sign in translating these geometric statements to $h^1\otimes h^1$. On degree-one cohomology geometric exchange is minus the ordinary tensor flip. In particular (4) belongs to the ordinary symmetric square, while (5) belongs to the ordinary exterior square.

Here is the precise scope of the usual adjoint interpretation. For a genuinely self-dual two-dimensional Galois constituent $S$, equipped with its alternating polarization, the ordinary symmetric square gives the adjoint factor after the polarization twist. The exterior square gives the determinant factor. With a multiplicity space $W$ one has
$$
 \begin{aligned}
 \operatorname{Sym}^2(S\otimes W)
   &=\operatorname{Sym}^2S\otimes\operatorname{Sym}^2W
                   \ \oplus\ \bigwedge^2S\otimes\bigwedge^2W,\\
 \bigwedge^2(S\otimes W)
   &=\bigwedge^2S\otimes\operatorname{Sym}^2W
                   \ \oplus\ \operatorname{Sym}^2S\otimes\bigwedge^2W .
 \end{aligned}                                                     \tag{7}
$$
Consequently the determinant component is excluded from (4) only in multiplicity one or after the appropriate self-adjoint contraction on $W$. A single arbitrary old operator does not supply that contraction. For dual but distinct constituents, (4) relates the two ordered projections. It need not kill either projection separately.

Thus the identity
$$
              L(E\otimes g\otimes g^\vee,s)
                   =L(E,s)\,L(E\otimes\operatorname{Ad}^0g,s)
$$
by itself does not identify the Abel–Jacobi projection of (4), and does not prove its vanishing. Conversely, neither the exchange calculation nor a nonzero value of the second factor proves nonvanishing of this specified integral cycle modulo $p$.

## 3. A Fricke-stable old-level variant

The original full old level is not normalized by the Fricke matrix $w_N$. To use a Fricke argument one must first correct that point. Replace its congruence group by
$$
                   K=\Gamma(M)\cap w_N\Gamma(M)w_N^{-1}.
$$
This contains $\Gamma(MN)$, is stable under $w_N$, and gives a cover of the original old curve whose degree has only the primes $2,3,5$. All these degrees are units at study primes. Take a field of definition containing the required old roots of unity, and keep the same auxiliary coefficient columns. Prime-to-$q,r$ old level changes are allowed in the semistable calculation.

Diagonal old basis changes normalize this intersection. For determinant-one $D$ their conjugates satisfy
$$
                             w_N D w_N^{-1}=D^{-1}.
$$
The modular map obeys $Y\circ w_N=-Y$, since the target curve has global sign $+1$ and the cuspidal constant has been cleared. The prime-to-$N$ auxiliary bases are transported along the Fricke isogeny. This transport preserves their labels. Its square is a central old or auxiliary basis action, which is constant in the linear deformation.

It follows directly from the Kummer construction that $w_N$ identifies the linear deformation with the one obtained by negating its $V$ coefficient ideal. The same statement applies to the genuine two-auxiliary construction because its point occurs linearly. Therefore on this Fricke-stable variant the first-order traces satisfy
$$
                          T_D(\gamma)=-T_{D^{-1}}(\gamma)          \tag{8}
$$
for Galois elements fixing the field of definition. No claim that $w_N$ acted on the unmodified full-$M$ curve is used.

Only the old anti-invariant combination can contribute to (8). Combining this with (6), the cycle using that combination has geometric exchange sign $(-1)^{n+1}$. In a genuinely self-dual constituent and after the symmetric multiplicity contraction, this puts the one-auxiliary trace in the determinant component and the two-auxiliary trace in the adjoint component. Both the old-level modification and the projection hypotheses remain part of this assertion.

The complete-CM-orbit vanishing argument, when used on this cover, must retain its full old marking. The extra conditions are at the same primes $2,3,5$, and their multiplicities are constant under transport by ideal isogenies prime to the level. This is the same transport argument as in R1935. A passage from this variant to any specific original component still has to use its actual covering projector.

## 4. The actual odd local types are not self-dual

There is a useful additional restriction before invoking the preceding self-dual interpretation. On a residual regular odd auxiliary block, the inertia characters of a two-dimensional constituent are
$$
                              \{\theta,\theta^q\},
                         \qquad \theta(-1)=-1.
$$
This pair is not equal to its dual pair. Equality would imply either $\theta^2=1$ or $\theta^{q+1}=1$. A character of order at most two on the cyclic group $\mathbf F_{q^2}^{\times}$ takes value $+1$ at $-1$, because $q^2-1$ is divisible by four. In the second case the exponent $(q^2-1)/2$ is a multiple of $q+1$, with the same consequence. The arguments remain valid on the prime-to-$p$ quotient since $p$ is odd.

Inertia at $q$ is contained in
$$
                       \Gamma=G_{\mathbf Q(E[p],\mu_M)}.
$$
Thus restricting to this $\Gamma$ does not turn such a constituent into a self-dual one. A further restriction killing a nontrivial character at $q$ changes this issue and also changes the field on which arithmetic nonvanishing is being asserted. It cannot be inserted silently.

This local observation does not remove the determinant factor from $S\otimes S^\vee$. It explains why one cannot treat the two distinct ordered Hecke projections as the same self-dual projection in (4).

## 5. Exact matrix density on an isolated residual block

Let $A_0$ be one local factor of the retained center. Suppose the actual undeformed cohomology has a Galois-stable direct summand $H_0$, free of rank $d$ over $A_0$, with the following properties.

- Its reduction modulo the maximal ideal of $A_0$ is absolutely irreducible as a representation of the actual subgroup $\Gamma$.
- This residual simple constituent occurs nowhere in the complementary summand.
- The old operator preserves this summand.

There is no multiplicity greater than one in the first condition. These conditions have to be proved for a proposed arithmetic application.

The group-algebra image on $H_0$ contains every scalar of $A_0$. This is precisely the common-inertia element $z_a$ from R1947, restricted to the summand. Its reduction is the full matrix algebra by density over the residue field. Since the image is an $A_0$ submodule of the matrix algebra, Nakayama now gives
$$
                   \operatorname{image}(k[\Gamma]\mid H_0)
                              =\operatorname{Mat}_d(A_0).          \tag{9}
$$
Here the actual group-algebra image is used, not merely an unrelated scalar span. The scalar containment is essential to this deduction.

The isolation hypothesis allows the projector onto $H_0$ to be taken in the group-algebra image. One can first obtain the residual projector using the absence of the simple constituent in the complement, and then lift across the nilpotent ideal. Since the undeformed decomposition is already stable, the lift can be made to act exactly as one and zero on its two summands. Equivalently a polynomial separates an invertible lift on the first summand from a nilpotent lift on the other.

Choose a trivialization making the prime-to-$p$ old operator constant. On $H_0$ it commutes with the full matrix algebra in (9), so it is an invertible scalar. Lift the above projector inside the image of the deformed group algebra. Its kernel over the undeformed image is square-zero, so idempotents lift there. This supplies an actual idempotent matrix in the deformed image, with a group-algebra preimage. Its first-order variation has zero diagonal blocks. An arbitrary lift of an idempotent in the undeformed image would not suffice for this statement.

If all the original weighted first-order traces vanish, put this deformed idempotent on both sides of a group-algebra element. The resulting identity isolates
$$
                         \operatorname{tr}_{A_0}\delta(x)=0
                             \quad\text{for all }x\in k[\Gamma]    \tag{10}
$$
on this summand.

For $x$ in the kernel of its undeformed representation, apply (10) to $xy$. The derivation rule gives
$$
                       \operatorname{tr}(\delta(x)\rho(y))=0
                                             \quad\text{for all }y.
$$
The matrix trace pairing and (9) imply $\delta(x)=0$. Thus $\delta$ factors through a $k$ linear derivation of $\operatorname{Mat}_d(A_0)$.

Its restriction to the center has the form $a\mapsto d_A(a)1$, because differentiating its commutation with every matrix shows that its image is central. Apply (10) to $ae_{11}$. The trace of the variation of $e_{11}$ is zero by the idempotent identity. It follows that $d_A(a)=0$ for every $a$. Hence the factored derivation is $A_0$ linear and therefore inner. This last fact follows directly from the matrix units, or from separability of a full matrix algebra over its center.

On an element $z_a$ with scalar undeformed action, an inner derivation is zero. The exact inertia identity from R1947 consequently gives
$$
                            \partial(a)\,C_{00}=0 .
$$
Choose $\partial(a)$ to be a unit. Then
$$
                                  C_{00}=0.                        \tag{11}
$$
The same argument applies to the genuine double-auxiliary operator $\mathcal M_r$ of R1950, with the corresponding coefficient center, whenever the same isolation and residual irreducibility conditions hold.

This proves a precise route from a nonzero diagonal inertia operator to a nonzero arithmetic trace on such a block. It does not prove that any of the actual operators has a nonzero diagonal projection there. Residual multiplicities, constituents becoming reducible on $\Gamma$, and congruences between global Hecke systems are all outside the hypotheses of this matrix argument. Keeping track of those possibilities is necessary for the remaining nonvanishing problem.


## 6. Exact characteristic-zero exclusion on a diagonal auxiliary type

The following local calculation is stronger than an inference from the factor $L(E,s)$. It is also more limited than an integral arithmetic nonvanishing theorem. It identifies precisely where congruences are unavoidable.

Let $F$ be a characteristic-zero splitting field for $G_q=\mathrm{GL}_2(\mathbf F_q)$, and let $\rho_1,\rho_2$ be irreducible cuspidal representations of dimension $q-1$. Let $B$ be a line stabilizer and $U$ its unipotent radical. Then
$$
  \dim_F\operatorname{Hom}_{G_q}
       \bigl(\mathrm{St}_q,\operatorname{Hom}_F(\rho_2,\rho_1)\bigr)
   =
   \begin{cases}
     0,&\rho_1\simeq\rho_2,\\
     1,&\rho_1\not\simeq\rho_2
                 \text{ and their central characters agree},\\
     0,&\text{their central characters differ}.
   \end{cases}                                                     \tag{12}
$$

Here is an elementary proof. A cuspidal representation has no $U$ invariants. The nontrivial additive characters of $U\simeq\mathbf F_q$ form one orbit of the diagonal torus, of size $q-1$. Since the representation has dimension $q-1$, each such character occurs once. Any $B$ stable subspace must therefore be either zero or the whole representation. The restriction to $B$ is irreducible. It is determined by its central character, since it is the representation induced from any one of these additive characters and that central character. Thus
$$
 \dim\operatorname{Hom}_B(\rho_2,\rho_1)
     ={\bf1}_{\text{same central character}} .
$$
Frobenius reciprocity and the characteristic-zero decomposition
$$
                         F[G_q/B]=1\oplus\mathrm{St}_q
$$
give (12), using Schur's lemma for the trivial summand.

The actual maps $Y_U$ satisfy $\sum_UY_U=0$. Thus their characteristic-zero permutation representation has only the Steinberg part. In the two-auxiliary case the actual $Y_{U,W}$ have both row and column sums zero, and hence use $\mathrm{St}_q\otimes\mathrm{St}_r$. Formula (12) shows that a characteristic-zero realization with the same local cuspidal type on the two sides has no angular coupling. With two auxiliary primes a nonzero such coupling must cross distinct types at both $q$ and $r$, with equal central characters at each.

This statement does not posit a characteristic-zero derivation lifting $\partial$. There is no such nonzero derivation of the semisimple center. Nor does it treat an arbitrary integer lift of a mod-$p$ matrix as equivariant. The following describes exactly what can be lifted, if a comparison with the explicit cycles is desired.

Choose a splitting discrete valuation ring $\mathcal O$ of characteristic zero whose residue field contains $k$, and use the full regular module. The primitive $B_{U_0}=-\partial$ commutes with $B$. Indeed $\partial[b]=0$ for $b\in B$, by the definition with base line $U_0$, and the derivation rule gives this commutation. The order of $B$ is prime to $p$. Take any integral matrix lift of $B_{U_0}$ and average its conjugates over $B$, dividing by $|B|$. This produces an actual $B$ equivariant integral lift. Extend it by
$$
                      \widetilde B_{gU_0}
                              =g\widetilde B_{U_0}g^{-1}.
$$
This family is well defined, $G_q$ equivariant, and reduces to the specified primitive family. One may also preserve its skew-adjoint property by averaging with its negative adjoint, since two is a unit. These are choices of integral primitive families. They do not lift the coefficient-center derivation, do not give a coefficient-center-linear characteristic-zero deformation, and are not asserted to be canonical.

For any such family, its block on a fixed characteristic-zero type $\rho$ is independent of $U$. With multiplicities, the $B$ centralizer on that block is $1_\rho\otimes\operatorname{End}(W_\rho)$, which already commutes with all of $G_q$. Consequently the conjugates defining $\widetilde B_U$ give the same operator on that diagonal type. The contribution of the family of maps is therefore proportional to $\sum_UY_U=0$.

This also gives vanishing of the corresponding diagonal-type component after the $h^1(E)$ Chow projector for these explicitly equivariant cycle lifts. The normalized graph of a morphism from a curve to $E$, with that target projector, is additive in the morphism. This follows from the biadditivity of the Poincaré line bundle on $E\times E$. Pulling that identity to the graph correspondences used here proves the asserted vanishing. In the two-auxiliary case a diagonal type at either one of the two primes makes the relevant row or column sum zero. No analytic height formula is needed for this local exclusion.

## 7. Why the mod-$p$ angular map survives this exclusion

Return to the residue field $k$, and let $\overline\rho$ be a retained residual cuspidal simple module. Its restriction to $B$ remains irreducible, by the same additive-character proof. Put
$$
        \mathcal P=k[G_q/B],\qquad
                  \mathrm{Aug}=\ker(\mathcal P\longrightarrow k).
$$
Now $p\mid q+1$, so the constant vector belongs to $\mathrm{Aug}$ and the permutation module does not split into a trivial module and the Steinberg module. Furthermore $\mathcal P$ is projective as a $k[G_q]$ module, since $p\nmid|B|$.

Apply $\operatorname{Hom}_{G_q}(-,\operatorname{End}\overline\rho)$ to
$$
                  0\longrightarrow\mathrm{Aug}
                    \longrightarrow\mathcal P
                    \longrightarrow k\longrightarrow0.
$$
The first two Hom spaces are both one-dimensional. The map between them is an isomorphism. Explicitly, a map from $\mathcal P$ sends every line basis vector to the same scalar endomorphism, and therefore restricts to zero on the augmentation kernel. Projectivity of $\mathcal P$ consequently gives an exact isomorphism
$$
 \boxed{\quad
   \operatorname{Hom}_{G_q}
         (\mathrm{Aug},\operatorname{End}\overline\rho)
         \simeq H^1(G_q,\operatorname{End}\overline\rho).
       \quad}                                                       \tag{13}
$$
Under the connecting map a functional on $\mathrm{Aug}$ is evaluated on the differences $g e_{U_0}-e_{U_0}$. Thus the already proved nonzero angular map is exactly the source of the local extension class in (13), with the sign prescribed by the original cocycle convention.

This explains why its primitive cannot be reduced to a primitive on one residual coefficient column. The operators $B_U$ on the regular module are $k$ linear, while their differences giving the angular map are center linear. The primitive does not preserve the maximal-ideal filtration of the center. Passing to a residue column first loses the primitive and retains the nontrivial extension.

The diagonal characteristic-zero projectors within a retained block have denominators divisible by $p$. The distinct types obtained by varying a $p$-power torus character become congruent. Therefore (12) and the vanishing of the diagonal components of an equivariant integral primitive lift do not prove that the center-valued mod-$p$ arithmetic trace vanishes. They locate its possible contribution in the integral data coupling those different congruent types. With two genuine auxiliaries this issue occurs at both primes.

In particular the conclusion is not that every absolutely irreducible residual Galois block is invisible. Such an $A$ free block may itself contain the congruent characteristic-zero auxiliary types. The isolated-block argument of Section 5 still applies exactly as stated. What is unavailable is a replacement of its missing integral diagonal operator by a generic characteristic-zero same-type adjoint cycle or a generic nonzero adjoint $L$-value.
