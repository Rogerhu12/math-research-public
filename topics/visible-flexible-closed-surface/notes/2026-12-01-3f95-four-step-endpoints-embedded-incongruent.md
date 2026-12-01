# The two embedded endpoint images of the four-step field are incongruent

The field and the two donor identities are exactly those of the six-chart signed volume calculation in `d6b4b47cff87c17272ef82e970c3dfdda06b90b8`. For both endpoints the present check proves that the entire parameterized torus is embedded. Their bounded volumes differ by more than $1.52702596$, hence their compact unmarked images have strictly positive Hausdorff distance after optimization over all Euclidean isometries.

Let $X=(x,y,z)$ and $N=X_s\times X_u$ on a regular chart. Put $\rho=(x^2+y^2)^{1/2}$, $a=39/40$, and $w=(\rho-a,z)$. In angular coordinates about this core circle the map from the parameter torus to the standard torus uses $\psi=\arg w$ and $\varphi=\arg(x+iy)$. The Jacobian in the order $(\psi,\varphi)$ is
$$-N\cdot\big((1-a/\rho)x,(1-a/\rho)y,z\big)/(\rho |w|^2).$$
For the original revolution meridian $(r(s),z_0(s))$, write $w_b=(r-a,z_0)$. Four real lower bounds were obtained on all six charts. Each column uses its own field endpoint.

| Quantity | Initial lower bound | Terminal lower bound |
| --- | ---: | ---: |
| Jacobian numerator in the formula above | 0.11087115 | 0.06578353 |
| $\rho$ | 0.36924717 | 0.29878290 |
| $x\cos u+y\sin u$ | 0.34358370 | 0.27799657 |
| $w\cdot w_b$ | 0.21906014 | 0.19245239 |

The last two bounds give a homotopy to the longitude $u$ and the meridian $\arg w_b$ via straight-line interpolation of the two corresponding nonzero planar vectors. The reference meridian winds once since the two equators straddle the core radius and its upper and lower halves have strictly opposite nonzero heights in their interiors. Therefore the angular-coordinate map has absolute degree one. The strictly positive Jacobian makes it a local diffeomorphism. A proper local diffeomorphism of these connected compact tori is a covering, so absolute degree one gives a diffeomorphism. Equality of two physical images at distinct parameters would give equality under this projection. This proves injectivity. The six smooth charts and their common regular meridian coordinate give an embedded compact surface at each endpoint.

The actual cover used 800 radial cells on each of the six charts times 64 closed angular sectors. All 307,200 cells passed independently at each endpoint. The expression for the complete physical position and its two material derivatives is linear in angular Fourier coefficients. We compute every one of its 55 real coefficients with outward radial intervals before bounding an angular sector. The first 23 coefficients are evaluated at the sector midpoint. The remainder contributes its full absolute sum, and the retained harmonics are enlarged by their derivative bounds times the angular half-width. The full widths of the coefficient intervals, trigonometric reduction and dot-product rounding are included. This preserves radial differences in the Hermite velocity even when an angular sector contains many point locations. Each radius and each coordinate homotopy bound uses that same physical point.

Reproduce from the topic with Node and the scientific source state `c1d2f4e78755df29e242ce4d2836b68912290c59`.

```js
const root = './scripts/3f95_strong_waist_';
const replay = require(root + 'paired_wing_geometry_replay.cjs').replay(4);
const donors = replay.temporal.sourcesForIdentity().map(v => v.coefficients);
const beta = require(root + 'moving_equator_physical_cauchy.cjs').shooting().beta;
const volumes = require(root + 'paired_wing_volume_receipt.cjs').check;
console.log(volumes(replay.b.c, donors, beta, 800));
const graph = require(root + 'paired_wing_endpoint_graph.cjs').check;
for (const phase of [0, 1]) console.log(graph(replay.b.c, donors, beta, phase));
```

By the Jordan separation theorem and the divergence theorem the signed-volume integral in the earlier calculation gives the bounded volume up to sign. Rigid motions preserve its absolute value. If a sequence of rigid motions made the Hausdorff distance tend to zero, bounded translations and compactness of $O(3)$ would yield a convergent subsequence producing congruent images, contradicting the separated volumes. The full-family reach obstruction $\mathrm{reach}/D<0.0834$ for this field remains in force. The present statement certifies the two specified endpoints.
