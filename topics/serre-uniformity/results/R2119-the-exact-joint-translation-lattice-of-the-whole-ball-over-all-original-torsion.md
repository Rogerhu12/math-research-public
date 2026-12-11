# The exact joint translation lattice of the whole ball over all original torsion

Let $(E,p)$ be any sufficiently large actual exceptional pair. Choose any finite list of distinct admissible auxiliary primes $r>p$ as in [the rooted derivative theorem](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md). Thus $E$ is good at $r$, the mod-$r$ image is full, $r\not\equiv\pm1\bmod p$ and $v_p(r^{p-1}-1)=1$. Write $\mathcal K$ for the combined linear field at these mixed fundamental systems, and put
$$
                    F=\mathbf Q(E_{\rm tors})\mathcal K .
$$
One may add arbitrarily many other fundamental linear fields to $\mathcal K$. We compute the image over $F$ on the projected division points of **all** simultaneous actual markings of [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md).

At each $r$ choose its own $N\ge l_0$ and ball radius $M\ge1$ and work with its specified high sibling types through $N$, of total weight $w=w_N$. Use $\mathcal U=\mathcal U_M$ for the actual undivided marking lattice and $S$ for its saturation in the indicated completed free component. Set
$$
          D=((p+1)p^M-2)w,\qquad B=(2p^M-1)w .
$$
Write $T=T_r$ for the rank-two $\mathbf Z_p$ Tate summand of $J_r$ with constant residual subline, $\mu:T\to\mu_p$ for its multiplicative quotient, and
$$
                  T'=\ker\mu,\qquad
                  A=\ker(S/pS\xrightarrow{\ \mu\circ\mathrm{Kum}\ }
                                 H_{M+1,N}^\times/H_{M+1,N}^{\times p}).
$$

**Theorem.** In $\prod_r\operatorname{Hom}_{\mathbf Z_p}(S,T)$ the exact joint translation group over $F$ is the product of
$$
              \{ f:S\longrightarrow T:\ \mu f
                                    \text{ vanishes on } A\}.        \tag{1}
