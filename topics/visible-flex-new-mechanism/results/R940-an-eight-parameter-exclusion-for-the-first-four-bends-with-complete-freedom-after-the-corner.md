# An eight-parameter exclusion for the first four bends with complete freedom after the corner

**Proved.** Keep the original [diagonal construction](./R940-four-diagonal-transverse-strips-close-exactly-through-the-entire-opening-of-the-two-pole-meridians.md) through the transverse lead, and the directions and lengths of the first four cylindrical segments. At each of the two end times independently allow **each of the four signed curvatures to change by up to .16** from the respective original shooting solution. Leave everything beyond the fourth corner free. Even with this freedom no closed filling can have both reach at least a tenth of initial diameter in both poses and a common squared metric comparison at tolerance $.0001$. We allow all sufficiently small roundings in the sense of the original construction, keeping the meridian marks and the corner placement and normal within the small perturbations specified below. No endpoint condition on the rest of the diagonal or assumption on intermediate times enters the proof. This gives a design constraint for changing the angles and lead station.

Use the [common tangent inequality](./R940-a-common-midpoint-tangent-excludes-every-thick-closed-filling-of-the-four-diagonal-strips.md) on the same corner and the same $11\pi/48$ meridian station. We can no longer use the ninth corner for diameter. But the initial opposite middle points of the two meridians alone give diameter greater than $8.95$ since the limiting horizontal radius is
$$
           .46+1.4\sin(.01)/.01+2.62\cos(.01)>4.4798.
$$
Use $R=.895$. The reach test forces $|k_j|\le 1/R<1.118$ on every retained cylinder. It also does so in the limit of vanishing cutoffs by the constant subportions of the bends. The old shooting corrections at the anchors change the trial curvatures by less than $.00001$ by the anchor estimate in the preceding comparison. Thus take independent trial-centered boxes of radius $.161$ intersected with $[-1.118,1.118]^4$. We first compute for the limiting bends.

## Interpolation in the four curvature variables

Let $X$ be the world chord directed from corner to meridian, $N$ the corner normal and $M$ the fixed meridian normal in the given pose. Divide each of the four intervals into twelve equal pieces, of lengths $w_i$. Use the original projected bend widths $h_i$ and put
$$
        L_i=(5-i)\ell/9,\qquad \theta_i=w_i h_i,\qquad i=1,\ldots,4 .
$$
The first and second partials of the normal in coordinate $i$ have norms at most $h_i,h_i^2$. The corresponding chord bounds are $L_i h_i,L_i h_i^2$. Indeed all the subsequent tangent vectors are products of rotations with only one varying factor, of angular derivative at most $h_i$. Within its own bend use the corresponding fractional angle. Integrate over the remaining path length.

Write $U_j=\sum_i L_i^j\theta_i^2/8$ for $j=0,1,2$. Multilinear interpolation gives errors at most $U_1$ for the chord and $U_0$ for the normal by telescoping the four positive linear interpolation operators. If $b$ is the least initial length at grid vertices, the least anywhere in the box is at least $b-P$ where $P=\sum_i L_i\theta_i/2$ by the nearest vertex. Therefore the second partials of the length have bounds $h_i^2(L_i+L_i^2/(b-P))$. A better lower bound for the length on the whole box is
$$
                     b-U_1-U_2/(b-P).                               \tag{1}
$$

For the other box fix the dual parameters $h=.712,\ p_1=.10,\ p_2=.28,\ \gamma=.69$ of the common tangent test. For each unit $V$ the quantity
$$
        X\cdot V/R +m_1(V\cdot N)^2+m_2(V\cdot M)^2
$$
is convex in $(X,N)$. At vertices use the upper bound by completion of the square in that test. Its right side uses $|X|^2/R^2$ and the two signed dot products of $X/R$, avoiding normalization of the chord. If the greatest such bound is $b_1$, convexity and the interpolation errors bound the quantity everywhere, uniformly in $V$, by
$$
                     b_1+U_1/R+2m_1 U_0 .                           \tag{2}
$$
Indeed the interpolated normal has norm at most one. No interpolation of the matrix inverse or of a chosen maximizing direction is used.

## Computation and slack

Run [the two boxes](../scripts/r940_bound_the_first_four_oblique_bends_over_two_independent_curvature_boxes.js) in Node without arguments. There are $13^4$ vertices per pose. For the initial pose $b>1.27489,\ P<.014$ and the loss in (1) is below $.000046$. For the final pose the maximum unscaled chord at vertices is below $1.220$, the two scalar diagonal entries of the dual test are above $.87,3.88$ and its determinant exceeds $2.67$. The computed $b_1<1.37244$ and the extra cost in (2) is below $.000052$. The required lower bound $2\sin h+c_1+c_2$ exceeds $1.37329$.

The same $4096$-panel integral and rotation bounds as in the preceding comparison apply, with $|h_i k_i|<.50$ for the first four bends. The geometry error at any one vertex is below $2\cdot10^{-7}$ in chord norm and $10^{-9}$ in the normal. For the dual upper expression the two by two inverse has norm below $2$ by the trace and determinant bounds. Its input dot product vector has norm below $2$, and $|X|/R<1.4$. The quadratic form error from these geometry errors is below $.000004$, allowing an additional $10^{-8}$ for final arithmetic. No accumulation occurs between vertices. In particular after these allowances and sufficiently small rounding we may subtract $.0001$ in (1) and add $.0001$ in (2). The final chord remains shorter than $2R$ by the chord interpolation bound.

The initial chord then forces the last intrinsic half length in reach units to exceed
$$
       \frac{1.27489-.000046-.0001}{2(.895)}
                       \sqrt{\frac{.9999}{1.0001}}>.712.
$$
But (2) is below $1.37244+.000052+.0001<1.37329$. This rules out all the stated endpoint changes jointly. The conclusion does not apply to independently changed bend directions, lengths or meridian geometry.
