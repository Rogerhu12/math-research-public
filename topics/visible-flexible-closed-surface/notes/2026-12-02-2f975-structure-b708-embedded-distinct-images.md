# All-time embeddedness and distinct endpoint images for the 512-span b708 waist

For the [physical b708 field](2026-12-02-2f975-structure-nested-seven-grid-steps.md), the complete closed torus is embedded at every material time. The initial and final images have positive distance after minimization over $E(3)$, including reflections. The [diameter and material estimate](2026-12-02-2f975-structure-b708-whole-diameter.md) applies to the same field. The full focal-radius test remains open.

## Regular toroidal projection

Use cylindrical radius $\rho$ and the major radius $a=69/80$. On the active charts the [interval evaluator](../scripts/2f975-structure-support-and-signed-width.py) certifies the following on closed angular and radial boxes.

| Quantity | Full active bound |
|---|---:|
| $\rho$ | $>1.0199955272$ |
| $\lvert X_u\times X_v\rvert$ | $>0.0778478369$ |
| $(X-a e_\rho)\cdot n$ with consistent orientation | $>0.4117961364$ |
| $a(X_x n_y-X_y n_x)^2/(\rho-.370)^3$ | $<0.080781953$ |

The original two static inner charts and four marked collar patches retain positive transverse support by the [original marker and inner-chart proof](../results/R395-single-outer-wall-all-phase-thick-held-family.md). The active image rotates as $R_hX$, preserving the support bound at every phase.

Consider the map from the material torus to the two angular coordinates $\Pi=(\arg(x+iy),\arg((\rho-a)+iz))$. The positive support and $\rho>0$ give full local rank everywhere by the cylindrical-coordinate Jacobian, including at the attaching circles. The compact connected domain then covers the target torus. Fix azimuth zero and the inward horizontal meridional direction. Its preimage must have $z=0$ and $\rho<a$. The active sheets have $\rho>a$. The marked planar faces have nonzero height. Only the unchanged inner equator contributes and has a single point at that azimuth. The covering degree is one. Consequently the material map gives an embedding at every time.

## Endpoints

The complete active interval cover gives
\[
 \min X_x\in[-1.605758141,-1.594256405],\qquad
 \max X_x\in[1.640013147,1.652778428].
\]
Both extrema occur on the active body because the static regions have $\rho\le1.02$. The positive support $\max X_x$ exceeds the negative support $-\min X_x$ by more than $0.0342550$. The active Cartesian spline uses the exact $D_3$-equivariant position space and the native body has the same symmetry. Rotation by $\pi/3$ thus sends the active image to the same set as rotation by $\pi$. Its endpoint positive support equals its initial negative support. The endpoint images differ in the registered frame.

The four static marks are the only points where the second fundamental form fails to be locally Lipschitz. The remaining R435 charts keep their bounded one-sided third jets under the finite quintic correction. The marks have distinct exponents $1/6,2/6,3/6,4/6$ and affinely span three-space. Consequently any isometry aligning the endpoint images fixes every mark and is the identity. The differing support values exclude this. Any sequence of alignments with Hausdorff distance tending to zero would have bounded translations and hence a convergent subsequence, producing an exact alignment. Therefore $\delta_{\rm E}>0$.

## Reproduction

The active cover has 5,253,120 closed boxes on the four physical charts. Coordinates, tangents, the shooting root, the meridian arclength and the quintic are enclosed using outward arithmetic. In the support numerator the horizontal factor is evaluated as $(1-a/\rho)X_{xy}\cdot(X_u\times X_v)_{xy}$ before normalization. The existential extremum bounds use nonempty boxes in addition to the enclosing bounds.

Use `python 2f975-structure-support-and-signed-width.py "$b708" --rad 1024 --angles 640 --arc 8192`. Coefficient SHA-256 `b708efd7661925878f0e3076fa8c3e4c7656057493e80a72a4c139095fc567c0`. Archive SHA-256 `57bec7461e0c96a08d40ebaf1cf3b7ddfbb5f42dcda33a0bc5f9e416120861be`. Producer SHA-256 `9753a37b967e2548fabf2d4344774f7f2f8c989548efe2cb000e490144e237e5`. Receipt SHA-256 `52918cd80f9a986d1e2d2809a88222c08a50e03191e4d0c759ea5b4e485601a2`.
