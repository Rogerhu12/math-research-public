# Two rigid windows in different motions suffice to certify a change of unmarked image

Consider a continuous $C^2$ family of closed connected embedded surfaces with two material patches that move rigidly, each by its own motion. They need not be fixed relative to each other. Choose one mark in the interior of each patch. Suppose their initial and final distances are different. **For all sufficiently small fixed support radii, and all sufficiently small positive heights after the radii are fixed, one of four choices of two genuine protrusions gives noncongruent initial and final surfaces.** No symmetry, centroid condition or orientation at a remote point is required. This applies in particular to the two flat openings specified below.

Use graphs with a common $C^2$ profile, nonnegative and compactly supported, on each rigid window. For the general statement on curved patches take a fixed ambient vector direction at the initial mark with positive outward normal component, transported by the rigid motion, and a graph in this direction over a small fixed planar disk in the orthogonal projection. This avoids any extra regularity assumption on the normal. The choices at both windows are heights $h$ and $2h$. The boundary changes lie in disjoint coordinate neighborhoods, registered to their own windows. To see that they stay clear of the rest of the surface, take slightly larger rigid neighborhoods and use compactness in material and time, separation from the complements, and the graph representation in each neighborhood. The region added in going from $h$ to $2h$ at a given window is the same solid up to a rigid motion at every time. Denote these two moving layers by $A_i,B_i$ at time $i=0,1$.

For the bounded body $\Omega$ use the isometry invariant
$$
 J(\Omega)=\tfrac12\int_\Omega\int_\Omega |x-y|^2\,dx\,dy .
$$
This equals $|\Omega|\int_\Omega |x|^2\,dx-|\int_\Omega x\,dx|^2$ and does not require an origin choice. Let $J_i(a,b)$ be the values for the heights $ah,bh$, $a,b\in\{1,2\}$. At either time the mixed difference
$$
 J_i(2,2)-J_i(1,2)-J_i(2,1)+J_i(1,1)=
 \int_{A_i}\int_{B_i}|x-y|^2\,dx\,dy
$$
cancels the whole original body and both individual contributions. With small enough supports and heights the distances on the right at the two times lie in disjoint intervals, as the two marked distances differ. Both layer masses are positive and individually unchanged in time. Thus the mixed difference of $J_1-J_0$ is nonzero. Some choice has absolute change at least one quarter of that mixed difference in absolute value. A rigid motion of the boundary would map the bounded complementary region as well. Noncongruence gives a strictly positive optimal Hausdorff distance since rigid motions producing bounded error have bounded translations.

## Two actual windows

Start with the [material conventions and fifteen vertices](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md), replacing vertices 0 and 14 by
$$
 (-4.104915244266,.045032267873),\qquad (-2.717167270866,3.070946699038)
$$
respectively. On the 36 original cells use zero on $0,\ldots,7$ and $27,\ldots,35$, use $.9995$ on $8,\ldots,16$ and $.30$ on $17,\ldots,19$. Keep the entries $20,\ldots,26$, endpoint continuation, length $l=3.88$, half smoothing width $.00001$ and phases $0\le\phi\le.86$. There is no additional multiplier. These are the bare openings of the [two rigid arcs](./R940-two-large-rigidly-moving-rim-arcs-can-carry-distinct-saddled-caps-on-a-single-thick-sphere.md). We choose other patches here so as to keep all thirty marked witnesses unchanged. Use the two centers
$$
 p=(-3.5,.05),\qquad q=(3.2,-.4)
$$
in the **original** marked plane and disk radius $.1$. They lie more than $.54$ and $.58$ from their respective closest side lines, by the directed determinant test on all fifteen edges. Their distances to every displacement witness in the two lists of the [weighted comparison](./R940-a-scaled-roll-with-two-large-material-witnesses-and-a-six-condition-developable-return.md) exceed $.65$ and $.81$ respectively.

Uniformly in phase the first center projects on the directrix axis at $x<-2.321$ and the second at $x>2.390$. This follows by testing endpoints and any stationary point of $x$. Hence the entire first patch has $x<-2.221$ and the second $x>2.290$. The curvature vanishes identically in both ranges even on including smoothing. Both patches are individually rigid. For the center distances the cell additions of the weighted comparison, now with multiplier one, give
$$
 2.3171<d_0<2.3173,\qquad 5.4018<d_1<5.4020 .
$$
The same degree-60 trigonometric bounds apply and the displacement correction for smoothing is at most $35(.00002)^2$ per point.

For completeness, applying the same Schur-pivot test to these two unchanged lists with threshold $2.869$ gives the following values within $.00002$ using the preceding cell rules.

| sign | $V$ | pivot 1 | pivot 2 | pivot 3 | pivot 4 |
|---|---:|---:|---:|---:|---:|
| $+$ | 15.098420 | 1.140602 | .024724 | 2.310016 | 2.118140 |
| $-$ | 11.780958 | 4.027695 | .310237 | .480161 | .850059 |

Consequently the marked bound after smoothing is greater than $2.8689$ and an initial diameter below $9.563$ suffices.

For $r=.1$ and $0<h<.001$ take the profile $(1-|z|^2/r^2)_+^3$ in plane coordinates $z$ from either center, along its outward normal. The layers have mass $m=\pi r^2h/4$. Every point in a layer is within $.102$ of its own center. Thus the mixed difference of the final minus initial invariant exceeds
$$
 m^2\big((5.4018-.204)^2-(2.3173+.204)^2\big)>20m^2.
$$
One of the four choices has absolute change greater than $5m^2$.

## Scope in a completion

Suppose the two open patches are retained in any closed completion with strict initial diameter and reach margins and with a common target equal to the original induced metric on the patches. Use the modified induced metric on those patches. It is independent of time and agrees with the original on their outer collars. All the listed material witnesses are unchanged. Smallness in $C^2$ at fixed support radius preserves the strict geometric bounds uniformly in time. For example, if the two-point normal inequality failed for a sequence of heights tending to zero at some intermediate strict radius, pass to limits of times and labels. Distinct labels contradict the original margin. Coincident ones contradict the normal curvature bound by second order expansion in a fixed chart, uniformly for this convergent family. Separation and injectivity follow in the same two cases by the original embedding and the differential lower bound. The initial diameter varies continuously. The selected protrusions and the modified target are to remain fixed under refinement. This lemma concerns a change of image once the metric and reach problems of the rest of the completion have been solved.
