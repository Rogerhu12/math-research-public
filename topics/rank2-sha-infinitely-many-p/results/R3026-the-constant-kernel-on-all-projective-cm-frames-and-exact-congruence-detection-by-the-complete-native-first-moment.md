# R3026 — The constant kernel on all projective CM frames and exact congruence detection by the complete native first moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-constant-kernel-on-all-projective-cm-frames-and-exact-congruence-detection-by-the-complete-native-first-moment.md)。以下保留全部证明正文。

# The constant kernel on all projective CM frames and exact congruence detection by the complete native first moment

Use the actual $E_{225}$, split study prime $p$, depth $N=p^b$, projective CM field $L_b$, and common old trace of the [full-level isogeny-map and affine-frame theorem](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md). We only need its ordinary strong split ray, with no additional condition on $a_p^2$. Write
$$
  \mathcal P_b=\mathbb P^1(\mathbf Z/p^b),\quad
  G_b=\operatorname{SL}_2(\mathbf Z/p^b),\quad
  B_w(g)=\sum_{\ell\in\mathcal P_b}w_\ell P_b[g\ell].
$$
The same original CM center is used for all $g$. The points $P_b[\ell]$ are the fixed-old traced images on the fixed elliptic curve $A$, including their stabilizer multiplicities when the line has a larger stabilizer.

At every $b$ the integral map
$$
 \mathbf Z_p^{\mathcal P_b}/\mathbf Z_p\mathbf1
       \longrightarrow\prod_{g\in G_b} A(L_b)\otimes\mathbf Z_p,\qquad
 w\longmapsto\big(B_w(g)-B_w(1)\big)_g                                \tag{1}
$$
is a saturated injection. For every integral list of weights on all the projective lines, put
$$
 d_w=\min\left(b,\min_{\ell,\ell'}v_p(w_\ell-w_{\ell'})\right),
 \qquad v_p(0)=+\infty.
$$
The maximum over frames of the order of $B_w(g)-B_w(1)$ modulo $p^b$ is exactly $p^{b-d_w}$, also in $A(K^{\rm ab})/p^b$. This includes weights with nonzero support on every first-direction fiber. The affine theorem gave an injection on the complement of each one of those fibers.

There is a consequence using only the complete native first moment itself. In homogeneous coordinates $[x:y]$ let its weight $w(\ell)$ modulo $N$ be $y/x$ when both coordinates are units and zero otherwise. These are precisely the first integer weights on the actual slopes $t=x/y$, since the raw vertex at $t$ was indexed by $\sigma_t$ and its coefficient by $t^{-1}$. Put $W_b(g)=B_w(g)\bmod p^b$. For $h\in G_b$, let $s(h)$ be its largest scalar congruence depth, with $s=0$ if its reduction is nonscalar and $s=b$ if it is scalar modulo $p^b$. Then
$$
 \max_{g\in G_b}\operatorname{ord}\big(W_b(gh)-W_b(g)\big)=p^{b-s(h)} .
                                                                        \tag{2}
$$
The same maximum is attained among the differences of these increments from the increment at the identity frame. Thus at every precision the full table of actual first moments distinguishes exactly the projective congruence of a change of frame. The statement applies to a fixed relative change $h$, allowing the testing frame $g$ to vary.

## A kernel on projective lines

Reduce (1) modulo $p$, initially before quotienting by $\mathbf1$, and call the kernel $D$. Equivalently $D$ consists of the weights which give a constant function of the frame. It is stable under $G_b$, and contains $\mathbf1$. For every $u\in\mathcal P_1$ write $C_u$ for its fiber in $\mathcal P_b$. Restriction
$$
                           D\longrightarrow\mathbf F_p^{C_u}
$$
is injective. Indeed a vector with zero restriction is supported on the complementary affine chart and lies in the kernel of that chart's evaluation, which is zero by the affine-frame theorem. There is such a chart for each $u$.

We claim that $D$ is inflated from level one. More generally consider a stable subspace in the permutation module at level $i\ge2$ with the same injectivity on each first-direction fiber. The element $1+p^{i-1}E_{12}$ acts trivially on every point over $[1:0]\bmod p$: for $[x:y]$ there one has $p\mid y$, so adding $p^{i-1}y$ to $x$ does not change the column. For a vector in the subspace the difference under this group element vanishes on that fiber, hence is zero everywhere. Every conjugate acts trivially by stability. These conjugates generate the last congruence kernel. Indeed the latter is the additive group of trace-zero matrices modulo $p$ via $1+p^{i-1}M$. The conjugates span it: they include nonzero multiples of $E_{12}$ and $E_{21}$, and conjugating $E_{21}$ by $1+E_{12}$ supplies the diagonal trace-zero direction. The reduction of the special linear group between levels is surjective by elementary-matrix generation.

The last congruence kernel acts transitively on each fiber from level $i$ to $i-1$. On an affine chart this follows from translations by $p^{i-1}\mathbf Z/p^i$, and all lines are covered after conjugation. Thus invariance under the last kernel makes our subspace a space of functions pulled back from level $i-1$, without averaging or division by $p$. The pulled-back coefficients still inject on restriction to every first-direction fiber. Induction proves the claim about $D$.

