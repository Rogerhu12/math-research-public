# R2751 — The original coefficient in an integrally split old summand avoiding level raising for every old eigenform

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-coefficient-in-an-integrally-split-old-summand-avoiding-level-raising-for-every-old-eigenform.md)。以下保留全部证明正文。

# The original coefficient in an integrally split old summand avoiding level raising for every old eigenform

Use the fixed old level $N$, the singly depleted weight-two form $F_q$ and $f^*(z)=\sum_{n\equiv1\bmod720}a_n(E_{2025})x^n$ of [the two old traces](../notes/2026-12-12-the-two-old-traces-of-the-actual-tame-logarithmic-form-and-the-original-diagonal-as-its-entire-old-trace.md). Enlarge $N$ on its old prime support if necessary to include the levels of the three original CM curves. Put $B=E_{2025}$, $A=E_{225}$. Let $c(t)\in\mathbf Z_t$ denote the original signed adelic coefficient whose valuation reads the usual $t$-primary group of $A$.

For **every** sufficiently large prime $t$ and $h\ge1$ there are positive-density strong level primes $q\equiv1\bmod N$ with $v_t(q-1)=h$ at which, with compatible markings,
$$
 \begin{split}
     a_q(f)&\ne 2,-2\bmod t
                     &&\text{for every old normalized eigenpacket},\\
     d_q:=\ell_q(Q_q)&=c(t)\bmod t^h .
 \end{split}                                                       \tag{1}
$$
In the first line reduce at every relevant coefficient place. One may prescribe any multiple $z c(t)$ in the second line. Let $V_q f(z)=f(qz)$ and $D_q=(q+1)^2-a_q(B)^2$. At these primes the actual angular form over $R=\mathbf Z/t^h$ has an integral direct-sum decomposition into the old space and the reduction of the characteristic-zero $q$-new lattice. Its old component is exactly
$$
       F_q^{\rm old}=\frac{d_q}{D_q}
             \big((q+1)q V_q f^*-a_q(B) f^*\big).                 \tag{2}
$$
In particular the old component carries $d_q$ without loss of any digit.

There is independent control of its new component. Given strong prime indices $r_i$ whose $Q_{r_i}$ have an exterior valuation minor invertible modulo $t$, with its columns away from $t$ and the fixed old primes, one can further prescribe arbitrarily all $a_{r_i}(F_q^{\rm new})$ modulo $t^h$. This includes the growing collections for almost all moving $t$ in [the high-rank theorem](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md). Take $q>\max r_i$ throughout.

## A regular element on the whole old residual spectrum

Fix a finite Galois field $F/\mathbf Q$ containing the original strong ray, $\mu_N$, the old cubic and marked-point fields, and all CM fields of the finitely many old newforms. Enlarge it to trivialize all old finite characters when needed. Work over $F$. Let $P$ be the compositum with $F$ of all the residual weight-two eigenform fields at level dividing $N$, taking coefficient places and including $A[t]$. Include $\mu_t$, which already occurs in the torsion field of $A$. The field $P$ is unramified outside $t$ and the fixed old places.

Select a uniform element in $\operatorname{Gal}(P/F(\mu_t))$. Every determinant is one. For a CM system the image on this subgroup contains the entire norm-one torus of order $t-1$ or $t+1$ over the underlying quadratic field. Indeed the type-one CM character on principal generators trivial at its fixed conductor is the generator in the chosen CM type. Local reciprocity on units at each prime over $t$ therefore realizes the full residue Cartan there, also after restriction to the fixed field unramified over $t$. Restricting the determinant to one gives the norm-one torus. Over $F$ the finite characters are trivial and the image is abelian. The two forbidden traces cost at most two elements on each such torus coset: the characteristic polynomial would have the repeated root $1$ or $-1$.

