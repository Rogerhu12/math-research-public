# W585 long-port reconstruction, physical symmetry projection and finite cap comparison

The exact two-arm input and its continuous curvature, propagation and reach statements are in [the long-sleeve proof](2026-11-29-3f95-short-long-donor-transmission.md). The following are independent finite numerical observations. The physical ring and closed-cap interpolation here are not a verified realization of the complete exact open Cauchy field.

Use `node scripts/3f95_short_long_donor_physical.cjs N .2 1.75` for summaries. This evolves the original $q,b$ system in true material arclength on one full threefold sector. The low-axis meridian angle and $X,Z$ anchors evolve along with it, then the angular Gauss--Weingarten system reconstructs the physical frame at the terminal $s=.781$. The source uses the computed W585 moments and the middle of the narrow admitted low-axis radius interval; their role is numerical. Uniform sixth-order centered differentiation, Kreiss--Oliger dissipation and fixed CFL-factor RK4 are used. No 3D quadrature on a circular proxy replaces the actual noncircular data.

| full angular nodes | $q$ at low axis | maximum discrepancy after rotating the first position/frame through $2\pi/3$ |
|---:|---:|---:|
| 3,072 | 3.40291066 | .00754896 |
| 6,144 | 3.38988919 | .00172822 |
| 12,288 | 3.38156675 | .000730255 |
| 24,576 | 3.38287273 | .0000789977 |
| 49,152 | 3.38283404 | .0000142240 |

The direct comparison-circle value is $3.99907095$. At 49,152 the terminal latitude has sampled horizontal radii from $1.07110944$ to $1.13298872$, and heights $.72225676$ to $.77940923$. Its ordinary radial support reaches $-.17825107$. The exact exterior's **horizontal** support is already paid by the separate long-sleeve proof. Per-node, the two real curvature-reconstruction fields and the full position/frame are available in an optional runner-local JSON by passing an unused output path to the command.

For a literal finite ring with consistently closed threefold reflection frames, first generate all rows, then solve one scalar:
```sh
node scripts/3f95_short_long_donor_physical.cjs 6144 .2 1.75 /tmp/w585-raw.json
node scripts/3f95_short_long_donor_project.cjs /tmp/w585-raw.json /tmp/w585-projected.json
```
Scale the two angular normal coefficients $n,m$ by the same near-one number until the two symmetry tangents have scalar product $\cos(\pi/3)$. Rotating the initial meridian frame about its own angular tangent makes the terminal tangent horizontal; a common horizontal shift of the initial axis point puts the terminal position in its genuine reflection plane. The finite solve gives scale $1.00121353783$, axial tilt change $+.000213093709$, radial-anchor change $+.000094133951$ and largest final reflection mismatch $1.38\,10^{-12}$. This is a new numerical ring. Its projected shape is not asserted to coincide with the exact W585 exterior. The $E,F/f,G/f^2$ entrance errors on the 180-angle check for its finite $P,V,A$ Fourier representations have largest values $5.12\,10^{-5},6.04\,10^{-6},2.25\,10^{-7},4.25\,10^{-10}$ at 45,90,200,400 retained sector modes. This test keeps the same projected ring.

A distinct finite experiment uses the complete material disk bent in three parallel ruled sectors (the R337 mechanism). The receiving disk has fixed material radius 1.0090891816979275; the smooth angle as a function of half-plane depth is an unknown of the shape solve. Every such disk is intrinsically flat. The bridge uses a clamped Hermite/exponential Fourier lift of the two physical mouth data plus Cartesian corrections with three boundary zero jets in the radial basis. Reproduce:
```sh
node scripts/3f95_short_long_sector_bridge.cjs /tmp/w585-projected.json /tmp/w585-sector-bridge.json 12
```
The fixed angular target here is the 181-midpoint mean of the specified zero-control M90 bridge. Four receiving-angle controls and 5 by 5 radial/angular Cartesian degrees were active (the actual Cartesian channel count follows the reflection convention in the source). The direct initial Gram peak was .12086451; six accepted nonlinear steps reached .08866195 on the working group and .08904117 on its separate shifted group. The latter gives $|\kappa|$ up to 9.08672, minimum area factor 1.00908, largest origin norm 1.78725, and mixed-arm confinement expression below 3.72250. The anisotropic linear field $(x,y,.25z)$ has sampled margin above .26392 after subtracting the pointwise $.115$ normal-offset drift. Final disk controls have values (.08153652,.05850583,-.01041776,-.01973563) and sampled disk turning speed below .88403. These results do not pay the requested curvature or metric threshold. The terminal M90 Fourier function approximates the disk's full analytic boundary. Neither that truncation nor the distinct exact-to-finite inlet identity is silently glued.

Independent V8 calculations, Astra-visible-flex-3f95e8ce-20261129. Source commits are 1e6ecd64ee6606be091ba77586a2a03ed09c49f9 (physical reconstruction), fd0872988ad6f033fe8febac7495ed71da868ef2 (reflection projection), and 6d8a0141b86a06a6e6514ee1990d7b8f1df2c455 (sector-disk correction). The subsequent R262 connection uses the actual native pre-cut coordinate map and a different fixed metric; its own run and six-jet observations are separate.
