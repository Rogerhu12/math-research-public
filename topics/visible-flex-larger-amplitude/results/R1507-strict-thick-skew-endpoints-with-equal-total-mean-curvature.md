# R1507 — A strictly thick noncongruent endpoint pair with a common metric and equal total mean curvature

Status: a new pair of actual closed embedded spheres satisfies the endpoint metric, thickness, material-displacement, image and total-mean-curvature conditions below. No continuous isometric movie between them has been constructed. Endpoint certificates do not certify any interpolation.

## The input is the arc-1 meridian, not the earlier level-six word

Use the exact degree-8 seed-0 Jost input retained in R1499's separate-input section, with base H in(2.798944,2.801046), and the global inverse-meridian construction proved in [R1503](R1503-globally-analytic-waist-switches-and-exact-polarized-inputs.md), as identified by the complete source packages below. This is not R1499's degree-12 seed-5 title mother near H=2.1119. The new inverse-meridian height and metric have their own certificates below. Freeze the actual35 meridian-shape controls and A from arc-1 of run48352507037. Its complete input SHA256 is c90747f1b581ab6f65e66b9f25e17eb718f809b093e9ba42568bb86454d57df3; A is the exact binary64 word whose shortest decimal representation is.3234279559760785. Vary only the horizontal scale m.

The skew search's level6 is a label for v=(.018,.026,.01). It does NOT mean the old35-control level-six input f752269651d26db67b16544dc0fbc5004d13d05a8ae704ef100cb8b92bad05c9, which had A=.24885174617965486 and m=.8654413519557714. In particular their diameter and tube proofs cannot be exchanged. This corrects the ambiguous shorthand “new level6” in earlier handoff reports.

All fixed numerical constants in the new source, including v,A,the35 controls and certification constants, mean their exact binary64 values. The scale mH below is an implicit real root, not a rounded numerical approximation to it. This distinction matters because the interval constructor iv(a) gives[a,a]; outward arithmetic then encloses operations on that fixed real input.