For a non-CM eigenform, [Ribet's large-image theorem](https://doi.org/10.1017/S0017089500006170) gives a normal $\operatorname{SL}_2(k)$ for a finite subfield $k$ of the residue field, $|k|\ge t$, with the image contained in scalar multiples of $\operatorname{GL}_2(k)$, for all sufficiently large $t$. Passing to the fixed field $F$ and killing the determinant preserves this special linear group. For the first restriction its simple projective quotient has order exceeding the fixed extension degree, and for the second use perfectness. On each remaining coset of $\operatorname{SL}_2(k)$ the two trace conditions have proportion $O(1/|k|)$. After removing the scalar factor, these are two specified traces on matrices of fixed nonzero determinant over $k$. For fixed trace and determinant there are $O(|k|^2)$ such matrices by choosing the first diagonal and first off-diagonal entries, treating a zero off-diagonal separately. The coset has order $|k|(|k|^2-1)$.

There are only finitely many old systems and embeddings, independently of $t$. Each projection of a uniform group element is uniform on its image. Summing these bounds, without assuming independence of any systems, shows that an element $g$ with all the required traces exists. Its CM value $u$ on $A[t]$ has norm one and $u-1,u+1$ are both units, also in the split algebra.

## Independence of the compact pairing from the old spectrum

Write $F_a=F(A[a])$. The finite group $\operatorname{Gal}(P/F)$ has a perfect normal subgroup with quotient of order prime to $t$. To see this take the intersection of the inverse images of all the normal special linear groups in the non-CM factors and of the identity in the CM factors. Its index is prime to $t$: the scalar and determinant quotients and the residual Cartans have order prime to $t$. Its image in each special linear factor has prime-to-$t$ index and is normal. It must be the entire factor, since a proper normal quotient of $\operatorname{SL}_2(k)$ has order divisible by $t$. Thus its image modulo the product of the centers is a subdirect product of nonabelian simple groups, and is itself a product of simple groups linked diagonally on isomorphic factors. The last statement follows by induction from the normal-subgroup description of a subdirect product of two groups: a new simple factor is independent or identified with a simple quotient of the preceding product. The kernel of projectivization has order prime to $t$. Taking the stable derived subgroup consequently leaves only a prime-to-$t$ quotient. The stable derived subgroup is characteristic in the chosen normal subgroup and is perfect. This argument includes old inner twists, repetitions and all coefficient conjugates.

In particular any normal subgroup obtained by imposing an abelian quotient still contains that perfect subgroup and has no nontrivial $t$-group quotient. This gives
$$
                              P\cap F_{mt}=F_t .
$$
Indeed $F_{mt}/F$ is abelian by CM, $P$ contains $F_t$, and $F_{mt}/F_t$ has $t$-power degree. Let $H_m/F_m$ be the original compact Heisenberg field of [the directed norm-one product](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). Its intersection with $F_{mt}$ is $F_m$: a common quotient is abelian, and the CM scalar $-1$ acts negatively on the Heisenberg abelianization but trivially on the abelian torsion extension. Moreover
$$
                             H_m\cap(PF_{mt})=F_m .                \tag{3}
$$
In fact the relative group $\operatorname{Gal}(PF_{mt}/F_{mt})$ identifies with the subgroup of the old residual group fixing $F_t$. It contains the perfect subgroup and has no $t$-group quotient. Its image on the indicated common field is a $t$-group and so is trivial. This puts the common field inside $F_{mt}$, as required.

Over $F$ the full CM units modulo $mt$ occur for large $t$. Lift $u$ to its norm-one Teichmüller lift, then multiply by the rational scalar $1+m$ at depth $mt$. The determinant is $1+2m\bmod mt$. By the intersection with $P$ this prescription extends $g$ and gives exact depth $h$ at degree-one Frobenius. By (3) a lift to $H_mPF_{mt}$ can be multiplied arbitrarily by the center of the genuine Heisenberg group. The resulting torus Kummer coordinate in local coinvariants changes by every member of $\mu_m$: Frobenius minus one is invertible on $A[m]$ and acts trivially on $\mu_m$. The fixed denominator of the compact lift is a unit at $t$. Thus $H_q=H_{{\rm int},q}(P_2,\sqrt{-3}P_1)$ can be prescribed modulo $m$ in a common torus index.

All three cubic twists are nonanomalous on this strong ray. In the fixed normalization of [the integer table, (8)](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) and $Q_q^2=Z_q^{12}\bmod\pi_q$ one has
$$
              d_q=(12d_0/k)(a_q(B)-2)c(t) H_q\pmod m .
$$
The coefficient multiplying $c(t)H_q$ is a unit, already fixed by the torsion prescription at level $m$. Choose $H_q$ to give (1) or its stated multiple. Chebotarev realizes every prescription at positive-density marked degree-one primes. In particular these primes split in the old field and avoid any finite list of exceptions.

## Integral old and new components

Let $i(f)=f$ and $j(f)=f|W_q=qV_qf$ on old weight-two forms. On these two degeneracies the pair of unnormalized traces $\operatorname{Tr}_q,\operatorname{Tr}_qW_q$ has operator matrix
$$
      \begin{pmatrix}q+1&T_q\\ T_q&q+1\end{pmatrix}.
$$
This follows from the two degeneracy formulas with the old diamond at $q$ equal to one. Its determinant $(q+1)^2-T_q^2$ is invertible on the full old integral lattice at $t$. Indeed the eigenvalues of $T_q$ on the characteristic-zero old space are the $a_q(f)$ of the finitely many old newforms, including their embeddings and multiplicities, and (1) makes its determinant a $t$-unit. Thus the degeneracies split off integrally and their complement is the joint trace kernel, with reduction commuting with this direct sum. Over characteristic zero the joint kernel is the $q$-new space. Weight-two cusp forms lift through all these good reductions as regular differentials, so the kernel over $R$ is the reduction of this actual new lattice.

The two trace coordinates of $F_q$ are $(0,d_q f^*)$. Since $q\equiv1\bmod M$, $T_q f^*=a_q(B)f^*$ by the classical Hecke recurrence and the residue projector defining $f^*$. Inversion of the displayed matrix gives (2). This also shows that the two old coefficients cannot both vanish modulo any higher power than $d_q$: the second numerator $q+1$ is a $t$-unit.

Finally the exterior columns are unramified in $H_mPF_{mt}$ as they avoid the old places and $t$. The unit valuation minor for the $Q_{r_i}$ therefore persists over this field. Kummer duality allows the logarithms $\ell_q(Q_{r_i})$ to be prescribed independently on lifts of the same Frobenius, because it fixes $K$ and $\mu_m$. For $q>\max r_i$ these are precisely $a_{r_i}(F_q)$. The old coefficient at $r_i$ in (2) is fixed by the already specified CM scalar, norm and $d_q$ modulo $m$. Subtract it to prescribe arbitrary coefficients of $F_q^{\rm new}$. This proves the claimed independent control.

The construction realizes the entire original coefficient on levels where no old eigenpacket can account for a congruence by level raising. Its value $c(t)$ itself may still vanish; (1) and (2) supply no lower bound for how often it is nonzero.
