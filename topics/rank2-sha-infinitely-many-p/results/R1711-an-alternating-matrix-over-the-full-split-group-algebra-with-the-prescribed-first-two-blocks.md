# R1711 — An alternating presentation over the full split group algebra

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-an-alternating-matrix-over-the-full-split-group-algebra-with-the-prescribed-first-two-blocks.md)。以下保留全部证明正文。

# An alternating matrix over the full split group algebra with the prescribed first two blocks

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $k=\mathbf F_p$, $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$ of even dimension $d$, and $W=S\oplus kT_-$ the ordinary elliptic Selmer group over $F$. Use sufficiently large $p$ and a finite elementary abelian extension $D/F$ cut out by directions in [the split family](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md). Put $G=\operatorname{Gal}(D/F)$, $R=k[G]$, $I$ its augmentation ideal, and $\#$ the inversion involution. Write $J=\operatorname{diag}(1,\ldots,1,-1)$ on the $d+1$ generators.

The **actual field group** $\operatorname{Sel}_p(E/D)$ is the kernel over $R$ of an alternating matrix
$$
       \mathcal A=\begin{pmatrix} Q & b\\ -b^{\rm t} &0\end{pmatrix},
       \qquad Q^\#=Q,\quad b^\#=-b,\quad
                 Q\in I^2,\quad b\in I.                              \tag{1}
$$
Entrywise ideal notation is used. The action on the source is by rotation on $R$ and reflection $J\#$, with the usual choice of Shapiro convention for the rotations. For a linear character $\chi:G\to k$, substitute $g\mapsto\exp(t\chi(g))$ modulo $t^3$. The degree-one row of $b^{\rm t}$ is, up to a common sign, $l_\chi$. The top block in degree two restricts on $\ker l_\chi$ to the [intrinsic alternating quadratic obstruction](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md), up to a common sign. These identifications use one fixed basis of $S$ and hold also over finite extensions of $k$.

## Auxiliary local coordinates stable under reflection

Choose finitely many places of $F$ of good reduction off $p$ and the conductor, split completely in $D$, together with their conjugates, so that the ordinary localization on $W$ is injective. Such a choice can be made successively. For each nonzero residual vector use an element fixing $FK(E[p])D$, $K=\mathbf Q(\sqrt{-3})$, with nonzero evaluation. It exists by the residual translation argument in [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md), since the elementary abelian extension has scalar weight zero and the vector representation has weight one. Chebotarev supplies places with this evaluation, and conjugates still split. We may use places with trivial Frobenius on $V$ and avoid all previous places.

Use the induced module $V\otimes R$ over $F$, twisted on the second factor by the tautological character into $R^\times$. At these auxiliary places the local degree-one group is obtained by extending scalars from $V$. With the additive Weil pairing and local invariant, the elliptic degree-one pairing is symmetric and nondegenerate, with finite space a maximal isotropic subspace. Take the direct sum at the auxiliary places. It is the hyperbolic space on its finite part $U$ and an isotropic complement $U^*$ identified with its dual. The complement can be chosen reflection stable. Indeed take an equivariant linear section by averaging, then subtract half its symmetric pairing using the finite part. Over $R$ use the sesquilinear pairing with inversion on the second argument. Composing it with extraction of the coefficient of the identity gives the perfect ordinary $k$-pairing for induced local duality, by the orthonormal permutation basis.

Via the injective localization identify $W$ with a subspace of $U$. Choose a reflection-stable complement $U'$ there, with the corresponding dual coordinates. Write a local class as
$$
                       (x,x',y,y')\in(W\oplus U'\oplus W^*\oplus U'^*)\otimes R.
$$
All coordinates here use the finite and complementary spaces just chosen, independently of the group algebra variables.

## Elimination without a transversality assumption

Let $\mathcal L$ be the local image of the global classes finite everywhere except possibly at the auxiliary places. At zero auxiliary conditions the strict group vanishes over $R$. Otherwise it has a nonzero element killed by $I$, which comes from a global elliptic class via the socle inclusion $V\to V\otimes R$. To verify this, the simultaneous kernel of the multiplication maps by generators of $I$ on the coefficient module is $V$ times the group norm. The image of the resulting coefficient map to a sum of copies of $V\otimes R$ injects on global degree-one cohomology, since the quotient has no global invariants by its filtration with factors $V$. The same applies to the socle inclusion. The finite conditions pull back under this inclusion. At $p$ this follows from unramified descent of the finite flat groups and the extension of quotient points by properness. At ordinary unramified places it follows on inertia, at the split auxiliary places from the split inclusion, and at the conductor and fixed bad places by acyclicity. This would give a nonzero elliptic class strict at the auxiliary set, contrary to its choice.

By Poitou–Tate with self-dual conditions at the other places, $\mathcal L$ is its own orthogonal complement for the $k$-pairing. This is the image form of the comparison of the strict and relaxed conditions. It is also isotropic for the full $R$-valued pairing, since one can multiply either global class by all rotations before testing the coefficient of the identity. We claim the coordinate map
$$
                \mathcal L\longrightarrow (W\oplus U'^*)\otimes R,
                        \qquad (x,x',y,y')\mapsto(x,y')               \tag{2}
$$
is an isomorphism. Its kernel, if nonzero, has a nonzero socle element, lifted from a residual relaxed global class by the same argument as for the strict group, using injectivity of localization on relaxed classes. For the residual problem the image contains precisely $W$ in the finite part and is isotropic, so the $W^*$ coordinate of every relaxed class is zero. With $y'=0$ this forces a finite class, and then $x=0$ forces zero. This proves injectivity, and equality of $k$-dimensions follows from self-duality. In particular the relaxed group is free, as a consequence of (2).

Set $y'=0$ in (2), and write $y=D x$ for the resulting linear map. The finite global group is exactly its kernel, since all auxiliary singular coordinates must vanish. It is the ordinary Selmer group over $D$ by Shapiro, including at $p$ by the integral unramified model. Isotropy gives $D^{\rm t}=-D^\#$, and reflection gives $D^\#=JDJ$. Thus $\mathcal A=JD$ is alternating. The residual matrix vanishes since the residual relaxed graph for $y'=0$ is the finite group $W$ itself. Inversion is minus on $I/I^2$, giving precisely (1).

## The first and second blocks

After any evaluation at $\exp(t\chi)$ with $t^2=0$ or $t^3=0$, the specialized graph is the relaxed graph for those new coefficients. In fact the projected classes remain finite away from the auxiliary places, including above $p$ by unramified descent. The strict vanishing and the projection isomorphism are proved in the same way on these local rings for $\chi\ne0$, using their one-dimensional socles and the perfect top-coefficient pairing with $t\mapsto-t$. For $\chi=0$ use the direct sum of the original problem. The projected classes cover all parameters of (2), proving the assertion. The same argument works after extending scalars.

For a residual class $x$, take the relaxed lift with fixed finite $W$ coordinate $x$ and $y'=0$. The first discrepancy from finite local lifts occurs only at auxiliary places. Its pairing with any residual test there is exactly evaluation of the degree-one $W^*$ coordinate on that test, since the finite part is isotropic. This computes the first obstruction, giving the claimed row. For positive $x$ in the kernel of the row the first discrepancy is zero. Thus the second discrepancy at the chosen lift, evaluated on any positive vector in the same hyperplane, computes the quadratic obstruction by its definition. At the split auxiliary places a finite correction can always be taken with zero singular coordinate. This gives the degree-two assertion, independent of the finite complements or the chosen representatives. Changing the overall convention for the comparison of finite and relaxed lifts only changes the indicated common signs.
