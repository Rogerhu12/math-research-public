# The original three closed meridian pairs violate the diameter-scaled intrinsic chord bound

Run [47350950328](https://github.com/Rogerhu12/math-research-public/actions/runs/47350950328), job 145102918669, checked four material points on each preserved meridian design from run 47347997729. All three fail a necessary condition for reach at least one tenth of the full diameter, even with relative Gram error $10^{-6}$. The positions used here come directly from the 457-station meridian records. They precede the Cartesian extensions in run 47350201938. No radius fit, meridian fit, or complete polar surface was recomputed.

| Central half-width as a fraction of $R$ | Diameter lower bound | Curvature ceiling $10/D$ at most | Upper bound on the short chord | Necessary chord minus actual chord, strictly greater than | Allowable simultaneous displacement per point |
|---|---:|---:|---:|---:|---:|
| .166 | 2.60955852 | 3.832066 | .39428759 | .00440458 | .00211621 |
| .180 | 2.61020358 | 3.831119 | .39412298 | .00459536 | .00220793 |
| .144 | 2.60962076 | 3.831975 | .39426059 | .00443410 | .00213040 |

In all three designs the pole is at height $H=1.245$. The diameter witness lies on the second meridian at index 127, $\rho=0.4794478619729077$. Horizontal half-turn and equatorial reflection provide its spatial antipode. The respective horizontal radii and heights are $(.477026009996,1.214452595362)$, $(.477030797676,1.214797226478)$, and $(.477025753169,1.214486132077)$. Each lower bound uses its own pair of positions. The largest saved principal curvature component is $4.011064257028112$, the transverse $\ell$ of the first meridian at $\rho=0.15536006450897494$. Its product with the witnessed diameter is respectively 10.46710, 10.46969 and 10.46735 to five digits rounded down. Even the saved *meridional* curvature on the second curve reaches respectively 4.00576, 4.01016 and 4.00623. These curvature values are sampled diagnostics. The positional exclusion below does not differentiate the immersion.

## A reach test using four material positions

Write $g=d\rho^2+P(\rho)^2du^2$ in a polar cap and extend the meridional arclength coordinate from the north pole over the reflected sphere. Its variation along any curve is bounded by the curve's $g$-length, including curves that leave the polar cap. Consequently relative Gram error at most $\epsilon$ gives intrinsic distance at least $d_0=\sqrt{1-\epsilon}\,|\rho_b-\rho_a|$. The reach-to-intrinsic-distance inequality gives, for reach at least $r$,

$$
 |X_b-X_a|\ \ge\ 2r\sin\!\left(\min\left\{\frac{d_0}{2r},\frac{\pi}{2}\right\}\right).
$$

Indeed a chord shorter than $2r$ has intrinsic distance at most $2r\arcsin(|X_b-X_a|/(2r))$. The displayed lower bound increases with $r$. Set $r=D_{\rm low}/10$, with $D_{\rm low}$ the separation of the diameter witness and its antipode. The test chord on the same second meridian runs from indices 102 to 248, at $\rho_a=0.38412792154233927$ and $\rho_b=0.8378508379918451$. The separation in meridional distance is 0.45372291644950585 before the Gram tolerance. The argument of the sine stays in $(0,1.56)$ for every certificate, including the perturbations in the last column.

All saved floating coordinates and material labels were interpreted as their exact dyadic values. Lower square roots were obtained by integer square root on a $2^{-62}$ grid. An additional grid unit gives an upper bound for the chord. The degree-seven alternating sine polynomial supplies a rational lower bound on this interval. For simultaneous displacements at most $\delta$ in the four world positions, replace $r$ by $r-\delta/5$ and increase the chord upper bound by $2\delta$. The certified dyadic tolerances, in table order, are $581701429/274877906944$, $606911633/274877906944$ and $292800741/137438953472$. The material labels stay fixed. The saved points meet this exclusion exactly, and a continuous realization inherits it as soon as its spatial discrepancy is bounded by the appropriate tolerance. The earlier independent quadratures did not certify that transfer. The test leaves open other meridian shapes and other material clocks.

## Reproduction

The trigger was `b6bcb1d1c0b6a2463d48e8275151bf8b06557cde`. The source, configuration and workflow git blobs were `335ed0f2aac5fa1d41e237527c48ce26a34544d5`, `521188afa5b1a79fe6b0ba44cd615f66772cbd9e` and `a6522829ee67f6327b4e10cd4826dd31792105b1`. The input archive was 15848128785, 458169 bytes, SHA-256 `d427ee8aec743ca4aca95154b3f8ff6599003a852ac859f5de1d1d67051a2d63`. The three 457-station input hashes are `feb1b9dab5d647eca19d5c473fad024308699b0de69021126407543cf5e27a4d`, `fa494d7272aa81dfde1e31b65720153fb1a880387a587a213ea951f9d6b36fc2` and `9f664fc50c8d0f4314ae6c16d368ff3ef4b2d1e8b11a3475b249381f08f8bb22`.

The complete official output archive 15850068959 is 3275 bytes, SHA-256 `e2db4cc4797b4886e2604d14156cba165a05f55cbbf7d749d68121430c400695`. It contains the source point coordinates, exact diameter lower bounds, rational chord certificates and all six meridian-chord tests. The first meridian provided no positive chord witness on these stations. The 7519-byte summary has SHA-256 `b3d3ff5667d65c21db197f8d536b917c41d3418738ee6f1d7f910083f808cf53`. Inner cost was 62,224,017 ns. Outer elapsed time, including imports and the inner computation, was 130,409,800 ns.
