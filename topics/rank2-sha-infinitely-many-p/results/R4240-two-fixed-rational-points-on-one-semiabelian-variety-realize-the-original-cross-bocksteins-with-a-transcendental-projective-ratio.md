# R4240 — Two fixed rational points on one semiabelian variety realize the original cross Bocksteins with a transcendental projective ratio

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-fixed-rational-points-on-one-semiabelian-variety-realize-the-original-cross-bocksteins-with-a-transcendental-projective-ratio.md)。以下保留全部证明正文。

# Two fixed rational points on one semiabelian variety realize the original cross Bocksteins with a transcendental projective ratio

Let $E=C_{34}$ and let $Q_1,Q_2$ be the independent rational points of the [global strict Bockstein construction](../notes/2026-12-14-seventeen-fixed-rank-one-twists-detect-every-marked-strict-line-by-an-actual-global-anticyclotomic-bockstein.md). Fix the distinct quadratic fields $K_i'$ and the anti-invariant nontorsion points $T_i\in E(K_i')$ from [one classical Heegner map](../notes/2026-12-14-one-fixed-heegner-map-detects-the-original-strict-class-at-every-good-prime-and-separates-two-anticyclotomic-lifting-directions.md). Use the raw idèle characters of the latter article. At split $p$ these have principal-unit components $\log_p,-\log_p$; at inert $p$ use $x\mapsto\log_p x-\log_p(cx)$. Write $\ell_j=\ell(Q_j)$ for the elliptic logarithms and
$$
 w=\ell_2 Q_1-\ell_1 Q_2,\qquad s_i=h_{a_i,K_i'}(T_i,w).
$$
After the fixed scalar normalization of an inert character, these are the actual compact-support pairings of the indicated unrestricted cups with the original strict class. No condition on $T_p\Sha(E)$ is imposed.

For every finite menu of $n$ sources there is a semiabelian variety $G^*/\mathbf Q$ over $E$, a positive integer $D$, and **two rational points** $B_1,B_2\in G^*(\mathbf Q)$ above $DQ_1,DQ_2$. They are fixed for all study primes. Its torus is
$$
 U=\prod_i \operatorname{Res}^{1}_{K_i'/\mathbf Q}\mathbf G_m.
$$
For $p$ outside a finite set depending only on the menu put $v_j=\log_{G^*,p}B_j$. Let $\omega$ be the pullback of the chosen elliptic differential. The single vector
$$
       V_p=\omega(v_2)v_1-\omega(v_1)v_2 \in\operatorname{Lie}U(\mathbf Q_p)       \tag{1}
$$
has $i$th split-character coordinate $D^2s_i$. Dividing that coordinate by $\sqrt{-md_i}$ gives a rationally defined covector for the trace-zero line, since the character differential and the square root both change sign under conjugation. The split-character conventions are fixed once using a common algebraic closure.

For every $\lambda\in\mathbf C_p^\times$, the inverse image of $\lambda\overline{\mathbf Q}$ under the map $(k_i)\mapsto\sum k_i s_i$ from $\mathbf Q^n$ has dimension at most $64$. Its kernel has dimension at most $16$. In particular among any $65$ fixed sources there are two nonzero readings with transcendental ratio at every sufficiently large study prime. They may be chosen from one finite set of pairs independent of $p$. A transcendental ratio persists on replacing individual raw characters by the algebraically rescaled $\mathbf Q_p$-valued characters. The statement concerns the actual Heegner points; rescaling them individually by unspecified $p$-adic Kato periods need not preserve it.

## Two rational points and fixed external corrections

Set $D_i=(T_i)-(-T_i)$, representing $2T_i$. Choose fixed rational degree-zero divisors $D'_j$ representing $Q_j$, with support disjoint from every $D_i$. The modulus $\mathfrak m_i=(T_i)+(-T_i)$ descends to $\mathbf Q$. The generalized Jacobian $J_{\mathfrak m_i}$ is an extension of $E$ by $\operatorname{Res}_{K_i'/\mathbf Q}\mathbf G_m/\mathbf G_m$, identified with the norm-one torus by $x\mapsto x/\bar x$. Its indicated geometric character has residue divisor $D_i$. Take $G^*$ to be the fiber product of these generalized Jacobians over $E$. The images of the $D'_j$ in the generalized Jacobians give two rational points $B^0_j$ in this **same** group. Explicitly, the line bundle $\mathcal O(D'_j)$ has its canonical rational section nonvanishing everywhere on $\mathfrak m_i$; it defines a rational rigidification there. Thus the fiber above $Q_j$ has the indicated rational point irrespective of possible nontrivial elements of $H^1(\mathbf Q,U_i)$. The quotient-to-norm-one morphism $x\mapsto x/\bar x$ identifies the tori as algebraic groups; correction by a norm-one element below uses an actual element of $U_i(\mathbf Q)$. Choose over $K_i'$ an invariant differential $\eta_i^*$ on $J_{\mathfrak m_i}$ whose torus restriction is this $d\log$; subtract its conjugate and divide by two to make it anti-invariant. The Abel pullback is a differential of the third kind with residues $D_i$.

