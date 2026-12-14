# Two moving axes give a uniform image distance on the whole interval

**Proved.** Let $S_t$, $t$ in a compact interval, be embedded spheres in $\mathbb R^3$, with a $C^1$ family of parametrizations into $C^2$. Assume every $S_t$ is invariant under the half turns about the three coordinate axes. Write $x(t),y(t)$ for the positive first and second axial intercepts. Suppose
$$
           x'(t)y'(t)\ne0,\qquad x([a,b])\cap y([a,b])=\varnothing .
$$
Then some $c,C>0$ give
$$
       c|s-t|\le d_{\rm E}(S_s,S_t)\le C|s-t|,\qquad s,t\in[a,b].       \tag{1}
$$
The lower bound applies even with improper registrations. In particular **every two distinct times give genuinely different images**. There is no requirement on a third moving axis, absence of extra symmetries or group constancy. The proof yields an existence statement for $c$, without a numerical value.

By the [axis theorem](./R940-three-axial-chord-lengths-suffice-to-test-image-change-on-any-symmetric-embedded-sphere.md) each tracked chord has endpoints at opposite axial positions, and a congruence between two times would give four distinct lengths in one sphere. This proves noncongruence, and the upper bound in (1) follows from the parametrizations. The [registered first variation](./R940-registration-cannot-reduce-the-first-order-image-change-on-a-three-mirror-interval.md) already applies with a fixed base time. It remains to justify the uniform lower bound, since two varying times may converge to a time of increased symmetry.

## A local comparison

Otherwise, by compactness take $t_i\ne s_i$ converging to the same $t_*$ with $d_i=d_{\rm E}(S_{s_i},S_{t_i})=o(|s_i-t_i|)$. Put $S=S_{t_*}$, with outward unit normal $n$. Its smallest enclosing center is the origin by the three half turns. Let $G$ be its full orthogonal symmetry group.

Use the normal graph functions $h_t$ over $S$ near $t_*$. They are $C^1$ in $t$ into $C^0(S)$ and converge to zero in $C^1(S)$. Indeed the normal-coordinate map has invertible differential on the zero section and is injective on a uniform small collar by compactness. Project the varying parametrizations to $S$ along its normals. This gives diffeomorphisms near the identity after identifying the parameter domain with $S$ at $t_*$. The inverse function theorem gives the asserted dependence. The same argument applies jointly with small rigid displacements, so their first-order graph effect at the identity and base surface is $x\mapsto n(x)\cdot(Ax+b)$ for skew $A$ and translation $b$.

For any two sufficiently small $C^1$ graphs the uniform norm of their difference is bounded by a fixed multiple of their Hausdorff distance. In fact for a point on one graph choose a closest point on the other. Their base points and signed heights differ by at most that multiple of the distance by the bounded inverse-coordinate derivatives on a smaller collar. Compare the second graph at those two base points using its bounded derivative. All estimates are uniform under the action of $G$.

In $L^2(S)$ with surface area let
$$
 \mathcal R=\{x\mapsto n(x)\cdot(Ax+b): A^\top=-A,\ b\in\mathbb R^3\}.
$$
Every $h_t$ is orthogonal to $\mathcal R$. Indeed it is invariant under the three half turns, whose group average kills the skew and translation parts. Also $h_t\circ U^{-1}$ is orthogonal to $\mathcal R$ for any $U\in G$, since the space is $G$-invariant.

Choose minimizing registrations $Q_iS_{s_i}+b_i$ to $S_{t_i}$. Let $U_i\in G$ be nearest to $Q_i$ in Frobenius norm and put
$$
        w_i^2=\|Q_i-U_i\|_F^2+|b_i|^2 .
$$
Then $w_i\to0$ by compactness and the enclosing-center property. In fact $w_i=O(d_i)$. Otherwise pass to a subsequence with $d_i=o(w_i)$ and
$$
             (Q_iU_i^{-1}-I,b_i)/w_i\to(A,b)
$$
of unit norm, with $A$ skew. The registered graph is
$$
       h_{s_i}\circ U_i^{-1}+w_i n(x)\cdot(Ax+b)+o(w_i)
$$
uniformly. The derivative assertion for normal graphs applies uniformly because the base graphs tend to zero in $C^1$ and $G$ is compact. Its difference from $h_{t_i}$ is $O(d_i)$. Projecting to $\mathcal R$ now gives $n(x)\cdot(Ax+b)=0$ on $S$. As in the first variation proof, this tangent rigid field generates a flow preserving $S$, which fixes its center. Thus $b=0$, $\exp(w_i A)U_i\in G$ and $Q_i$ is $o(w_i)$ away from that symmetry, contradicting nearest choice. We conclude
$$
            \|h_{t_i}-h_{s_i}\circ U_i^{-1}\|_\infty=o(|t_i-s_i|).       \tag{2}
$$

## Ruling out reversal of the normal velocity

Write $f=\partial_t h_t|_{t=t_*}$. This continuous function is nonzero at both tracked axes by transversality and the two nonzero intercept velocities. It takes equal values at the two ends of each chord by the half turns. For $t\ne t_*$ near $t_*$ the derivative of $\|h_t\|_2$ tends on the right to $\|f\|_2>0$ and on the left to $-\|f\|_2$. This follows from $h_t=(t-t_*)f+o(|t-t_*|)$ and continuity of its derivative. Taking norms in (2) therefore rules out times on the same side, including equality with $t_*$. On opposite sides the same relation forces $|t_i-t_*|/|s_i-t_*|\to1$. Passing to $U_i\to U$ in (2) then gives
$$
                        f\circ U^{-1}=-f .
$$

Let $K$ be the closed group of proper symmetries of $S$ preserving $f$. It contains the three given half turns, and conjugating either tracked half turn by $U$ gives another half turn in $K$ because $U$ reverses $f$. The two tracked axes and their two images under $U$ represent **four distinct orbits of axes in $K$**. The lengths separate the first axis and its image from the second and its image. The nonzero opposite signs of $f$ on the endpoints separate each axis from its image. But the orbit count in the axis theorem applies to any closed subgroup of $SO(3)$, including $K$. There are at most three such orbits. This contradiction finishes (1).

The condition on the two separate velocities is stronger than nonzero intercept-difference speed. It is checkable directly on affine spline segments, and deals with an entire interval once immersion and embedding have been settled.
