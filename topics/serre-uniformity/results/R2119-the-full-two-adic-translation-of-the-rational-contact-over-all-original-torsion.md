# The full two-adic translation of the rational contact over all original torsion

**Theorem (proved).** In the [primitive rational contact theorem](R2119-a-primitive-rational-contact-coordinate-and-its-totally-ramified-quartic-of-halves.md) assume that one of the indicated ramified primes $q$ is greater than $37$. Let $R\in E^\chi(\mathbf Q)$ be the indicated point for $\chi=\psi\gamma$. Put $F=\mathbf Q(E_{\rm tors})$. Then
$$
 \operatorname{Gal}\big(F(2^{-\infty}R)/F\big)
                  =T_2 E^\chi\simeq T_2E
$$
via translation on compatible halves. In particular the $S_4$ splitting field of the halves intersects $F$ in precisely $\mathbf Q(E[2])$.

For the same $E$ take any finite list of such coordinates $R_j$ from possibly different polarizations, with pairwise distinct characters $\chi_j$. The witnessing primes may differ. If the $\mathbf F_2$-rank of the characters is $s$, the joint translation image contains
$$
                           2^{s+c}\prod_j T_2 E
$$
for some absolute $c$. This last conclusion requires distinct characters, and does not assert how many such characters occur.

## 1. A four-cycle that cannot be detected by the full torsion image

Every quadratic field belongs to $F$ by the Weil pairing and the cyclotomic description of quadratic fields, so all the twisted torsion is rational over $F$. Write $M$ for the splitting field of the four halves of $R$. The preceding theorem gives $\operatorname{Gal}(M/\mathbf Q)=S_4$, with translation kernel $V_4$ over $\mathbf Q(E[2])$. Thus $M\cap F$ is either this binary field or $M$, since the three nonidentity translations are conjugate.

Suppose $M\subseteq F$, giving an $S_4$ quotient of the full adelic image $G$ of $E$. Choose the element $\sigma$ of inertia at $q$ used in the preceding theorem. Its square maps to a nonidentity translation in $S_4$. At every coefficient prime other than $q$, the original $\sigma^2$ acts by the scalar $-1$. Indeed the action on the potentially good special fibre is the square of the same order-four automorphism, and all prime-to-$q$ torsion specializes equivariantly. In particular the commutators
$$
                          [g,\sigma^2]\qquad(g\in G)
$$
are supported only at $q$ and have determinant one. Their closed normal closure $H$ in $G$ maps onto $V_4$ since the nontrivial translation is not central and the action on the three nonzero translations is transitive.

This is impossible for the pure $q$ factor. View $H$ inside $\mathrm{SL}_2(\mathbf Z_q)$. Its level-one kernel is pro-$q$ and dies in $V_4$. Its reduction $\bar H$ is normal in the full residual image at $q$. By [R1, §1](R1-exact-remaining-image.md) this image is either $\mathrm{GL}_2(\mathbf F_q)$ or the full normalizer of a nonsplit Cartan. In the full linear case a normal subgroup of $\mathrm{SL}_2(\mathbf F_q)$ is either central or the whole group by simplicity of $\mathrm{PSL}_2$ and perfection of $\mathrm{SL}_2$ for $q>3$. Neither has a Klein-four quotient. In the normalizer case the displayed commutators reduce into the cyclic Cartan because the quotient by the Cartan is abelian, so their whole normal closure reduces into the same cyclic group. This is again impossible.

Consequently $M\cap F=\mathbf Q(E[2])$, as required. The image of $G_F$ on a compatible sequence of $2^n$-division points of $R$ is a closed additive subgroup of $T_2E$ projecting surjectively modulo two. It is a $\mathbf Z_2$-submodule by closedness and is the full module by Nakayama.

## 2. Joint integral control

Write $\Lambda$ for the joint translation image in $\prod_j T_2E$ after identifying the twists over $F$. It projects onto each factor. Conjugating by $g\in G_{\mathbf Q}$ preserves $\Lambda$ and acts by
$$
                  (v_j)_j\longmapsto(\chi_j(g)\rho_{E,2^\infty}(g)v_j)_j.
$$
Indeed the differences between two compatible choices of division points are torsion, fixed over $F$. This gives the formula independently of those choices.

By K. Arai, [*On uniform lower bound of the Galois images associated to elliptic curves* (2008), Theorem 1.2](https://www.numdam.org/item/JTNB_2008__20_1_23_0.pdf#page=3), there is an absolute $a\ge2$ such that the original two-adic image contains $1+2^aM_2(\mathbf Z_2)$ for every non-CM $E/\mathbf Q$. Squares of elements of $G_{\mathbf Q}$ are in the kernel of every $\chi_j$. The squares of this congruence subgroup fill $1+2^{a+1}M_2(\mathbf Z_2)$, for instance by the convergent binomial series for the square root at this depth. Thus by subtraction $\Lambda$ is stable under simultaneous multiplication by $2^{a+1}B$ for every $B\in M_2(\mathbf Z_2)$. Taking $B=\rho_{E,2^\infty}(g)^{-1}$ after the conjugation action shows stability under $2^{a+1}\operatorname{diag}(\chi_j(g))$.

The joint sign image has order $2^s$. Summing these last operators over representatives with coefficients $\chi_i(g)$ gives $2^{a+1+s}$ times projection to the $i$-th factor by character orthogonality. Since each individual projection is onto, summing the resulting pure submodules proves the theorem with $c=a+1$.
