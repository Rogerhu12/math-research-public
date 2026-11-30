# Exact endpoint-volume separation and independent inspection of the third unequal-packet refinement

For the sphere obtained by adding the groups d133, cd1e and 34a2 to the native 69d position, the normalized endpoint Hausdorff distance modulo all Euclidean motions, including reflections, satisfies
$$
\delta_{\rm E}/D>2.0423\,10^{-8}.
$$
This bound uses the enclosed volumes of the smooth surfaces. The mesh volumes below are a separate numerical check.

Let $S_0,S_1$ be the embedded endpoint spheres with enclosed regions $B_0,B_1$. The complete local geometry certificate for these literal groups gives $r=.1107$ as a two-sided reach lower bound, $D<1.106547761$ for $S_0$, and $||B_0|-|B_1||>1.5550941\,10^{-6}$. Write $T_d$ for the two-sided tube of radius $d$ about $S_0$ and $A_0$ for its area. The normal parameterization and Gauss–Bonnet give
$$
|T_d|=2dA_0+8\pi d^3/3\qquad(0<d<r).
$$
The surface lies in the closed ball of radius $D$ centered at any one of its points. Applying the same formula up to $r$ by monotone convergence and enclosing the tube in the ball of radius $D+r$ gives $A_0<34.137$.

Take $d=2.26\,10^{-8}$. Suppose some rigid motion puts $S_1$ at Hausdorff distance at most $d$ from $S_0$. Its boundary lies in the closed tube. Outside that tube there are exactly two connected components. Indeed the offsets of $S_0$ at $\pm d$ are nested spheres and the closed tube is their intervening collar, by the injectivity of normal coordinates. The unbounded component lies outside the registered $B_1$. The bounded inner component must lie inside $B_1$. Otherwise $B_1$ would be contained in the closed tube, whose volume is less than $1.5431\,10^{-6}$. At every boundary point of the smooth $S_1$ its inward tangent ball of radius $r/2$ lies in $B_1$, with volume greater than $.000678$. Thus $B_0$ and the registered $B_1$ can differ only in the closed tube. Its volume contradicts the verified smooth endpoint volume difference. The infimum over rigid motions is attained because both sets are compact, translations may be restricted to a bounded set and the orthogonal group is compact. Finally $d/1.106547761>2.0423\,10^{-8}$.

The independent program `3f95_short_unequal_independent.py` was run with the physical checkpoints root, the directory containing the original directed JSON reports, and the three actual 34a2 STL files in chronological order. It verified all group SHA-256 values and their literal parent lists, the native seed digest, and the disjointness of the supports of all 452, 833 and 633 nonzero spatial-control pairs from the open two-dimensional grip. The true grip has $|x|\le .1109999$ and $.00465\le y\le .00505$. Its $y$ range lies strictly inside the first native packet's flat plateau, where $p=1$, $q=0$, the horizontal longitudinal taper is constant, and the actual physical transverse line element is one. One time-dependent rigid registration fixes it pointwise. The values of the four directed whole bounds in units $10^{-6}$, rounded upwards, are $.994201521,.964840477,.939982378,.846478181$. The first three true point lower bounds, rounded downwards in the same units, are $.965245856,.950391763,.883534899$. The three strict successive inequalities are integer comparisons in units of $10^{-45}$.

Each binary STL has 79,284 positively oriented nondegenerate triangles, 39,644 vertices, 118,926 distinct unoriented edges, and 3,964,284 bytes. Every edge occurs twice with opposite direction. The 65 exact binary32 vertices lying in the specified closed grip rectangle with $z=0$ agree as a set across all three frames. The original emitter counts 201 registered vertices over its wider plateau. Summing the signed tetrahedron volumes of the actual STL bytes independently gave $0.14670019471942503$, $0.14669633838323298$, and $0.14669154280158397$. The three STL SHA-256 digests are, in order,

- `26dc413c15723bc3212e0a2047a103012f2af6b2ffd7307ece57b6dcb507b91b`
- `21f56f08a8f517da3914a73f7c6e8e1c6a1ad6770f2febbc4529758f16b07e8e`
- `effc9b0b743396e226f05f832535a0b20159c97f6efc5dfc0cdb3bfcf27d58cf`

The metric is still the original 48-phase mean on the inlay and the original induced metric on the unchanged exterior. These finite strict comparisons establish refinement on that single metric. A continuation to numerical solver tolerance or a rigorous exact realization remains open.
