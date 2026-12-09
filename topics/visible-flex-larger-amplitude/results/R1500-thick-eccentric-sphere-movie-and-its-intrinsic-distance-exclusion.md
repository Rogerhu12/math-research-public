# R1500 — an entire thick eccentric sphere movie and a quantitative intrinsic-distance exclusion

The explicitly defined closed sphere in the [whole source/proof/receipt package](../scripts/r1500/eccentric-thick-sphere-full-source-proof-and-returns.json) satisfies the strong spatial-C², embeddedness, material-displacement, nonrigid-image and uniform-reach conditions. Its fixed-material common-metric condition fails by a strict analytic amount. It is therefore not a solution of this topic.

## The single physical family

Use the exact constants H=1.15, flat roof radius Rf=3.8, rounded-side curvature radius R=1.06, ramp length eps=.03, eccentric cap center b=3.05, Enneper scale mu=12, hard-cap radius A=.30 and outer collar radius B=.68. The complete source gives the quintic cutoff, its primitive, both side-meridian real integrals and a globally invertible material chart. All numbers are exact decimal rationals; pi and the integrals have their mathematical values. The numerical reader uses Gauss quadrature only to display the short side ramps.

Each roof has a compact Enneper saddle at (b,0) with a matching C² collar and a disjoint broad bump at(-1.65,0), radius1.8, height.48. Its bump height is .48 max(0,1-|p-c|²/1.8²)^3. The saddle's horizontal map W(v)=bar(v)-v³/(3mu²) is injective on |v|<=B, with minimum differential singular value >=1-B²/mu². A circular open outer roof collar joins the fixed rounded side with matching two-jets. The two roofs rotate through opposite angles -pi*t/2 and pi*t/2, with the actual material chart shifted by the same angle. On the circular collar these operations cancel. Thus the entire surface, both Cartesian poles and every seam form one strong spatial-C² movie.

## Global normal tube, including mixed regions

The package's integer interval verifier covers all4096 adjacent closed transition intervals at72-bit outward rounding. Root independently executed that entire verifier and obtained exactly:
- height upper49866251896811501775 / 2^72 < .011;
- gradient upper301472349154009303650 / 2^72 < .12;
- squared raw Hessian upper3846589872538808089315 / 2^72 < .93².

Transforming the Hessian through W gives
||D²f_C|| <= [.93+(2B/mu²).12/(1-B²/mu²)]/(1-B²/mu²)² < .95.
The broad bump's Hessian norm is <.89. Supports are disjoint, so the whole flatly extended roof satisfies ||D²f||<1. Its height is >1.139.

Taylor's formula makes every normal point at distance<1 from one roof uniquely closest to its base point within that roof. The two roof normal images lie in opposite z half-spaces. Since the boundary gradient vanishes, integration to the nearest edge gives |grad f(p)|<=Rf-|p|. Consequently all short normal points over either roof interior have horizontal radius<Rf.

For the rounded side, write its tangent as(cos beta,-sin beta). Its radial gain is >=R sin beta; its normal's horizontal component is sin beta. Thus its short normal images have horizontal radius>Rf. The vertical side obeys the same strict separation. The side itself belongs to the convex reference body which is the Minkowski sum of its inner unit parallel and the unit ball; this proves its own normal-map injectivity. At the two seam circles normal points have radius exactly Rf and opposite signed heights. These cases exhaust every pair of normal points. Nearest-point existence on the compact surface now proves reach>=1 for every time. No sampled curvature or local-only argument is substituted for this mixed-pair proof.

The side is bounded by sqrt(Rf²+(H-R)²)+R+eps<4.9, and every roof also lies in that radius. Hence the actual initial diameter D0<9.8 and reach>=1>.1D0.

## Actual material and image change

The two material cap centers start at distance2H and end at distance2sqrt(b²+H²). For every full Euclidean motion, their pair-distance change implies maximum material displacement >=sqrt(b²+H²)-H>2.1096>.215D0.

The wide bump gives each half-solid the same nonzero horizontal first volume moment. The saddle contributes zero horizontal first moment and zero volume increment by its angular symmetries. Opposite final half-rotations cancel the horizontal centroids; the vertical centroid remains zero. Volume and raw second moment are unchanged by these rotations, so the centered second moment increases by the squared initial centroid magnitude. This invariant excludes both rotations and reflections. The same image argument survives deleting the entire saddle-height feature, so it is carried by the broad nonminimal bump. Compactness then gives a strictly positive Euclidean-quotient Hausdorff distance.

## The actual common metric is quantitatively excluded

At the initial time a path between the genuine cap centers runs along their nearest east roof radii and the rounded side. Its length is less than
2(.75)sqrt(1+.121²)+2(R*pi/2+eps)+2(H-R) <5.10.
The terminal Euclidean chord has square4(b²+H²)=42.5. If both registered endpoint metrics lie within relative operator error epsilon of one g, length comparison forces
42.5 < [(1+epsilon)/(1-epsilon)]5.10²,
hence epsilon>(42.5-26.01)/(42.5+26.01)>.240.
For maximum orthonormal component error, the elementary operator<=2*component conversion still excludes epsilon<=.120. An arbitrary coordinate-component convention requires its own conditioning.

Even arbitrary continuous exact isometric re-registrations along these same image surfaces cannot evade this pole obstruction: the intrinsic curvature level K=-4/mu² is locally isolated at each moving true Enneper center. The image of its initial label must stay at that moving center by an open-and-closed continuation argument. The numerical positive-tolerance bound above is restricted to retention of the marked polar pair; no uniform arbitrary-re-registration tolerance is claimed.

All three ORIGINAL full Cartesian audits completed at12x16x3,52x72x7,86x112x11. Their metric errors were1.430418,2.106296,2.330198; the final sampled curvature.943397 is only a check, separate from the rigorous tube. Full peaks, norms, grids and original controls remain in the complete18391-byte package, Git blob f8772ba27ffacc720ec3365706b6c9cdf49bc01a. Neither this exact input nor its old fixed collars should receive more metric fitting; a new input must first remove the intrinsic-distance conflict.
