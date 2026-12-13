# R2916 — A seven-by-seven determinant of actual two-prime cubic Brandt moments tests finiteness of the whole original primary at arbitrary tame depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-seven-by-seven-determinant-of-actual-two-prime-cubic-brandt-moments-tests-finiteness-of-the-whole-original-primary-at-arbitrary-tame-depth.md)。以下保留全部证明正文。

# A seven-by-seven determinant of actual two-prime cubic Brandt moments tests finiteness of the whole original primary at arbitrary tame depth

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and fix the bounded cubic-marked integer Brandt table for $B:y^2=x^3+2025$ in R2684. Take any sufficiently large study prime $p$ and a marked unramified CM coefficient ring $O$. Write $D_p=\Sha(A/\mathbf Q)[p^\infty]$. The coefficient calculations below use only mixed moments of order two, even when there are many residual Selmer classes or a large finite subgroup in $D_p$.

Fix a depth $a\ge1$, and take disjoint lists of good split regular conductor primes $q_1,\ldots,q_n$ and $r_1,\ldots,r_n$, all with $p^a\mid q_i-1,r_j-1$. Regularity means that both the original and the reference $C:y^2=x^3+25$ have residue group order prime to $p$. Use order-$p^a$ angle quotients and fix a generator at each prime. On a pair define the actual mixed moment $b_{ij}$ of the two-prime period by
$$
              b_{ij}=[X_iY_j]T_{\{q_i,r_j\}}\pmod {p^a},
         \qquad X_i=\sigma_{q_i}-1,\quad Y_j=\sigma_{r_j}-1.
$$
Equivalently sum the original weights $\Omega(x) f(xg_{q_i}g_{r_j})$ times the product of the two discrete logs of the respective angular labels. The weights are from the same fixed finite table for all conductors and depths. The integer lifts of either log do not affect the result. One can translate either angular starting label in a pair; algebraically this translates the period by a group element. Fix the initial choices prime by prime except when the specific diagonal translations below are requested.

**Theorem.**

1. If $D_p$ is infinite, **all** $7$-rowed minors of these matrices are zero in $O/p^a$, for every $a$, every $n$, and even after arbitrary independent angular translations for the individual pairs. If the divisible corank of $D_p$ is at least four, all entries are zero. If the divisible corank is two, every such matrix factors through a module free of rank six after including a common scalar factor. At sufficiently large depths a genuine six-rowed minor is nonzero for suitable primes.
2. If $D_p$ is finite and $t=\log_p|D_p|$, every $a>7t/2$ allows two lists of seven primes giving a nonzero seven-rowed determinant for one of eight explicit markings. For $l=0,\ldots,7$, translate the $r_i$ starting label in pair $(q_i,r_i)$ by $\sigma_{r_i}^l$, with no change off the diagonal. One of these actual matrices works. Any desired larger determinant size is possible at high enough depth if the diagonal entries may be translated independently.
3. Consequently one nonzero seven-rowed minor at *any* depth and with *any* initially fixed markings proves finiteness of the whole usual $D_p$. Existence with the eight indicated marking rules is equivalent to that finiteness. At $a=1$, even a single such nonzero minor implies $\Sha(A/\mathbf Q)[p]=0$. Exhibiting high rank on any two finite sets of regular primes is sufficient; an estimate for a single first angular derivative is not part of this sufficient condition.

Here a nonzero determinant means nonzero modulo the displayed $p^a$, which is weaker than requiring a unit when $a>1$. The same statements hold in either marked CM slot. The converse existence assertion permits the specified pair-dependent diagonal translations; it is not an assertion about an arbitrary a priori fixed ordering of every downward orbit.

## A single product containing both lists

Put $\Sigma=\{q_i,r_j:1\le i,j\le n\}$ using each distinct prime only once. Compute in the group ring for all the original angles together, modulo $p^a$ and all terms of total degree at least three. In these degrees the variables have independent monomials over $O/p^a$: the linear and quadratic terms of $(1+Z)^{p^a}-1$ both have coefficients divisible by $p^a$ for odd $p$. In particular the mixed coefficient is the stated genuine pair of logarithms. Setting variables to zero is ordinary face projection.

By R2421 the full usual Selmer complex admits a minimal integral alternating matrix $N$, and R2684 identifies the principal ideal of $T_\Sigma$ with the ideal of $\operatorname{Pf}(N)$ in the local group ring. We may multiply by one unit in the full product for this equality of generators. A simultaneous integral change of basis puts the augmentation into the form
$$
                 N(0)=p^{e_1}J_0\oplus\cdots\oplus p^{e_h}J_0
                              \oplus 0_c ,
 \qquad J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad c=2+\operatorname{corank}_{\mathbf Z_p}D_p .
$$
Fixed units in the planes can be absorbed into the basis. Write $v=\sum_i e_i$, half the length of the finite reduced part. In the infinite case the even number $c$ is at least four. Every term of the Pfaffian must cover every one of these $c$ indices with a positive-degree entry. A factor covers at most two of them. Thus degree zero and one vanish **integrally** at every support, and degree two also vanishes when $c\ge6$.

