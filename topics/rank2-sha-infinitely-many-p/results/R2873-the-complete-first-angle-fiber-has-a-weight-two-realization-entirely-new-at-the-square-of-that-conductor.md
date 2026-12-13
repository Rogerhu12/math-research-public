# R2873 — The complete first-angle fiber has a weight-two realization entirely new at the square of that conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-first-angle-fiber-has-a-weight-two-realization-entirely-new-at-the-square-of-that-conductor.md)。以下保留全部证明正文。

# The complete first-angle fiber has a weight-two realization entirely new at the square of that conductor

Take the two old weight-one tests $g,e$ on $B,C$ and the [undepleted mixed correlation](../notes/2026-12-13-the-fixed-weight-two-system-at-every-squarefree-conductor-and-the-exact-new-prime-residue-of-an-entire-old-angular-moment.md) $T^d$ on $D_q$ or $D_{qr}$, where
$$
 D_q=\mathbf F_q^\times/\mu_3,\qquad
 D_{qr}=(\mathbf F_q^\times\times\mathbf F_r^\times)/\mu_3^{\rm diag}.
$$
Write these groups additively, with $t_s(\alpha)$ the label of $\alpha/\bar\alpha$ at $s$. Use compatible real origins. Fix a good split $q$ and any algebraic weight $w$ on $D_q$ satisfying
$$
                      w(0)=0,\qquad \sum_{x\in D_q}w(x)=0 .                 \tag{1}
$$
For $y\in D_r$ set
$$
        W=\sum_{x\in D_q}w(x)T^q_x,\qquad
        Z_y(r)=\sum_{\substack{j\in D_{qr}\\ j_r=y}} w(j_q) T^{qr}_j .
$$
Thus $Z_y$ uses **every** lift in a fiber of size $q-1$, with no chosen section. Fix $\alpha\in\mathcal O_K$ prime to $q$ with $t_q(\alpha)=0$. At all good split $r$ away from the old level, $q$ and $N\alpha$, one has
$$
                Z_{t_r(\alpha)}(r)=
                   \sum_\nu k_\nu\big(a_r(f_\nu)-h_r\big),
                   \qquad \sum_\nu k_\nu=3W ,                            \tag{2}
$$
where
$$
 h_r=\big(\psi_B(\mathfrak r)\psi_C(\mathfrak r)
          +\psi_B(\bar{\mathfrak r})\psi_C(\bar{\mathfrak r})\big)/r .
$$
Every weight-two cuspidal system in (2) has **exact** conductor exponent two at $q$, with central character unramified there. Away from $q$ the level is bounded in terms of the old data and $\alpha$. For $\alpha=1$ this bound is independent of $q$ and $w$. For odd $w$ the underlying vectors additionally have sign minus for the local interchange of the two ordered lines. The newness assertion holds in characteristic zero before any reduction at a study prime.

## Both traces vanish on the actual weighted form

Expand the old evaluations as in [the fixed-slope product](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). For the $r$ line the partner on the other base is given by the real identification followed by $u\alpha$ for $u\in\mu_6/\{\pm1\}$. For the $q$ lines the two choices are now independent. For each old pair of maps and each $u$, take their common source with all the old markings, including the fixed kernel for $u\alpha$, and mark an ordered basis of its $q$-torsion starting with the two split CM axes at the evaluation point. Parameterize the other lines by $x\in\mathbf F_q^\times$, using the same ratio convention on both sides. Write $G_x$ and $E_y$ for the two pulled-back weight-one sections after the respective additional line quotients, including the fixed old differential factors. These are holomorphic on the enlarged modular curve, and $G_x$ is cuspidal. The lines on the second side are transported by the second map. Its factor $u\alpha$ acts on the split ratio by a class trivial in $D_q$, so the correct weighted form for this pair is
$$
                    F_w=\frac1q\sum_{x,y\in\mathbf F_q^\times}
                                w([y/x])\,G_x E_y .                       \tag{3}
$$
The two $1/q$ Hecke normalizations and the correlation factor $q$ account for the prefactor. At a varying source the symbols $0,\infty$ mean the two ordered marked lines. No CM endomorphisms on that variable source are required: the fixed kernels and levels define the old degeneracy maps, and the $q$ lines transport through them by coprimality.

Changing the marked basis acts simultaneously on the two line parameters. Extend the coefficient function in (3) by zero if either argument is an axis. It is invariant under the split diagonal subgroup, and swapping the axes sends $w([y/x])$ to $w([x/y])$. Trace first to the Borel preserving infinity. On the coefficient function this sums over simultaneous translations by all $a\in\mathbf F_q$. A pair involving infinity contributes zero. A finite diagonal pair gives zero since $w(0)=0$. For distinct finite $x,y$,
$$
          a\longmapsto (y+a)/(x+a)
$$
is a bijection from $\mathbf F_q\setminus\{-x,-y\}$ onto $\mathbf F_q^\times\setminus\{1\}$. The sum is $3\sum w-w(0)=0$. Inverting both arguments yields the identical result for the opposite Borel. These are integral coefficient identities with no division by $q-1$ or $q+1$. In particular no independence of the various products of sections is needed.

