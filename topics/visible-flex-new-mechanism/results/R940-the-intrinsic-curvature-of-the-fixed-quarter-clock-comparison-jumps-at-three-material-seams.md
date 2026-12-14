# The intrinsic curvature of the fixed quarter clock comparison jumps at three material seams

**Proved by interval computation.** Use the [fixed metric $g$ determined by 570 forms](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#a-fixed-comparison-at-570-physical-times) of the eleven-change motion at $e=75\cdot10^{-6}$. There is no $C^2$ immersion into Euclidean space inducing $g$, even locally across any of the three material points below. In particular refinements converging in $C^2$ to an exact isometry of this specific metric cannot work. This result gives no positive lower bound on the uniform spectral error for approximations whose second derivatives lose equicontinuity.

## Numerical input and intervals

[Source](https://github.com/Rogerhu12/math-research-public/blob/3b7f3ad10e5ef3ebd1c0e7e8013bfd25248dd529/topics/visible-flex-new-mechanism/scripts/r940_differentiate_the_frozen_quarter_clock_metric_at_radial_interfaces_and_true_material_interiors.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3b7f3ad10e5ef3ebd1c0e7e8013bfd25248dd529/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49372455906](https://github.com/Rogerhu12/math-research-public/actions/runs/49372455906), job 151948654366. Archive 16800287052 SHA-256 e3dc03c92f1e9fa70c222c782bf0629231de3bbd381c968e313c60db8c9c9603. The intrinsic.json SHA-256 is 152937583187630104120b41e6219900806b81dc30c8ff3ba17237c93ecceda2.

In left angular cell $j$ take the normalized argument $x$. Compare the last radial endpoint of cell $k-1$ to the first radial endpoint of cell $k$. They represent the same material point. The curvatures on the two smooth sides have the following one-sided limits. All displayed intervals have been widened.

| $j$ | $x$ | $k$ | Left limit | Right limit | Right minus left |
|---:|---:|---:|---:|---:|---:|
| 6 | $-1/5$ | 50 | $(-1.028106,-1.028104)$ | $(-.965805,-.965804)$ | $(.062299,.062301)$ |
| 93 | $3/5$ | 60 | $(-1.06842760,-1.06842759)$ | $(-.96491652,-.96491651)$ | $(.1035110867,.1035110869)$ |
| 30 | $3/5$ | 50 | $(-1.16613621,-1.16613620)$ | $(-1.35463074,-1.35463073)$ | $(-.1884945356,-.1884945355)$ |

None of these paired cells intersects one of the eleven change regions. In particular the region centered at 37 starts at angular cell 32 and that centered at 97 has radial indices 48 through 52. The separate twelfth change at angular center 6 is excluded from the definition of $g$.

The [original position reconstruction](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md) gives the physical controls on the selected panel and its partner $239-j$. For each position component the radial coordinate has six Bernstein coefficients. Its derivatives of orders one through three are successive forward differences multiplied at each step by the degree before differencing. Angular derivatives use ordinary polynomial differentiation at $x$, or at $-x$ with the factor $(-1)^b$ for order $b$ on the other panel. For analytic terms with a Taylor remainder the terminal coefficient encloses the highest scaled derivative throughout the panel. Its product with the falling factorial for order $b$ is the remainder enclosure in the Taylor expansion of that derivative itself. This applies also to the integrated tangent, where division by the new degree converts the terminal interval to the scaled derivative of the primitive. No assumption on the derivative of a pointwise remainder is needed. The common physical scale multiplies the derivative vectors. The exchanged ambient axes cancel from dot products. Evaluate the time controls with weights $\binom{4}{l}h^l(4-h)^{4-l}/256$ for $h=0,1,2,3$, adding $h=4$ only on link 70 for each side. This gives all 570 physical jets.

On each side independently use a constant triangular linear change of local coordinates making the first pose's Gram matrix the identity at the evaluation point. The change is **held constant** when computing all derivatives there. If the initial derivative pair is $U,V$ in the local radial and angular coordinates, take
$$
 r=|U|^{-1},\qquad z=|V-U\langle U,V\rangle/|U|^2|^{-1},
 \qquad s=-z\langle U,V\rangle/|U|^2.
$$
Thus $\partial_u=r\partial_t$ and $\partial_v=s\partial_t+z\partial_x$, where $t$ is the radial Bernstein argument. The routine called normalize expands these commuting derivatives by the binomial theorem. Ordinary product differentiation of the Gram entries gives their first two derivatives. The intrinsic curvature is a scalar, so rescaling the radial argument on the next cell has no effect on the comparison.

## Derivatives of the implicit center

Write $G_i$ for the Gram matrices. For $\sigma=\pm1$, let $a_\sigma=\sigma+e$, $S_{i\sigma}=a_\sigma g-\sigma G_i$, $P_{i\sigma}=S_{i\sigma}^{-1}$. The exact stationarity condition and its negative derivative in $g$ are
$$
 \sum_{i,\sigma} a_\sigma P_{i\sigma}=0,\qquad
 L(W)=\sum_{i,\sigma}a_\sigma^2 P_{i\sigma} W P_{i\sigma}.
$$
All slacks are positive and $L$ is strictly positive in the trace inner product. The smooth implicit definition extends to each closed cell locally at the point of interest since the analytic and polynomial pieces extend and the slacks are strictly positive there.

Before differentiation the source encloses the exact $g$. Three additional Newton steps improve the proposed midpoint. At its final value $Z$ all unscaled slacks are independently checked strictly between zero and $.0002 I$. Write $V=\sum a_\sigma P_{i\sigma}(Z)$. The [decrement estimate](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#error-from-evaluating-this-center) applies with
$$
 r_0=\frac{.0002(|V_{11}|+2|V_{12}|+|V_{22}|)}{(1-e)\sqrt{1140}},
 \qquad \eta=\frac{e r_0}{1-r_0}.
$$
Indeed, the Frobenius norm of a symmetric variation dominates the norm of its three independent coordinates, and each of 1140 terms bounds the negative Hessian below by $(1-e)^2/.0002^2$ times the identity in those coordinates. Thus $-\eta Z\preceq g-Z\preceq\eta Z$. By the operator norm in the $Z$ inner product, the error in entry $i,j$ is at most $\eta\sqrt{Z_{ii}Z_{jj}}<2\eta$. The interval calculation uses this last radius in every entry and rechecks positive definiteness on the entire resulting box. At all six seam evaluations $\eta<1.3\cdot10^{-25}$.

For coordinate indices $p,q$ suppress the summation indices on $P,a,S$. Differentiating the stationarity condition once and twice gives
$$
 L(g_p)=\sum a\sigma P (G_i)_p P,\qquad S_p=a g_p-\sigma(G_i)_p,
$$
$$
 L(g_{pq})=\sum a\left[\sigma P(G_i)_{pq}P+
 P S_p P S_q P+P S_q P S_p P\right].
$$
These formulas follow from $P_p=-P S_p P$. The three-column linear solves use the basis of symmetric matrices with coordinates $(11,12,22)$ and outward ball arithmetic. The helper named triple forms $P S_p P S_q P$ plus its transpose.

Write $g$ in these coordinates as $(E,F,G)$. The covectors of Christoffel symbols of the first kind are
$$
 A=(E_u/2,F_u-E_v/2),\quad B=(F_v-G_u/2,G_v/2),
 \quad C=(E_v/2,G_u/2).
$$
The last calculation uses
$$
 K=\frac{F_{uv}-(G_{uu}+E_{vv})/2+
        \langle C,C\rangle_{g^{-1}}-\langle A,B\rangle_{g^{-1}}}
        {EG-F^2}.
$$
All derivatives here refer to the exact center. No differences of nearby numerical center values are used.

## Why a jump excludes an exact immersion

On either open smooth cell the intrinsic curvature of a $C^2$ isometric immersion equals its extrinsic Gauss curvature. For completeness, in the displayed numerator replace the first three second-derivative terms by
$$
 \langle X_{uu},X_{vv}\rangle-|X_{uv}|^2
$$
for a parametrization $X$. Direct product differentiation gives this identity for smooth $X$ by cancellation of all third derivatives. For $C^2$ maps it follows in distributions by local smoothing in $C^2$, since the metric converges in $C^1$ and the displayed right side converges uniformly. The Christoffel terms remove exactly the tangential products of the second derivatives. Hence on a smooth cell equality holds pointwise by continuity. The extrinsic expression with normal projections is continuous across the seam for any $C^2$ immersion, since the differential retains rank two there. This contradicts each pair of disjoint intervals. The obstruction applies to the specific fixed comparison. The physical reference motion remains a certified approximate solution at its earlier 74.75 ppm bound for a different smooth comparison.

## A local rule for changing the target

**Proved.** Consider a fixed material chart and a $C^2$ rule
$$
 h=\Phi(p,G_1,\ldots,G_m)
$$
from a tuple of positive definite first fundamental forms at one material point to a positive definite form. The inputs come from arbitrary $C^2$ immersions of a patch that are smooth up to a straight interface on each side. Suppose the one-sided Gauss curvatures of $h$ always agree at the interface, for every such choice of immersions and every interface direction. Then on the full product of positive definite cones
$$
 \Phi(p,G_1,\ldots,G_m)=Q(p)+\sum_{i=1}^m w_i(p)G_i.
$$
Conversely any such $C^2$ coefficients preserve agreement of the two curvature limits wherever the result is positive definite. If the rule fixes the diagonal, $\Phi(p,G,\ldots,G)=G$ for every $G$, and gives positive forms for all positive inputs, then $Q=0$, all weights are nonnegative and they sum to one. Permutation symmetry in all inputs forces equal weights.

To prove this choose linear coordinates with transverse direction $n$ and interface direction $t$. Brackets denote the jump across the interface. The tensor is $C^1$, and mixed derivatives involving a tangential direction have matching one-sided traces by tangential differentiation of the common first jet. Consequently the curvature formula gives
$$
 [K_h]=-\frac{[\partial_n^2 h](t,t)}{2\det h},
 \qquad
 [\partial_n^2 h]=\sum_i D_i\Phi\,[\partial_n^2 G_i]
$$
in this basis. For each individual immersion $X$ the only possible jump in its third derivatives is the pure transverse one. In the dual basis write $\nu(n)=1,\nu(t)=0$. Then
$$
 [\partial_n^2 G_i]=\nu\otimes a+a\otimes\nu,\qquad
 a(v)=\langle[\partial_n^3 X_i],dX_i(v)\rangle .
$$
Every such $a$ is possible at an arbitrary tuple of forms. Take affine immersions with the prescribed Gram matrices at the point. Modify the chosen one by adding $y\max(x,0)^3/6$ in the transverse coordinate $x$, choosing $y$ to give the two desired dot products. This is still a local immersion on a sufficiently small patch. It leaves all other input jets unchanged. Thus for every $t\ne0$ the linear map $L=D_i\Phi$ preserves the plane of symmetric tensors $A$ for which $A(t,t)=0$.

The dual of $L$ therefore has every rank-one evaluation $A\mapsto A(t,t)$ as an eigenvector. Its associated eigenvalue depends continuously on the direction of $t$ and belongs to the finite spectrum. The projective line is connected and the evaluations span the dual space. It follows that $D_i\Phi=w_i I$ at each tuple. For any input component $b$ of matrix $G_j$, pick a different component $a$ among the three independent entries. Equality of mixed partial derivatives gives
$$
 \partial_{(G_j)_b}w_i=
 \partial_{(G_j)_b}\partial_{(G_i)_a}\Phi_a
 =\partial_{(G_i)_a}\partial_{(G_j)_b}\Phi_a=0 .
$$
Integration on the connected product gives the asserted affine formula. The coefficients inherit the stated regularity in $p$ by evaluating on fixed tuples. The jump identity proves the converse directly. The diagonal condition gives $Q=0$ and unit total weight, and a negative weight is impossible by taking just that input to be an arbitrarily large multiple of the identity.

This is a classification of rules preserving the seam condition for **arbitrary** input jets. An individual motion can have special cancellations. It does not impose an affine restriction on metrics obtained by solving a spatial equation or by smoothing across labels. For constant nonnegative weights summing to one, the actual comparison is also the Gram tensor of the $C^2$ immersion formed by stacking the positions $\sqrt{w_i}X_i$ in a Euclidean direct sum. This supplies continuous intrinsic curvature without implying isometric realizability in three dimensions.
