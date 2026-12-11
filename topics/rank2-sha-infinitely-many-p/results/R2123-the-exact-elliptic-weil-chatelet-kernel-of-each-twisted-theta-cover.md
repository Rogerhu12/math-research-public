# R2123 — The exact elliptic Weil–Châtelet kernel of each twisted theta cover

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-elliptic-weil-chatelet-kernel-of-each-twisted-theta-cover.md)。以下保留全部证明正文。

# The exact elliptic Weil–Châtelet kernel of each twisted theta cover

Let $K=\mathbf Q(\sqrt{-3})$, $E=E_{225}$, $C=E_{1/225}$, $n=p^m$ with $p>5$, and let $F$ be a number field containing $L_m$ and unramified at the old place five over $K$, in the notation of [the horizontal Brauer construction](../notes/2026-12-11-the-horizontal-brauer-pullback-of-a-strict-class-and-the-minimal-cyclic-cover-which-principalizes-its-original-cm-component.md). Use its symmetric smooth genus-two curve $H$ in the graph quotient of $E\times C$. At split $p$ use its directed cyclic intermediate cover $W\to H$ with deck group $G$ of order $n$; at inert $p$ use its complete cover $W=V$ of deck group $G$ of type $(n,n)$. The groups here are geometric deck groups with arithmetic action, which need not be constant over $F$. Write $D$ for the ambient abelian surface of $W$ (the cyclic intermediate quotient or $E\times C$, respectively). Let $x\in H^1(F,G)$ and write $W_x\subset D_x$ for the twist by deck translations; $D_x$ is a torsor under $D$. The directed map $h_0:D\to C$ is induced by $[\bar\pi^m]\operatorname{pr}_C$ at the split prime with target orientation $\pi$, and by $\operatorname{pr}_C$ at the inert prime. Write $\beta=(h_0|G)_*x\in H^1(F,C)[n]$. At an ordinary prime it is the desired Weil–Châtelet class multiplied by the unit $\bar\pi^m$ on its orientation. Put $\mathcal O_K=\mathbf Z[\omega]$.

**Theorem.** For every $x$ there is an equality of actual subgroups
$$
 \ker\bigl(H^1(F,C)[p^\infty]\longrightarrow H^1(F(W_x),C)\bigr)
                      =\mathcal O_K\,\beta.                         \tag{1}
$$
The equality is integral and allows arbitrary maps from the curve to elliptic torsors. It imposes no solubility condition. If the translation image of $x$ over $F(G)$ is all of $G$, every morphism over $F$ from $W_x$ to any $C$-torsor factors through a morphism from $D_x$ to that torsor. In this case (1) holds on the whole Weil–Châtelet group as well.

## A character calculation on the actual twist

Take $M=F(G)$. The restriction of a cocycle for $x$ to $G_M$ is a homomorphism into $G$; let $B$ be its image. This is an arithmetic-stable subgroup. The action on the deck module is abelian by the CM description, and an element $s$ of the inertia at five acts through an old cubic scalar with $s-1$ invertible. These assertions apply to quotients by $B$: in fact the inverse of $s-1$ is a polynomial in $s$ up to a denominator dividing three. The image of $x$ in $H^1(F,G/B)$ factors by inflation from $\operatorname{Gal}(M/F)$. Since this group is abelian, its $H^1$ on $G/B$ vanishes by the central element $s$ (compare the evaluations of a cocycle at $st$ and $ts$). Consequently one may choose a representative $z:G_F\to G$ taking values entirely in $B$.

Choose an auxiliary prime $\ell\equiv1\pmod n$ inert in $K$, possible by Dirichlet and $p>5$. For $G$ commutative every character $\chi$ of $G$ takes values in $\mathbf Q_\ell$. The $G$-invariant part of geometric $H^1(W,\mathbf Q_\ell)$ is $H^1(H,\mathbf Q_\ell)$ and has dimension four. Every other character space $T_\chi$ has dimension **two**. For example embed the coefficient geometry in $\mathbf C$ and use a cellular complex of the unramified connected regular cover. Its virtual cochain representation is $(2-2g(H))\mathbf Q_\ell[G]$, while $H^0,H^2$ are both trivial representations. Comparison with étale cohomology gives the claimed multiplicities.

