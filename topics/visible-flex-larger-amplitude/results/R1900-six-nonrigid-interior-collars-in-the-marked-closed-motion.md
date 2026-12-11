# Six nonrigid interior metric collars in the marked closed motion

**Status: proved on the stated protected regions.** On the finite R1892 movie one may include six additional fixed positive-width exact metric collars, at $x=\pm.8,\pm1.6,\pm2.4$, preserving the two full explicit polar disks, the waist, $D_0<3.294$, and the $.664$ material displacement. The two endpoint images can have different volumes. All nine protected pieces have joint surface-normal balls of radius $.095$; the two disks and waist retain their R1892 joint radius $1/3.014$. On the eight intervening annuli the target strain and whole-body tube remain open. These collar data also apply to the actual balanced boost $d^*$ throughout the R1808 directed bracket. The prescribed new circles replace the old free meridian shapes at their cuts.

At a northern cut let $T$ be the angular unit tangent and $D$ the transverse unit tangent orthogonal to it in the direction of increasing $x$. Put $N=T\times D$, $v=\sqrt{g_{qq}}$, $s(q)=\int_0^q v\,dq$, $L=s(2\pi)$ and $k_0=2\pi/L$. The signed geodesic curvature $k_g$ and $K$ are those of the original physical endpoint. Make a centered closed plane curve of this length with
$$
 k(s)=k_0(1+\epsilon\cos(2k_0s)),\qquad |\epsilon|\le.045 .
$$
The tangent angle is $\pi/2+k_0s+(\epsilon/2)\sin(2k_0s)$. Its half-period antipodality gives position closure. Positive curvature gives strict convexity. Varying $|\epsilon|$ changes the maximum curvature, hence the image up to rigid motion. Take any smooth clock in this interval with varying absolute value.

If $c$ is the horizontal principal normal and $b$ the upward unit vector, set $a=k_g/k$, $D=ac+\sqrt{1-a^2}\,b$. This makes the tangential curvature exactly $k_g$ and the transverse material vector is $(g_{xq}/v)T+\sqrt{g_{xx}-g_{xq}^2/v^2}\,D$. In the orthonormal frame $(T,D)$ the angular, mixed and transverse second form entries are
$$
 k_n=-\sqrt{k^2-k_g^2},\qquad
 m=\frac{k_g k_s-k\,\partial_s k_g}{k\sqrt{k^2-k_g^2}},\qquad
 \ell=(K+m^2)/k_n .
$$
Indeed $N=ab-\sqrt{1-a^2}\,c$, so $D_s\cdot N=-a_s/\sqrt{1-a^2}$. These are noncharacteristic analytic spatial Cauchy data for the same metric by the construction of R1836. Compactness gives a fixed width for each clock. The directed bounds below hold for every angle, clock and boost in $[1.76,6.68]10^{-6}$ at $b_{\rm boost}=.004$.

| Cut | Lower $k_n^2$ | Upper $\|S\|$ | Lower $1-a^2$ |
|---:|---:|---:|---:|
| .8 | .7542 | 1.587 | .9480 |
| 1.6 | .5404 | 1.380 | .7569 |
| 2.4 | .5674 | 1.758 | .9349 |

The maximum plane curvature is below $.98$ at all three cuts. On a single convex plane circle either signed surface-normal ball of radius $.5$ excludes all other circle points: the horizontal normal is a scalar of magnitude at most one times the planar normal, and the planar radius-$.5$ rolling-disk test is strict. The uniform curvature margin below $2$ and compactness extend both ordered tests to a narrower true collar as in R1820.

For the simultaneous closed geometry choose heights $.20,.45,.70$ and their central reflections. The horizontal radii are positive and below $1.28$: the centered primitive equals minus one half of the tangent integral over a half-period, and the tangent differs by at most $.045/2$ from the round tangent there. Thus $R\le(1+\pi\cdot.045/4)/k_0$. At fixed horizontal azimuth the transverse height derivative is positive, since the angular velocity has zero vertical component and $D_z>0$. Retain open collars, shorten them into disjoint height slabs, and extend their radial graphs to be constant in height on either side. Between them smoothly interpolate the positive radii at fixed horizontal azimuth. At the upper cap use the exterior skirt of R1892, with its constant-radius end shortened to height $.82$. All new initial pieces have norm below $1.647$ (on the new central intervals $R<1.38$, $|Z|\le.82$). The R1892 material collar identifications and terminal volume adjustment apply inside the unused joins. Distinct protected components have height separation greater than $.19$ after shrinking. This gives the joint radius $.095$ and the stated nine-piece conclusion for the actual initial metric.

The certificate on a 4096-cell angular mesh encloses the arclength and both shape eigenvalues using R1836's directed endpoint jets. It bounds $k_s$ by $2|\epsilon|k_0^2$ and includes the exact trigonometric curve at all times. Run 48795379079 completed all three inputs and all three nested coefficient bounds $0,.015,.045$. Its complete producer is the literal `PY_PLANAR` in `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at `b38965d3885758738bceabb48a18e7547d399f26`. Output ZIP SHA256s in increasing cut order are `5af84fd32820cfaf0082c49d89aaa5a8c88a9a8c4a2b94ad0c78b125e7900702`, `b25cf00dc6c4241206a09b4ee45c0e378f6df46716e09d47fa47eeb66cc21177`, and `c36090383d79eaf397bc1d83434f69c3d7d71ddb0d2480e21bf151bf15e5a38a`.

The separate R1896 two-channel computation completed its 24 steps in run 48790361278. On 109 meridian intervals, 191 angles and 37 times the six end-jet discrepancies were below $1.89\,10^{-11}$ while the three whole-shoulder errors were $.03990,.06160,.12379$ and the sampled curvature reached $23.93$. The final frame rotation discrepancy before the exact positional cutoff was $.05460$ radians. The original ZIP 16525499543 (10574 bytes) has SHA256 `d5dd3f61280ceaf6526af66f25ce715622c577c6cffe8f880beda003de974a22`.
