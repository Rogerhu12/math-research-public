# Two-sided area comparison passes an extrinsic curvature bound to a uniform limit of induced metrics

Let $M$ be a compact smooth surface without boundary, $F:M\to\mathbb R^3$ a $C^2$ embedding, $h=F^*e$, and assume both principal curvatures have absolute value at most $B>0$. Suppose the fixed $C^2$ Riemannian metric $g$ on the same labels satisfies $(1-\epsilon)g\le h\le(1+\epsilon)g$ everywhere, $0\le\epsilon<1$. Denote by $V_k(t)$ the area of the radius-$t$ model disk of constant Gaussian curvature $k$, up to its first conjugate radius when $k>0$. Explicitly $V_{B^2}(t)=2\pi(1-\cos Bt)/B^2,\ V_{-B^2}(t)=2\pi(\cosh Bt-1)/B^2$.

For every center and $R$ with $R\sqrt{1+\epsilon}<\pi/B$, one has
$$
 V_{B^2}(R\sqrt{1-\epsilon})\ \le\ (1+\epsilon)\,\mathrm{Area}_g B_g(R),
 \qquad
 (1-\epsilon)\,\mathrm{Area}_g B_g(R)\ \le\ V_{-B^2}(R\sqrt{1+\epsilon}).
\tag{1}
$$
This includes the lower-curvature test through the second inequality. If $K_g\ge k>B^2$ throughout a $g$-ball of radius $R$, with $R$ below its normal radius and the model conjugate radius, then the first right-hand side is at most $(1+\epsilon)V_k(R)$. If $K_g\le-k<-B^2$ throughout such a normal ball, the second left-hand side is at least $(1-\epsilon)V_{-k}(R)$. Either strict contradiction gives a finite-tolerance test. The established R135 result already applied the positive-curvature direction to a different fixed metric and supplied an explicit numerical tolerance. [R135](../../visible-flex-held-10pct/results/R135-q20-fixed-metric-finite-error-reach-obstruction.md)

For smooth $F$, Gauss gives $-B^2\le K_h\le B^2$. The conjugate radius is at least $\pi/B$ by scalar Jacobi comparison. Klingenberg's injectivity-radius formula for a smooth compact manifold gives the minimum of its conjugate radius and half the length of the shortest nonconstant closed geodesic. Any such unit-speed geodesic has ambient curvature bounded by $B$, since its acceleration is its second fundamental form evaluated on its tangent. Fenchel's total-curvature inequality gives length at least $2\pi/B$. Thus all radii below $\pi/B$ are free of cut points. Equivalently Alexander–Bishop's Theorem 3 gives this injectivity bound in a Euclidean ambient space. For surface polar coordinates, the angular Jacobi length $j$ satisfies $j''+K_h j=0,\ j(0)=0,\ j'(0)=1$. Comparing on either side with $\sin(Bt)/B$ and $\sinh(Bt)/B$, and integrating in angle and radius, puts the $h$-ball area between the two model areas. The form comparison gives
$$
 B_h(R\sqrt{1-\epsilon})\subset B_g(R)\subset B_h(R\sqrt{1+\epsilon}),\qquad
 (1-\epsilon)dA_g\le dA_h\le(1+\epsilon)dA_g .
$$
These give (1). For the original $C^2$ embedding, use smooth approximation in $C^2$ on the fixed compact domain. $C^1$ closeness preserves the embedding, the absolute principal curvatures are bounded by $B+o(1)$, and the metric inequalities persist with $\epsilon+o(1)$. The center, $g$-ball and its area in (1) are fixed. Passing to the limit gives the asserted inequalities with no continuity assumption on global reach. [Iwen, Schmidt and Tavakoli, Lemmas 2.9 and 2.11](https://arxiv.org/pdf/2202.06161) · [Alexander and Bishop, Theorem 3](https://arxiv.org/pdf/math/0511570)

Now take a sequence on the same labels with $\epsilon_j\to0,\ \limsup B_j\le B$. At each center apply (1) at a fixed sufficiently small $R$ and pass to the limit to get $V_{B^2}(R)\le \mathrm{Area}_gB_g(R)\le V_{-B^2}(R)$. For $C^2$ $g$, continuity of $K_g$ in polar Jacobi's equation gives $\mathrm{Area}_gB_g(R)=\pi R^2-\pi K_g(x)R^4/12+o(R^4)$. The two model expansions now give $\lvert K_g(x)\rvert\le B^2$ at each $x$. This proves closure of the curvature bound under relative uniform convergence of first forms; it requires no uniform modulus of continuity of the embeddings' second derivatives. A scalar point violating this necessary bound rules out refinement at fixed curvature budget; a specified finite tolerance requires enough information on an entire neighborhood to apply (1).

In the present centered two-pole construction the fixed endpoints imply $D\ge2H_0$, so a reach target $D/10$ yields $B\le5/H_0$. The twenty-first computation rigorously enclosed the fixed reference curvature by $6.022755$ in absolute value; the two poles give $B^2$ up to $15.747040$. The curvature comparison supplies no exclusion at these values. [True fixed-reference screen and two new physical positions](../notes/the-twenty-first-sphere-replaces-both-polar-disks-and-fits-the-full-cartesian-latitude-fields.md)