For $b\ge2$ the evaluation of a first-direction fiber sum at $u$ modulo constants and modulo $p$ is $a_p^{b-1}$ times the first-level evaluation at $u$. Indeed the tree recursion in the full-level theorem gives $a_p^{b-2}(a_p P_1[u]-P_0)$, and the old center $P_0$ is frame-independent. Recall that the first-level evaluation on the augmentation subspace is injective even after passing to functions modulo constants: the subspace is the irreducible Steinberg representation and its seventh-moment evaluation differs on two determinant-one frames. The constant line gives a constant frame function. Since $p+1$ and $a_p$ are units, the kernel of this first-level evaluation is precisely the constant line. This proves $D=\mathbf F_p\mathbf1$ at every depth, including $b=1$.

The full sum of the points is frame-independent integrally, since a frame permutes all labels. The primitive vector $\mathbf1$ generates a direct summand in the coefficient lattice. The independent reduced columns on the quotient lift to part of a basis in the free ambient point lattice; there is no $p$-torsion on $A(L_b)$. This proves (1). The content of a weight modulo constants is the ideal generated by its coordinate differences: subtract any one coordinate from all entries. The order formula follows, including the maximal abelian version by the point-quotient injection of the [original numerator theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md).

## The only possible geometric index

The full projective calculation also gives the exact remaining index in geometric Hom without the extra condition on $a_p^2$ in the full-level theorem. Write $F_0$ for the pullback of the old elliptic homomorphism and $F_{\ell,b}$ for the isogeny homomorphisms. For the sphere of radius $b$ put
$
       C_0=1,\quad C_1=a_p,\quad C_2=a_p^2-p-1,\qquad
       C_j=a_p C_{j-1}-p C_{j-2}\quad(j\ge3).
$
The adjacency recursion gives $\sum_{\ell\in\mathcal P_b}F_{\ell,b}=C_b F_0$. Choose any one line $\ell_0$. The family consisting of $F_0$ together with $F_{\ell,b}$ for all $\ell\ne\ell_0$ is saturated independent at $p$. Indeed in a dependence modulo $p$ its CM frame differences kill $F_0$, and (1) forces the other coefficients, with coefficient zero assigned to $\ell_0$, all to be zero. Frame differences of a geometrically divisible map are divisible in the actual abelian point group, as checked by descent of the unique divided homomorphism in the full-level theorem. Now $F_0$ itself is primitive by its fixed old primitivity and the absence of an abelian $p$-quotient in the geometric deck group.

It follows by replacing the remaining column by $C_b F_0$ that the only possible nonunit elementary divisor of the geometric isogeny lattice in its saturation is the $p$-part of $C_b$. At large ordinary $p$ it equals one, except that $a_p=\pm1$ and $b\ge2$ give exactly $p$ if these values are allowed by the chosen ray. In fact modulo $p$ one has $C_b\equiv a_p^{b-2}(a_p^2-1)$ for $b\ge2$, and Hasse's inequality gives $a_p=\pm1$ when this vanishes for large $p$. In that case $C_2=-p$ and $C_3=-2p a_p$. The recurrence shows inductively that $C_j/p$ remains a unit for every $j\ge3$: for $j\ge4$ its reduction is $a_p(C_{j-1}/p)$. This also proves $C_b\ne0$ in every case considered. The full-frame difference calculation in (1) is unaffected by a possible index on this constant direction.

## The exact first-moment stabilizer

Take the difference weight $w'(\ell)=w(h^{-1}\ell)-w(\ell)$. Then $B_{w'}(g)=W_b(gh)-W_b(g)$ modulo $p^b$ by reindexing. We determine the content of $w'$ modulo constants. Scalar depth is unchanged by taking inverses.

First consider a nonscalar change modulo $p$. On $\mathcal P_1$ in the coordinate $v=y/x$ the weight is the identity $v$ on the entire affine line and has value zero at infinity. If $w(h^{-1}\ell)-w(\ell)$ were constant, the fractional linear action on $v$ would coincide with an affine translation $v\mapsto v+c$ away from its pole. There are more than two such finite arguments for the primes considered, so clearing the linear denominator proves equality of the fractional linear transformations. It fixes infinity, and evaluation of the weight difference there forces $c=0$. The transformation would be projectively scalar. This proves content zero in the nonscalar case.

If $1\le s<b$, write $h^{-1}=u(I+p^sM)$ modulo $p^{s+1}$ with $u$ a unit and $M=(m_{ij})$ nonscalar over $\mathbf F_p$. Stabilization of labels modulo $p^s$ gives $w'\equiv0\bmod p^s$: on the two nonunit coordinate neighborhoods both weights are zero, and on unit coordinates the ratio is unchanged to that precision. On the unit directions the next digit is
$$
          w'/p^s \equiv m_{21}+(m_{22}-m_{11})v-m_{12}v^2\pmod p .
$$
On the nonunit neighborhoods the next digit is zero. If this digit were constant over all projective labels, that constant would be zero and the quadratic polynomial would vanish at every $v\in\mathbf F_p^\times$. This would make $M$ scalar. The depth of the weight modulo constants is therefore exactly $s$. If $s=b$ the weight difference itself vanishes modulo $p^b$. This completes the calculation.

Apply (1) to $w'$ to obtain the asserted maximum for the differences of increments. The increments themselves are all divisible by $p^s$ and at least one of any two whose difference has order $p^{b-s}$ must have that order. This proves (2). Saturation over $K^{\rm ab}$ again preserves the orders.

The injection uses the arithmetic evaluation across the full frame orbit, including frames beyond the CM normalizer. Formula (2) gives no lower bound on the single value $W_b(1)$ of the original reciprocal CM marking.
