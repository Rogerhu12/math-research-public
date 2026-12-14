# A free quartic displacement on every independent link of a thick closed motion

**Proved by interval arithmetic.** Two physical motions on the same material sphere are continuous in spatial $C^2$. In each case there is one smooth comparison metric for the entire motion. The uniform relative spectral error is strictly below **77 ppm** in the first case, **76.5 ppm** in the second. Each starts with $D_0<2.986681$, is embedded with reach at least $.298672$ throughout and attains $\delta_{\rm mat}>.300161D_0$ and $\delta_{\rm E}>0$ simultaneously. This is a separate trajectory from the [position fields at individual knots](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md). It leaves the one ppm and fixed-input refinement requirements open.

## Positions

Use the [original physical sphere and 123 local terms](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) before adding its 72-row displacement table. Use exactly the same Cartesian coefficient space, spatial scale, polar profiles, three mirror reflections and time reversal with axis exchange. Independent links are numbered $0,\ldots,70$. Let $P_\ell(\tau)$ be this base including local terms, $0\le\tau\le1$ on link $\ell$, and $J(x)$ the position increment of a single coefficient row. The first motion has the positions
$$
 P_\ell(\tau)+\sum_{r=0}^4\binom4r\tau^r(1-\tau)^{4-r}J(x_{4\ell+r}).
