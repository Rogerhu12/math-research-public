# R1793. A local curvature test makes a large closed material motion change the whole image

**A conditional global witness at the original regularity.** Any common metric extending one of the exact negative-curvature patches of [R1785](R1785-full-common-metric-collars-with-localized-negative-curvature-on-both-rims.md) has a finite intrinsic isometry group on a connected closed material surface. Consequently every continuous exact isometric family on that surface which reaches material discrepancy greater than a prescribed positive threshold also has a time at which both that threshold is exceeded and the whole-image discrepancy is strictly positive.

The statement applies to strong spatial-$C^2$ embeddings. Their induced metric is only required to be $C^1$ globally. It supplies no uniform numerical lower bound for the image discrepancy. The actual common-metric construction and the full normal tube of a closed completion remain separate obligations.

## A general local criterion

Let $M$ be a compact connected material surface and let $g$ be a $C^1$ Riemannian metric. Suppose $g$ is smooth on one open patch. On that patch form
$$
 K,\qquad J=|\nabla_gK|_g^2 .
$$
If
$$
 dK\wedge dJ\ne0                                             \tag{1}
$$
at one point, then $\operatorname{Isom}(M,g)$ is finite. Smoothness is needed only on a neighborhood of this point to define these two invariants and their derivatives.

We give the low-regularity details. The Riemannian case of Matveev and Troyanov, *The Myers--Steenrod theorem for Finsler manifolds of low regularity*, Theorem 2.2, includes $k=1,\alpha=0$. It makes every distance isometry of a $C^1$ metric a $C^2$ diffeomorphism preserving the metric. The source is [arXiv:1605.03850](https://arxiv.org/abs/1605.03850), published in *Proceedings of the American Mathematical Society* **145** (2017), 2699--2712. This is the low-regularity theorem used here. No globally smooth metric or globally smooth Killing-field theory is assumed.

The group $G$ of distance isometries is compact in the uniform topology. Indeed its maps and their inverses are equicontinuous on the compact metric space $M$. A simultaneous subsequential limit of a sequence and its inverses is again an inverse pair of distance isometries.

In fact this group is compact in the $C^1$ topology as well. In fixed coordinate neighborhoods the relation $\phi^*g=g$ uniformly bounds $D\phi$. The transformation formula for the continuous Christoffel symbols gives
$$
 \partial_i\partial_j\phi^m
   =\Gamma^\mu_{ij}(x)\partial_\mu\phi^m
    -\Gamma^m_{\nu\lambda}(\phi(x))
       \partial_i\phi^\nu\partial_j\phi^\lambda .             \tag{2}
$$
Use a finite atlas and sufficiently small coordinate neighborhoods for the maps and their images. All right sides have uniform bounds. Thus the derivatives are uniformly locally Lipschitz. Any uniformly convergent sequence has a subsequence converging in $C^1$, and its derivative limit is the derivative of its uniform limit. This establishes the claimed compactness and continuity of the action in this topology.

We also need that an isometry fixing a nonempty open set is the identity. Here is a proof at the same regularity. For such an isometry $\phi$, let $H$ be the closure in $G$ of its cyclic subgroup. Every element of the compact group $H$ fixes that open set. Let $I$ be the interior of the common fixed set. If $p$ is a boundary point of $I$, then every $h\in H$ fixes $p$ and has $Dh_p=I$, by continuity from points of $I$.

Choose a coordinate chart $z$ near $p$ and a sufficiently small $H$-invariant metric ball centered there. Compactness and the uniform derivative bounds allow averaging on that ball,
$$
 A(x)=\int_H z(hx)\,d\mu(h),
$$
where $\mu$ is Haar probability measure. This is $C^1$, has derivative $Dz_p$ at $p$, and is $H$-invariant. On a smaller ball it is injective by the inverse function theorem. Its invariance then forces every element of $H$ to fix that smaller ball pointwise. Thus the common fixed set has interior at every boundary point of $I$. The nonempty set $I$ is both open and closed, so connectedness gives $I=M$. In particular $\phi$ is the identity.

Now shrink the smooth patch in (1) so that $(K,J)$ is an injective coordinate map there. Choose a smaller nonempty open patch with compact closure inside it. Every sufficiently near-identity member of $G$ maps this smaller patch into the first patch. It preserves both intrinsic scalar invariants, hence fixes the smaller patch pointwise. By the preceding argument it is the identity globally. Therefore the identity is isolated in the compact topological group $G$. Its translates isolate all members, so compactness makes $G$ finite. This proves the criterion without increasing the regularity of $g$ elsewhere.

## The test on the actual R1785 metric

At one of its entrance arcs, R1785 prescribes
$$
 g=dy^2+r(x,y)^2dx^2,\qquad
 r_{yy}=f^2r,\quad r(x,0)=1,\quad r_y(x,0)=0,
$$
with
$$
 f=y^2\psi\left(\frac{x}{a-8y}\right),\qquad a=.01 .
$$
The fixed even cutoff $\psi$ is positive in $(-1,1)$, equals one near zero and decreases to zero at the endpoints. Choose $x_0$ in a transition interval where $\psi(x_0/a)>0$ and $\psi'(x_0/a)\ne0$. Put
$$
 Q(x)=\psi(x/a)^2.
$$
Near $x_0$, with remainders differentiable to all the orders used,
$$
 K=-f^2=-y^4Q(x)+O(y^5),\qquad r=1+O(y^6).
$$
Therefore
$$
 J=K_y^2+r^{-2}K_x^2=16y^6Q(x)^2+O(y^7).
$$
Differentiating gives
$$
 dK\wedge dJ=
 \left(32y^9Q(x)^2Q'(x)+O(y^{10})\right)\,dx\wedge dy .
 \tag{3}
$$
At $x=x_0$ its leading coefficient is nonzero. Hence (1) holds for all sufficiently small positive $y$ on this line, inside any of the retained positive-width R1785 collars. The rest of a proposed completion can have any topology and any $C^1$ metric consistent with this local one. The finiteness conclusion follows in every case.

This argument concerns the particular fixed common metric. Making the patch small does not remove (3), although it prevents extracting a uniform quantitative image bound from this proof.

## A simultaneous image and material witness

For a strong spatial-$C^2$ family of embeddings $F_t:M\to\mathbb R^3$ with the same metric $g$, define
$$
 \begin{split}
 d_{\rm mat}(t)&=\inf_{A\in E(3)}
        \sup_{p\in M}|F_t(p)-A F_0(p)|,\\
 d_{\rm im}(t)&=\inf_{A\in E(3)}
        d_H(F_t(M),A F_0(M)).
 \end{split}                                               \tag{4}
$$
Here $E(3)$ includes improper orthogonal maps and translations. The first quantity is continuous in $t$, with $d_{\rm mat}(0)=0$. This follows directly from the triangle inequality and uniform continuity of the embeddings.

The equality $d_{\rm im}(t)=0$ means actual congruence of the two compact images. To see that an infimum of zero is attained, take a sequence of ambient isometries with Hausdorff error tending to zero. Their translations are bounded by the bounded images, and their orthogonal parts have a convergent subsequence. The limit realizes the congruence.

At any such time write
$$
 F_t=A\,F_0\circ\phi .
$$
Because both embeddings induce $g$, the induced material bijection $\phi$ belongs to $\operatorname{Isom}(M,g)$. For each of the finitely many possibilities set
$$
 c_\phi=\inf_{B\in E(3)}
       \sup_{p\in M}|F_0(\phi(p))-B F_0(p)|.
$$
Absorbing $A$ into the ambient registration shows that
$$
 d_{\rm im}(t)=0\quad\Longrightarrow\quad
 d_{\rm mat}(t)\in\{c_\phi:\phi\in\operatorname{Isom}(M,g)\}.  \tag{5}
$$

Suppose $d_{\rm mat}(T)>m>0$ at some time. Consider the connected component of
$\{t:d_{\rm mat}(t)>m\}$ containing $T$. Its left endpoint has material discrepancy $m$, since the discrepancy is zero at the initial time. If the image discrepancy vanished throughout this component, (5) and continuity would make the material discrepancy constant there. Its value would be greater than $m$, contradicting the value at the left endpoint. There is consequently a time in the same component with
$$
 d_{\rm mat}(t)>m,\qquad d_{\rm im}(t)>0 .                   \tag{6}
$$
No differentiability in movie time is used.

## Consequence for the current closed construction

A completed exact family retaining the R1777 trajectories and an R1785 patch has the terminal material lower bound $2.04$. If its full initial diameter satisfies $D_0<10$, choose $m=.2D_0<2.04$ in (6). It follows that one actual time satisfies both the required material amplitude and a nonzero whole-image discrepancy. All-time embedding and reach bounds, once proved for the family, also hold at that time.

Thus a completion need not retain R1781's particular final width estimate in order to meet the qualitative image requirement. The new high polar placements in R1799 pursue an independent quantitative image lower bound. Equation (6) supplies an alternative when a local test such as (1) is preserved.

This is an implication for an exact common-metric closed family. It neither converts a finite Gram residual into exact isometry nor supplies the missing two connecting annuli. A numerical candidate would still need its stated refinement, material registration and complete normal-map verification. The conclusion does not promise that every high-displacement time has a changed image, or that the first chosen endpoint must be the witnessing time.
