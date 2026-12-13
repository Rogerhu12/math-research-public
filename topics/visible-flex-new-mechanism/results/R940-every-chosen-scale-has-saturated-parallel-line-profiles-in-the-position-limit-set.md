# Every chosen scale must exhibit whole parallel-line profiles among the uniform position limits

**Proved.** Take the [fixed middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) and a near-minimizing sequence with the geometric inequalities uniformly strict. Suppose $e_*>0$. Use the [compact uniform limit sets](./R940-only-uniform-position-limits-need-be-tested-at-each-selected-resolution.md) $K_0\subset K$, for any fixed high band $0<\eta<e_*/4$. Write $l=\sqrt{1-e_*}$ and $u=\sqrt{1+e_*}$. The following necessary test works at **every prescribed sequence** $r_j\downarrow0$, with no regularity or uniform affine-approximation assumption on these sets.

After passage to a subsequence there are $X_j\in K$ converging uniformly to one $X\in K_0$ with the following property. At a foot $p$ look at local uniform limits on the whole material tangent plane of
$$
   Z_j(\xi)=\frac{X_j(\exp_{p_j}(r_j\xi))-X_j(p_j)}{r_j},
                             \qquad p_j\to p ,                         \tag{1}
$$
using smooth orthonormal frames locally. For each $r=u$ or $l$, keep an oriented pair $(v,w)$ of unit material and spatial vectors if there is such a profile of the form
$$
                 Z(xv+yn)=rxw+h(y)m                                   \tag{2}
$$
for orthonormal frames $(v,n)$ and $(w,m)$, with $h(0)=0$ and $l\le(h(y)-h(z))/(y-z)\le u$ for all $y\ne z$. Use upper sign for $u$, lower sign for $l$. The centers may depend on the pair. Then at least one of the following holds.

* A foot carrying both signs is approached by feet having at least three different spatial lines among these profiles. A constant sequence of feet is allowed.
* One foot and one fixed spatial unit vector $w$ admit zero in each of the two convex hulls of material vectors $v$ of the corresponding profiles, separately for $r=u$ and $r=l$.

One can use a **single subsequence of scales and a single sequence of positions** for the witnesses, with convergence in (1) for every one of the countably many profiles needed. In particular the two signs cannot be supplied by unrelated sequences of movies. If two such witnesses at one foot are incompatible with a single map having both parallel-line properties, their centers must have distance divided by $r_j$ tending to infinity. For example this is required for opposite signs with nonorthogonal spatial lines, or with nonorthogonal material lines. This refines the [sphere pressure alternative](./R940-tangential-squares-through-a-mirror-remove-the-wall-exception-in-the-sphere-tests.md) even when derivatives of the limiting positions have strong oscillations.

## Proof

Use the diagonal choice and whole-time heat step of the position-limit test at artificial time $r_j^2$ on the high band, with the same taper, exchange and polynomial approximation. That part of the argument used only compactness of the high-band uniform position limits. Choose a graph furnished by the sphere pressure alternative for the resulting near-minimizing sequence. Before heat, its underlying individual poses $Y_j$ converge uniformly to $X\in K_0$ and satisfy $\|Y_j-X_j\|_\infty=o(r_j)$ for some $X_j\in K$. Require the terminal polynomial approximation to have spatial $C^2$ error $o(r_j)$. Choose countably many peak tests witnessing the alternative in that graph, using finite convex combinations for the convex hulls. Hausdorff graph convergence gives for each test centers $p_j$ realizing convergence of the full jets, with the same movie positions used for every test.

For one such choice take the rescaled heat solution
$$
 V_j(\xi,\tau)=
   \frac{U^{(j)}(\exp_{p_j}(r_j\xi),r_j^2\tau)-Y_j(p_j)}{r_j},
                         \qquad 0\le\tau\le 1 .
$$
By the [uniform heat estimates](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) there are uniform spatial Lipschitz and temporal half-Hölder bounds on compact cylinders (restart the displacement estimate at any intermediate time). The scaled spatial gradients have a common parabolic Hölder bound on compact subcylinders away from $\tau=0$. Their spatial second derivatives have local space-time $L^2$ bounds there by the estimate $J(b)\le Cb$ in the same proof before rescaling. Thus along a subsequence the maps converge locally uniformly through time zero and in spatial $C^1$ on compact sets of positive time. Their images lie in the limit in one plane. Indeed a chord from $Y_j(p_j)$ along the fixed image has normal component bounded by its squared length divided by twice the common reach bound. On compact sets this becomes $O(r_j)$ in rescaled units. Take a subsequence of the base normals.

The rescaled domain metrics converge smoothly to Euclidean on compact subsets. The ambient zeroth-order normal forcing in the heat equation is multiplied by $r_j$ and tends uniformly to zero. The speed coefficient converges locally uniformly at positive time. Passing weakly in the Hessians gives the planar equation
$$
        \partial_\tau V=4(\lambda+\mu)^{-2}\Delta V .
$$
Here the limiting singular values are in $[l,u]$ by the two barriers. The limit is smooth at positive time by interior parabolic regularity. More explicitly the principal coefficient is parabolically Hölder, and on each smaller cylinder the map solves the linear equation with that coefficient. One may use the interior Schauder estimate there: the uniform limit is also a viscosity solution of the linear scalar equation componentwise by the touching test on the converging smooth solutions with their coefficients frozen as functions of space and time. Equivalently solve the scalar linear equation on an interior cylinder with the limiting parabolic boundary data, approximated uniformly by smooth data. Interior Schauder bounds give a classical limit and comparison identifies it, by perturbing a touching test by a small multiple of time. The same regularity holds up to the terminal slice using backward cylinders. Differentiation then bootstraps, since the coefficient is smooth on injective matrices. No derivative of a curvature of the incoming images is used.

At $(0,1)$ the limiting matrix takes $v$ to $rw$ by selection of the test. Apply the [planar saturation theorem](./R940-saturation-of-the-planar-diffeomorphism-heat-flow-forces-an-entire-product.md) and take its continuous time-zero trace. This is (2), with precisely the required oriented pair. The zero-time profile is unchanged on replacing $Y_j$ by $X_j$ since their distance is $o(r_j)$. This proves the test. A diagonal subsequence gives all required profiles simultaneously.

Finally, bounded scaled distance of two centers on a subsequence makes the corresponding whole profiles translates in the argument and value, after another subsequence, by smoothness of the material charts. Translation preserves a parallel-line property. A Lipschitz profile having two such properties has, almost everywhere, a differential taking both prescribed vectors to the prescribed multiples of their images and its adjoint taking each spatial vector back to the same multiple of its material vector. For opposite signs these must be orthogonal singular pairs, since $l<u$. This proves the separation assertion. The claim is about blow-ups of members of $K$ and does not identify their derivatives with those of the original polynomial sequence.
