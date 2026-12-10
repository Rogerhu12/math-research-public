# Mixed polar disks and two-sided developments on the matched sphere

The target in all three calculations is the R1594 metric. The first calculation keeps the R1599 hard caps. The next two replace their anisotropy with new finite Dirichlet data on the same complete polar disks. For the position fits the pole-stroke case again prescribes the full $4.71$ increase. [The geometric requirement on the waist](../results/R1608-the-waist-conormal-must-turn-on-the-thick-pole-stroke.md) applies to any exact target-reach realization of that stroke.

## Boundary curvature tests

In proper meridian coordinates the two unprojected Codazzi rows are $rn_s=m_q+p(\ell-n)$ and $rm_s=\ell_q-2pm$. Testing against $\phi$ and $r\psi$, respectively, and integrating by parts bounds the true inner boundary flux $\int(r\phi n+r^2\psi m)\,dq$ by an interior integral. The tests vanish at the far end. The symmetric tensor paired with the second form in the interior has entries
$$
 \psi_q r-p\phi,\qquad(\phi_q-r^2\psi_s)/2,\qquad -r\phi_s .
$$
For any such tensor $A$, maximizing this pairing over arbitrary principal directions and the admissible curvature branches gives the support value
$$
 (C+K/C)|\operatorname{tr}A|/2+
 (C-K/C)\sqrt{((A_{11}-A_{22})/2)^2+A_{12}^2}.
$$
Indeed, for fixed eigenvalue magnitudes the maximal pairing is obtained with aligned eigendirections. The maximal absolute trace and maximal eigenvalue difference are reached simultaneously on the curvature pair $C,K/C$ or its negative. On the positive component touching the hard disk the computation instead restricts the trace to $[2\sqrt K,C+K/C]$ and retains the independent upper bound $C-K/C$ on the eigenvalue difference; this yields a valid majorant. The boundary normalization was one. The three spaces have $42,72,110$ real controls. At $\lambda=1.20$ the independent quadratures of the optimized upper functional are $1.359399,1.338213,1.334670$; at the axis-exchanged upper value $1.17$ they are $1.398332,1.376985,1.374082$. A value below one with controlled quadrature would provide a separation. All six returned above one. [Source](../scripts/r1511-explicit-outer/cap_codazzi_curvature_dual.py) and [complete native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48576366398).

## Actual alternative polar data

On the complete material paraboloid write $h$ for its new height. The target horizontal metric is $g-dh^2$. Flatness of this metric where positive definite is equivalent to
$$
 (1+\gamma^2r^2)\det D^2 h-\gamma^2(xh_x+yh_y)\Delta h
 -\gamma^2+\gamma^2|\nabla h|^2=0.
$$
The physical boundary perturbations are $\gamma R^2(s_2\cos2q+s_3\cos3q+s_4\cos4q)/2$ with $R=.75$. The [source](../scripts/r1511-explicit-outer/mixed_finite_polar_disks.py) gives all eight fixed triples in order. Each was fitted using $27$ and $65$ regular solid-harmonic and radial basis functions, with seven correction steps. The horizontal Cartesian coordinates are recovered from a planar orthonormal coframe and its connection by radial integration. Its actual rim positions, both tangent directions and the full scalar second form seed the one-sided physical development.

On the finer disk spaces the eight independent scalar equation defects, in the input order, were $6.05\cdot10^{-10}$, $3.11\cdot10^{-10}$, $1.26\cdot10^{-8}$, $7.25\cdot10^{-8}$, $6.58\cdot10^{-8}$, $1.95\cdot10^{-6}$, $1.32\cdot10^{-16}$, $2.79\cdot10^{-7}$. The seventh input is the unmixed second mode. On each of the two angular resolutions, inputs $0$ through $6$ reached the specified small circumferential curvature cutoff and input $7$ reached the curvature ceiling before the waist. These are stopping events in the implemented outward Cauchy chart. The original array for every polar fit and all sixteen scalar histories are in the [native result](https://github.com/Rogerhu12/math-research-public/actions/runs/48577440909).

## Both halves developed on the full annulus

Consider $S_0=\operatorname{diag}(k,c/r)$ in the meridional frame and set $S=M^t S_0 M$ with
$$
 M=R_\theta
 \begin{pmatrix}e^a&b\\0&e^{-a}\end{pmatrix}.
$$
This enforces $\det S=K$ without dividing by the evolving circumferential curvature. Both disks prescribe their own frames and boundary tensors. The interior controls vary all three fields using both angular parities. The two Cartesian integrations start independently at the two rims. A smooth cutoff blends them across a broad middle interval; the reported Cartesian tangent and second derivative at the mesh nodes determine physical Hermite data there. The sampled induced Gram, normal curvature, support and signed-area diagnostics use the joined position and derivatives. A small determinant error for $S$ alone gives no guarantee on that physical metric.

The pole-stroke input uses triples $0,1$, and $66$ variables with nine updates at each of four positive times. The eight-mark input uses triples $2,4$, with a free upper pole height, $112$ variables and twelve updates at each positive time. The two weighted angular modes of the actual cap give the respective numerical initial pole coefficients $-.004629815,-.01222047$. For the prescribed pole stroke the coefficient fixes the quadratic launch and a cubic term reaches $4.71$ at the terminal time. Each word uses its own fixed control nodes at $0,.25,.50,.75,1$; three additional interior times per interval were audited on the finer spatial grids. All updates were accepted.

| Input | Spectral Gram errors at $.25,.50,.75,1$ | Terminal meridian, shear and angular errors | Terminal maximum sampled curvature | Pole chord | Pre-blend waist position gap |
|---|---|---|---:|---:|---:|
| Prescribed pole stroke | $.03492,.16917,1.34755,5.20663$ | $5.16555,1.19687,.76873$ | $2.19401$ | $10.20219$ | $5.17063$ |
| Free pole and eight marks | $.51799,.81234,1.10856,2.10122$ | $2.07182,.90883,.75866$ | $1.76500$ | $10.00011$ | $3.04075$ |

The zero-time Gram errors were below $2.79\cdot10^{-14}$. The two terminal Gauss determinant errors for the control tensors were below $1.4\cdot10^{-16}$, while the corresponding maxima of the two Codazzi errors were $(2.7705,5.0505)$ and $(1.3371,3.8784)$. Eight actual material positions gave terminal full-Euclidean RMS lower bounds $2.36414$ and $2.25849$. Both full annuli miss the common-metric requirement. Their sampled areas and curvatures do not certify a signed tube. [Source](../scripts/r1511-explicit-outer/sl2_two_polar_annulus.py) and [original fitted control arrays, independent times and full scalar results](https://github.com/Rogerhu12/math-research-public/actions/runs/48580393721).
