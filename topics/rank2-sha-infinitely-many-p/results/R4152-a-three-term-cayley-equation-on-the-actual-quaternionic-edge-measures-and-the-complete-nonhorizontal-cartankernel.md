# R4152 — A three-term Cayley equation on the actual quaternionic edge measures and its nonhorizontal Cartan average

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-three-term-cayley-equation-on-the-actual-quaternionic-edge-measures-and-the-complete-nonhorizontal-cartankernel.md)。以下保留全部证明正文。

# A three-term Cayley equation on the actual quaternionic edge measures and its nonhorizontal Cartan average

Use the quaternion order $\mathcal R$, old group $H$ and its unit subgroup $U$, primes $n=19,37$, ordinary study primes $p$, and normalized edge measures of [the common multiplicative coordinate](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md). At the fixed auxiliary prime $2$, inert in $K=\mathbf Q(\omega)$, the zero Hecke eigenvalue gives a three-term identity pointwise in every actual study row. The identity includes its two old corrections, and gives a vanishing integral for a specified, generally nonzero, projection of the old source.

## A pointwise equation on the tree

Write $H_\pm$ for the two norm classes $\pm1$ of $(\mathcal R/3)^\times$, with $H_+=H$. On old inputs of norm sign $\pm1$ consider the span $V_\pm$ of
$$
 F(x)=\sum_{J\in\mathbf P^1(\mathbf F_n)}
      \mathbf1_{U(r_Jx\bmod3)=C}\,w(JM_n(x)),                            \tag{1}
$$
where $C\in U\backslash H_\pm$, $w$ is any zero-sum function on the projective line, and $Nr_J=n$ with row $J$ at $n$. All these functions are invariant under multiplication by global units on the left. Right translation $\rho_g F(x)=F(xg)$ by a unit at $3n$ changes the sign component according to $Ng\bmod3$. For $v\in V_+$ set
$$
             \mu_v(L)=\alpha^{-s}\big(\alpha v(t_L)-v(t_{L^-})\big),
                        \quad L\in\mathbf P^1(\mathbf Z/p^s).
$$
Every such measure is compatible. Indeed switching a norm-$p$ factor across $r_J$ as in the linked paper, the $p+1$ neighbors at $p$ give, by the exact old count, $a_p(f)$ times the selected old indicator plus a constant. The latter sums to zero against $w$ on all the transformed rows. This proves the vertex adjacency equation, and the ordinary root relation gives compatibility.

At $2$ the order is a split matrix order: its trace pairing has determinant $9$, so the reduced discriminant is $3$. The three norm-two representatives up to left units are $1+e j$ for $e\in\mu_3$. In fact the full norm-two set consists of the $36$ ordered pairs of Eisenstein units. Their reductions account once each for all $36$ residues in $H_-$. Thus their three left classes give every element of $U\backslash H_-$ exactly once. For $F\in V_-$ and any $x$ of old norm sign $+$ we have
$$
                    \sum_{e\in\mu_3}F((1+ej)x)=0.                       \tag{2}