$$
In an adapted basis this is $T^B\times(T')^{D-B}$ at each auxiliary. In particular the degree at depth $p^a$ on $S$ has base-$p$ logarithm
$$
                          2aD-(D-B)\qquad(a\ge1)                   \tag{2}
$$
per auxiliary. On the actual undivided lattice $\mathcal U$ the group is obtained by restriction of (1). The additive derivatives contribute independent translations as well as the multiplicative classes.

## 1. The fields and the two residual coordinates

The identification of $T$ and $\mu$ is the integral fundamental projection used in [the first-level construction](R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md), §3. The coefficient ring is $\mathbf Z_p$ because $r$ is non-Wieferich. In a basis with constant residual subline,
$$
        T=\mathbf Z_p e_1+\mathbf Z_p e_2,\qquad
        T'=\mathbf Z_p e_1+p\mathbf Z_p e_2 .
$$
By [the two stable lattices](R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections.md) the quotient of $T'/pT'$ by its cyclotomic subline is the constant first coordinate. Use the compatible finite Kummer maps on completed point lattices. Torsion has no part of the indicated sibling types by the elementary-divisor theorem.

Let $H$ be the compositum of the $H_{M+1,N}$ for the list. Even together these projective fields do not contain $\mu_p$. Indeed the element $z$ of §1 of [the joint radical calculation](R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology.md) fixes the projective $p$-tower by scalar action and all prime-to-$p$ torsion of $E$, while its cyclotomic character is nontrivial modulo $p$. The image of $G_H$ on the fundamental towers contains their full joint determinant-one group by §2 there since $H\subset X^*$ in that result.

Choose a basis of $S$ lifting a basis of a complement to $A$, followed by lifts of a basis of $A$. The first group has independent multiplicative classes. On the second group choose cocycles whose reduction is in the constant line by subtracting coboundaries lifting the multiplicative coboundaries. Their values now belong to $T'$. Their residual first coordinates are independent constant classes by full residual injectivity of the saturated lattice, since a dependence would give zero in full residual cohomology. The constant preimage is unique in cohomology by absence of $\mu_p$. These facts hold over each individual projective field. The rank $D$ follows from the sphere ranks including the $(p-1)w$ at the root. The multiplicative dimension $B$ is the intersection calculation in §1 of [the integral lower bound](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md) at distance $M+1$, which uses only the common elliptic translating element and the elementary divisors. In particular that dimension does not use the good-twist hypothesis of its local calculation.

## 2. An independent auxiliary group inside the compositum

For each listed $r$ the image on $F$ contains the subgroup $C_r=\mathrm{SL}_2(\mathbf Z_r)$ supported at the $r$-adic Tate module of $E$ alone, trivial also on $\mathcal K$. Here are details allowing arbitrary images at every unrelated prime.

Take the closed normal subgroup generated by inertia at $r$. By good reduction it is trivial on all prime-to-$r$ torsion of $E$. In the residual $r$-representation inertia has a nonscalar element, since its determinant is onto and scalar determinants are squares. Its normal closure in the full residual group contains $\mathrm{SL}_2(\mathbf F_r)$, by simplicity of $\mathrm{PSL}_2(\mathbf F_r)$ and perfectness of $\mathrm{SL}_2(\mathbf F_r)$. Indeed a nonscalar does not centralize the projective special linear group, and the nontrivial normal commutator image there is full. Passing to the closed derived subgroup gives residual image exactly $\mathrm{SL}_2(\mathbf F_r)$.

A closed subgroup of $\mathrm{SL}_2(\mathbf Z_r)$ with this full reduction is the whole group. A lift of $1+E_{12}$ has $r$-th power $1+rE_{12}\bmod r^2$: the correction for a lift differing by $rX$ is $r$ times a sum of terms $(1+iE_{12})X(1+(r-1-i)E_{12})$ modulo $r^2$, and the sums of powers of degrees zero, one and two vanish modulo $r$. Conjugation spans the first trace-zero layer and powers lift every successive layer. In particular this group is topologically perfect by applying the same argument to its derived subgroup. The projection on $\mathcal K$ is prosolvable, since it is built from triangular residual groups and pro-$p$ kernels. At every finite solvable stage taking sufficiently many successive closed derived subgroups therefore kills this projection while retaining the full $r$-adic special linear group. Compactness proves the assertion for $C_r$.

On every sibling type at $r$ this group has no trivial constituents modulo $p$. Indeed it acts transitively on the projective lines over $\mathbf Z/r^l$, and the sibling type is the kernel of summation to the previous sphere. A constant vector in this kernel vanishes since $p\ne r$. The group has pro-order prime to $p$ by the assumptions on $r$, so the same assertion holds on subquotients. The other factors of a marking tensor are fixed by $C_r$.

## 3. Independence over the full torsion field

Put $H_r=H_{M+1,N}$ with the choices at $r$. For either $V=\mathbf F_p$ or $V=\mu_p$ the kernel of restriction
$$
           H^1(H_r,V)\longrightarrow
                        \operatorname{Hom}_{\rm cont}(G_F,V)
$$
has trivial $C_r$-action. In fact it is inflated from $H^1(\operatorname{Gal}(F/H_r),V)$. Every element of $\operatorname{Gal}(F/H_r)$ is scalar at $r$ modulo $r^N$. Its commutator with $C_r$ belongs to the group supported only at $r$ and congruent to the identity modulo $r^N$ there. This is a normal pro-$r$ subgroup fixing both coefficient lines. Every such cocycle vanishes on it. Since $C_r$ fixes the coefficients, the induced action on the inflated classes is trivial.

The independent classes of each of the two groups in §1 thus stay independent on $G_F$ by §2. Here the spans are stable: on the multiplicative side use the whole image, and on the constant side use its kernel in the marking space and the unique constant preimages. For different auxiliary primes the corresponding spaces are independent together since $C_r$ acts trivially on the classes from other levels and has no trivial quotient on its own. This can also be seen by averaging over its finite action. Finally the two coefficient types cannot cancel after restriction. In the common scalar-valued functions on $G_F$, conjugation of the argument by $z$ multiplies the multiplicative functions by $\bar\epsilon(z)$ and leaves the additive ones unchanged, by the cocycle rule and $z\in G_{H_r}$. These eigenvalues differ.

## 4. Filling the other coordinate of each lattice

The joint image is now a closed additive subgroup of the product of $T^B\times(T')^{D-B}$ surjecting on all the residual quotients of §1 simultaneously. It is stable under $G_H$ by the cocycle rule since the points are defined over $H$. In the reduction of this target modulo its **own** multiple by $p$, the common upper unipotent with upper entry one adds the second coordinate to the first on $T/pT$. On $T'/pT'$ only its lower entry divided by $p$ can act off the diagonal. That entry may be made zero at each listed level by an independent first congruence adjustment. Conversely the matrix $1+pE_{21}$ supported at just one level is trivial on $T/pT$ and adds the constant first coordinate to the second in the basis $e_1,pe_2$ of $T'$. These choices are in the determinant-one group of §1. Subtracting the identity action therefore fills both kinds of remaining coordinates separately. Closedness and Nakayama over $\mathbf Z_p$ give (1). In the original $T/p^aT$ each $T'$ contributes $2a-1$ to the degree exponent, proving (2).

The computation uses all original torsion. It does not allow replacing the base for the constant-coordinate assertion by arbitrary abelian extensions of the individual marking fields, which could themselves contain constant-coordinate division characters.
