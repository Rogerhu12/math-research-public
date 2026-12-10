# Recombining the true two dihedral inductions in the noncube Eisenstein case

**Proved.** Suppose the actual Cartan field attached to the sufficiently large exceptional $p$ of a non-CM $E/\mathbf Q$ is
$M=\mathbf Q(\sqrt{-3})$. There is no denominator or local hypothesis. Fix any odd character $\alpha$ modulo $p$ of order greater than two and put $\eta=\chi_{-3}$. For every non-CM weight-two newform $f$ of level $3p$ with character $\alpha\eta$ the following holds.

Write $W$ for either of the two odd-central cuspidal representations of $\mathrm{GL}_2(\mathbf F_3)$ evaluated on $E[3]$; **either choice may be prescribed**. Write $T=\operatorname{Ind}_M\psi$ for the standard two-dimensional representation of the splitting field of $X^3-J$, $J=j(E)$, where $\psi$ has order three. For some actual Cartan weight $\phi$ at $p$ extending $\alpha$ on scalars, and some $a=\pm1$,
$$
         L\!\left(f\otimes W^\vee\otimes
                 (\operatorname{Ind}_M(\phi\psi^a))^\vee,1\right)=0 .       \tag{1}
$$
Induction is to $\mathbf Q$, and characters of the actual Cartan are pulled back on $G_M$. Every such Artin tensor of dimension four is irreducible and every such triple has positive finite and global signs. This applies to **all** the integral Cardano branches with both sign fields $M$, including the three fixed rank-zero pairs. Neither a good twist at 3 nor one at $p$ is needed. The number of non-CM forms at fixed $\alpha$ is $(p+1)/3+O(1)$ as in [the level $3p$ theorem](R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md).

## 1. The four-dimensional three-marking

By [R2055](R2055-an-absolute-prime-bound-for-all-original-eisenstein-rational-cubes.md) $J$ is not a rational cube for sufficiently large $p$ in this field. The four original three-lines have group $S_4$ and their three pair partitions have precisely the indicated $S_3$ field, by [the octahedral neighbor theorem](R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies.md). Explicitly, the depressed resolvent has cube $-\Delta/27=(-c_4/3)^3/J$. The projective image lifts to all of $\mathrm{GL}_2(\mathbf F_3)$, since a lift of a projective four-cycle has fourth power $-I$.

For the level-$3p$ label maps, the finite factor at 3 is the principal series
$$
                      P_3=\operatorname{Ind}_B^{\mathrm{GL}_2(\mathbf F_3)}
                                      (1,\eta).
$$
In fact the stabilizer of the vertical line acts by the indicated quotient character on the horizontal generator modulo that line; Frobenius reciprocity and the two Bruhat cells give this irreducible representation. It has an exact identity
$$
                                  P_3 \simeq W\otimes T.            \tag{2}
$$

Here is a direct verification for either $W$. On a scalar the two four-dimensional characters agree. On a nonscalar of projective order two, $W$ has trace zero by its faithful projective action. The principal series has trace zero also: either there is no eigenline, or the two eigenvalues are opposite and contribute opposite signs. On a projective four-cycle there is no eigenline and $T$ has trace zero, since a four-cycle acts on pair partitions by a transposition. On a nonidentity unipotent there is a single eigenline, giving trace one on $P_3$. The two nontrivial cube roots occur on $W$ (no unipotent invariants and determinant one there), and $T$ has trace $-1$ too. Multiplication by a scalar handles the remaining lifts. This verifies (2).

## 2. Absorbing the low cubic character

A $p$-Cartan weight $\phi$ restricts to $\alpha$ on scalars, and the corresponding two-dimensional normalizer module is $\operatorname{Ind}_M\phi$. The two inductions have exactly the same index-two subgroup. Thus
$$
   (\operatorname{Ind}_M\phi)\otimes T =
         \operatorname{Ind}_M(\phi\psi)\ \oplus\
         \operatorname{Ind}_M(\phi\psi^{-1}).
