# R1505 — an exact mirror-paired input with a certified full affine tube and a symmetric half-path reduction

This is a new fixed input. Its exact paired metric, whole affine embeddings, material amplitude, tube and mirror reduction are established below. Its affine movie has a strict common-metric error floor, so it does not complete the topic. The subsequent nonlinear half-path must satisfy its own metric, tube and image conditions.

## The actual closed analytic family

Use the original R1475 regular quadrupole on its proven shooting-root bracket[0.1317272177890,0.1317272177905], with R=47/100 and H=63/100. Keep the original regular polar normalization, and define
m=1, A=21/10, v=(36/1000,36/1000,25/1000),
D=A Y+v cross X, F_t=X+(1-2t)D, 0<=t<=1.
Here X is the actual analytic rotational sphere and Y its global regular quadrupole. At the poles use the same Cartesian charts as the proven R1475 mode. No rounded endpoint approximation is used in this definition.

The new[whole source adapter](../scripts/r1505/true-mirror-pair-whole-affine-tube-source.json) explicitly replaces m and v in the existing whole-geometry kernel, tightens the original shooting bracket in BOTH the meridian and the regular-mode ODE, and preserves its full stopping and unknown rules. Its parent identities are fixed in the source. The R1475 existence and regularity proof supplies a true root in this bracket; that conclusion is not recomputed.

Since sym(dX^T dY)=0 and the cross-product matrix is skew,
I_t=I_X+(1-2t)^2 dD^T dD.
Thus the two endpoints have exactly the same positive material metric. The intermediate metrics are generally different.

## Exact mirror symmetry and endpoint mean curvature

On the material sphere set P(w,q)=(w,pi/2-q), including the induced Cartesian polar maps. In space let O(x,y,z)=(y,x,z). Then X(Pp)=O X(p). The regular quadrupole has
Y=(-2B cos^3 q,2B sin^3 q,Z cos2q),
so Y(Pp)=-O Y(p). Since O v=v and det O=-1,
v cross X(Pp)=-O(v cross X)(p).
Consequently F_(1-t)=O F_t P for the entire affine family.

The common endpoint metric g is P-invariant. The endpoint images are congruent under the full Euclidean group. Their outward total mean curvatures agree exactly: the two orientation reversals are accounted for by the domain map and the ambient reflection. The same is true of all unoriented Euclidean shape invariants. A nonzero endpoint volume difference is neither claimed nor needed for this half-path input.

## Whole affine reach and initial diameter

All four original radial pieces finished, with no shortened budget or unresolved box. The[complete proof and original returns](../notes/2026-12-09-mirror-pair-complete-four-part-geometry.json) contains their full terminal scalars, source identities, actual pull and instruction comparisons.

| Taylor-cell range | Visited boxes | Accepted leaves | Unknown | Greatest extra depth |
|---|---:|---:|---:|---:|
| 0–85 | 32640 | 32640 | 0 | 0 |
| 85–169 | 78080 | 55168 | 0 | 7 |
| 169–253 | 561192 | 296724 | 0 | 12 |
| 253–337 | 604520 | 318388 | 0 | 16 |
| Total | 1276432 | 702920 | 0 | |

These use all337 original regular-mode Taylor cells, Q=12, four initial time cells and permitted extra depth24. All six final lower margins in every piece are strictly positive. The kernel verifies the actual full-sphere and all-time position bound |F_t|<1.53/2, focal positivity at both offsets±.153, and weighted outward support with the full rotated physical normal. Its positive diagonal Q interpolates from(.54,1.95,.51) to the first-two-coordinate interchange.

For each offset, focal positivity makes the parallel map regular. Positive weighted radial support makes its radial projection a covering of the sphere, hence one-to-one for this connected sphere. The offset surfaces are ordered strictly along each weighted ray, so distinct offset levels do not meet. This is the previously proven anisotropic normal-tube argument, applied to the NEW fully checked word. It gives
reach(F_t)>=.153 for EVERY t, D0<1.53.
The kernel also verifies coherent positive-K endpoint signs and the original low-K nonantipodality test. These facts do not imply that the affine intermediate metrics are constant.

The reported sampled radial support near.087 is a different radial test and is not substituted for this weighted whole-tube proof. Neither a sampled curvature maximum nor a sampled diameter is used in the certified bounds.

## Full E(3) material amplitude

At the equatorial labels q=0,pi, the two maps give antipodal pairs. Their half-chord lengths are
sqrt((R+A R^2/3)^2+R^2(v_y^2+v_z^2))
and
sqrt((R-A R^2/3)^2+R^2(v_y^2+v_z^2)).
Their difference is greater than.30892. For any ambient translation and any orthogonal map, taking a pair difference eliminates translation, and the reverse triangle inequality bounds its chord discrepancy by twice the largest material discrepancy. Therefore the full E(3) material quotient is greater than.30892, and
delta_mat/D0>.2019.

The separate[root exact-integer check](../scripts/r1505/mirror-mark-and-affine-metric-gap.mjs) uses96 fractional bits and integer square roots. The squared half-chords are exactly3905869858/10^10 and998825858/10^10. Their lower/upper root integers are49515192076620614044501171886 and25039431955619301500157658825 over2^96. Subtraction gives24475760121001312544343513061/2^96, approximately.308927524560407. The proof uses the directed integers, not this decimal approximation.

