# Focal curvature, a second foot and an intrinsic test on a thick sphere

Let \(X\) be a \(C^{1,1}\) embedded closed connected sphere with outward unit normal \(N\) and reach at least \(r>0\). Take \(S=dN\), so outward-positive principal curvatures belong to \([-1/r,1/r]\) almost everywhere. Call a foot saturated at this chosen radius if either a principal curvature has modulus \(1/r\), or one of its radius-\(r\) tangent spheres has a distinct second foot. Almost-everywhere saturation is an additional hypothesis on the surface. Merely knowing its global reach gives no such condition at an individual foot.

## What a positive-area set of distinct contacts entails

Fix \(\sigma=\pm1\) and use the center map \(c_\sigma=X+\sigma rN\). At almost every foot where \(I+\sigma r S\) is invertible and the signed tangent sphere has another foot, the partner has
\[
 q=p+2\sigma rN(p),\qquad N(q)=-N(p).
\]
Here \(p,q\) denote world points. Indeed the nondifferentiability set of the Lipschitz map has zero area and its image has zero two-dimensional Hausdorff measure. The area formula gives the same conclusion for the image of its rank-deficient differentiability points. The rest is covered up to area zero by countably many bi-Lipschitz pieces. At almost every point of any two coincident images their approximate tangent planes agree. Removing the exceptional values and pulling back to a rank-two sheet again loses zero source area. The tangent plane to each image sheet is the actual tangent plane at its foot, since \(I+\sigma r S\) acts within that plane. The normals at two feet must therefore be parallel. Both radii have the same sign, since the center is in the interior or exterior of the original body. Equal normals would give the identical foot. Opposite normals give the displayed partner.

The two oppositely signed open tangent balls based at any two feet are disjoint. Squaring the two center separations and adding them gives
\[
                          r|N(a)-N(b)|\le |a-b|.
\]
Apply this to pairs of partners at a density point of the contact set and take difference quotients in every tangent direction. The density theorem supplies sequences with any prescribed limiting direction. This yields
\[
           r|Sv|\le |(I+2\sigma rS)v|,\qquad
           (1+\sigma r\kappa)(1+3\sigma r\kappa)\ge0 .
\]
The first factor is strictly positive on the signed nonfocal sheet. Therefore **ordinary inward contact requires \(\kappa_{\max}\le1/(3r)\)** there, and **ordinary outward contact requires \(\kappa_{\min}\ge-1/(3r)\)**. These are almost-everywhere statements on sets of contacts. At a globally supporting foot the closed outer tangent ball has just that foot in the supporting half-space, so only the inner sign can have a second foot.

## How much exposed focal curvature a saturated sphere needs

Set \(\mathcal N=\int_\Sigma \max(-K,0)\,dA\), using the signed Jacobian of the outward Gauss map. At almost every spherical direction \(n\) the support point is unique by differentiability of the convex support function. The area formula allows us to discard all directions coming from exceptional material points, parabolic feet, or points of nondifferentiability of \(N\). At a remaining supporting foot the second form is positive definite, by the supporting plane and the nonvanishing of \(K\). For almost-everywhere saturation, such a foot either has a positive focal principal curvature \(1/r\) or it belongs to the inward paired set.

On the paired set the partner map has differential \(I-2rS\) tangentially at its density points. Its two eigenvalues lie in \([1/3,3]\) by the preceding bound. Thus this map on the measurable paired set also has a countable bi-Lipschitz decomposition up to a null set. At almost every partner the shape operator, using the same tangent plane, is
\[
                 S_q=-S_p(I-2rS_p)^{-1}.
\]
Indeed one differentiates \(N(q)=-N(p)\) on this density set. Consequently the partner is a positive-\(K\) foot with negative definite outward second form. At its direction \(-n\) there is a different positive-\(K\) supporting foot. The outward Gauss map has degree one, so that direction also has a negative-\(K\) foot. The signed counting formula for Lipschitz maps applies at almost every direction. Integrating the count and using invariance of the spherical area under the antipodal map shows that the image of inward-paired supporting feet has measure at most \(\mathcal N\). Thus the spherical area of the normals of **focal supporting feet** is at least \((4\pi-\mathcal N)_+\).

## A test using only the actual intrinsic metric

