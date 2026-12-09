# R1470 — Two enclosed, noncongruent, strongly displaced polarizations of one closed metric

Only the two endpoints are constructed. Continuously connecting them through immersions of this same material metric is open. Each prescribed endpoint has its own verified normal tube. The argument does not assert that an arbitrary exact infinitesimal bending integrates.

## The metric and a genuine polar mode

Put R=47/100, H=63/100. For −1≤x≤1 and q mod 2π set X=(r(x)cos q,r(x)sin q,Hx), c=√(1−x²), r=RcU(x). Here U is the degree-eight Bernstein polynomial in x² with control values one plus (0,a,2/3,1/3,4/5,4/5,5/6,6/5,2). The coefficient a will be a real root in [1317272000,1317272450]/10¹⁰. The positive U makes X a smooth closed sphere, including both poles.

Take k=2, f=k²−1. On x≥0 put t=atanh x and seek B=c exp(−kt)h(x), up to a constant factor. The normalizing pole value is h(1)=1. Substitution into Bxx+f(rxx/r)B=0 uses V=Utt/U and rxx/r=(V−1)/(1−x²)². In y=1−x the polynomial equation is
```
(2y−y²)U hyy + 2(3−y)U hy + 3[(2y−y²)Uyy+2(1−y)Uy] h=0.
```
The regular series at y=0 is unique. At y=1 define D=−hy−2h. D=0 is exactly Bx(0)=0. The construction, or the uniformly convergent series and successive regular initial value problems, makes D continuous in a. The two endpoint signs from mixed_regular_mode_interval.js are opposite. The same kernel encloses h over the entire parameter interval and all x in (0.9364,1.3456); at the waist h is in (0.9365,0.9366). Choose any root and reflect B evenly to the other hemisphere. The ODE with even analytic coefficients near zero guarantees the genuine even analytic extension. Normalize B so B(0)=−R²/6 and let Z=(r Bx+3rxB)/(2H). Then Zx=2rx Bx/H. In cylindrical coordinates er,eθ,ez define Y=−2Bcos(2q)er+Bsin(2q)eθ+Zcos(2q)ez. Direct differentiation gives sym(dXᵀdY)=0. Near a pole B=c³ times a function analytic in x, and Z=c² times such a function. The horizontal frequencies of B are 1,3 and the vertical frequency of Z is 2. These expressions are smooth in the pole chart (c cos q,c sin q). In particular no finite first latitude substitutes for a regular pole.

Put A=21/10, a_vec=(.030,.042,.025), W=AY+a_vec×X and F±=X±W. Rigid rotation velocity contributes zero to the linearized metric. Both first forms are exactly g=dXᵀdX+dWᵀdW on the identical material sphere, which is everywhere positive definite. This g generally depends on q.

## Directed univariate verification

The complete three-source bundle is in `computations/r1470-polarized-endpoints/`. Run it from that directory with Node:
```
node mixed_regular_mode_interval.js
node mixed_polarized_tube_cover.js
```
The first command verifies the separated endpoint signs and a whole-parameter regular branch. The second regenerates all radial enclosures at order 38 for the stated smaller bracket. All integer intervals use directed fixed-point arithmetic with 162 fractional bits, including non-dyadic rational controls. For A(y)h''+B(y)h'+C(y)h=0 the code translates each polynomial to the local z=(y−y₀)/d chart, multiplying B by d and C by d². At the true pole the m-th coefficient has divisor A₁m(m−1)+B₀m, elsewhere A₀m(m−1). Coefficients are computed recursively from the lower ones. For all remaining m>N the sum of the absolute off-diagonal factors divided by the diagonal is <1, using the explicitly checked bound (Σ_offA−A_lead)N(N−1)+NΣ_offB+Σ|C|<0. Thus every omitted normalized coefficient is bounded by the maximum of the computed absolute coefficients. The step is 1/4 in z. The value and derivative tails are bounded by 2M/4^(N+1) and 2(N+2)M/4^N. Local coefficient matrices depend affinely on a, so the hull of their two translated endpoint coefficients covers all intermediate parameters. Ordinary cells propagate two fundamental columns. The profile call retains only runtime enclosures of their combination for the bivariate cover.

## Diameter, curvature and reach

The reference nonsingular frame on the unit sphere has components ∂θ and ∂q/c, x=sinθ. For any map F, use Fθ,Fq/c and spherical covariant second derivatives Fθθ, Fθq/c+xFq/c², Fqq/c²−xFθ/c. The added tangential first derivatives vanish on contraction with the actual normal. In the north chart write B=c³b(x), b=−R² h(x)/[6h(0)(1+x)²] (h(0) in the x convention). Put
```
u1=c²Ux−xU,  u2=c⁴Uxx−2xc²Ux−U,  b1=c²bx−3xb,  b2=−3u2 b/U,
z0=R(U b1+3u1 b)/(2H),  z1=2R u1 b1/H,  z2=2R(u2 b1+u1 b2)/H−x z1 .
```
Then rx=Ru1/c, rxx=Ru2/c³, Bx=c b1, Bxx=b2/c, Z=c² z0, Zx=z1, Zθθ=z2. The source cancels all singular denominators in every Cartesian jet before interval evaluation. On the south reflect X,Y in z=0 before adding the fixed rigid velocity; meridian and mixed derivatives also change sign. The f=3 terms and double angles are differentiated in the rotating horizontal basis.