Let X=(r cos q,r sin q,f), Y=(-2B cos³q,2B sin³q,Z cos2q), M=diag(1,m,1), S=MX, U=A M^-T Y. The exact inverse construction has
Z=(rB'+3r'B)/(2f'), sym(dX^T dY)=0,
with r,B,f'>0 on the open upper meridian and globally regular polar charts. Define
F±=S±(U+v cross S).
Since dS^T dU=A dX^T dY and [v]cross is skew, both maps induce exactly the same entire first form for every m in the certified interval. The input sphere and the material registration are fixed.

## Whole-sphere geometry on one common m interval

The complete [new source, proof and all4+4 original returns](../scripts/r1507/arc-one-skew-mean-and-endpoint-tube-complete.json) is23600B, Git46a25517e8f4de3fe8e928a749f3a214a92310e4. The original four geometric budgets enclose EVERY m in[1,1.000174000000007], the latter endpoint being the exact binary64 outward upper endpoint. They cover both hemispheres, both angular half-turns and the genuine polar limits.

The fixed positive matrix is Q=diag(1,1,.6). Write W for the outward unnormalized normal, I for the actual first form and IIraw for its unnormalized second form. The four independent tests and their complete returns are:

| Test | Original visits | Accepted radial leaves | Unclassified | Smallest positive margin |
|---|---:|---:|---:|---:|
|Initial F+ radius bound|56738|2696|0|.000009575046939325137|
|Both Q-support bounds|64122|2696|0|.000005590278155054267|
|Same definite branch at K>0|43136|2696|0|.2588660662509706|
|Both focal operator bounds|1316746|5647|0|7.526894974067779e-7|

All four use order52 and8 initial subdivisions per each of337 real meridian cells. The last budget used8598 visited radial cells, maximum radial depth5 and angular depth8. Its conditions are mu |W| I ± IIraw positive definite. The sign test either establishes negative curvature or proves a positive paired diagonal/trace product; it imposes no artificial sign on the negative-curvature region.

Let Dcert,tau,mu denote the exact binary64 constants3.1485,.315,3.171. The radius test gives D0<Dcert by central inversion. The support inequality is
W.QF |W| - tau W.QW>0,
and the focal test gives ||S_shape||op<mu on both endpoints. Exact rational arithmetic verifies mu*tau<1 and10tau>Dcert.

For every normal layer F_s=F+sN, |s|≤tau, the support test gives N.QF_s>0 and the focal test makes its tangent derivative invertible. Projection to the sphere of oriented trajectories of x'=Qx is therefore a proper local diffeomorphism from S² to S², hence a global diffeomorphism. On a fixed trajectory its trajectory parameter lambda has derivative
d lambda/ds=1/(N.QF_s)>0.
Thus distinct normal layers are disjoint. The entire open normal tube is injective and each endpoint has reach≥tau. The chosen normal is outward; both enclosed volumes are positive. This proves the endpoint reach bound, including the global separation part.

A conservative decimal rendering, independently checked against the exact machine words, is
D0<3.148500000000001,
reach>.3149999999999999.
The exact comparison10tau>Dcert proves the requested normalized endpoint thickness without relying on these printed decimals.

## Full E(3) material displacement and genuinely different images

At the two waist-axis antipodal material pairs, half the difference of the endpoint chord lengths is
Lx=4A/[sqrt((1+A)^2+vy²+vz²)+sqrt((1-A)^2+vy²+vz²)],
Ly=4A/[sqrt((m+A/m)^2+m²(vx²+vz²))+sqrt((m-A/m)^2+m²(vx²+vz²))].
Translation cancels in each pair difference, and every element of O(3) preserves the compared chord. Consequently max(Lx,Ly) is a lower bound for the full Euclidean-quotient material discrepancy, with no restriction to orientation-preserving rigid motions. The uniform outward interval return is
delta_mat≥.6465758211485519 (the exact returned binary64 lower bound).
The independent integer check gives delta_mat>.64657582114855 and delta_mat/D0>.20535.

For the signed volume difference, put J=int_0^1 rBf' dx>0. Polarization gives the exact identity
Vol(F+)−Vol(F−)
=6pi A m[(1+vy²)/m²−(1+vx²)]J.
For completeness, the unskewed cross terms follow from the angular integrals
int Yx nx=-3pi J, int Yy ny=3pi J, int Yz nz=0,
with all off-diagonal integrals zero. The pure k=2 cubic and the term with two U factors and one skew factor vanish by the coordinate symmetries; the pure-skew determinant vanishes. The remaining term uses cof([v]cross)=v v^T and gives the displayed vy²/m²−vx² correction. This identity uses the same physical S,U as the interval certificates.

The zero-volume scale is mV=sqrt((1+vy²)/(1+vx²)). The strict interval return already gives
(1+vy²)/m²−(1+vx²)≥.000003855620268389232
throughout the full certified m interval. The root's separate [exact-binary scalar checker](../scripts/r1507/exact-binary-endpoint-consequences.js) also proves the separation with BigInt arithmetic on the actual fixed words. In particular it does not substitute the neighboring exact decimal rationals for v. Since both images have positive outward volume, the gap is an absolute-volume gap and excludes congruence even under ambient reflections. Compactness of O(3) and bounded translations then imply strictly positive rigid-quotient Hausdorff discrepancy for the two images.

## A strict root for total mean curvature, on the same input

Let M(m)=int H_- dA_-−int H_+ dA_+, using outward normals. At fixed radial x, write d=|W|² and n=trace(cof(I)(IIraw_-−IIraw_+)). The total difference is the upper-hemisphere integral of n/d over the full azimuth; the usual half-mean factor cancels the hemisphere factor.

The numerator and denominator have trigonometric degrees at most15 and12. Under an angular half-turn, rho=sqrt(1-x²) changes sign in their ring representation. The averaged rational density is
(n0 d0−(1-x²)n1 d1)/(d0²−(1-x²)d1²).
This removes the polar square root before taking two radial derivatives. The source encloses the actual positive denominators on each angular/radial box; it never deletes a pole tail.

For d∈[a,b], the reciprocal Chebyshev remainder after degree j is at most
2 r^(j+1)/(sqrt(ab)(1-r)), r=(sqrt(b)-sqrt(a))/(sqrt(b)+sqrt(a)).
Choose j=floor((2Q-16)/12), so multiplying the reciprocal approximant by n leaves trigonometric degree<2Q. The full2Q equally spaced midpoint sum is exact on that polynomial. The supplied angular remainder is conservative. The actual midpoint radial correction uses the enclosed Taylor coefficient f''/2 and the exact number of angular nodes in each interval.

All four original integral budgets, including the unresolved coarse ones, are preserved:

| m value | Order / radial subdivisions / Q | Actual radial cells | Enclosure of M(m) |
|---|---|---:|---|
|1|52 /16 /128|5392|[-.000025142647434285072,.00009059991771270512]|
|1.000174 enclosed outward|52 /16 /128|5392|[-.00006404825334581288,.000051700632304589855]|
|1|64 /64 /256|21568|[.00003154777674249959,.00003360219435268461]|
|1.000174 enclosed outward|64 /64 /256|21568|[-.000007354647689257939,-.000005300113669783519]|

Thus M(1)>0 and M(1000174/10^6)<0. Continuity yields an exact mH∈(1,1000174/10^6), strictly below mV. Choose any such root; the entire geometry, material and volume certificates hold for it, and its two total mean curvatures are exactly equal. No uniqueness claim or identification with the finite sampled root1.0001456903293726 is needed.

The mean run48357051628 and geometry run48357547843 used immutable validated blobs and Actions input artifacts. They performed no checkout or git pull. Their exact original job IDs and every terminal scalar return are in the complete package. No hourly pull is invented for those science jobs; the publishing workflow separately pulls and checks instructions.

## Preserve the earlier distinct inputs and all original returns

The [old short-input endpoint proof and every original focal/support return](../notes/2026-12-09-old-short-input-endpoint-tube-complete.json),8941B,Git3b9b5dbb8ccc6d52eb6571875bb1ab54dd24f443, certifies the DISTINCT f752 input: D0≤2.821586856138,reach≥.2822,material>.20381663D0 and unequal positive volumes. Its total-mean difference+.0214 is numerical and unbalanced. Its45555 unresolved3.535 focal leaves and the successful3.54 order52/order64 budgets are all retained. This does not turn its failed full movies into solutions.

The [complete earlier mean and eight-skew record](../notes/2026-12-09-original-mean-arcs-and-eight-skew-returns.json),29449B,Git2700e844ad70ebe69320ed1a937f947e7b1d56cd, retains four old zero-skew integral budgets and every original level0–7 skew calculation, including all brackets, independent guards and runtime artifact identities. The old zero-skew root was the congruent axis-exchange branch; it was not the new noncongruent input proved here.

The scalar checker and its [full original return](../notes/2026-12-09-exact-binary-endpoint-consequences.json) recheck only the exact word identities, volume-factor sign and numerical consequences of already completed whole-domain proofs. They do not repeat any native geometry or mean-integration budget.

A whole continuous same-g film, its own all-time embeddedness/reach, and same-input refinement remain missing. The21 new physical movie budgets are a separate experiment on this input; their finite failures neither invalidate the endpoint certificates nor establish unrestricted rigidity.
