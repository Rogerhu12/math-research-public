# R4204 — The full Gaussian rank-two derivative is a single level-thirty-two ordinary edge measure on the two opposite ideal classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-gaussian-rank-two-derivative-is-a-single-level-thirty-two-ordinary-edge-measure-on-the-two-opposite-ideal-classes.md)。以下保留全部证明正文。

# The full Gaussian rank-two derivative is a single level-thirty-two ordinary edge measure on the two opposite ideal classes

Use the [nonhorizontal twelve-path transport](../notes/2026-12-14-the-twelve-nonhorizontal-three-adic-paths-transport-the-real-gaussian-odd-colour-to-the-opposite-dyadic-endpoint.md) and its notation $R,I_0,I_1,I_\pm,t=(1+i)^3,\zeta,\xi=\xi_{13}$. Let $\epsilon(I_+)=-1,\epsilon(I_-)=1$ on the opposite genus. Retain large distinguished split study primes from the [actual triple for $E_{-39}$](../notes/2026-12-14-a-genuine-inert-three-quartic-half-and-one-split-colour-put-the-rank-two-minus-thirty-nine-curve-on-the-same-level-thirty-two-projector.md) with $p=1\bmod3$. These still have positive density: the quartic field ramifies totally at $13$ and has trivial intersection over $K$ with $K(\sqrt{-3})$. Write $a_d=a_{p^d}(E_1)$, $a_{-1}=0$, and $\alpha,\beta$ for its ordinary and nonordinary roots.

## A finite state on the actual projective row

Use the split matrix $M(b+ta j)$ with first row $(b,ta)$ and second row $(-\bar t\bar a,\bar b)$ in the marked embedding. Let $l\in\mathbf P^1(\mathbf F_{13})$, and let $L\in\mathbf P^1(\mathbf Z/p^s)$, $s\ge1$. Build a right superlattice $M(l,L)\supset R$ with unit components elsewhere, of ideal norm $1/(13p^s)$. At $13$ enlarge the column lattice by $13^{-1}$ times the inverse image of the kernel of a primitive row spanning $l$. At $p$ do the same with $p^{-s}$ and $L$. Consequently the joint row condition on $y\in I_A$ is precisely $yM(l,L)\subset I_A$: the rows annihilate the respective enlarged column lattices modulo the indicated powers. At $s=0$ omit the study enlargement.

For each $w\in\mathbf F_9^\times/\mathbf F_3^\times$, let $M_w(l,L)$ be the right subideal of $M(l,L)$ with index nine at three given there by the column line $\ker\operatorname{Tr}(w z)$. At every other prime it agrees with $M(l,L)$. Its ideal class is in the negative genus. Define
$$
   F(l,L)=\sum_w\zeta(w)\epsilon([M_w(l,L)]),\qquad
   m_l(L)=\alpha^{-s}\{\alpha F(l,L)-F(l,L^-)\},                       \tag{1}
$$
where $L^-$ is the previous row truncation. In particular only two dyadic endpoint signs are needed. On each base vertex the four marked lines give two endpoints of each sign by the [four-vertex calculation](../notes/2026-12-14-four-ideal-classes-and-the-four-explicit-inert-neighbours-of-the-genuine-dyadic-order-of-the-gaussian-rank-two-projector.md). Thus $F$ takes values in $\{0,2(1+i),2(1-i),-2(1+i),-2(1-i)\}$, independent of the study depth. The functions $m_l$ give bounded compatible masses on projective residue balls: the adjacent $p$-lattice classes sum with eigenvalue $a_p$ on $\epsilon$, by the same Brandt calculation. The one parent and $p$ children, together with $\alpha^2-a_p\alpha+p=0$, give compatibility in (1).

Let $b\ge1$, $s=b+1$, and write $[e]$ for the basis element of the group ring of $\mathbf Z/p^b$ indexed by $e$. For a row $(u:v)$ write $z=v/u$, when defined. Give $l$ its actual split colour $W(l)=\xi(t_+)^{-1}\xi(z(l))$, zero on the axes. Normalize the original full raw regulator by removing its weight-two congruence generator, the central radial factor $9s_f(1/9)$ of Hsieh's (3.8) (here $s_f$ denotes the specialized weight character), and the usual tame interpolation unit. Use the unnormalized tame trace. The resulting group-ring value is
$$
  36\,\frac{\alpha-1}{(\alpha+1)(\alpha-\beta)}
   \sum_l W(l)\!
      \sum_{\substack{L\in\mathbf P^1(\mathbf Z/p^s)\\z(L)\in(\mathbf Z/p^s)^\times}}
       m_l(L)\,[\,\ell_p(z(L)/t)\,],\quad
                \ell_p(u)=\log_p(u)/\log_p(1+p)\bmod p^b.                \tag{2}