At a good prime with all the fixed divisors having disjoint reductions, the contribution at $p$ to $h(2T_i,Q_j)$ is
$$
                    2\{\eta_i^*(\log B_j^0)-c_{i,p}\ell_j\}.
$$
Indeed both split places contribute the same value since the differential and the idèle character are anti-invariant and $D'_j$ is rational. At an inert place subtraction of the conjugate gives the same factor two. Here $c_{i,p}$ is the entire Coleman–Gross normalizing coefficient for the fixed residue divisor, common to both $j$. Local logs on integral points of the good semiabelian model are compact-group logarithms. Thus changing the branch on a uniformizer has no effect there. Integrality of the points and their models outside a fixed finite set also follows by spreading out the finitely many algebraic divisors and maps. [Besser, Proposition 2.3 and §§3–6](https://arxiv.org/pdf/math/0209006).

At a finite place away from $p$, the local height is the rational intersection number on a regular model with the usual vertical correction times the idèle value of a uniformizer, in the same reciprocity convention. Outside a fixed finite set those intersections all vanish by disjoint reduction. At a conjugation-fixed place the unramified anticyclotomic character is zero. At a split place $\mathfrak l$ choose once a generator $(\xi_{\mathfrak l})=\mathfrak l^h$. For every admissible $p$ outside the fixed set, global principality gives
$$
        a_{i,\mathfrak l}(\varpi_{\mathfrak l})
             =-h^{-1}\log_p(\xi_{\mathfrak l}/\bar\xi_{\mathfrak l}).
$$
This holds with either raw local prescription at $p$, because $\xi_{\mathfrak l}$ is a unit above $p$. All finite-place corrections to $h(2T_i,Q_j)/2$ are therefore rational sums of logs of **fixed norm-one $S$-units**. Take one $D$ clearing all coefficients for the fixed menu and absorb the corrections into $[D]B^0_j$ by multiplying its coordinates by those actual norm-one elements. This gives $B_j\in G^*(\mathbf Q)$ with
$$
       D\, h_{a_i}(T_i,Q_j)=\eta_i^*(\log B_j)-D c_{i,p}\ell_j .
$$
Multiplication by $\ell_2,-\ell_1$ and addition prove (1), since $\omega(v_j)=D\ell_j$ and $\eta_i^*|_{\operatorname{Lie} U}$ is the indicated character. In this order of the two arguments the cancellation occurs separately on each $i$th row. Both lifts remain rational and have the same two original projections for all $i$. In particular the $p$-adic Lie closure of the group generated by $B_1,B_2$ has dimension two at every sufficiently large $p$ when $n\ge17$.

## The determinant when the arguments are in the other order

There is also a fully fixed description of the normalization one would encounter by placing $D'_j$ first. Use the extension $G$ of $E$ by $\mathbf G_m^2$ with extension classes $Q_1,Q_2$, and fixed invariant differentials $\theta_j$ over $\mathbf Q$ as in the seventeen-source theorem. Let $b_i^0\in G(K_i')^-$ be the Abel image of $D_i$. Its projection is $2T_i$. Anti-invariance here is literal: $cD_i=-D_i$ as divisors. Keeping the fixed external norm-one corrections as above gives, upon a common multiplication $D'$ and torus adjustment, fixed $b_i\in G(K_i')^-$ above $2D'T_i$. Write $q_j^\natural$ for the point of the universal vectorial extension $E^\natural$ defined by the fixed differential pair consisting of $D'_j$ and the Abel pullback of $\theta_j$. Use the convention in which this point projects to $Q_j$ and adding a holomorphic differential adds it to the vector subgroup. For the raw character the formula reads
$$
 \begin{split}
 D's_i={}&\ell_2\theta_1(\log b_i)-\ell_1\theta_2(\log b_i)\\
 &-2D'\ell(T_i)\{\ell_2 u(\log q_1^\natural)-\ell_1 u(\log q_2^\natural)\}.
 \end{split}                                                                   \tag{3}
$$
In fact $h(2T_i,Q_j)/2$ is the integral of the third-kind form for $D'_j$ along the divisor $D_i$ plus the fixed toric correction. The multiplicative factor in front of $\ell(T_i)$ records that the projection of $D_i$ is $2T_i$.