$$
Each constituent $R_a$ is irreducible: $\phi^c/\phi$ has even order because the exponent on the order-$(p^2-1)$ group is odd and the ratio has order $(p+1)/\gcd(p+1,\text{exponent})$. Multiplication by a character of order three preserves even order. Further $\det R_a=\alpha$ by restriction to $G_M$ and evaluation on complex conjugation. Both remain odd.

In fact $R_a\otimes W$ is irreducible on $G_{\mathbf Q}$, whether or not the division fields are disjoint. The projective image of $W$ on $G_M$ is $A_4$, since $M$ is the sign field of the pair partitions. The restriction is irreducible and has no nontrivial self-twist: such a twist must be quadratic by determinants and its kernel of index two would have reducible restriction, since an intertwiner for the twist would preserve two lines there. Its projective image would then be cyclic, impossible for a normal subgroup of index at most two in $A_4$. Indeed $A_4$ has no index-two subgroup. By the projection formula $R_a\otimes W$ is induced from $\phi\psi^a\otimes W|_{G_M}$; this is irreducible and inequivalent to its conjugate by what we just proved, giving the assertion.

## 3. Actual localization and the signs

Use the same rational quotient by the vertical cyclic subgroup of order $3p$ with a horizontal generator as in the level $3p$ theorem. The [unavoidable elliptic contact](R2119-an-unavoidable-elliptic-contact-on-the-original-curve-without-neighbors.md) supplies the original finite residue disk, here even at 5 since $K_p=M$. Its saturation and degree argument applies to the nonzero full marking space of pullbacks, independently of the original reduction type at 3 or $p$. Evaluating on the canonical degree adjustment and taking the equivariant section as before, we obtain, by (2) and the decomposition of §2, some $R_a\otimes W$ with nonzero detected logarithm in the given coefficient coordinate. This is valid after first prescribing either $W$ in (2). The [logarithm transport theorem](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md) yields the nonzero localized finite class at each auxiliary embedding.

The triple $(f,R_a^\vee,W^\vee)$ has central-character product one. The first factor is everywhere principal at finite places, so all finite signs are $+1$ by the dual-pair determinant calculation of the level $3p$ theorem. The infinite sign is positive as well. The second and third factors are cuspidal weight-one forms by dihedral and solvable Artin modularity. The third has projective $S_4$, therefore no quadratic self-twist (its restriction to any index-two subgroup is still irreducible). For the second, its only inducing field is imaginary $M$ unless its projective group is a four-group. In that case choose the ordinary auxiliary prime inert in the unique real quadratic subfield as in §3 of the level $3p$ theorem: any element nonsplit in this subfield is nonscalar on $R_a$, and if it is scalar on $W$, multiplying by complex conjugation retains the first condition and makes $W$ nonscalar. Otherwise use the complex conjugation class itself. Thus both weight-one polynomials are separable and the real multiplication condition is satisfied. The three conductors have squarefree gcd dividing $3p$. All remaining hypotheses and the Kummer self-duality are exactly those checked in that section. Its four-stabilization local duality argument applied to the nonzero localization proves (1).

## 4. Removing the remaining choice of cubic direction

Let $H=\mathbf Q(\mathbf P E[p])$ and let $\lambda$ act on $G_H$ by $\alpha$ of the actual scalar. Then
$$
  \operatorname{ord}_{s=1}
    L_H\big(f|_{G_H}\otimes W^\vee|_{G_H}
              \otimes\lambda^{-1}\psi^{-1}|_{G_H},s\big)\ \ge 2 .
$$
Indeed the induction of $\lambda\psi|_{G_H}$ first to $G_M$ and then to $G_{\mathbf Q}$ is the sum of all $\operatorname{Ind}_M(\phi\psi)$ as $\phi$ runs over the extensions of $\alpha$ to the Cartan. The opposite choice $\phi\psi^{-1}$ gives the same induced representation as $\phi^c\psi$, already in this list. This is true whether or not the two cubic directions define disjoint extensions. Artin formalism identifies the displayed function with the product of the corresponding triple functions. They are holomorphic at the center with positive sign, and at least one vanishes by (1). This order bound uses a prescribed field and a prescribed scalar and cubic twist, without a leftover choice of angle; no upper bound below two has been proved for any one of the required forms.
