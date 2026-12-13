# Only the unmarked Hausdorff limit family needs a uniform tube margin

**Proved.** In the [fixed-middle problem without the mirrors](./R940-only-active-geometry-can-support-a-positive-floor-on-the-fixed-middle-sphere.md), center each pose as there. Put $R=.298772$. Suppose there is a minimizing sequence with uniform strict margins for the initial diameter and the two displacement inequalities. Take all Hausdorff limits $S$ of images at arbitrary single times on subsequences going to infinity. It suffices to use a single subsequence of the movies and its own limit set $\mathcal K$. If
$$
                      \inf_{S\in\mathcal K}\operatorname{reach}(S)>R,    \tag{1}
$$
then $e_*=0$. The individual approximants may have focal radius exactly $R$ at every noncentral time except in shrinking time intervals. Vanishing-scale defects invisible in the images of $\mathcal K$ cannot sustain a positive floor by themselves.

In particular for a positive floor with strict diameter and displacement margins, the infimum in (1) equals $R$ on every such subsequence. We do not assert that the infimum is attained. Reach can increase at a Hausdorff limit.

## Geometry in the uniform topology

Here are details of the smoothing used to prove the result. Consider a uniformly bounded family of smooth embedded spheres of reach at least $R$, with signed distances negative on the inside. On a smaller uniform tube these functions have Lipschitz gradients locally with uniform bounds, by the formula $A(I+tA)^{-1}$ for the derivative of the normal on the parallel surface, where $A$ is the old shape operator. The functions themselves are globally 1-Lipschitz.

Along a Hausdorff convergent subsequence, extract also a locally uniform limit of the signed distances. Its absolute value is distance to the limiting set. On the tube of width $R$ of that set, convergence is locally $C^1$ on a further subsequence by the local derivative bounds and compactness, and the limiting function has unit gradient. Hence the zero set is a $C^{1,1}$ surface. It has reach at least $R$: at a point off it of distance below $R$, differentiability of the distance determines the nearest point uniquely, by comparison with distance to each nearest point. The limit is connected by compact connected convergence. The choice of overall sign will be immaterial.

For use also with greater reach, recall the normal ball criterion. On a compact embedded $C^1$ surface with a continuous unit normal $N$ and reach at least $L$, each $x+tN(x)$ with $|t|<L$ has foot $x$. Indeed on the open tube the map to (nearest point, signed normal coordinate) is continuous injective and open by invariance of domain. It has relatively closed image in the product of the surface with $(-L,L)$, by the explicit inverse and continuity of the projection there. It contains the zero slice. Consequently
$$
                 |N(x)\cdot(y-x)|\le |y-x|^2/(2L).                    \tag{2}
$$
Conversely (2) gives uniqueness by expanding squared distances along a normal. For a $C^{1,1}$ surface satisfying (2), at almost every point of the surface in smooth graph coordinates the shape operator has norm at most $1/L$, by the second order expansion along each direction at a differentiability point of the gradient. In a smaller tube the projection is Lipschitz with constant at most $(1-|t|_{\max}/L)^{-1}$, by pairing the difference of two normal displacements with the difference of their feet and using (2). The signed distance gradient is the transported normal. Its derivative has norm at most $1/(L-|t|)$ almost everywhere there: use the same parallel surface derivative formula at differentiability points of the normal. The exceptional base set times a bounded interval has volume zero in the product charts and its image under the locally Lipschitz normal map has volume zero. This also justifies the weak Hessian bound for convolution, since the gradient is locally Lipschitz.

## A spatial change without material estimates

Choose $L>R$ below the left side of (1), and take $\eta\downarrow0$. The signed distance $\phi$ of each actual pose is smoothed by convolution with a radial smooth probability kernel of radius $\eta$, giving $\phi_\eta$. For **fixed** $\eta$ and every sufficiently late movie, all poses satisfy
$$
    \|D^2\phi_\eta\|\le 1/(L-5\eta)+\eta
          \quad\text{at distance at most } 2\eta\text{ from the pose}. \tag{3}