Here $u$ is any fixed rational functional on $H^1_{\rm dR}(E)$ taking value $1$ on $\omega$. To verify (3), the Coleman–Gross map on differential pairs is the $p$-adic logarithm of $E^\natural$ with target $H^1_{\rm dR}(E)$. The coefficient subtracted from the third-kind form comes from projecting this logarithm to the holomorphic line along the chosen complement. The resulting linear functional differs from $u$ by a multiple of the quotient map to $\operatorname{Lie}E$, evaluated in the coordinate $\omega$. On the two logarithms of $q_j^\natural$ its difference is therefore $k_p\ell_j$ for the same $k_p$. These two terms cancel in the alternating bracket, giving (3). The bracket itself is independent of $u$ and is an actual alternating de Rham determinant. No algebraicity of the individual splitting coefficients is required. Formula (1) gives the same global height in an order in which no individual splitting coefficient needs to be evaluated. [Coleman, *Vectorial extensions of Jacobians*, §§1, 5](https://www.numdam.org/item/10.5802/aif.1234.pdf); [Besser, *$p$-adic heights and Vologodsky integration*, introduction and §2](https://arxiv.org/pdf/1711.06957).

## A transcendental projective ratio

For any fixed admissible prime, (3) writes every $D's_i$ as $L(\log b_i)$ for one $\mathbf C_p$-linear functional $L$ on $\operatorname{Lie}G$. Its restriction to the two-dimensional torus is $(\ell_2,-\ell_1)$ and is nonzero. The functional may have transcendental coefficients. The independent elliptic projections of the $b_i$ imply that each nonzero integral combination generates a Zariski-dense subgroup of $G$. Indeed the independent extension classes rule out a proper connected subgroup surjecting onto $E$. Seventeen independent rational relations on the $s_i$ would give seventeen algebraic points with independent projections whose logarithms lie in the same plane $L=0$. Applying the zero estimate of the seventeen-source theorem to these combinations shows that the space of relations has dimension at most sixteen.

Suppose that the inverse image of $\lambda\overline{\mathbf Q}$ has dimension at least $65$. After quotienting its kernel and clearing denominators there are $49$ independent combinations $b'_j$ with $L(\log b'_j)=\lambda u_j$, where $u_j$ are algebraic numbers independent over $\mathbf Q$. Replacing $\lambda$ by a nonzero rational multiple incorporates $D'$. Take $H=G\times\mathbf G_a$, of dimension four, with algebraic points $z_j=(b'_j,u_j)$. Their logarithms lie in the three-dimensional hyperplane $L(x)-\lambda y=0$. Every nonzero integral combination of the $z_j$ generates a Zariski-dense subgroup of $H$. Its connected algebraic closure projects onto $G$ by the preceding density argument and onto $\mathbf G_a$ by $u_j$-independence. If the intersection with the additive kernel is all of $\mathbf G_a$, this subgroup is $H$. Otherwise it projects isomorphically to $G$: in characteristic zero the additive group has no nonzero finite subgroup. This would give a nonzero algebraic homomorphism $G\to\mathbf G_a$, impossible since $G$ is semiabelian. This argument also covers disconnected algebraic closures since multiples of the same nontorsion point meet the identity component.

For completeness, place all $z_j$ in a small exponential chart by common multiplication; if necessary make the zero-log torus adjustments from the seventeen-source theorem, which preserve the independent elliptic projections. Compactify $H$ in the product of the equivariant projective bundle for $G$ with $\mathbf P^1$, on which translation preserves numerical degrees. Fix a very ample embedding. The projective height of $\sum k_j z_j$ for $|k_j|\le S$ is $O(1+S^2)$ by the semiabelian height bound there and the $O(1+\log S)$ height of the single additive coordinate. The field of the points is fixed as $S$ grows. Choose
$$
                 8/49<\delta<1/6,\qquad S=\lfloor D_0^\delta\rfloor .
$$
A degree-$D_0$ section vanishing on the entire grid would cut out a proper set of degree $O(D_0)$ on $H$. Intersect with a translate using a grid displacement of side at most $S/16$, avoiding all coincidences between top-dimensional components. Each pair of components forbids at most one displacement, since two would give a Zariski-dense element stabilizing a proper component. The degree at most squares at each intersection by Bézout. After at most three intersections the result is finite. At each step the number of forbidden displacements is $O(D_0^8)=o(S^{49})$, so every required choice exists. The finite set has $O(D_0^8)$ points but contains the half-grid: subtracting any sum of the chosen displacements keeps it in the original box. Take closures of the components meeting $H$ at every step. This proves that evaluation is injective on the restricted sections.

Take $N\asymp D_0^4$ independent degree-$D_0$ monomials and a nonzero square determinant of their evaluations at $N$ grid points. Its absolute logarithmic height in a fixed affine chart is $O(ND_0S^2+N\log N)$. At the distinguished place all samples lie in a strictly smaller disc of the fixed three-dimensional exponential chart. Distinct Taylor monomials in the alternant have total degree $\gg N^{4/3}$, while the Gauss norms of the degree-$D_0$ sections contribute $O(ND_0)$. The negative logarithm of the absolute value of the determinant is therefore $\gg N^{4/3}-O(ND_0)$, exceeding its field-degree times height for large $D_0$ because $\delta<1/6$. The product formula gives the contradiction.

A vanishing original rank-two Kato class would now lead to a contradiction if it forced the projective ratios of these marked readings to be algebraic. The explicit formula for the genuine rank-one classes controls the marked Mordell–Weil direction in the unrestricted global obstruction group. The published Beilinson–Flach comparison gives the rank-one class multiplied by the $p$-adic $L$-function of the original curve; it supplies no such projective implication at the vanishing center. [Bertolini–Darmon–Venerucci, Theorem 4.2 and the definition of the Beilinson–Kato pair](https://www.esaga.uni-due.de/f/massimo.bertolini/publications/BDV-Final.pdf).

