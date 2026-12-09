# R1508 — A thick traveling-torsion movie and a global intrinsic obstruction

**Status.** One explicit connected closed smooth embedded sphere movie satisfies the material-displacement, image-change and all-time thickness targets. Its induced metric varies. Its initial and final metrics are not isometric under any material registration, even though their curvature and area forms agree at the same material points and every integrated local intrinsic differential invariant agrees. It is not a common-g solution and gives no quantitative one-ppm exclusion.

The [complete standalone source and full proof](../scripts/r1508/traveling-torsion-source-and-proof.json) is the original14760B package, Git f4112f178184d3e20054f4bf25f98513ba9d2d19. It contains traveling_pipe.js, traveling_pipe_certificate.js and traveling-pipe.md. The mathematical equations and exact integrals define the smooth motion; the point evaluator uses finite quadrature. The [complete original80-bit return and separate root check](../notes/2026-12-09-traveling-torsion-original-return.json) retain the original N=65536 calculation. It has not been rerun for this publication.

## One surface and one entire motion

Let s∈[-U,U], U=6.8, q∈R/(2πZ), t∈[0,1]. The constants are S=3.7,P=3.1,w=.8,epsilon=.0001,c(t)=2.34(1-t),kstar=pi/6.9. These displayed terminating decimals denote exact rationals here; the accompanying BigInt certificate encloses their discretizations.

Let J be the even probability mollifier proportional to exp[-1/(1-y²)] on |y|<1, rescaled to width epsilon. With H(v)=10v³-15v⁴+6v⁵ on[0,1], extended constantly outside, set
k=J*[kstar(1-H(2(|s|-S+.5)))],
T_c=J*[(17/5)(1-((s-c)/w)²)_+^4].
The positive part is taken before its fourth power. The centerline and its frame satisfy
gamma'=e, e'=k n, n'=-ke+T_c b, b'=-T_c n
from the same initial position and orthonormal frame at s=-U. The lateral surface is gamma+a(n cosq+b sinq).

Both straight terminal pieces receive the same fixed convex cap, moved by the actual terminal frame. Its proper meridian u has
theta(u)=int_0^u chi(v/d)dv,
R(u)=int_u^V sin(theta(v))dv,
h(u)=int_0^u cos(theta(v))dv,
where d=1/20, chi is the explicit smooth step in the whole proof, and V=pi/2+d/2. Set a=R(0). The transition is flat at the cylinder seam and agrees with a round sphere on an open pole neighborhood. It yields a C-infinity closed sphere and a strong spatial-C-infinity movie, hence the requested C² regularity. In particular there is no cut edge, unresolved pole or relabeling substitute for an actual motion.

The cap has a,h(V)∈[1,41/40], and each cap point lies at distance at most41/40 from its terminal centerline station. The proof uses the positive excess measure du-dtheta of mass1/40, rather than a sampled cap bound.

## The all-time radius-one normal tube

Adjoin both infinite straight rays to the centerline. Its total curvature is exactly pi and 0≤k≤kstar. Put Rstar=1/kstar. For two stations with intervening total curvature l≤pi, take the tangent at the station of half that curvature. Projection of the centerline chord on this tangent is at least
Rstar int_0^l cos(y-l/2)dy=2Rstar sin(l/2).
Each endpoint normal vector with length<Rstar has a projection with absolute value<Rstar sin(l/2). Thus open normal disks of radius Rstar at distinct stations are disjoint. If l=0 they lie in distinct parallel planes. This is a global estimate and is uniform over the entire torsion movie.

For each lateral offset |r|<1, its radius is a+r<Rstar. A cap offset has radial and axial coordinates
R(u)+r cos(theta(u)), h(u)+r sin(theta(u)).
They remain in the correct ray's normal disks; the radial coordinate is positive off the pole and the axial coordinate is positive off the seam. The cap meridian has curvature≤1, and the same angle-bisector estimate makes its open radius-one normal strip injective. These statements, including the seam and tip charts, prove global injectivity of the whole open normal tube. Consequently
reach(F_t(S²))≥1 for every t∈[0,1].