$$
To prove it substitute (1), and replace $J$ by $J'=J M_n(1+ej)$. On the integral order the two factors switch as $r_J(1+ej)=u\,r_{J'}$ for some $Nu=2$, since the left side belongs to the row ideal $\mathcal R r_{J'}$. For fixed $J'$ the three resulting norm-two left classes differ: in the matrix order at $2$ their rows are the three distinct norm-two rows transformed by $M_2(r_{J'})^{-1}$. The fixed class condition in (1) therefore holds exactly once, independently of $J'$. The result is $\sum_{J'}w(J'M_n(x))=0$.

The identical switch between norm two and the norm-$p^s$ generator $t_L$, also valid at the parent, gives the pointwise edge identity
$$
       \sum_{e\in\mu_3}
          \mu_{\rho_{1+ej}F}\big(L M_p(1+ej)^{-1}\big)=0.               \tag{3}
$$
This form keeps all three rotations and their old right translations. It integrates against arbitrary locally constant tests and, by boundedness, all continuous tests.

## One projected source and the two Cartans

Put $r=1+j$, $D=\mu_3$, $D'=rDr^{-1}$ and $P_{D'}v=3^{-1}\sum_{h\in D'}\rho_hv$. Each $1+ej$ is $u^{-1}ru$ for one $u\in D$. If $K(L)$ is invariant under right multiplication by the global units $D$ at $p$, applying (3) to $F=\rho_{r^{-1}}v$ and changing the row by the corresponding global unit gives
$$
                     \int K(LM_p(r))\,d\mu_{P_{D'}v}(L)=0.              \tag{4}
$$
More explicitly a generator for the row $Lu^{-1}$ is $t_Lu^{-1}$, and $K(Lu^{-1}ru)=K(Lu^{-1}r)$. This turns the three old arguments into $t_{Lu^{-1}}rur^{-1}$. The formula is valid for any $v\in V_+$. In (4) take as the new $D$-invariant test the average of $K_0(L M_p(u r^{-1}))$ over $u\in D$, for arbitrary $K_0$. It follows that
$$
               \int \sum_{h\in D'}K_0(LM_p(h))\,d\mu_{P_{D'}v}(L)=0.    \tag{5}
$$
Here one term uses $K_0(L)$ with its original coordinate.

For $K_0(z)=\mathbf1_{\operatorname{ord}_p z=0}\log_p z$, the sum in (5) has the following concrete description. In the coordinate $t=(z-1)/(z+1)$, $D'$ acts through $t\mapsto\omega^i t$. Thus, whenever all three coordinates are units, their log sum is
$$
             \log_p\frac{1+t^3}{1-t^3}
                      =\log_p\frac{z(z^2+3)}{3z^2+1}.                  \tag{6}
$$
At each of the six residue directions above the three zeros and three poles, omit the one nonunit factor before taking the logarithm. These directions are distinct at sufficiently large retained $p$; formula (5) with the indicators also covers their centers, including infinity. The central shift $-\log_p(3)$ on the unit set can be retained in exactly the same way.

## The actual old projection

For the native source $v=\phi_n$, the projection in (4) is nonzero and is proper. Here are the finite representation details. Right multiplication on $U\backslash H_+$ induces $S_3$. In the presentation modulo $3$, the classes $1+(1-\omega)(a+bj)$ give a normal elementary abelian group of order nine. Its line coming from the Eisenstein units is in $U$, and conjugation by $j$ acts by minus on the quotient line. This gives the asserted permutation group. The functions (1) realize the tensor of its two-dimensional zero-sum representation with the zero-sum representation on $\mathbf P^1(\mathbf F_n)$. The sum over all $C$ vanishes, both factors are absolutely irreducible by double transitivity, and the function is nonzero by the subset calculation in the linked paper. The two right actions can be made independently on old residue inputs by the Chinese remainder theorem.

The original $D$ fixes all three old classes modulo $3$. In $D'$ the image of a generator is instead translation by a nonzero multiple of $(1-\omega)j$, as is seen by conjugating $1-\omega$ by $1+j$ before reduction. Thus $D'$ cycles the three classes. At $n$ its eigenlines are $+1,-1$, whereas $D$ has eigenlines $0,\infty$. The two groups at $n$ generate $\mathrm{PSL}_2(\mathbf F_n)$. For the two norm-one quaternion generators $u=\omega$ and $u'=r\omega r^{-1}$ one has $\operatorname{tr}(uu')=1/2$: their pure quaternion axes are orthogonal and the scalar part of each unit is $-1/2$. They share no eigenline and cannot belong to one dihedral subgroup, whose elements of order three lie on one torus. Their product cannot have projective order at most five: its squared trace $1/4$ is none of $0,1,2,4$, and does not satisfy $t^2-3t+1=0$ at $19$ or $37$. The [Dickson classification](https://archive.org/details/lineargroupswith00dickrich) of subgroups of $\mathrm{PSL}_2$ over a prime field now excludes the three exceptional finite groups as well as subfield groups. In particular the nonconstant $D$-fixed vector $w_n$ cannot be $D'$-fixed at $n$. The old coset indicator minus its mean has nonzero components in both nontrivial characters of the three-cycle at $3$. Tensoring it with $w_n$ gives a nonzero $D'$-average, since some nontrivial $D'$ component at $n$ pairs with its opposite at $3$. The original tensor cannot be $D'$-invariant: comparing its two nonzero old components would require $w_n$ to have both different single characters at once.

Consequently (5) supplies an extra Cartan equation on a specified projection of the genuine old table. It does not identify the unprojected first moment in [the rational-product criterion](../notes/2026-12-14-a-single-rational-product-with-fixed-bounded-integer-exponents-reads-the-original-fermat-derivative-at-every-precision.md). The omitted residue disks in (6) and the projection in (4) are both part of the exact arithmetic identity.