Suppose now the induced metric is smooth on the interiors being tested. On \(0<K<r^{-2}\) set
\[
 F=(1-r^2K)^{-1},\qquad
 H=(1-r^2K)^3(\nabla^2 F+KFg)
 =r^2(1-r^2K)\nabla^2K+2r^4\,dK\otimes dK+
        K(1-r^2K)^2g .
\]
At almost every nonumbilic positive focal supporting foot there is a nonzero real \(v\) satisfying **both**
\[
               H(v,v)=0,\qquad (\nabla_v H)(v,v)=0 .
\]
Here is the density argument. Write the distinct eigenvalues \(k_1,k_2\) in a smooth local orthonormal principal frame \(e_1,e_2\). At a density point of \(k_1=1/r\), its successive derivatives through order three vanish for almost every point in this level set. This follows by iterating the differentiability and density lemma on the preceding vanishing jets. Take \(v=e_1\) and let \(a=\langle\nabla_1 e_1,e_2\rangle,\ b=\langle\nabla_2 e_1,e_2\rangle\). Codazzi gives \(a=e_2k_1/(k_1-k_2),\ b=e_1k_2/(k_1-k_2)\); the Gauss equation is \(K=-e_1b+e_2a-a^2-b^2\). At the stated vanishing jets we have \(a=e_2a=0\), \(k_2=rK\) to the required order, and \(b=e_1\log F\) to first order. Hence \(\nabla^2 F(e_1,e_1)+KF=0\). This equality holds on a full-measure subset of the level set. At its density points its derivative also vanishes. Since \(\nabla_1e_1=0\), this gives the cubic equation above. Umbilic exposed focal points have \(K=r^{-2}\).