For each cell let T1,T2 denote the two first derivatives and n=T2×T1. Let G be their Gram matrix and J the symmetric matrix of the second derivatives dotted with n. The kernel verifies |n|>0 and G±τ J/|n| positive definite by two leading principal minors, with τ=153/1000. Thus every actual principal curvature on both images has |κ|<1/τ. It verifies 4|F+|²<(153/100)² everywhere. In particular the actual initial image has diameter <1.53. On each endpoint it also verifies ν·Q(F−τν)>0 for ν=n/|n|. Here Q+=diag(.54,1.95,.51) and Q−=diag(1.95,.54,.51). The inequalities extend to the genuine poles by continuity of the spherical frames in each angular sector.

For completeness, for each d in [−τ,τ] the immersion F_d=F+dν has its oriented normal ν and QF_d·ν>0. The flow exp(tQ) gives a smooth projection of every nonzero point along its orbit to the round unit sphere. The composite with F_d is a local diffeomorphism and hence a one-sheeted covering of the simply connected sphere. Thus every F_d is embedded. At an intersection with a fixed flow line its flow-time coordinate has derivative 1/(QF_d·ν)>0 as d increases. The closed normal tube is therefore injective for each original map. Compactness and nearest-point normality give reach≥τ. In this convention ν is outward: the origin lies on the inner side of each oriented star-shaped level with respect to this expanding flow.

The quarter-angle sectors use w=tan((q−q₀)/2) from 0 to 1, evaluated through the rational sine and cosine formulas and signed 90-degree rotations. The radial profile is covered on 337 intervals from y=0 to 1. The initial 24 contiguous binary64 angular intervals per sector, both hemispheres and both endpoints are exhaustively split in radius or angle until all margins are strictly positive. The maximum depth is 14; an unresolved leaf counts as failure. Binary64 arithmetic bounds add/subtract/multiply/divide and integer scale with outward padding 2^-49 times the rounded endpoint magnitude plus 10^-297. Each basic operation is rounded once and its extra error is smaller than the padding in the finite ranges used. The square root bounds are squared back; its only vanishing lower bound is for a known nonnegative argument. Local Bernstein evaluations use the exact polynomial derivative control coefficients, the Taylor bound from their convex hull on [0,1], and intersection with this actual domain. All radii, controls, heights, extents and comparison constants use directed rational conversion. The final original 24-interval run checked 231688 cells, accepted 180548 leaves and had zero unresolved cells. The smallest accepted determinant margin was >1.95e−7. A separate 16-interval run is optional and does not contribute cells to this result.

## Two material distances and unequal enclosed volumes

Use the opposite material points q=π/2,3π/2 at x=0. The difference of their two physical chord lengths divided by two equals
```
sqrt((R+d)²+R²(ax²+az²))−sqrt((R−d)²+R²(ax²+az²)),  d=A R²/3 .
```
It is >.3089 by squaring the positive rational sides (equivalently 4Rd>e²+2e sqrt((R−d)²+R²(ax²+az²)) for e=.3089). Any Euclidean isometry translates both endpoints equally and preserves their mutual distance. The maximum material displacement is at least half the chord-length difference, hence >.2D0.

Write oriented volume as (1/3)∫F·(Fq×Fx)dq dx. Its polarization gives V(F+)−V(F−)=2∫W·(Xq×Xx)+2V(W). The first angular integral is zero. Y changes sign under a quarter rotation combined with the corresponding material angle shift, so V(Y)=0; V(a_vec×X)=0 because its image is planar. The coefficient linear in a_vec in the cubic volume of W is proportional to ∫(a_vec×X)·(Yq×Yx). This vanishes: X and Y transform as ordinary vectors under both vertical coordinate reflections with their material reflections, and ∫X×(Yq×Yx) is an axial vector invariant under both distinct reflections. The remaining term follows from (a×v)×(a×w)=a[a·(v×w)]. The tensor ∫Y(Xq×Xx)ᵀ is diag(t,−t,0), where t=−3πH∫rB dx/2, by the angular harmonics. Thus the difference is −3πHA(ax²−ay²)∫rB dx. Here rB=−R³(1−|x|)²U h/(6h(0)), U≥1, and the ground-state bounds imply |∫rB dx|>.0115. The enclosed volumes differ by >.00012. Compactness of rigid motions acting on two bounded compact sets (translations may be restricted to a bounded set) implies their minimized Hausdorff distance is positive. The same argument applies to either orientation of a candidate rigid congruence because the two embedded, outward-oriented boundaries enclose unequal ordinary volumes.


## Independent execution and remaining task

Astra-larger-6b811939-20261207 independently checked the complete derivation and all three source files, then ran the unchanged original kernels in native Node: run48237366201/job148075670762, commit4e667935db647493d2c69dc284024bd138531a7d. Both separated 36-order pole signs and the38-order whole-parameter ground-state enclosure returned. The fresh full24-angle/depth14 cover returned231688 evaluated cells,180548 accepted leaves,zero unresolved. Four minimum slacks were4.0430193326557106e-6,.2956351994874838,1.9501474136096258e-7,.09585321801689198. Its runtime artifact16252611207 has ZIP SHA25600ee5d804dd454041590301d8422b2bdb05f77ea3459c09d4007ab057560ae41. Complete source-and-proof blob7fb85fbdb614824d973ab740d67a83d84e114d96 is20812B.

These are the same two exact endpoint bodies throughout the metric,diameter,material,volume and tube arguments. They do not establish a same-g continuous movie. The separate finite Chebyshev realization and any corrected intermediate XYZ must pay their own actual metrics and whole geometry; the exact endpoint certificates are not transferred to them.
