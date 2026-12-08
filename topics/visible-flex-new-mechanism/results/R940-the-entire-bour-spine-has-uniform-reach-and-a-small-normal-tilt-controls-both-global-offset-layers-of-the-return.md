# Uniform reach of the physical spine and a two-sided normal graph criterion for its complete return

For the [balanced Bour family](R940-the-balanced-physical-bour-return-exceeds-both-displacement-thresholds-and-passes-the-seven-phase-focal-and-ball-checks.md), put \(S=.53555\). The [positive Laurent quotient](R940-a-positive-laurent-quotient-proves-the-actual-bour-spine-curvature-bound-through-every-pitch-and-both-zero-radicals.md) gives \(|\Gamma'|>0,\ |\kappa_\Gamma|<1/S\) at every pitch and longitude.

A spatial arclength interval of length \(L<\pi S\) has no critical chord perpendicular to the initial tangent. Indeed its tangent turns by less than \(\ell/S\) in its first \(\ell\) units, giving \(T(0)\cdot(\Gamma(L)-\Gamma(0))\ge S\sin(L/S)>0\) for \(L>0\). The same observation excludes a return to its starting point.

Now enclose the real cylindrical phase and height on 128 closed pitch slabs and 768 closed longitude intervals. Integrate their true primitive derivatives with the midpoint derivative-oscillation enclosure. Antiperiodicity supplies the second half from the first. Every pair of longitude intervals includes its entire product and shares a single pitch slab. The 37,797,888 interval pairs were discharged as follows.

| Continuous exclusion | Interval pairs |
| --- | ---: |
| One connecting arc has upper length below \(\pi S\) | 16,117,822 |
| Euclidean chord length is strictly greater than \(2S\) | 21,678,437 |
| The chord has strictly nonzero projection on its first endpoint tangent | 1,629 |
| Unresolved | 0 |

This also proves embeddedness. Away from the diagonal a zero chord cannot pass either of the latter two tests, and a positive-length short arc cannot have one. To check the normal tube, its disk bundle map is a local diffeomorphism up to radius \(S\) by the curvature inequality. At a first loss of global injectivity below \(S\), two distinct boundary points must meet at the same radius. An interior point of one disk bundle neighborhood would, by the inverse function theorem, give a collision at a smaller maximum radius. Transversely intersecting boundary sheets likewise intersect at smaller radii. At first contact the two sheets have collinear normals. The radial normals of these sheets point from their two distinct footpoints to the point of contact. Equal radial normals would give equal footpoints, so they are opposite. The chord is then perpendicular to both tangents and has length less than \(2S\), excluded above. Compactness and local injectivity give the limiting contact when taking the infimum of possible radii, so every pitch has \(\operatorname{reach}(\Gamma)\ge S\). The calculation used run 48016381229, job 147306324856, artifact 16147053729, 5150 bytes, SHA256 0d9c0f65660d3a18ac5df88cdab8148dfc09f6b036dd1fa37b32421bb4e19aec.

## The two offset layers of a normal graph

Let \(\Gamma\) be any smooth closed embedded curve with reach at least \(S>0\). Write \(d\) for its distance function on \(0<d<S\). In that tube, the Hessians of both \(d^2/2\) and \((S-d)^2/2\) are bounded above by the Euclidean identity as quadratic forms. To see this, use the radial direction, the circular direction in the normal plane and the longitudinal direction with the normal vector parallel transported in the normal bundle. In these three orthonormal directions the eigenvalues of \(\operatorname{Hess}d\) are respectively \(0,1/d,-k/(1-dk)\), where \(k\) is the signed curvature component toward the chosen radial vector. Since \(k\le 1/S\), the last eigenvalue is at least \(-1/(S-d)\) and at most \(1/d\). Substitution gives the two asserted upper Hessian bounds.

Let the embedded material graph be \(Y=\Gamma+A\,n_w\) on the normal circle bundle, with unit normal \(N\), \(c=N\cdot n_w>0\), and \(\|\mathrm{II}_Y\|_{\mathrm{op}}<1/r\). Assume
\[
             r<\min\{A,S-A\}\,c
\]
at every material point. For \(-r\le b\le r\), \(z(b)=Y+bN\) remains inside \(0<d<S\) by the triangle inequality. Along this unit-speed straight line, the Hessian bounds above give
\[
 (d^2/2)'(b)\ge Ac+b>0\quad(-r\le b\le0),\qquad
 ((S-d)^2/2)'(b)\le -(S-A)c+b<0\quad(0\le b\le r).
\]
In particular \(N\cdot\nabla d(z(b))>0\) on every layer. The curvature condition makes \(Y+bN\) an immersion. Its radial projection to the normal circle bundle is thus a local diffeomorphism. It has degree one by the homotopy to \(b=0\), hence it is globally a graph for every \(b\). On a fixed normal ray, differentiation of the intersection with a layer gives \(d\rho_b/db=1/(N\cdot\nabla d)>0\). The layers are disjoint and the graph has reach at least \(r\).

The unaltered circular torus over this spine has reach at least \(\min(R,S-R)=.2671558381\ldots\) for \(R=.2683941618330342\). This exceeds one tenth of the [rigorous whole initial diameter upper bound](R940-the-complete-initial-bour-torus-diameter-is-below-2p6701439-and-interior-phases-retain-a-measured-focal-margin.md). For the actual balanced torus, the height vanishes outside \(|w|<.62\). The altered sector still requires its complete tilt and second-form inequalities. The global two-foot argument for the spine already includes all points of that curve.
