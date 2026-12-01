# A single material chart across both D2 waist seams

On the finite physical parent with native SHA-256 `221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91`, the inner-wall peak remains above nine percent after the inner rim is restored. We moved both material coordinates across J3, J4 and J5 in one map. The rotation phase and the original R395 target stay fixed. The cutoff of the retained 216-piece band and the inner equator have the identity two-jet.

Write \(q\) for the arclength of the unmarked radial target from the inner equator to the retained cut, \(Q\) for its total length and \(x=q/Q\). This coordinate is continuous through both flat-chart seams. The new material label is
\[
 x'=x+\sum_{i,k}c_{ik}B_i(x)\cos(ku)/L,\qquad
 u'=u+\sum_{i,k}d_{ik}B_i(x)\sin(ku).
\]
Here \(u\) is the corotating angle. The upper half uses the same map conjugated by its original D2 identification. The normalized radial coordinate has thirteen spans. The ten active cardinal cubic splines have centers \(2,\ldots,11\) in span coordinates. Both displacements vanish with their first two derivatives at both ends. The radial displacement has frequencies zero through six, and the angular displacement has frequencies one through six. The literal scaling factor \(L=2.282881076306275\) comes from the pricing grid. The chart means the exact finite coefficients on the normalized original meridian.

The scalar controls have SHA-256 `30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77`. On each closed radial span at most four translates of the cubic are active, and both the cubic and its first derivative have absolute value at most \(2/3\) in span coordinates. Summing the absolute values of the active controls using upward 80-bit dyadic rounding, and using \(L>1\), gives the following exact upper bounds on the two row sums of \(D(\Phi-\mathrm{id})\):
\[
 \frac{214012301271497678751744}{3626777458843887524118528},\qquad
 \frac{87981792581067098021888}{3626777458843887524118528}.
\]
Both are less than .06. Extending the displacements by zero in \(x\) and periodically in \(u\) gives a contraction equation for the inverse on the universal cover. Thus \(\Phi\) and its inverse give a global \(C^2\) diffeomorphism of the cylinder. The fixed ends allow gluing to the retained band and the reflected half. Composition preserves each physical image, including its reach whenever the parent has a bound. The endpoint material chord used on the retained band is unchanged. At 113 interior points, inverse composition differed from the input by at most \(2.23\times10^{-16}\); central differences of the map and its two-jet differed by less than \(9.06\times10^{-10}\).

The optimizer takes both signs of the generalized metric spectrum. If \(I v=\lambda H v\), \(v^THv=1\), and \(H=(D\Phi)^T g(\Phi)D\Phi\), then the derivative with the spatial position frozen is \(-\lambda v^T(\delta H)v\). Each accepted step is rescored using the nonlinear inverse-Jacobian formula and the target circumference at its changed radial label. Eight steps were accepted on the 40-radial/58-angular training grid. The maximum changed from .0928178424272 to .0890283199356.

| Independent radial/angular counts | Cell offset | Initial maximum | New maximum | New maxima on J3 / J4 / J5 |
|---|---:|---:|---:|---|
| 74 / 116 | .419 | .0928565821769 | .0902027151176 | .08950625 / .08871797 / .09020272 |
| 117 / 181 | .133 | .0928709243646 | .0904918171071 | .08965056 / .08873961 / .09049182 |

The counts refer to each curved chart. The short flat chart has one quarter as many radial subdivisions, rounded up. The independent meridian quadratures give lengths 2.28288111720349 and 2.28288111810481. These observations use the unmarked graph and numerically differentiated target factors. The four localized static marks contribute additional terms to the full reference and position. This experiment pays the exact chart invertibility gate; whole marked Gram bounds for this reparametrization remain open.

The chart evaluator, exact derivative bound and inverse are in `scripts/3f95_short_waist_d2_whole_meridian_mark.cjs` at `a7c900627145d0fecaf348825118df097a3ff3b8`. The optimizer and independent evaluations are in `scripts/3f95_short_waist_d2_whole_meridian_mark_fit.cjs` at `fcbb1d9a759127886cd7e01b47afeef828793884`. Run the latter with the circularized input directory, its full SHA above, and an output JSON path. The current V8 run reproduced the complete 130-coefficient SHA on a second execution.
