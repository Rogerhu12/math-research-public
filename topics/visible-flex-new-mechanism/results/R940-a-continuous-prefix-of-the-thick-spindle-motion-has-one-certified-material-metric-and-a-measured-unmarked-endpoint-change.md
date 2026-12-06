# A continuous part of the thick spindle motion with a fixed metric

Let \(F_s\) be the complete embedded sphere in the preceding time-dependent tube certificate, with its original material labels. On \(0\le s\le1/8\) the induced tensors satisfy
\[
 (1-\varepsilon)G_0\ \preceq\ (dF_s)^TdF_s\ \preceq\ (1+\varepsilon)G_0,\qquad G_0=(dF_0)^TdF_0,\qquad \varepsilon<8.896071\times10^{-7}.
\]
All the surfaces on this interval have reach at least .4824. The same actual endpoint satisfies
\[
 \delta_E(F_0,F_{1/8})>.00117769150842,\qquad
 .01813778579010<\delta_{\rm mat}(F_0,F_{1/8})<.01814760878916 .
\]
Its marked displacement falls short of \(0.3D_0\), which exceeds \(1.4453\). These results identify the magnitude attained by this particular family. The parameter can be rescaled linearly to \([0,1]\).

## A norm bound on the original material sphere

Write \(t=\sin q,\ w=\cos q,\ A(t)=R(Tt)/w\) and express the three position components in the rotating horizontal frame used in the tube certificate. The unit-sphere tangent columns are \(P=F_q,\ U=F_\phi/w\). The initial columns are \(P_0=(p,0,Tw)\), \(U_0=(0,A,0)\), with \(p=(1-t^2)A'-tA\). The full tensor error is formed as
\[
 H=(P_0,U_0)^T(\delta P,\delta U)+(\delta P,\delta U)^T(P_0,U_0)
       +(\delta P,\delta U)^T(\delta P,\delta U).
\]
At every real sample the verifier encloses all three entries, including \(H_{12}\). The square root at the exact polar node encloses the nonnegative real value on the material sphere. At a fixed radial cell, choose the constant diagonal matrix \(D\) from outward lower bounds on \(p^2+T^2(1-t^2)\) and \(A^2\) there. A bound on \(\|D^{-1/2}HD^{-1/2}\|_{\rm op}\) bounds the true relative metric error throughout the same cell.

For each fixed real unit vector \(v\), the quadratic form \(f=v^TD^{-1/2}HD^{-1/2}v\) is a trigonometric polynomial in \(\phi\) of order at most 24 and an algebraic polynomial in time of degree at most 12. The finite metric data are evaluated at all 45 time Lobatto nodes and at a full-circle mesh with 256 nodes. Spatial reflections carry the entire matrix by orthogonal conjugation, so the 65 representatives on one closed quadrant suffice for the operator norm. The univariate radial functions need an additional remainder. On each intersection of a physical meridian piece and a spline interval the code uses a complex disk about the radial interval midpoint of radius four times its half-width. If the disk touches the branch cuts of a chosen expression, the real interval is bisected first.

The radial function \(f\) has a regular analytic continuation even at \(t=1\). For the horizontal components, both differentiated plane harmonics in \(P,U\) have only even powers of \(w\). The vertical components of both columns are \(w\) times polynomials in \(t\), and in each Gram product two such factors give \(1-t^2\). The reference polar factor has \(A^2=T(H_{\rm cap}+Tt-c)/(\lambda^2(1+t))\). The disk check separates its numerator and denominator from zero. No complex square root of \(1-t^2\) is required at the pole. On the waist the code bounds \(1+T^2t^2\) and \(1-t^2\) away from zero. On the intermediate cap the compact polynomial correction uses the same denominator check as its underlying cylindrical coordinates.

For any polynomial in a Bernstein basis, the absolute sum on the complex disk is bounded by the greatest absolute control times \((|\xi|+|1-\xi|)^n\). Apply this to the known physical polynomial pieces, the exact quintic displacement controls and their degree-four derivatives. The archived three nodal arrays enter through one uniform absolute bound for their time interpolation coefficients. The resulting positive \(M\) bounds \(|f|\) on the entire disk, for every real angle, time and unit vector. Division by the minimum entry of \(D\) accounts for its normalization. Cauchy's coefficient bound gives a uniform error \(\eta\le M/(3\cdot4^d)\) between \(f\) and its degree-\(d\) midpoint Taylor polynomial on the original interval. The radial degree is increased until \(\eta<4\cdot10^{-12}\). The Taylor coefficients need not be evaluated.

At a real extremum, the derivative of a trigonometric polynomial \(g\) vanishes. Bernstein's inequality twice gives \(\|g''\|_\infty\le n^2\|g\|_\infty\) for order \(n\). If all points are within angular distance \(h\) of a sample, Taylor's bound gives the norm multiplier \(1/(1-n^2h^2/2)\). A polynomial on an ordinary interval is evaluated at affine images of \(\cos\theta\); its Lobatto nodes obey the same angular bound. For radial norm multiplier \(c_r\), angular multiplier \(c_\phi\), time multiplier \(c_s\), and greatest enclosed sampled operator norm \(L\), the resulting bound is
\[
 \sup_{\rm cell}\|D^{-1/2}HD^{-1/2}\|_{\rm op}
       \le c_r(c_\phi c_s L+\eta)+\eta .
\]
This comparison is applied for each real \(v\) before taking the supremum over \(v\). Controls, samples, multipliers and the analytic remainder all use outward enclosures.

One self-contained verification of the Bernstein inequality uses the \(2n\) shifts \(a_j=(2j-1)\pi/(2n)\) and coefficients \(c_j=(-1)^{j-1}/[4n\sin^2(a_j/2)]\). Their absolute sum is \(n\), by differentiating the log-derivative of the sine product on equally spaced shifts. The finite Fourier transform \(L(k)=\sum_j c_j e^{ika_j}\) has vanishing second differences for \(-n<k<n\), as the factor \(2-2\cos a_j\) cancels the sine square and leaves a geometric sum. The endpoint values are \(L(\pm n)=\pm in\). Thus \(L(k)=ik\) for all \(|k|\le n\), establishing \(g'(x)=\sum_jc_j g(x+a_j)\) and the required norm bound.

## Both physical displacements

The diameter of the initial centrally symmetric sphere equals twice the maximum radial distance \(\sqrt{R(z)^2+z^2}\). An outward one-dimensional enclosure gives
\[
  2.40886185805559 < D_0/2 < 2.40886485571336 .
\]
The final image contains an antipodal pair whose half-distance exceeds 2.41004254722177, at \(t=124608831881097/140737488355328,\phi=0\). Consequently its Hausdorff distance from every rigid copy of the initial image is at least the certified half-diameter difference above.

The three independent fixed spatial reflections act by the same three material involutions throughout the embedded motion. They preserve octant signs for each material point. Applying the squared-distance average to its eight sign orbit, every rigid map has a largest marked error at least the pointwise distance between its initial and final absolute-coordinate triples. The unchanged coordinate signs and the identity rigid map give \(\delta_{\rm mat}=\sup_p|F_{1/8}(p)-F_0(p)|\). At \(t=0,\phi=0\) a directed evaluation gives the reported lower bound. Restricting the quintic spline controls on all original intervals, with 48 angular sectors per quadrant, gives the reported upper bound everywhere.

The first calculation, run 47591485148, job 145898658966, certifies both endpoint displacements and the first 64 deterministic continuous metric domains, with a carried upper bound \(8.896070844493763\cdot10^{-7}\) on those domains. The original real square-root evaluation lost its nonnegative domain when enclosing the pole. The continuation bounds the true real tangent there and carries the original completed prefix from its job log. Run 47593239470, job 145904245542, carried 27,424,800 original site evaluations and paid 2,805,075 further sites in the final five domains. The 69 domains cover the complete sphere and time interval; the largest outward result was 8.896070844493763e-7. An intervening recovery job stopped before any numerical work when its log client required an explicit raw-output option. Artifact 15963218831 contains 2059 bytes and has SHA-256 `b9532b720d86f596557c591cb85e1ebe685162e672c24da5851eaa23adc9cfa9`. The original endpoint geometry receipt is artifact 15963031315, SHA-256 `141af6e7951c178b2bbc5b07d5676afa770eff30937196c571f0dff0e2f139a4`. All statements refer to the time-polynomial controls of artifact 15961209675, SHA-256 `9a515a789d5b8acb82d14b2966488cd65ad22f704724c5457378b5facb62ca10`.

[Complete physical movie and its all-time tube](./R940-one-continuous-motion-of-an-extended-ellipsoid-capped-sphere-has-a-certified-whole-normal-tube-and-a-positive-unmarked-endpoint-distance.md) · [Metric verifier](../scripts/r940_bound_the_full_spindle_metric_from_chebyshev_and_fourier_nodes_with_an_analytic_radial_remainder.py) · [Endpoint displacement verifier](../scripts/r940_enclose_the_unmarked_and_entire_marked_displacements_at_the_common_metric_prefix_endpoint_of_the_extended_spindle.py) · [First calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47591485148) · [Polar continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/47593239470)

The bound certifies the actual polynomial motion on the stated fixed interval. A sequence on the same metric, parameters and time interval with errors decreasing to solver precision still has to be constructed for requirement 5. A corresponding refined mesh export is also outstanding.
