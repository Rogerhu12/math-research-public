# Positive middle bands for two independently selected physical polar disks

[R462](../results/R462-the-positive-central-band-between-two-independent-polar-caps.md) gives the full matching implication, including the two independently chosen cap scales, the orientations, the material phase and the signed integral budget. The computations here measure actual boundary mismatches for physical continuations of the $b=0$ donor in R460. All band computations below are floating, including the negative strips producing the input ports. A short transition from each negative input curvature to the positive middle curvature still needs to be paid.

The lower and upper shape profiles are taken in their own outward orientations. For the upper disk rotated by material angle $\delta$, the target at the right end is $Q_+(\theta+\delta),-P_+(\theta+\delta)$ and the scale is $\sigma=w(T)/w_+$. Use $x=\tau/T$ and prescribe
$$
 k=k_L(1-x)+k_R x +K_0\sin^d(\pi x)\exp(e(2x-1)),\qquad
 T=(u_-+u_+)/\int_0^1k(x)\,dx.
$$

The [linear observer](2026-12-06-e68bc6c3-two-real-polar-port-positive-transfer.py) uses every nonzero frequency below Nyquist of the supplied material arrays and reports the size of the Nyquist entry. At $q_0=\sqrt{1-u^2}, P=0$, each positive material frequency $m=4j$ of the full linearized system satisfies, with $z=q_0\,\delta Q_m$, $h=iw\,\delta P_m$,
$$
 z_\tau=m q_0 h/w,\qquad h_\tau=mwkz/q_0^3.
$$
Eliminating the tridiagonal Dirichlet flow of successive frozen radial cells returns both predicted fluxes. Their errors are compared against both actual entire boundary spectra, allowing a relative material phase.

The [nonlinear observer](2026-12-06-e68bc6c3-two-real-polar-port-positive-dirichlet.py) uses $S=(P^2+k)/Q$, $Q_\tau=P_\theta+uS$, $P_\tau=S_\theta-uP$. Prescribe the full sampled $Q$ at the first end and its nonconstant part at the second. Its missing constant and the complete $P$ traces at both ends are outputs. An implicit midpoint radial scheme and a staggered material-angle difference solve the nonlinear equations by continuation from the rotational reference. Aligned or interchanged reflection axes permit a half-period calculation. The option --phase instead uses the entire material period, both real Fourier quadratures and the lower scalar mean-$P$ row. At phase zero the extra cosine-$P$ quadratures vanish to roundoff. Even a small discrete Codazzi residual still leaves both physical $P$ traces and the upper $Q$ mean to match.

## Axial geometry

With common reflection axes the two symmetry meridians lie in vertical planes. Each positive meridian tilt increases from $\beta_-$ to $\beta_e=\pi-\beta_+$. The common arclength is $\ell=\int w\,d\tau$. Under an absolute physical shape bound $L$, the arclength measure on the tilt interval dominates $d\beta/L$. Indeed $0\le d\beta/ds\le L$ and integration against every nonnegative function of $\beta$ proves the claim. Remove the mandatory arc length $(\beta_e-\beta_-)/L$, its horizontal displacement $(\sin\beta_e-\sin\beta_-)/L$ and its vertical displacement $(\cos\beta_--\cos\beta_e)/L$. The displacement of the remaining length divided by that length is in the convex hull of the arc of unit tangents. Its horizontal displacement is known from the full $\sigma R_+-R_-$. The convex hull confines the vertical displacement between the chord and the circular arc. Adding both cap heights gives an interval for pole-to-pole height. The two axis intervals must intersect. For nonaligned phases that break both spatial reflections this particular planar test does not apply.

With $k_L=k_R=.05,K_0=d=12,e=0$, $L=6.05$, aligned axes, and the common donor reference height $.59662$, the long $.32$ lower port and shallow upper port at $1.22$ give two required height intervals $[4.67057,4.82074]$, $[4.42777,4.59677]$. Correcting the common donor height translates both intervals by the same amount. This proposed positive metric and these ports fail the comparison at the observed data. Replacing the lower port by the long $1.56$-shoulder port (cut 84) gives a nonempty intersection $[5.327,5.357]$. Its earlier local witness $.269394$ allows $D<5.38788$ provided every point of the new middle and upper cap clears the witness ball.

## Complete physical trace measurements

The [early-cut generator](2026-12-06-e68bc6c3-amplitude-early-fourfold-physical-cuts.mjs) writes the actual material arrays of the $1.56$-shoulder negative continuation. For cut 84 with the shallow $1.22$ upper cap and the above central metric, $32/32$ and $64/64$ angular/radial grids reach both full boundary amplitudes. The upper mean-$Q$ corrections are $-.1017$ and $-.0701$, the lower $P$ rms errors $.6158$ and $.6869$, and the upper $P$ rms errors $.9307$ and $.9065$. The refined sampled middle peak curvature is $4.972$. For cut 84 below and cut 58 above with a nonaligned relative material phase $.36$, a $64$-angle, $28$-radial full-period solve reaches both full $Q$ profiles and gives middle shape $4.806$, upper mean correction $-.0952$, and lower/upper $P$ rms errors $.6133$, $1.2606$. These profiles remain separated in physical Cauchy data.

Two wider lower inputs use a first negative shoulder of scale $.14$ to $1.88$ and a second of scale $.84$ to $1.92$, or the $.18,.82$ pair ending at $1.93$. Their double-cap comparisons before insertion of a new middle have sampled displacement witnesses $.364499$ and $.338819$. For $k_L=.025,k_R=.04,K_0=5,d=20$ the following $48/48$ calculations reach the full angular Dirichlet profiles.

|Lower end|Upper end|$e$|Upper mean-$Q$ correction|Lower / upper $P$ rms error|Sampled middle shape|
|---|---|---:|---:|---:|---:|
|$1.92$|shallow $1.22$|0|$.02485$|$1.048$ / $.526$|$4.070$|
|$1.92$|early cut 42|$-1$|$.05682$|$1.032$ / $.613$|$4.035$|
|$1.93$|early cut 58|$-1$|$.06057$|$.879$ / $.542$|$4.452$|

The $1.92$ comparison point is approximately $(2.04027,.00004,1.29994)$ relative to $h(1)$. A point with height over $1.615$ clears its radius-$.315$ ball. This leaves the actual low middle, the rigidly placed upper cap, the whole-image diameter and the full shape and reach to be checked after the unresolved Cauchy traces meet.

For the last table run the nonlinear observer on the two port JSON paths with --n 48 --m 48 --left .025 --right .04 --peak 5 --power 20 and the stated --skew parameter. The SHA-256 digests of the $1.92$, $1.93$, long $1.56$, shallow $1.22$ and $.32$ port files respectively are 3d610b4c42e819fb325ed8beca73ec56a808b86d0238d482bb9399117f37519f, 17d800e5c6400fdea0a0dd8e61066d8a5ef3ec3ce03c3d1552e74e277c7a0843, 8b8a61e8774cab8f1a9afdbf0a5658a312f148c56cb95d742f6654cad6777db1, 2a9f5e76808f3b819977d40ed4b8522c621d10b192af3eeb322eaae470ff2656 and bcb3b9995b5f3191361d2fe416ad7b05aba2cf45d50518c635ccece37cdf2665. The large boundary arrays can be reconstructed with the physical port and negative characteristic generators.