$$
The shared endpoint rows and the unchanged interpolations of the base ensure continuity in spatial $C^2$. In particular neither of the two interior controls of the original cubic is a new vertex. Restore the [285 by 5649 binary64 table](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#all-285-physical-bernstein-controls-allowed-to-move) from [run 49275094471](https://github.com/Rogerhu12/math-research-public/actions/runs/49275094471), artifact 16748268405. The row-major little-endian array digest is 6d8ad583b9fefbe9eb48a0aeb1eebdca50e45bc7b297ae11a64257aa31e28193. The other archive and file digests are in the linked record. The last row is verified symmetric before use. The signed Cartesian maps have at most one unit entry per row, so they select or negate exact binary values. Radial spline and angular cubic transforms then use interval enclosures. Polar terms are included separately with the same regularity as in the original proof.

For the second motion apply precisely the [additional seventeen records](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#interior-quartic-changes-on-the-free-285-row-table) to these quartic controls, with each interior joint changed on both incident links. Those eight spatial products have zero outer two-jets and support in the 50 paired cells $106\le j<116,\ 74\le k<79$. The additions do not meet the polar chart, the mirrors or the exchange-symmetric middle. The chosen.json digest is 99c23998e84c73b36270c05f3ce80457ca604f0e0b0b9a968825341e2ed3dd65.

## Full coverage

For the first motion use the [two pinned sources and workflows](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#all-angular-sectors-of-the-first-285-control-field), [run 49285109924](https://github.com/Rogerhu12/math-research-public/actions/runs/49285109924) for $p=0$ and [run 49285272036](https://github.com/Rogerhu12/math-research-public/actions/runs/49285272036) for $p=1,\ldots,4$. In group $p$ take $0\le j<120$ with $\lfloor j/6\rfloor\equiv p\pmod5$ and all radial indices $0\le k<102$. Each entry includes both actual angular cells $j$ and $239-j$. The jobs assert their index lists before publishing the checks.

| Group | Job | Pairs passing 76.5 of 2448 | Geometry leaves | Artifact | Archive SHA-256 | support.json SHA-256 |
|---:|---:|---:|---:|---:|---|---|
| 0 | 151637630631 | 2448 | 744649 | 16752479242 | aa2fb6845830c7d598b7e30ee158afd971c448842289fd3d164574b4c1e61752 | e904f8d4ea8ec3e2f47e669a7c189d69ba671765aaf3c56fd9bc7524dd45ffe6 |
| 1 | 151638189879 | 2448 | 671328 | 16752572864 | ff93c2f8f2019dbac1510f6749b312da6dec1d2b6f88056632a20b046f93704a | eaaab675798d69033ea41f66d2b55f92013df9cb07b7e9680c252b3e03a8f6a6 |
| 2 | 151638189151 | 2448 | 651928 | 16756001721 | f05cbfaef01a95b49cbc7e8e6fffe294fead4abc0f04774521351f012a06f2ac | a24ec927b443548fdac2e78e018c1b0f390d6b27c8878a9ae15e51e1b161a9ca |
| 3 | 151638189750 | 2446 | 714640 | 16756875182 | 80fb376d4d92a2dd3be319ee1ee75bef3a83d1c979c9269be2ac410f3ae25dbd | 975a7fd4dfc7f752760d737a67fc3260d1bd35c223ba8397ccc8683e2a5eef60 |
| 4 | 151638189538 | 2448 | 754263 | 16763026220 | 531bcb9db49aaa0a39444ba0a6c57f4f319ff5c1215d1ec5a6ac715679b3877e | 3eaa531cd209406d4463edfedb39ad6809d04df3ef3b1747d758da9dbb3656a4 |

The first motion therefore passes 76.5 ppm except at $(110,76),(111,76)$, which pass 77 ppm. Every geometric and movement check passes, with 3536808 geometric leaves. For the second motion remove all old tests in the altered rectangle, ten pairs in group two, thirty in group three and ten in group four. Substitute the [full rectangle verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49292111228), job 151661943938. It includes both exceptional pairs. All 50 pass at 75.8 ppm with the same position and curvature bounds, on 7189 geometric leaves. The other 12190 pairs are unchanged.

## Interval inequalities

The [degree-eight tests](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#time-degree-eight-on-the-actual-285-control-table) apply the same outward arithmetic and pole cancellation as the original proof. In each paired cell one reference and $142\cdot5$ actual differential controls supply 711 rows of spatial polynomials. Degree elevation is performed on positions before forming Gram matrices. For each link, the product of time controls $a,b$ contributes to Gram coefficient $a+b$ with weight
$$
 \binom4a\binom4b\big/\binom8{a+b}.
$$
All ordered products are included. Each spatial coefficient therefore has one reference and 1278 time coefficients. For a relative tolerance $e$, at each spatial coefficient the search proposes a single matrix $H$. Interval verification requires both strict signs
$$
 (1-e)H<G<(1+e)H
$$
over the full time range, allowing midpoint subdivision of the nine time coefficients per piece. The trial is common to all pieces and both signs. Interpolation in the spatial Bernstein basis gives such an $H$ pointwise because both inequalities are convex in $(H,G)$. Strict positive comparisons in regular coordinates extend over neighborhoods by time compactness. At the polar point use the regular tangent frame of the base polar chart. Convex combination in a smooth partition gives one global smooth metric per motion.

For geometry the verifier packs five actual position jets per link in place of the former two or four. The [two curvature signs](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md) use all $5\cdot4\cdot6=120$ entries on each spatial and time block. At the same time the bound on displacement from the original uncorrected base includes the affine time history of the 123 compact terms elevated to degree four. At each of the 285 controls bound each Cartesian component by the largest modulus of the six radial coefficients over the whole angular interval. Combine by the Euclidean norm and restore the scale. The bounds are strictly below $.00014$, including the extra changes in the second motion. More precisely, the five maximum movement bounds in group order are below $.000101891,.000121479,.000122172,.000113361,.000098054$. The maximum of the 50 individual bounds in the replacement is below $.000082621$. Thus $.0001222$ suffices for both. Convex time interpolation and the second-half exchange preserve that bound.

The spectral test gives immersion. The [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) applies since $.00014<.0002174$ and $.2986651<.298672<.30$. Thus all positions are embedded and the reach bound holds throughout. Also $D_0<2.986436+2(.0001222)<2.986681$ and $.1D_0<.2986681<.298672$.

## Two displacements at one time

Group zero computes at the waist the initial axial half-chords $X_0,Y_0$ and the first link's next axial half-chord $X_1$. The second motion agrees there. The outward values give
$$
 X_0-Y_0>.896486196131,\qquad X_0-X_1>.000793779564.
$$
Thus on the last link the marked pair initially on the shorter axis covers the half-chord interval $[X_0-.0000005,X_0]$. Every such length gives the material inequality by the triangle inequality and $.896486196131-.0000005>.300161(2.986681)$. The three mirrors make each axial endpoint critical for radius. The initial squared-radius function is $C^2$ with a measure-zero set of critical values. Choose a length in this interval whose square avoids that set. The initial and selected images have unique inversion center zero by central symmetry and boundedness. Any congruence would preserve the squared-radius critical values, so $\delta_{\rm E}>0$ at the same time.