The positive-curvature regularity needed here is local. In a compact subdisk with smooth intrinsic metric and \(K>0\), a \(C^{1,1}\) isometric immersion is locally uniformly convex up to choice of the normal, and its material position is locally \(C^{2,\alpha}\). In a height direction sufficiently close to this normal the Darboux equation has uniformly definite Hessian and smooth coefficients. Local Schauder bootstrapping gives the higher derivatives used above. Three linearly independent directions in the same open normal cone give this for all components of \(X\). This argument uses local positive curvature only. See [Conti, De Lellis and Székelyhidi, Corollary 4](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/iso60.pdf), and [Schulz, Theorem 1](https://doi.org/10.1017/S0004972700028653).

Let \(U\) denote the measurable region \(0<K<r^{-2}\) where \(H\) is definite. The preceding lower bound on focal directions and \(\int K_+\,dA=4\pi+\mathcal N\) imply the intrinsic necessary inequality
\[
                      \int_U K\,dA\le2\mathcal N .
\]
A test requiring fewer point evaluations is available on connected **real analytic metric cells**. Form the binary quadratic \(P(v)=H(v,v)\) and binary cubic \(Q(v)=(\nabla_vH)(v,v)\). A common nonzero real root forces their homogeneous resultant to vanish. Its zero set is intrinsic, since invertible frame changes multiply the resultant by a nonzero factor. In an analytic frame the resultant is analytic even across \(K=0\) and \(K=r^{-2}\), using the polynomial expression for \(H\). A single rigorous nonzero value anywhere in a connected analytic metric cell proves the nonumbilic focal set in that entire cell has zero positive Gauss mass. It also rules out identically \(K=r^{-2}\) on that cell, so its umbilic focal set has zero mass as well. If such witnesses cover the cells up to area zero and \(\mathcal N<4\pi\), **no realization of that metric with reach at least \(r\) can be saturated almost everywhere at \(r\)**. The Gauss-map count itself started at \(C^{1,1}\); smoothness of \(X\) is never required across a parabolic curve or a spline seam.

For a positive-error conformal realization \(e^{2f}g\), these tests use its own intrinsic curvature. A small uniform bound on \(f\) by itself does not transport the curvature mass or the Hessian test from the frozen reference \(g\). A fixed-input refinement converging exactly to \(g\) does permit the test on its exact limiting realizations. The existence of a complete one-ppm motion still needs all the other requirements in the topic.


## A central interior ball can replace the negative-curvature test

Suppose a closed ball \(\overline B(O,b)\) is contained in the enclosed body. If a globally supporting foot \(p\) at a regular direction \(n\) has paired inward contact as above, its partner is \(p-2rn\) with outward normal \(-n\). The partner's exterior radius-\(r\) ball has center \(p-3rn\). Its interior is disjoint from the central interior ball, forcing
\[
                          |p-3rn-O|\ \ge\ b+r .
\]
Thus any positive area of directions where *every* supporting foot violates this bound must be supplied by focal supporting feet under the saturation hypothesis. The same argument uses any known interior ball and does not require its center to be a symmetry center.

In particular take \(b=r\), set \(H=\max_{p\in\Sigma}|p-O|\), and assume \(r<H<5r\). At a maximizing foot \(p_0=O+Hn_0\), any supporting foot \(p\) in direction \(n\) satisfies \(n\cdot(p-O)\ge H\,n\cdot n_0\), so
\[
 |p-3rn-O|^2\le H^2+9r^2-6rH\,n\cdot n_0<4r^2
 \quad\hbox{when}\quad n\cdot n_0>\frac{H^2+5r^2}{6rH}.
\]
The cutoff is strictly less than one in the stated range. Focal supporting normals therefore occupy at least
\[
                  2\pi\left(1-\frac{H^2+5r^2}{6rH}\right)>0
\]
of spherical area. If all analytic material cells have passed the nonzero resultant test, this already contradicts almost-everywhere saturation, regardless of the amount of negative curvature. For \(b>r\) the angular cutoff uses \(H^2+9r^2-(b+r)^2\) in its numerator. For a centrally symmetric embedded sphere of reach at least \(r\), the center ball is interior as proved by the [signed-distance and central reflection argument](https://github.com/Rogerhu12/math-research-public/commit/8939dcf3); alternatively it suffices to prove interiority and the ball for the particular family. Central symmetry also gives \(H=D/2\). The diameter or supporting cap here belongs to the same instantaneous surface whose saturation is tested.


## The exceptional squared radii of a fixed analytic metric

Keep the intrinsic metric fixed and put \(\tau=r^2\). At any material point, every coefficient of \(H\), and of its completely symmetrized covariant derivative, is polynomial of degree at most two in \(\tau\). The connection depends only on the fixed metric. The five rows of the homogeneous Sylvester matrix therefore give a polynomial of degree at most ten. If a single material sample in an analytic cell gives a nonzero determinant at one trial radius, the polynomial at that sample is nonzero and has at most ten roots. At every other positive radius the entire cell has zero focal supporting normal area under the hypotheses above. Thus, for finitely many such cells, the union of the exceptional radii is finite. An open admissible interval of radii has a choice avoiding all exceptions. This statement concerns saturation at the chosen radius. Passing to a smaller radius changes that condition, even when an existing rolling-ball bound remains valid.

There is a version with a single analytic cell. Use the round heat operator on each coordinate of a smooth initial material sphere. At every positive heat time its coordinates are real analytic, and as that time tends to zero they converge in every finite derivative norm available. One can instead approximate a globally \(C^2\), piecewise smooth position in \(C^2\), with \(C^5\) convergence on a compact subdisk of a smooth piece, by the same operator. Indeed cut the position off in a larger smooth disk around this compact set. The complementary part is supported a positive distance away and contributes arbitrarily small derivatives there by the off-diagonal heat kernel bounds. A nonzero determinant at an interior point of that disk persists because its value is continuous in the position five-jet at that point. The smoothed induced metric is analytic on the connected sphere, so the single witness controls its entire focal supporting set. A time-uniform smoothing of an existing compact family in \(C^2\) preserves strict diameter, two-sided reach and marked-motion inequalities with their margins, and commutes with round orthogonal material symmetries and linear world symmetries. This construction changes the initial physical surface and its intrinsic metric. The one-ppm requirement must still be verified for the changed family and its chosen common metric.

### Three physical grids on the eighteenth-degree sphere

The native evaluator used the complete polar position arrays of the actual eighteen-degree motion. It evaluated the intrinsic jets of its frozen comparator \(W\) in the common weighted product immersion, and the intrinsic jets of the physical initial sphere \(G_0\) separately. The Gauss second fundamental forms used the projection onto the orthogonal complement of the *joint* two-dimensional tangent plane. The finest quadrature at \(R=.298832\) returned the following. These are numerical evaluations.

| Metric | Minimum and maximum sampled \(K\) | \(\int K_-dA\) | \(\int K_+dA\) | Positive Gaussian mass on the definite quadratic region | Minimum, over the 30 radial pieces, of the largest sampled absolute resultant |
|---|---:|---:|---:|---:|---:|
| Frozen \(W\) | \(-6.03842484,\ 9.91813768\) | 8.97182409 | 21.53819470 | 6.64814788 | .00340286 |
| Physical initial \(G_0\) | \(-6.45326547,\ 9.89325876\) | 9.08743600 | 21.65380662 | 6.89940545 | .00897271 |

Both signed curvature integrals agreed with \(4\pi\) within \(9\times10^{-14}\) on this quadrature. On the two preceding quadratures the negative masses for \(W\) were 8.97646990 and 8.96975638. For \(G_0\) they were 9.08955304 and 9.08590355. The definite-region masses fall short of twice the respective negative mass by 11.29550029 and 11.27546655. Thus the definite-region integral alone gives no exclusion on either frozen metric. On both grids' finest samples, the largest values of \(R^2 K\) were .88569530 and .88347360, respectively. A directed witness of \(1/3<R^2K<1\) would already obstruct an absolutely saturated \(C^2\) sphere with differentiable Gaussian curvature by the [curvature interval theorem](R940-a-closed-sphere-with-one-curvature-saturated-in-absolute-value-almost-everywhere-is-round-under-differentiable-gaussian-curvature.md). A finite grid does not certify a supremum or any resultant inequality.

The complete run contains all three grids, both radii, and the point coordinates of the selected witnesses on every radial piece. Its source commit is `6cbbbd8150e8f34cd839178a6ecdee386e2825eb`, job `150679538046`, artifact `16625362765`, SHA-256 `4f7ff086c418e259a567c18d9faa1d65b988a4e64d0c253019667c55f542ee82`. [Native run 48989186951](https://github.com/Rogerhu12/math-research-public/actions/runs/48989186951)


### Directed witnesses on all thirty analytic radial cells of both actual metrics

The `focal_witnesses` subtask of [run 48997741101](https://github.com/Rogerhu12/math-research-public/actions/runs/48997741101) completed all 120 requested witnesses: the 30 open radial cells of each of the frozen comparator \(W\) and the actual initial metric \(G_0\), at both \(r=.29883\) and \(r=.298832\). Job 150706878464 printed `DIRECTED PHYSICAL FOCAL-RESULTANT WITNESSES 120 MISSING []`. Its output `directed-intrinsic-focal-resultants-on-the-actual-two-metrics.json` is in artifact 16630459888, SHA-256 `f1c28acbcda0db5e0e6c0e6e322f2b0e9586287192490b396641d15fd481b304`. The later failure in that job concerns a separate quadratic area/scale comparison. The [actual physical evaluator](../scripts/r940_certify_the_intrinsic_focal_resultant_on_the_analytic_radial_cells_of_the_actual_time_polynomial_sphere.py) used the full common product tangent projection for \(W\), the ordinary initial tangent projection for \(G_0\), precision 200, and genuine Cartesian jets through degree five. The [frozen configuration](https://github.com/Rogerhu12/math-research-public/blob/f55bf02da5ba3732de6d0aa1c210480a8d38c247/topics/visible-flex-new-mechanism/computations/20261212-certified-collar-of-the-calibrated-continuous-equatorial-metric.json) identifies both radii and the three permitted true interior stations.

Consequently at the two listed radii every \(C^{1,1}\) isometric realization of either metric having the specified reach has zero spherical area of positive focal supporting normals. The coordinate edges, polar point and spline seams have zero material area and their Lipschitz Gauss images have zero spherical area. For a realization merely assumed saturated almost everywhere at either radius, the preceding counting argument therefore requires \(\int K_-\,dA\ge4\pi\). The separate Gauss-mass grids above remain numerical.

There is also a radius-independent conclusion about the two actual metrics. Neither has **any nonempty open patch of constant intrinsic Gaussian curvature**, of any sign or value. On such a patch \(H=K(1-r^2K)^2g\) is covariantly constant, so both rows of the cubic in the Sylvester determinant vanish. Analytic continuation on any intersected open radial cell contradicts its directed nonzero witness even at just the first trial radius. Each nonempty open set meets a cell interior; reflections cover the other octants. Gauss–Bonnet forces at least one open positive-curvature subpatch for each metric. In particular neither metric can be the exact induced metric of any selected critical sphere on which every nonnegative-curvature open patch is spherical. That last implication requires the particular variational selection which gives the spherical-patch theorem. No curvature data are transported from these fixed metrics to bodies at positive tensor error.

## A single equal-area waist rules out every round comparator by more than thirty percent

Let a physical closed sphere have area \(A\) and a simple curve of physical length \(P\) separating two regions of area \(A/2\) each. Suppose a metric \(g\), under any material registration, satisfies \((1-e)g\le G\le(1+e)g\), \(0\le e<1\). In its own coordinates the two regions have areas \(a,b\ge A/[2(1+e)]\) and the shared boundary has length \(l\le P/\sqrt{1-e}\). This uses the two-dimensional area Jacobian and retains the true separating curve through the change of labels.

For a round comparator of any radius, spherical isoperimetry gives \(l^2\ge4\pi ab/(a+b)\). The right side increases in each of \(a,b\). Consequently
\[
 e\ \ge\ \frac{\pi A-P^2}{\pi A+P^2}.
\]
For the true initial eighteenth-degree sphere, its horizontal mirror interchanges the two regions, \(P=2\pi(1.0477)\sigma<6.30\), and \(23.548645811<A<23.548646189\). Every round comparator therefore has \(e>.30166\), allowing arbitrary relabeling and independent changes of world scale. The scale independence follows since both \(\pi A\) and \(P^2\) scale quadratically. The waist length uses the [actual physical multiplier](./R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md). The area uses the [directed disk integrals](https://github.com/Rogerhu12/math-research-public/commit/0870fe64c3132e4eec8e4826c549b8739ad83381).

There is a quantitative constraint on general smooth targets. Put \(a_-=A_{\rm lo}/[2(1+e)]\), \(a_+=A_{\rm hi}/[2(1-e)]\), \(L^2=P_{\rm hi}^2/(1-e)\). On **each** topological disk the Bol inequality \(l^2\ge4\pi a-(\sup K_g)a^2\) yields \(\sup K_g\ge(4\pi a_- - L^2)/a_+^2\) when its numerator is positive. On the whole sphere, a positive lower curvature bound \(k\) gives \(l^2\ge k ab\) by normalized Lévy–Gromov comparison, since the model sphere has curvature \(k\). Thus \(\inf K_g\le L^2/a_-^2\), with the same bound immediate when the infimum is nonpositive. The estimates apply to smooth metrics and to piecewise smooth \(C^1\) metrics with a continuous intrinsic Gaussian curvature, by smoothing in charts when the metric is \(C^2\), or by the corresponding upper and lower curvature comparison for a metric of bounded integral curvature. For the numeric bounds it suffices to use the smooth case or piecewise \(C^2\) metrics with matching first jets and uniformly bounded second derivatives, smoothing their scalar curvature bounds on compact subsets and then across the seams. For background see G. Bol, *Isoperimetrische Ungleichungen für Bereiche auf Flächen*, Jahresber. Dtsch. Math.-Ver. 51 (1941), 219–257, and [Cavalletti and Mondino, Theorem 1.2](https://doi.org/10.1007/s00222-016-0700-6).

At \(e=10^{-6}\) each disk therefore has \(\sup K_g>.78097\) and the whole sphere has \(\inf K_g<.28630\), in the original physical length units. The same argument covers all convex combinations of the nineteen actual knot metrics, including combinations with zero weights. Both the combination and the initial metric lie in \((1\pm.000610)W\) by the proved whole-motion bound, hence they are within \(e=.001222\) of one another. Each disk then has \(\sup K>.77742\) and the sphere has \(\inf K<.28735\). The latter estimates require the curvature regularity just specified. The round-target exclusion itself only uses lengths and areas.

Finally, suppose an exact critical realization has continuous intrinsic \(K\) and the property that every nonnegative-curvature open patch is spherical of one fixed radius \(R\). Gauss–Bonnet makes \(\{K>0\}\) nonempty. On this open set \(K=R^{-2}\), so continuity also makes the set closed. Connectedness gives a round metric on the entire sphere. The length and area test excludes this type of critical realization for **all** continuous-curvature near targets above, even when it is sampled under completely new labels. The requirement on critical realizations is essential to that last statement.
