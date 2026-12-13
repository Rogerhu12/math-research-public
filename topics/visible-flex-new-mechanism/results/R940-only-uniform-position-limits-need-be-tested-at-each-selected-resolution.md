# At any chosen good resolution only uniform position limits need be tested

**Proved.** Use the [fixed middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) with uniform strict geometric margins on a near-minimizing sequence. Suppose $e_*=\inf e_n>0$. Fix **any** $0<\eta<e_*/4$. Let $K$ consist of all **uniform position limits** of single poses in the first halves with errors at least $e_*-\eta$, along subsequences going out to infinity. Let $K_0\subset K$ use errors tending to $e_*$ instead. This is a compact set in $C^0$ by the uniform Lipschitz bound, centering, and diagonal selection.

Then $K$ cannot be a compact subset of $C^1$ (in its $C^1$ topology). This is a condition on the set of limits alone. The incoming maps may have unbounded second derivatives and order-one gradient oscillations invisible in every limit. More precisely, the following holds using just $K$.

In smooth material charts on a fixed finite atlas, suppose there is a sequence $r_j\downarrow0$ such that, uniformly on the smaller covering charts,
$$
 \sup_{X\in K,\,p}\;\inf_A\;r_j^{-1}
   \sup_{|y|\le r_j}|X(p+y)-X(p)-Ay|\ \longrightarrow 0 .              \tag{1}
$$
Choose any such affine slopes with uniformly vanishing error. At a fixed $X\in K$ use only limits $A$ of those slopes along $X_j\in K$ tending uniformly to $X$ and $p_j\to p$. Use all subsequences of the **chosen** resolutions. Convert slopes to the actual tangent spaces. Choices with vanishing errors give identical sets, by testing the coordinate directions. Put $u=\sqrt{1+e_*}$ and $l=\sqrt{1-e_*}$. For each sign keep the lines of $Av$ for $|v|_g=1$ and $|Av|=u,l$ respectively. Then at some $X\in K_0$ one of the following is necessary.

* A foot carrying both signs is approached, on this same $X$, by feet with at least three distinct spatial lines, allowing a constant sequence.
* At some foot a common spatial line with representative $w$ has zero in the convex hull of the upper preimages $\{v:Av=uw\}$, and separately in that of the lower preimages $\{v:Av=lw\}$, always using unit $v$.

In particular one may select a favorable sequence of scales first. There is no need to classify the limit graphs of the derivatives of the approximants themselves.

## Putting the heat step on the entire time interval

Choose successively later polynomial movies with all poses of error at least $e_*-\eta$ within $r_j/j$ in uniform distance of $K$. This is possible by compactness and the definition with the fixed closed error band. Use the [short material heat flow](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) independently at each time. Use artificial time $r_j^2$ if the original error is at least $e_*-\eta/2$, zero below $e_*-\eta$, linearly interpolated between. The motion is continuous in spatial $C^2$ by dependence on the smooth starting maps, has unchanged images, respects the mirrors, and is unchanged at the middle. Extend by time reversal with the usual exchange. The error increases by at most $Cr_j^2$, and the marked displacement changes by $O(r_j)$ at most. The strict margins persist. Approximate each resulting movie by a polynomial with the fixed middle and all symmetries as in the [two-pass result](./R940-two-passes-in-time-for-local-descent-rules-without-common-frames.md), taking spatial $C^2$ error as small as desired, in particular $o(r_j)$, with degrees allowed to grow. We have obtained another near-minimizing sequence. This argument makes no assumption on the time modulus and does not vary the metric.

Take any sequence of near-peak poses in the new movies. Its errors tend to $e_*$. The corresponding old poses therefore had errors tending to $e_*$ too, so they used the full artificial time. Pass to a uniform limit $X\in K_0$. Denote these old poses by $Y_j$, with arbitrary further subsequences understood. Pick $X_j\in K$ at uniform distance at most $2r_j/j$ from $Y_j$. They have the same limit $X$.

## Identifying the surviving jets

Smooth $X_j$ in the chosen charts by even kernels with support radius a fixed small multiple of $r_j$, taking a fixed partition of unity. Call the result $Z_j$. We have uniformly
$$
 \|Z_j-X_j\|_\infty=o(r_j),\qquad
 \|D^2 Z_j\|_\infty=o(1/r_j),\qquad
                        dZ_j(p)=A_j(p)+o(1) .                         \tag{2}
$$
Indeed subtract the affine function in (1) at the point from each convolution, gaining $o(r_j)$ against kernel derivatives of orders zero through two. A change of smooth charts transforms the affine approximation on a small common ball with only $O(r_j^2)$ extra error because the slopes are bounded. The transformed slopes agree to $o(1)$ on overlaps by uniqueness to that accuracy. Terms differentiating the partition have the required bounds as its derivatives are fixed. The chart neighborhoods can be chosen with the supports of the partition in their interiors.

Use $Z_j$ in the ambient comparison of the heat proof. The initial discrepancy is $o(r_j)$, the forcing and the Laplacian of $Z_j$ together cost $o(1/r_j)$, hence at artificial time $r_j^2$ the uniform discrepancy is $o(r_j)$. The scaled gradient estimate (2) of that proof, followed by difference quotients at distance $\epsilon r_j$ and then $\epsilon\downarrow0$, implies
$$
               \|dU^{(j)}_{r_j^2}-dZ_j\|_\infty=o(1).
$$
Polynomial approximation contributes another $o(1)$ in that norm. Every jet in any Hausdorff graph limit of these new high poses therefore uses one of the slopes specified in the statement.

Apply the [sphere test with the mirror clauses removed](./R940-tangential-squares-through-a-mirror-remove-the-wall-exception-in-the-sphere-tests.md) to this new near-minimizing sequence. It gives one graph with one of the two alternatives. Both alternatives persist when the allowed jets at each foot are enlarged to the stated sets of slopes. This proves the assertion.

If $K$ were compact in $C^1$, (1) would hold for every sequence of resolutions by uniform continuity of the gradients over $K$. Every slope at a given limit $X$ would then equal $dX$ at that point, by compactness and uniqueness of the uniform limit. At a foot carrying both signs the singular values are distinct, with just two orthogonal spatial lines. This remains a simple pair on a neighborhood, and there is no common spatial line. Both alternatives are impossible. In fact the same reasoning only needs the following weaker property: for every $X\in K_0$, every sequence in $K$ converging uniformly to $X$ has gradients converging uniformly to $dX$ (assuming the members are $C^1$). Indeed (1) and (2) are then needed only on the chosen $X_j$ approaching $K_0$, where they follow directly from this property.
