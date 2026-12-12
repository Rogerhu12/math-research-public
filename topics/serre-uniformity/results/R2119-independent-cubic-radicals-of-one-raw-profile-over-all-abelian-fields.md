# Many independent cubic radicals of one unmodified profile even over all abelian fields

Keep the three unmodified $R_i$ and the good profiles of [the companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md), and put
$$
 L=K\mathbf Q(E[2],\omega),\quad \omega=\zeta_3,\quad
 z_i=\frac{R_i^3}{\prod_j R_j},\qquad
 W(x)=\omega^2\frac{x-\omega}{x-\omega^2}.
$$
Let $M$ be any fixed number field.

**Theorem (proved).** For any fixed list of distinct positive integers $d_1,\ldots,d_m$ and any label $i$, the $m$ values
$$
                              W(z_i^{d_j})
$$
are independent modulo cubes in $LM\mathbf Q^{\rm ab}$ for all sufficiently large exceptional $p$ and **each** retained profile. Thus even one such profile gives degree $3^m$ over this compositum. At every true pole the radicals are already locally split over $L$. Their global degree remains $3^m$ even if we replace the abelian enlargement by any Galois extension of $LM$, normal over $\mathbf Q$, whose group over $LM$ is central in its full Galois group (take $M$ Galois in this version).

## 1. The other ordered triple

By [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) the elements $Y_i=X_{ij}X_{ik}$ for $\{i,j,k\}=\{1,2,3\}$ satisfy
$$
                Y_i^{16}=z_i,\qquad gY_i=Y_{gi}^{\varepsilon(g)}.
$$
They belong to $L$. Their heights tend uniformly to infinity. Indeed $z_i\ne z_j$ and $\prod z_i=1$. Their heights are equal by transitivity and inversion. Also $(z_i/z_j)=(R_i/R_j)^3$, so $2h(z_i)\ge3h(R_i/R_j)\gg H/\sqrt p$ by the same theorem. None is a root of unity for large $p$. Thus all six values $Y_i^{\pm1}$ are distinct: equality of two $z_i$ is excluded, and two being reciprocal would make the third equal to one. The stabilizer of $Y_i$ on $K\mathbf Q(E[2])$ has order at most two, since it must have positive sign and fix the label. Enlarge $M$ to a fixed Galois field containing $\omega$. Then $[M(Y_i):M]\le6$ and $[LM:M(Y_i)]\le2$.

## 2. A fixed list of powers

Given a nonzero exponent vector $(e_j)\in\{0,1,2\}^m$, put $D=\max\{d_j:e_j\ne0\}$. In the function
$$
                      B(x)=\prod_j W(x^{16d_j})^{e_j}
$$
at least $32$ distinct geometric points have order prime to three. If $D=1$ use the sixteen simple zeros and sixteen simple poles before raising to $e_j$. For $D>1$ use all primitive $48D$-th roots of unity. They map under the $16D$-th power to primitive cube roots, and cannot map to either of them under a smaller positive exponent $16d_j$. Moreover $\varphi(48D)\ge32$ since $\varphi(48)=16$ and multiplication of $48$ by any prime increases its totient by a factor of at least two.

If $B(Y_i)$ were a cube in $LM$, it would be one already in $M(Y_i)$ by the norm. This gives a point of degree at most six on the smooth model of $y^3=B(x)$, with distinct conjugate $x$-coordinates. This cover is geometrically integral of genus at least $30$ by the displayed branch count. The [low-degree lemma](R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md) with $d=6$ excludes unbounded heights for such points. We may avoid the finitely many branch or exceptional fibres by §1. The exponent vectors form a fixed finite set, so the exclusions hold simultaneously.

## 3. Central enlargement

Write $B_i=B(Y_i)$, and let $\eta$ be the sign of the action on $\omega$. We have
$$
                         gB_i=B_{gi}^{\eta(g)\varepsilon(g)},
$$
since replacing $\omega$ by $\omega^2$ or inverting the argument inverts $W$. Suppose $B_i$ acquires a cube root in the indicated central enlargement $U$ of $LM$ (this includes $LM\mathbf Q^{\rm ab}$). Every class over $LM$ acquiring a cube root there transforms under $G_{\mathbf Q}$ by $\eta$. Indeed the Kummer homomorphism from $\operatorname{Gal}(U/LM)$ to $\mu_3$ is injective as a function of the class, and conjugation on its source is trivial. Hence
$$
                         [B_{gi}]=[B_i]^{\varepsilon(g)}
                 \quad\text{in }(LM)^\times/(LM)^{\times3}.
$$
A lift of a binary three-cycle with positive sign exists by squaring a lift. Thus all three classes coincide. Applying any element with negative Cartan sign now makes this common class equal to its inverse, hence zero, contrary to §2. This proves independence over $U$ for the original list, since taking the Galois closure of $M$ was harmless for the abelian enlargement.

Finally the original $z_i$ reduce to one at every true pole by the companion formulas. The $W$-values reduce to $-1$ there and are cubes locally by Hensel's lemma. This gives the claimed splitting without restrictions on the number or orders of the poles.