$$
In particular replacing the basis element by its exponent gives the unmodified first derivative to precision $p^b$ up to the indicated normalization. The central value vanishes, hence derivatives of the removed tame unit do not enter.

## Counting supersets at the opposite endpoint

Fix $l,L$. First remove the study column restrictions but retain all determinant and row restrictions. On the two shells count all elements (also allowing a content at $p$), keeping their three-character weights. At $p$ norm exponent $s+d$ the result, before the common theta prefactor $8/16$ and $W(l)$, is
$$
                       72\,a_d\, F(l,L),\qquad d\ge0.                    \tag{3}
$$
Indeed the transported old weight from the twelve paths and the inner shell is $18\sigma_A C(y)$ for $y\in I_A$, where $\sigma_0=1,\sigma_1=-1$ and $Ny=13p^{s+d}$. The split rows are unchanged under every one of the left multipliers, and the temporary absence of column restrictions permits their complete sum. Write $w=y^*v$ in the three-character sum. For $M=M(l,L)$, set $M'=y^{-1}I_A$. It is a right superlattice of $M$ of relative ideal norm $p^{-d}$, equal locally away from $p$. Conversely every such lattice is in one of the two positive classes. It gives four choices of $y$ identifying it with its representative $I_A$, with the stated norm and rows. At three the endpoint of the line $y\ker\operatorname{Tr}(w z)$ is the class of the lattice $M'_w$, obtained by the same three modification to $M'$. By (1) of the twelve-path transport its sign is exactly $\sigma_A\theta(v)$. Extension at $p$ gives a bijection of these superlattices with the degree-$p^d$ superlattices of $M_w$, since the modification at three commutes with taking the superlattice at $p$. The degree-$p^d$ Brandt operator on the two negative vertices acts on their difference by $a_d$, by the norm-lattice theta proof of the four-vertex calculation (or the usual good-prime Hecke recurrence). With four identifications and the factor $18$ this proves (3).

At fixed row, primitive weighted counts $T_d$ (the quaternion has at least one unit matrix entry at $p$) are consequently
$$
       T_d=72\{a_d F(l,L)-a_{d-1}F(l,L^-)\}.
$$
To remove imprimitive terms, divide by the rational scalar $p$. This reduces the norm exponent by two and the row depth by one. At $13$ the row is unchanged. In the three-character factor the rational scalar has quadratic norm character one. At $d=0$ an imprimitive element cannot satisfy the determinant and row conditions.

## Restoring both physical rows

Let $X_d,Y_d$ count the weighted primitive elements above with first or second row zero modulo $p$. The sets are disjoint. For $p=\pi\bar\pi$ with $\pi$ of positive valuation in the marked embedding, division on the left by $\pi$ or $\bar\pi$ gives
$$
                   X_d=T_{d-1}-Y_{d-1},\qquad
                   Y_d=T_{d-1}-X_{d-1}\quad(d\ge1).
$$
This step is made on the original two physical shells in $R$, before any attempt to transport column exclusions through individual norm-nine generators. Left multiplication by a Gaussian generator scales both $a,b$ by that generator, preserves the split-thirteen row, and acts on the three weight by $\theta(\pi)=(p\bmod3\mid3)=1$, also on the divided inner row. No dyadic integrality is lost, since these scalars are units there. The undeleted nonzero row modulo $p$ generates the specified line modulo $p^s$. Integrality and the determinant of the quotient imply its other row is also on that line when $d\ge1$. This proves the two recurrences, including their converses.

The actual physical count $N_d=T_d-X_d-Y_d$ therefore satisfies $N_d-N_{d-2}=T_d-2T_{d-1}+T_{d-2}$ for $d\ge2$. At $d=6,5,4,3$ the primitive ordinary numerator is
$$
 N_6-\beta N_5-N_4+\beta N_3
   =72(\alpha-1)^2\alpha^3\{\alpha F(l,L)-F(l,L^-)\}.
$$
This uses $a_j-\beta a_{j-1}=\alpha^j$. Inserting the common $8/16$, the true $13$ weight, the marked $p$-unit condition and test, and the projector denominator $\alpha^{s+3}(\alpha^2-1)(\alpha-\beta)$ gives (2). Thus the left nonhorizontal operators preserve the original derivative after the actual terminal subtraction. Evaluating the first moment in (2) nontrivially for infinitely many study primes remains the global requirement for this curve.