Inversion $j=[-1]$ on $D$ is defined over $F$. It preserves $W$: the homomorphism $D\to J$ carrying $W$ to its theta curve commutes with inversion and the theta divisor is symmetric. It acts on deck translations by $b\mapsto-b$. Thus $j^*$ interchanges $T_\chi$ and $T_{\chi^{-1}}$. Cup product $\langle\ ,\ \rangle$ on the curve is perfect alternating with values in $\mathbf Q_\ell(-1)$; the only character space pairing nontrivially with $T_\chi$ is $T_{\chi^{-1}}$. The form $\langle v,j^*w\rangle$ on $T_\chi$ is nondegenerate. It is alternating since $j^*$ is an isometry and squares to one, hence
$$
  \langle w,j^*v\rangle=-\langle j^*v,w\rangle=-\langle v,j^*w\rangle.
$$
This argument uses $j$ on the untwisted cover, where it is an actual arithmetic involution. Therefore $\det T_\chi=\mathbf Q_\ell(-1)$ on $G_M$ for $\chi\ne1$.

The $G_M$-representation $H^1(C_{\bar F},\mathbf Q_\ell)$ is irreducible over $\mathbf Q_\ell$. Indeed take a rational prime $q$ of good reduction splitting completely in the normal closure of $M/\mathbf Q$ and different from $\ell$. It splits in $K$. The ordinary CM Frobenius of $C$ belongs to $\mathcal O_K$ with norm $q$ and is nonrational; its characteristic polynomial remains irreducible over $\mathbf Q_\ell$ as $\ell$ is inert. The same applies to dual Frobenius conventions. In particular its determinant as a representation is $\mathbf Q_\ell(-1)$.

On $G_M$ the character space of $W_x$ is $T_\chi$ twisted by $\chi(z)$ or its inverse, according to the identification of the twist. If an $F$-homomorphism $h:\operatorname{Jac}(W_x)\to C$ has nonzero cohomological projection onto this space, irreducibility of the source $H^1(C)$ of $h^*$ makes the projection an isomorphism onto the two-dimensional space. Comparing determinants forces $\chi(z)^2=1$ on $G_M$. As $G$ has odd order, $\chi|_B=1$. Thus the whole image of $h^*$ is $B$-invariant. Faithfulness of the Tate module on homomorphisms gives
$$
              h\circ (t_b)_*=h\quad\text{on the geometric Jacobian}
                    \qquad(b\in B).                                  \tag{2}
$$
This argument applies even when $B$ is a proper nonzero subgroup. Since the chosen descent cocycle has values in $B$, equation (2) also shows that the very same geometric homomorphism $h$ is defined over $F$ on the untwisted Jacobian.

## The arithmetic kernel and the connected quotient

Choose a geometric map $f:W_{\bar F}\to C_{\bar F}$ inducing $h$ on Jacobians. From (2) each difference $f(w+b)-f(w)$ is constant in $w$, because it induces zero on Jacobians. The constants define a homomorphism $\phi_h:B\to C[\exp B]$. It is $F$-equivariant: $h$ is defined over $F$ and any two choices of $f$ differ by translation. The untwisted cover has a point over $F(\sqrt[3]{15})$, of degree dividing three. Indeed the six Weierstrass points on the symmetric theta divisor are rational there and their unique two-torsion lifts lie on the corresponding untwisted covers. Hence $[\operatorname{Pic}^1 W]$ is killed by three. The change of descent by $z$ gives
$$
 h_*[\operatorname{Pic}^1 W_x]
       = h_*[\operatorname{Pic}^1 W]\ \mathbin{\pm}\ (\phi_h)_*[z].
                                                                    \tag{3}