$$
Otherwise pass to a Hausdorff limit and a limiting point. The signed distances converge locally uniformly along a subsequence, hence their convolutions converge smoothly at this fixed scale. On the ball of convolution at the limiting point the absolute distance is at most $3\eta$. The preceding weak Hessian bound for the limit contradicts failure of (3). Only small $\eta$ are used.

In a fixed smaller tube, say of width $R/8$, the old and smoothed functions differ by $O(\eta^2)$ in value and $O(\eta)$ in gradient by evenness and the uniform tube bounds. For $x$ on the old surface project onto the new zero level by solving
$$
              \phi_\eta(x+b(x)\nabla\phi_\eta(x))=0 .
$$
There is a unique small root $|b|\le C\eta^2$ by monotonicity, and tangential derivatives of $b$ are $O(\eta)$ by implicit differentiation. This is a smooth map $P_\eta:x\mapsto x+b(x)\nabla\phi_\eta(x)$ of each smooth pose, continuous in time, with tangential differential within $O(\eta)$ of inclusion. It is injective: a coincidence requires an old chord of length $O(\eta^2)$, and projection of that chord to the old surface gives a path of at most twice its length on which the displacement has derivative $O(\eta)$. Its normal at the new point is the normalized new gradient. Thus its difference from the old normal at $x$ is $O(\eta)$. The error change of material squared speeds is $O(\eta)$ by the old speed bound alone.

We verify a uniform strict reach margin after the change. The new absolute curvatures are at most $(1/(L-5\eta)+\eta)/(1-O(\eta))$ by (3) and the gradient estimates. For fixed $R<L_1<L$ we claim (2) with $L_1$ for all sufficiently small $\eta$ on sufficiently late tails. If not, choose failing $\eta\downarrow0$ and movie indices tending to infinity satisfying (3), with violating chords. If chord lengths do not tend to zero, a further subsequence gives a nonzero limiting chord violating (2) with $L$ by convergence of the points and normals. If lengths tend to zero, project the old chord onto the old surface. For length $a$ the projected path has length at most $a/(1-a/R)$. The new path obtained by $P_\eta$ has length at most $(1+O(\eta))a/(1-a/R)$, and the new chord is at least $a-O(\eta)a/(1-a/R)$ by the same derivative estimate on the displacement. Hence the new path has length $(1+o(1))$ times the new chord. Integration of the normal variation along that path bounds the absolute normal component by half the curvature bound times the squared path length. This again contradicts violation. This proof gives a uniform tail for each sufficiently small fixed smoothing scale, as asserted.

## Keeping the middle exact

At the single fixed smooth middle $H$ the restriction of $P_\eta-\operatorname{id}$ converges to zero in $C^2$, since $\phi$ is smooth there, the convolutions converge smoothly and the implicit derivative is bounded away from zero. Extend this displacement by the fixed smooth nearest projection near $H$ times a cutoff in distance. This extension tends to zero in $C^2$. Compose **all** new poses with the inverse of identity plus the extension. This fixes the original middle exactly, costs $o(1)$ in error and retains, for example, a reach bound $(L_1+R)/2$ by the ambient change estimate. The construction respects the axis exchange by radial convolution, the formula for projection and invariance of $H$; the implicit map is independent of the signed-distance sign. Recenter.

Take successively smaller $\eta$ and sufficiently late movies, then restore finite polynomial degrees with arbitrarily small loss as in the fixed-middle theorem. The diameter and displacement margins survive since all changes tend to zero in position. Under the supposition $e_*>0$ the cap $.000148$ also has strict slack on the tail by the original strict seed. These are now near-minimizers with all geometric margins uniformly strict. The uniform decrease theorem contradicts $e_*>0$. This proves the assertion.
