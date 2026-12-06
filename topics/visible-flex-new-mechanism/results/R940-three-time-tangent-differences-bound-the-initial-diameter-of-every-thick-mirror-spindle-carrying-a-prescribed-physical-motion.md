# Finite-time tangent differences bound every thick baseline for a prescribed material displacement

Consider the material displacement \(D_s(p)=F_s(p)-F_0(p)\) of the stored extended-cap spindle. Choose a different embedded initial sphere \(B(p)\), a scalar \(a\ne0\), and \(0<T\le1\). For the family \(Y_h=B+a D_{Th}\), \(0\le h\le1\), suppose that every induced metric is within relative eigenvalue error \(10^{-6}\) of one common positive tensor. The tensor can be freely chosen. Suppose \(B\) has reach at least \(0.1\operatorname{diam}B\), its material waist is its fixed set for a horizontal spatial mirror, and \(B\) intertwines that reflection with the prescribed material involution. Then, at the selected endpoint,
\[
  \frac{\delta_{\rm mat}(Y_0,Y_1)}{\operatorname{diam}B}<0.142807 .
\]
For the complete displacement schedule \(T=1\), the ratio is less than .099091. Hence every member of this class misses the requested marked ratio .3. The initial surface and common metric may be changed together. The calculation applies to the prescribed displacement trajectories in the original material labels.

## Eliminating the unknown initial tangent

Write \(W=\partial_\phi B/(aT)\) along the waist and \(G_j=\partial_\phi D_{T h_j}/T\). If \(\varepsilon\) is the common-tensor tolerance, comparison of each tensor with the actual initial tensor gives
\[
 \left|2W\cdot G_j+|G_j|^2\right|\le e |W|^2,\qquad e=\frac{2\varepsilon}{1-\varepsilon}.
\]
This estimate allows \(W\) and its length to vary with the angle. For any real weights \(\omega_j\) set \(c=|\sum_j\omega_j|G_j|^2|\), \(b=|\sum_j\omega_jG_j|\), and \(M=\sum_j|\omega_j|\). Multiplying and summing yields \(c\le 2b|W|+eM|W|^2\). Thus
\[
  |W|\ge \frac{c}{b+\sqrt{b^2+eMc}}
\]
when \(c>0\); zero is always an available lower bound. The same selected weights apply to the whole angular and endpoint-time cell. Integrating the maximum of these lower bounds gives the stated lower bound on the initial waist length divided by \(|a|T\).

The planar waist curve \(C\) inherits the initial sphere's reach. If a planar point has distance less than \(r=0.1\operatorname{diam}B\) to \(C\), its unique closest point on the closed sphere must lie in the mirror plane. It belongs to \(C\). The open planar radius-\(r\) tube around \(C\) consequently has area \(2r\,\operatorname{length}C\), by integrating both signed offset lengths up to any \(r'<r\) and passing to the limit. Its diameter is at most \(\operatorname{diam}B+2r\). The planar isodiametric inequality gives
\[
  \operatorname{length}C\le1.8\pi\,\operatorname{diam}B.
\]
The identity rigid alignment also gives \(\delta_{\rm mat}\le |a|\sup_p|D_T(p)|\). Combining these estimates compares a necessary initial diameter lower bound with the diameter allowed by the \(0.3\) marked threshold.

## The actual trajectory

The archived finite time polynomial has degree at most six and no constant displacement term. Consequently \(D_{T h}/T\) extends polynomially through \(T=0\), and \(D_T/T\) has six time Bernstein control fields. On every radial knot interval the verifier bounds the actual three displacement components of each of those six control fields in 48 angular sectors per quadrant. The convexity of the Euclidean norm bounds the supremum over every material point and every endpoint time.

At \(t=\sin q=0\), the zero mode has rotating-frame azimuth derivative \((0,a_0)\). For a positive even mode put \(u=a_n+b_n,\ v=b_n-a_n\). Its horizontal azimuth derivative is
\[
 (-(nu+v)\sin n\phi,\ (u+nv)\cos n\phi).
\]
These expressions directly evaluate the prescribed true material derivative. The program uses times \(h_j=1/4,1/2,3/4,1\), and compares every pair. Candidate weights come from the time ratio and from dyadic approximations to ratios of midpoint tangent components. Only the subsequent outward bound on the full angular and temporal cell enters the result. Four quadrants of the *prescribed displacement* give the same scalar bound; the new initial waist need only have the single stipulated horizontal mirror.

In a second calculation, the time-Chebyshev coefficients of \(|\partial_\phi D_s|^2\) of orders 7 to 12 are invariant under adding any common initial tangent. Indeed \(2W\cdot\partial_\phi D_s\) has degree at most six. Each such coefficient \(c_k\) requires \(|W|^2\ge\pi |c_k|/(4e)\), since the Chebyshev integral of an error bounded by \(e|W|^2\) gives this coefficient bound. This supplies an independent check on the portion of the temporal metric change that a common baseline cannot alter.

There are 1,024 closed azimuthal intervals per quadrant and 16 closed intervals for (T). The lower bound on initial waist length divided by `|a|T` is 5.7771147383 over the entire domain. The upper bound on displacement divided by `|a|T` is .1458936171. Thus the initial diameter divided by `|a|T` exceeds 1.0216181860, while the marked target would require this quantity to be below .4863120569. At (T=1) the two corresponding waist length and diameter lower bounds are 8.3258307131 and 1.4723301259. The strongest separately observed high-order time coefficient was the seventh, with absolute value greater than (8.52986\times10^{-9}) at one true material ray.

Run 47593206656, job 145904137501, trigger `48f955059391496e2d9237c404f227244b0f1994`. Artifact 15963726928 has 294585 bytes and SHA-256 `f70ed6976c1314a66a685b40db595391e847fe30e499b981ecead0ac86705264`. It stores the selected weight and verified lower estimate for every spatial and endpoint-time cell, the six independent temporal coefficients and the combined result. No moving coefficients were refitted.

[Saved physical family](./R940-one-continuous-motion-of-an-extended-ellipsoid-capped-sphere-has-a-certified-whole-normal-tube-and-a-positive-unmarked-endpoint-distance.md) · [Complete interval calculation](../scripts/r940_test_every_common_physical_baseline_for_the_stored_three_mirror_spindle_motion_using_its_actual_waist_tangent_changes.py) · [Input](../computations/all-common-baselines-for-the-chosen-extended-spindle-displacement-and-its-scalar-multiples-20261206.json) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/47593206656)
