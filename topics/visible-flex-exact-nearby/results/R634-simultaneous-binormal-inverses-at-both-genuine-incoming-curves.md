# Simultaneous binormal inverses at both genuine incoming curves

Arbitrarily close to the original closed-angle body on its **fixed full two-turn metric**, there exist actual closed-angle embedded bodies with the following property. Preserve short genuine positive pieces of both wings, then take the [two rapid continuations to slopes $.46,.59$](R634-two-actual-parallel-cuts-with-hemispherical-normal-data.md). Give both ends the round Dirichlet disks of their respective actual heights. At **both** incoming spatial curves the map
$$
  G\longmapsto (\dot{\mathcal T},\dot F(0)),\qquad
                    \dot C=-B_{\rm in}G                                     \tag{1}
$$
is a bounded isomorphism from the invariant $C^{k+2,\alpha}$ functions onto the invariant mean-free $C^{k,\alpha}$ functions times $\mathbb R$. Here $k\ge1$ is integral, $0<\alpha<1$, and $\mathcal T$ is the horizontal turning discrepancy in [the whole-angle inverse](R634-a-whole-angle-inverse-with-one-pole-condition-at-both-actual-height-disks.md). The second output is the responding disk's pole height change. The velocities are actual binormal directions of the respective incident curves. There is no transfer of derivatives from the responding edge.

For each such selected body the norms of the inverses stay bounded in the limit of the two genuine pieces and the two rapid layers shrinking to zero. The bound may depend on the selected body. These are **free spatial boundary** operators: the result makes no claim that the two binormal directions can already be chosen independently by the end controls in a common admissible bending.

## Analytic dependence on the bearing at fixed measured height

At one end first retain the limiting curve from the true turn in polar orientation. Its material speed $w$ and height $f$ are the data for the cap of terminal slope $m$. Write $v=f'/w,\ a=\sqrt{1-v^2}$ and
$$
 V=aT+vp,\qquad T'=\lambda JT,\qquad j^2=|V'|^2=(v')^2/a^2+a^2\lambda^2 .
$$
Here $p$ is the vertical axis and $J$ the positive plane quarter turn. At the incident curve $\lambda>0$, and $j>m$ by the strict bounds of the continuation. Let $\lambda_f$ be the bearing speed of the [embedded isometric disk](R634-both-real-height-traces-on-embedded-round-metric-disks.md) at the same $f$. It also has $\lambda_f>0$ and $j_f>m$ by strict convexity of the projected boundary and $Q_f>0$. Both speeds are invariant and have mean one. Their interpolation $\lambda_s=(1-s)\lambda+s\lambda_f$, $0\le s\le1$, gives curves by integrating the bearing from its marked initial direction, then integrating $wV$. The horizontal period vanishes by threefold symmetry and the vertical one by construction. Align the disk by a plane rigid motion. Both $\lambda_s>0$ and $j_s>m$ hold pointwise throughout by monotonicity of $j$ in positive $\lambda$.

At a proposed curve in this interpolation put $B=V\times V'/j$, $d=p\cdot B=a^2\lambda_s/j>0$. The derivative of its bearing under $\dot C=-BG$ is
$$
 \dot\phi=-\frac{(BG)'\cdot JT}{wa}.
$$
Here $B\cdot JT=-v'/(aj)$ by the cross product formula. Thus the incident contribution to $\dot{\mathcal T}$ has leading coefficient $v'/(wa^2 j)$ on $G''$. The disk contribution is the negative derivative of
$$
 \frac{m+bv'/a^2}{z_f},\qquad b=\partial_\nu F,\qquad z_f=\sqrt{a^2-b^2},
$$
with height variation $-dG$. Only the variation of $v'$ contributes at order two since the Dirichlet-to-Neumann response of $b$ is of order one. The **combined** leading coefficient is
$$
              c_s=\frac{v'+b\,a^2\lambda_s/z_f}{w a^2 j}.                    \tag{2}
$$
It is strictly positive all along the interpolation. For $v'\ge0$ use $b>0$. For $v'<0$ put $x=-v'/m$. Angular Hessian positivity gives $0<x<b<a$. The condition $j>m$ gives $a^2\lambda_s>m\sqrt{a^2-x^2}>m z_f$, proving (2). This argument needs no assertion of a matching conormal anywhere along the path.

In fact the same leading coefficient is positive for every smooth positive bearing of mean one with $j>m$. With the actual Dirichlet disk held fixed, (1) along the interpolation is a real analytic operator family between fixed Banach spaces. Only integration, analytic multipliers and fixed linear Dirichlet operators are used. The first component has mean zero identically by the bearing periods. Its lower-order terms are compact from the indicated domain into $C^{k,\alpha}$. The operator on all invariant functions with first output unrestricted, before appending the scalar, has index zero by comparison with $c_s(\partial_\theta^2-1)$. Restricting its target to mean-free functions raises the index by one, and adding the pole functional restores index zero.

At $s=1$ invertibility is precisely the matched-edge theorem cited above. We can replace $\lambda_f$ by an invariant trigonometric polynomial of mean one sufficiently close in any required finite smooth norm. All strict tests and invertibility at the far endpoint persist. This choice keeps the entire path angularly analytic on some common strip when the initial curve is analytic, without a boundary analyticity assumption about the disk itself.

The singular parameters are isolated. Indeed at any parameter split off the finite dimensional kernel and a complement to the range. The remaining operator block is an isomorphism, still so locally, and elimination leaves a square analytic matrix. Its determinant either vanishes identically near that parameter or has isolated zeros. The identically singular alternative cannot start anywhere along a connected interval with an invertible endpoint, by the same local description at any boundary of that alternative. Thus arbitrarily small positive $s$ give (1) invertible at the chosen physical end. By smooth coefficients and the gain of one derivative in the lower terms, any kernel element bootstraps to smoothness. Index zero therefore gives the same invertibility for all the indicated Hölder orders.

## Returning to one physical body

Only sufficiently small $s$ on the chosen path need be propagated. The speed $w$ and height $f$ were fixed, and at the true turn the original material slope is $u_0$, not $m$. The strict inequality $j>|u_0|$ and all original open frame conditions hold for sufficiently small $s$. These curves converge on a common smaller analytic strip. By [two-way stability](R634-two-way-analytic-stability-from-either-physical-turn.md), prescribing such a curve at the southern turn gives a true nearby closed-angle body all the way to the northern turn. Invertibility at the southern limiting mouth is open under sufficiently smooth changes of both height and bearing, by strict ellipticity and smooth dependence of the Dirichlet solution and its inverse. Apply the same analytic path construction to the northern curve of that nearby body, with its own actual height. Propagate back from this end, choosing the new perturbation small enough to retain the southern inverse. This yields both inverses on the same whole negative body. The strict tests for both disks persist throughout these small changes.

Finally the true short positive pieces and rapid layers converge in every fixed angular smooth norm to the two selected limiting spatial curves, and their terminal radii converge to the corresponding radii. Rescale each disk to a fixed unit spherical sector of slope $m$ when taking its Dirichlet inverse. All coefficients and the operators in (1) converge in operator norm at every fixed order by smooth elliptic dependence. Stability of bounded inversion proves the stated uniformity for short layers. In the exact speed chart of the matched-edge proof, now using only incident $B,T$ to form the perturbed curve at each end, the nonlinear inverse theorem prescribes arbitrary sufficiently small changes of both whole angular discrepancies and both pole heights. The finite corrections needed for zero discrepancy and the realization cost within one fixed metric family have not been estimated.