## Actual image change of the affine family, and an exact metric-error floor

The affine midpoint is X. Its area is strictly smaller than the endpoint area because I_X is positive definite and I_end=I_X+dD^T dD, with dD nonzero on an open set. Since the whole maps are embedded, this is an actual difference of image areas, so the midpoint image cannot be Euclidean congruent to either endpoint. For compact bounded images the infimum of Hausdorff discrepancy over Euclidean motions is attained whenever it approaches zero; bounded translations and compact O(3) suffice. Hence the affine family's image quotient is strictly positive.

Nevertheless the affine family fails the requested metric condition for EVERY common g. At w=0,q=0,
X_q=(0,R,0), Y_q=0,
D_q=(-v_z R,0,v_x R).
Set c=v_x^2+v_z^2=1921/10^6. Along this one fixed material tangent, the endpoint and midpoint squared lengths are R^2(1+c) and R^2. Relative to the actual initial metric the midpoint error is exactly
c/(1+c)=1921/1001921.
For ANY positive common metric, minimizing the maximum of the two scalar relative errors gives the lower bound
c/(2+c)=1921/2001921>959 times10^-6
for the common-metric operator error. Consequently its maximum absolute entry in a common-g orthonormal frame is greater than479.5ppm. The one-direction scalar bound also applies directly whenever the chart error definition controls that direction relative to its g-length. Thus neither a different fixed tensor nor finer sampling can make this affine family pass1ppm. This is an exact finite defect, not an optimization failure.

## The precise half-path problem left open

It is sufficient to find a NEW isometric half-path H_s from F_0 to an actual regular map M satisfying M=O M P. Define the second half by O H_s P in reverse order. Because P^*g=g, both halves then induce the SAME fixed endpoint tensor g. Spatial-C² continuity suffices at the join. If additional time smoothness is desired, a monotone clock flat at the join can match the one-sided time derivatives without changing the set of states.

The new half-path must independently pass all-time embeddedness/reach and an actual image-change witness. The certified affine tube is not transferred to it, and the area argument above is only for the affine path. The endpoints themselves have image quotient zero. This is a reduction for constructing the missing full movie, not an assertion that any symmetric midpoint exists.

The geometry run was48352994608, jobs148478398058/148478398725/148478398827/148478398706. Its actual pull was2026-12-09T16:45:14.082556713Z atf58950ff4a47e045e7c8aea78d05804af96231ab; root, topic and sister README identities all matched. The complete source and receipts retain the entire original budget.

## Addendum: this exact endpoint metric has finite intrinsic isometry group

The complete [four-disk source, proof and original return](../scripts/r1505/mirror-four-intrinsic-disks-source-and-return.json) is6307B, SHA25617ea41d46f8504cca5a784af78534978e5afff96aee5d5271f60dd6cfde75751, Git9871e8127a042342a50c3df59c7eda97c33d1511. It uses the whole true shooting interval and THIS m=1,v=(.036,.036,.025), with no optimized-word substitution.

In northern material coordinates y=1-w and u=tan((q-j*pi/2)/2), take four disjoint closed disks
y in[3/4,7/8],u in[11/64,11/16],j=0,1,2,3.
Their interior points (13/16,13/32) have the following strict upper bounds for K+7; their entire boundaries have the indicated strict positive lower bounds. These are directed enclosures, not a grid test.

| Disk | Center upper bound | Whole boundary lower bound | Visits/leaves | Unknown |
|---|---:|---:|---:|---:|
|0|-.5127742727036154|.013283768873673161|206/136|0|
|1|-.4769306251520142|.003323060074186347|200/133|0|
|2|-.1622108286006684|.01505857738305282|182/124|0|
|3|-.47888328424690224|.020191576806244553|202/134|0|

The original complete budget used790 visits,527 leaves,maximum depth6,zero unknown. The regular-frame formula is K=(l*n-m*m)/D^2 with D=|F_1 cross F_2|^2 and l,m,n contracted against the unnormalized normal. The parent already encloses D>0. Tangential connection terms have zero normal contraction.

If the compact Lie group Isom(g) had positive dimension, it would contain an effective circle. Its nonzero Killing generator has isolated zeros of index+1, so Poincare-Hopf on S² permits exactly two zeros. The orbit through each designated center stays in its disk because K is invariant and its boundary has K>-7. Such an orbit is a fixed point or an embedded circle; a circle inside a disk bounds a disk on which the tangent generator has boundary index1, hence contains a zero. Four disjoint disks force four zeros. Therefore Isom(g) is finite.

This resolves the image-witness issue CONDITIONALLY for an EXACT continuous isometric movie of THIS g joining these endpoints. If every image were congruent to the initial image, each map would be A F0 sigma for A in E(3) and sigma in the finite group Isom(g). Then f(t)=inf_R sup_p|F_t(p)-R F0(p)| is continuous and takes only finitely many values. It must be constant, contradicting f(0)=0 and f(1)>.30892. Some intermediate image is noncongruent; bounded translations and compact O(3) then make its rigid-quotient Hausdorff discrepancy strictly positive.

The actual common-g movie is still missing. This exact conditional theorem gives no quantified1ppm allowance and is not transferred to the later SPD-modified inputs. A new movie still needs its own all-time tube proof; the earlier affine tube is not such a proof. The source was run in V8; no new native pull is claimed for this four-disk check.