$$
This follows by transporting $f$ under descent: precomposition by $t_{z(g)}$ changes its value by the constant $\phi_h(z(g))$. The simultaneous sign has no effect on the subgroup computed here.

The restriction $i=h_0|G$ identifies $G$ with $C[\pi^m]$ at split $p$ and with $C[n]$ at inert $p$. In the split case $B$ is the unique subgroup of its order $p^e$ in that cyclic module. On $C[p^e]$ the two CM coordinates have distinct old cubic eigenvalues at five; their difference is a unit since $p>5$. Every equivariant map $B\to C[p^e]$ therefore takes values in the prescribed coordinate. It is a scalar multiple of $i|_B$. In the inert case $i(B)$ is stable under an old primitive cube root, so it is an ideal submodule of the free rank-one $\mathcal O_{K,p}/p^m$-module $C[n]$. If its exponent is $p^e$, it equals $C[p^e]$. A map commuting with the old cubic action commutes with all of $\mathcal O_{K,p}/p^e$ and thus is multiplication by a scalar there. Such scalars lift to $\mathcal O_K$, as do the ordinary scalars above. With $B=0$ the assertion is immediate. In all cases $(\phi_h)_*[z]$ belongs to $\mathcal O_K\beta$.

A $C$-torsor trivialized by $F(W_x)$ admits a rational map from the curve, which extends by properness. By the Albanese property its class is $h_*[\operatorname{Pic}^1 W_x]$ for an $F$-homomorphism of Jacobians as above. If this class is $p$-primary, its prime-to-$p$ contribution in (3) is zero. This proves one inclusion in (1). The map $W_x\subset D_x\to (h_0)_*D_x$ realizes $\beta$, and composing with endomorphisms of $C$ gives all its multiples. This proves the other inclusion.

When $B=G$, the invariant subspace has dimension four and equals the pullback from $D$: the untwisted $D\to J$ is an isogeny and $H$ realizes its genus-two Jacobian $J$. The map $\operatorname{Jac}(W_x)\to D$ is surjective with connected kernel. Over $\mathbf C$ the smooth ample divisor $W\subset D$ surjects on fundamental groups by the Lefschetz hyperplane theorem for smooth ample divisors, hence it surjects on integral first homology. Surjectivity on the lattice gives both assertions, and translation twists preserve the geometric calculation. By (2) $h$ kills the connected kernel, since its cohomological pullback lands in the invariant subspace. Every $h$ consequently factors integrally through $D$, and the induced factor is defined over $F$ by uniqueness. For a map to a torsor the same applies after a geometric translation, which then descends with the map. All kernel classes now arise from the $p$-power torsor $D_x$, giving the full-group version of (1).

## Allowing every genus-two base and every cover with the same deck module

Fix $F,p,m$ and the geometric deck module $G$ with its **given** arithmetic action and its chosen equivariant embedding $i:G\hookrightarrow C[n]$ as above. Let $H'$ be any smooth geometrically connected projective genus-two curve over $F$. Consider any geometrically connected finite étale $G$-torsor $Y\to H'$ with this marked deck module. Among its translation twists by $H^1(F,G)$ there is a unique marked twist $Y^0$ on which the hyperelliptic involution of $H'$ has an $F$-rational lift. Uniqueness here is up to isomorphism preserving the cover and its deck marking; the lift itself need not be unique.