If $c=4$, a term contributing in degree two must pair the four zero indices among themselves and use only constant entries elsewhere. Let $L_z$ denote the alternating matrix of the linear coefficient of the zero block in coordinate $z$. The homogeneous quadratic part, up to one common unit, is exactly
$$
               p^v\,\operatorname{Pf}\!\left(\sum_{z\in\Sigma} Z_z L_z\right).
                                                                         \tag{1}
$$
All positive-degree terms of the unit multiplying the Pfaffian have disappeared. Identifying four-by-four alternating matrices with two-forms on a free four-dimensional module, the coefficient of $X_iY_j$ in (1) is
$$
                 p^v\,\operatorname{vol}^{-1}(L_{q_i}\wedge L_{r_j}) .
                                                                         \tag{2}
$$
This integral exterior pairing factors through the six-dimensional second exterior power. In particular no division by a possibly nonunit minor of the finite block is involved.

Forgetting $z$ multiplies the smaller period by the split Hecke deletion factor of R2684; its constant $h_z=a_z(B)-\Omega(\mathfrak z)-\Omega(\mathfrak z)^{-1}$ is a unit. Since the lower degrees vanish, going from the full product to the pair $(i,j)$ just multiplies its mixed term by $\prod_{z\ne q_i,r_j}h_z$. This is a common unit times a row and a column scaling. The same rank-six factorization therefore holds for the matrix of the actual individual pair periods. A translation of the angular label in an individual pair changes its mixed coefficient only by a combination of its lower coefficients, which are zero here. The seven-rowed determinants vanish even for pair-dependent translations. This proves the upper bounds without any uniform choice of presentation or unit across separate finite products.

For sharpness when $c=4$, use the free compact kernel at augmentation in its fixed basis. Its reduction is a four-dimensional subspace of the residual usual Selmer space: in the displayed elementary coordinates the free kernel is a primitive summand of degree one. This subspace descends to the rational residual Selmer space: restriction and the involution split the compact group over $K$ into the rational plus and minus parts, and $J$ exchanges them up to the $p$-unit $-3$. The same decomposition holds modulo $p$ and commutes with reduction of the compact classes. The linear obstruction restricted to it is the reduction of $L_z$ in the duality coordinates, up to the common change of basis/orientation. R2820 with trivial old group allows arbitrary alternating residual forms on the entire rational Selmer space, and arbitrary larger fixed tame depth, at positive-density regular primes split in the cubic fields. Extend each desired form on the four-dimensional subspace to the full residual space. Choose six row and six column primes giving dual bases on the second exterior power. The determinant of their normalized exterior-pairing matrix is a unit mod $p$. Thus the six-rowed determinant in (2) is nonzero modulo $p^a$ for $a>6v$. At depth one, if $D_p[p]\ne0$, its residual Selmer dimension is even and at least four. Apply the same argument directly after reducing the whole augmentation modulo $p$: in dimension four it gives rank at most six and in higher dimension it gives zero. This includes finite $D_p$ with nonzero $p$-torsion.

## Nonzero determinants in the finite case

Suppose now $D_p$ is finite. The exact order theorem R2684 supplies seven different regular $q_i$ with $p^a\mid q_i-1$ and
$$
                        v_p([X_i]T_{\{q_i\}})=t/2
                                       \quad\text{modulo }p^a .
$$
Indeed it gives positive density at arbitrarily large precision, and projection to the chosen depth retains this valuation. Its cubic reversal identity gives the same valuation in both marked components in the split case. Select any seven other distinct regular $r_j$ at that depth. The constant of each one-prime and two-prime table is zero by the original rank two. On forgetting $r_i$ the linear term in $X_i$ in the pair is therefore $h_{r_i}[X_i]T_{\{q_i\}}$. Set this to $c_i$; it has valuation exactly $t/2$.

Translating the second coordinate in the diagonal pair multiplies the period by $(1+Y_i)^l$ (or its inverse if the label convention is reversed; choose the indicated direction). At mixed degree this adds exactly $lc_i$ to that entry. Thus the determinant of the translated matrix is
$$
                    P(l)=\det\big((b_{ij})+
                                      l\,\operatorname{diag}(c_1,\ldots,c_7)\big).
$$
The seventh finite difference of $P$ is $7!\prod_i c_i$. Its valuation is $7t/2<a$ since $p>7$. Consequently $P(l)$ is nonzero modulo $p^a$ for at least one $0\le l\le7$. If one seeks order $n$ with arbitrary $n$, the mixed first difference in the $n$ separate diagonal shift variables of $\det((b_{ij})+\operatorname{diag}(l_i c_i))$ is exactly $\prod_{i=1}^n c_i$. This is nonzero for $a>nt/2$ and uses only choices $l_i\in\{0,1\}$, with no factorial restriction. This proves the converse and the unbounded sizes.

The resulting maximal nonzero minor sizes over all depths are zero, six, or unbounded according as the divisible corank is at least four, two, or zero. The coefficient used on each pair is a double discrete-logarithmic sum of a fixed bounded table on actual quaternionic CM packets. The converse uses already-known first-order support to give witnesses. For the original infinitude problem, the independent remaining possibility is a lower bound of seven for the rank of such genuine two-prime moment matrices at infinitely many different study primes.