## Whole initial diameter and full Euclidean material quotient

The fixed-point certificate treats both end times with N=65536,80-bit arithmetic, a Cayley frame integrator and explicit continuous error allowances. The frame allowance includes the full L¹ change from smoothing the raw coefficients, the integrated midpoint error, Cayley error and integer rounding. The position allowance then controls the true integral-defined centerline. At the initial time513 retained stations cover every centerline point; checking every station pair, adding the covering radius and cap bound, bounds the actual initial diameter.

The original integer return, with quantum Q=2^80, gives

| Quantity | Exact returned integer divided by Q | Strict decimal consequence |
|---|---|---|
|Initial diameter upper bound|11540663168651738226079194/Q|D0<9.547|
|Final physical tip-chord lower bound|14859596860174275512751220/Q|L1>12.291|
|Half the increase in the labeled tip chord|2553676478267534728503821/Q|delta_material>2.112|

All intermediate frame, position and raw-chord integers are retained in the full receipt. The [small exact consequence checker](../scripts/r1508/check-original-scalar-consequences.js) only cross-multiplies those original integers; it does not repeat the original spatial calculation.

For any rigid motion, translations cancel in the two material tip differences and every orthogonal map preserves chord length. The triangle inequality therefore makes half the chord-length increase a lower bound for the maximum registered material displacement. The exact integer check proves
delta_material/D0>.221.
The final diameter is at least its physical tip chord. Since absolute diameter difference is at most twice the Hausdorff distance, for every rigid placement of the two images,
d_H(F_1(S²),QF_0(S²)+b)>1.37.
The independent exact comparison also gives
reach(F_t(S²))/D0>.1047
for the same actual movie at all times. The later diameter may exceed D0, as the topic permits.

## Equal local intrinsic data do not supply a global common metric

In the actual fixed material coordinates, put d0=1-ak cosq. The lateral metric, area form and Gauss curvature are
g_c=d0² ds²+a²(dq+T_c ds)²,
dA=a d0 ds dq,
K=-k cosq/(a d0).
Thus K and dA are identical at every material point for all times, including the rigid caps. The torsion pulse and a neighborhood of its support lie entirely within the constant-curvature plateau k=kstar. There the local metric in the pulse translates in s. The remainder is unchanged and independent of s on the plateau. Subtracting the zero-pulse value before integrating shows that the integral of every isometry-natural local intrinsic scalar of any finite differential order is constant. The same is true for smooth functions of finitely many such scalars.

A global intrinsic measurement still distinguishes the two metrics. The minimum-curvature set is exactly the compact arc
q=0, |s|≤B=S-.5-epsilon.
Its unordered endpoints are intrinsically defined. On this arc, with the positive-coordinate-trace convention,
Delta_g K
=kstar/[a(1-akstar)²] * [1/a²+T_c(s)²/(1-akstar)²].
Strict unimodality of the mollified pulse makes its unique maximum the point s=c. The arc's intrinsic line element is
sqrt((1-akstar)²+a²T_c(s)²)ds.
Its excess above (1-akstar)ds is symmetric about c and supported strictly inside the arc. Hence the absolute difference of intrinsic arc lengths from that marked point to the two endpoints is exactly
2|c|(1-akstar).
It is positive initially and zero finally. Any global isometry would preserve the minimum-curvature arc, its unordered endpoints, the Laplacian maximum and these two intrinsic lengths. None can identify the initial and final metrics. Allowing arbitrary re-registration therefore does not turn this motion into an exact common-g movie.

This obstruction concerns exact intrinsic isometry. No numerical C⁰-strain threshold follows from it. The original approximate point reader and this strict geometric certificate also do not constitute same-input refinement of the Gram error to solver tolerance. The common-g construction required by the topic remains open.