Indeed the hyperelliptic involution $\iota$ induces inversion on the geometric Jacobian (the degree-two fibers $P+\iota P$ form one linear equivalence class). Hence it acts by $-1$ on the geometrically abelian fundamental group. Every subgroup defining an abelian étale cover is therefore preserved, so $\iota$ has a geometric lift $j$. Conjugation by $j$ inverts $G$, and $j^2$ belongs to $G$ and commutes with $j$. As $G$ has odd order, this gives $j^2=1$. The other lifts are $t_bj$. Write $\sigma j\sigma^{-1}=t_{c(\sigma)}j$ for the original descent action. The group law gives $c(\sigma\tau)=c(\sigma)+\sigma c(\tau)$, and replacing $j$ by $t_bj$ adds the coboundary $\sigma b-b$. Twisting the descent by the cocycle $z$ changes the discrepancy to $c+2z$, since $j$ inverts translations. The obstruction vanishes in exactly one translation-twist class, $[z]=-[c]/2$. The twist set here really is $H^1(F,G)$: the automorphisms over the geometric base preserving the marking are precisely deck translations. On $Y^0$ any rational lift has exactly one geometric fixed point above each of the six Weierstrass points: on that fiber the equation is $2b=d$ in a torsor coordinate. Their sum is an $F$-rational zero-cycle of degree six. In particular $[\operatorname{Pic}^1Y^0]$ is killed by six.

Now write $Y$ as the twist of $Y^0$ by $x_Y\in H^1(F,G)$, and put $\beta_Y=i_*x_Y$ in $H^1(F,C)[n]$. The dimension and determinant argument above applies to $Y^0$ with its rational $j$; it uses only an unramified abelian cover of a genus-two base, not an embedding in an abelian surface. The adjustment of $x_Y$ to a cocycle in its translation image $B$, and the classification of $B\to C[\exp B]$, use only the prescribed arithmetic deck module. Formula (3) therefore gives
$
 \ker\bigl(H^1(F,C)[p^\infty]\to H^1(F(Y),C)\bigr)
                      \subseteq\mathcal O_K\beta_Y.                  \tag{5}
$
The neutral term here is killed by six, prime to $p$. The containment allows arbitrary changes of the genus-two base and of the geometric étale cover. For the theta covers the ambient map supplies the reverse inclusion in (1).

## The exact number of curves needed for the high layers

For a product of finitely many such twists over the same $F$ (with independent function-field variables), the $p$-primary kernel is exactly the sum of their individual groups $\mathcal O_K\beta_i$. Indeed the Albanese of a product is the product of the Albanese varieties, with Albanese torsor the product of the respective torsors. A rational map from the smooth product to an elliptic torsor extends by the extension theorem for abelian varieties after geometric translation. Thus its class is a sum of images as in (3); their contributions of order dividing three disappear from its $p$-primary component. The reverse inclusion follows by projection. The same statement for the directed union of such independent product fields follows by finite presentation.

In particular use the actual strict images of [the norm and capitulation calculation](../notes/2026-12-11-universal-norms-and-capitulation-in-the-actual-finite-moving-eigenspaces.md) at $F=L_m$. With its conventions put $j_m=m-b_m+\lfloor\sqrt m\rfloor$, $T_m=p^{j_m}Z_m$. For all sufficiently large $m$ at each fixed $p$, the least number of geometrically connected unramified covers of arbitrary genus-two bases, with the prescribed directed arithmetic deck module at this depth, whose product function field annihilates all of $T_m$ is exactly
$$
               \operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
                                                                    \tag{4}
$$
The empty product means $F$. Indeed (3) and (7) of the norm calculation show respectively that $T_m/pT_m$ has this residue-field dimension and that every class in $T_m$ is represented by an original strict class at thickness $p^m$. Thus minimal module generators lift to admissible curve twists. At split $p$ the scalar unit in $h_0$ can be absorbed into a generator. Conversely the subgroup of the oriented Weil–Châtelet group killed by a product of $t$ such arbitrary covers is contained in the span of $t$ elements over the coefficient DVR modulo a power of $p$, by (5) and the product Albanese calculation (the neutral terms now have order dividing six). Every submodule of a finite module generated by $t$ elements over a DVR is generated by at most $t$ elements, by taking its inverse image in the free module of rank $t$. This proves the matching lower bound even when the individual twisting classes are allowed to range outside $T_m$. No estimate for the right side at infinitely many $p$ follows from the individual-curve calculation.