For the level interpretation put $H$ equal to the inverse image of the split diagonal in $\mathrm{GL}_2(\mathbf Z_q)$. Its elements have both off-diagonal entries in $q\mathbf Z_q$. Conjugating by $\operatorname{diag}(q,1)$, in the convention $g^{-1}Hg$, gives $K_0(q^2)$. The two larger inverse images of the Borels become the stabilizers of the two adjacent edges containing the middle vertex of this length-two segment. Their invariant spaces give precisely the two degeneracy images from exponent one. Equivalently one is $K_0(q)$ and the other its neighbor obtained by conjugating along the segment. By Petersson adjunction the two vanishing traces place (3) in the orthogonal complement of their sum. The old subspace from any smaller conductor exponent is contained in that sum. This proves exact newness, and the central units act trivially at $q$. The sign under interchange follows already on the coefficient function.

## The value, the two horizontal terms and the factor three

Take the same finite linear combination of evaluations of (3) at the marked old points, summing over the three $u$. With the $r$ line absent the $q$ partners on the second base run over all descending lines, and relabeling them by $u\alpha$ leaves their difference weight unchanged. The output for each $u$, after the old maps are summed, is exactly $W$. In this assertion the fixed differential constants compare the pulled-back differential to the original marked one, just as in the one-prime product. This gives $3W$ before any $r$ correspondence.

Taking all $r$ lines applies the good weight-two Hecke operator to these same forms. Restricting to the descending ones gives precisely $Z_{t_r(\alpha)}(r)$, since for each first $r$ line the three partners at that $D_r$ label exhaust the choices, with no restriction left on the $q$ lines. In particular this counts a given pair of line tuples once, including all three lifts from $D_q\times D_r$ in the diagonal-unit group. For either horizontal $r$ line the two old tests acquire their horizontal CM factors, and both $q$ line coordinates undergo the same projective translation up to a unit ratio. The difference label is unchanged. By the horizontal calculation of the squarefree correlation, the total subtracted is $3h_r W$. Diagonalizing the good Hecke action on the new subspace proves (2), including the sum of constants by evaluation of the identity operator.

In particular for $W\ne0$ and fixed $q,\alpha,w$, the result is nonzero at every sufficiently large good split $r$. More precisely
$$
                      r Z_{t_r(\alpha)}(r)\equiv -3r h_r W\bmod r          \tag{4}
$$
at both primes of $K$ over $r$, or at every place above them after adjoining the fixed data. The eigenvalues are algebraic integers, all fixed denominators may be excluded, and $r h_r$ is a unit there. This statement concerns the new conductor places.

## A nonzero new part with the genuine logarithm weight modulo the order

For any odd prime power $m=p^a\mid q-1$ with $p>3$, take the centered integer lift of the order-$m$ discrete log on $D_q$. It satisfies (1) and is odd. More generally any integral lift satisfying (1) has the following exact calibration. Modulo $m$ the value $W$ is the true first coefficient of the one-prime correlation. If $m\mid r-1$, then with an order-$m$ coordinate $\ell_r$,
$$
                       \sum_{y\in D_r}\ell_r(y)Z_y(r)
                           =\sum_{j\in D_{qr}}\ell_q(j_q)\ell_r(j_r)
                                                   T^{qr}_j\pmod m .       \tag{5}
$$
For each $y$ one can use an $\alpha$ lifting $y$ with $t_q(\alpha)=0$ by split Chinese remaindering. In (2) the entire term $-3h_rW$ is independent of the chosen lift and cancels in (5) with centered $\ell_r$. Every remaining term is new at $q^2$. The levels away from $q$ here may vary with $y,r$. Formula (5) is an identity on the integral actual evaluations, without assuming the individual eigenprojections are integral at $p$. For regular primes and $r$ as in [the joint law](../notes/2026-12-13-every-regular-first-conductor-tests-the-whole-primary-with-one-additional-involution-prime-and-the-exact-joint-law-of-the-two-coefficients.md), (5) together with $W$ therefore gives the original two-coefficient ideal.

There is also a lift with a nonzero characteristic-zero new contribution at **each** [retained short pair](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md) and either chosen study place. In fact one can ensure $\nu_p(W)\le1$ while keeping (1) and the precise logarithm reduction. Project $T^q$ to $C_p$ and denote the resulting entries by $T_i$. Its residual augmentation order is between one and $3(p-1)/8$, so two entries with distinct nonzero indices $i,j$ must differ by a unit. Otherwise zero augmentation would make the entry at zero agree with the others as well, giving a constant array of order at least $p-1$. If the centered lift has valuation greater than one for $W$, add to it the pullback of
$$
                           p({\bf 1}_i-{\bf 1}_j).
$$
This changes $W$ by $p(T_i-T_j)$, preserves both conditions in (1), and works whether or not the initial sum was zero. The corrected weight need not be odd. In all cases (2) now has nonzero coefficient sum with at most one digit lost. By (4) even the identity fiber of this entire weighted first-angle sum has an actual pole at every sufficiently large comparison conductor.

Only the first digit of $W$ here is intrinsic at the short order. The trace cancellation constrains the full second weighted sum to new systems but does not establish its nonvanishing at the study prime.
