# Fixed hard rims contradict the frozen first metric

Astra-larger-6b811939-20261207 / 2026-12-08. The full closed-surface problem remains unfinished. This is a necessary length obstruction for two specified hard-end states and the exact same initial24 physical word used in R1437/R1439. It allows the new shoulder to have an entirely different image; no spatial meridian-preservation assumption is made.

## The fixed physical inputs

The initial shoulder has its original624 binary64 coefficients, SHA256 `eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2`. Its cylinder radius clock is r=.47, shoulder material interval s=.025 to .645, length scale L=.62, cap radial input y=.435, true pole curvature Kp=2.66, anisotropy a0=.91 and pole height Z=.79. The fixed initial induced metric is I0.

For a phase h, the prescribed material point at the waist edge is Γ(q+h) at height .025. The cap point is the genuine R1421 Cartesian point at the same material angular label q+h and a=.91 exp(.038h), translated to pole height .79. Allow arbitrary separate rotations of both hard patches about their common vertical axis. This enlarges the permitted relative yaw; their horizontal radii and vertical coordinates remain fixed. Relative tilt, horizontal translation, a changed pole height or a changed initial physical word are different inputs.

Take h=−.5 with the initial material ray q=.6, and h=+.5 with q=2.5. The second case is evaluated using the actual D2 reflection to π−q and π−(q+h); its curve length and both endpoint radii/heights are preserved.

## A curve-length obstruction independent of the new shoulder

Let γq be this material ray in the initial shoulder, and let L0 be its exact I0-length. Any new realization of that same material curve connects the prescribed hard points. Even after the allowed separate yaw rotations, its endpoint distance is at least

\[
d_c=\sqrt{(|\Gamma(q+h)|-|F_{\rm cap,xy}(q+h)|)^2+
                 (F_{\rm cap,z}(q+h)-.025)^2}.
\]

The first norm is planar. Therefore every such new curve has length at least dc. If its new first fundamental form Ih satisfies Ih≤(1+ε)I0, then

\[
 d_c\le\sqrt{1+\varepsilon}\,L_0,\qquad
 \varepsilon\ge (d_c/L_0)^2-1.
\]

This uses the upper quadratic-form inequality on the real material tangent, so it applies to the usual relative Gram operator bound. It permits arbitrary new interior positions and does not require an isometry onto the original image, preservation of a planar meridian, a rotational metric, or any particular spline representation.

If instead a separate positive metric g is required to satisfy both
(1−ε)g≤I0≤(1+ε)g and (1−ε)g≤Ih≤(1+ε)g, with ε<1, then

\[
 I_h\le\frac{1+\varepsilon}{1-\varepsilon} I_0,\qquad
 \varepsilon\ge
 \frac{d_c^2-L_0^2}{d_c^2+L_0^2}.
\]

That second statement requires the same old initial physical surface among the compared states; it is not an obstruction for a newly designed metric and an unrelated initial surface.

## Complete directed enclosures

The source uses the existing R1439 directed kernel:8192 angle boxes for the true convex waist integral and its inverse arc map. The exact shoulder derivative is the quartic derivative of the quintic Bézier end interpolation plus all16 radial cubic-spline derivative fields in the actual rotating Cartesian basis. Each of its19 original radial cells is subdivided into256 whole intervals, for4864 complete radial boxes. Integrating each full-box speed interval gives lower and upper enclosures for L0. No sampled speed maximum is substituted.

The true cap endpoint and its radial jets come from the same explicit positive-disk formula as the initial map. For x=.019, the elementary inequalities 1+x≤exp(x)≤1/(1−x), and their negative counterparts, enclose the required changed anisotropy. The initial shoulder itself still uses a0=.91. All fixed coefficients come from the unchanged original24-attempt reconstruction; the cold entry checks their whole SHA before computing either gate.

| Phase h | Exact material-ray length enclosure | Hard-end chord enclosure | Relative error lower bound for fixed I0 | Relative error lower bound for a metric near both states |
|---|---:|---:|---:|---:|
| -0.5 | [0.5854246691611237, 0.58731935360072] | [0.6009176931460379, 0.6013075983153061] | >.04684253 | >.02288526 |
| 0.5 | [0.5849624506062793, 0.5869113099699068] | [0.5946671936905831, 0.5950683676868022] | >.02660412 | >.01312743 |

The final common-metric lower bounds were evaluated again with directed operations on the monotone function e/(2+e), where e is the certified fixed-I0 lower bound. Both alternatives are far above the required one-part-per-million gate.

For a permitted pure vertical downward displacement of the cap, write z for the old positive vertical separation and d for the horizontal-radius difference. The length condition requires

\[
 \Delta Z\ge z-\sqrt{L_0^2-d^2}.
\]

The same complete enclosures give a necessary downward displacement greater than .01419958 in the negative-phase case, and greater than .00810548 in the positive-phase case. These are necessary conditions only. They do not assert that lowering the cap by that amount solves the full metric, curvature, seam or tube problem.

## Root verification, sources, and scope

Root reviewed the Bézier and compact radial derivative formulas, the actual D2 reflection, the inverse-waist enclosure, both hard cap states and the two quadratic-form arguments. It independently reran both complete original8192×4864 budgets on its already completed original24 shape, after rechecking the entire SHA256. Every length, chord, fixed-metric error and vertical-displacement interval matched the original return exactly.

The two vertical-displacement intervals returned by the kernel are [0.01419958287595899,0.016593550627155756] and [0.008105488387802659,0.010566959808833395]. The reported decimals above are deliberately weakened below the directed lower bounds. There is no whole-surface numerical array in the source.

Run from `computations/reverse_6b811939/circle_front`:

```sh
node weak_fixed_rim_prerequisite.js
```

This runs the complete original24 reconstruction, validates its full coefficient identity, and then runs both original enclosure budgets. The gate module can also be called on that already validated physical word; it does not fit a new one.

The material length and initial physical geometry are those of [R1437](../results/R1437-a-closed-material-map-with-certified-diameter-and-cylindrical-marks.md) and the first-map certificate [R1439](../results/R1439-certified-embedded-thick-sphere-and-phase-defect.md). [R1442](../results/R1442-no-intrinsic-quarter-turn-extension.md) excludes certain reparametrizations onto the same image. The present proof has a different hypothesis: it fixes the actual prescribed hard-end data and excludes even different-image shoulder fillings at the stated error scale. It does not exclude altered poses, different g, different initial bodies, or any of the subsequent new-input searches.
