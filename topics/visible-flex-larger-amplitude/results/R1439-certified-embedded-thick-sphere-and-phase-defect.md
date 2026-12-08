# R1439 — The first R1437 map is an embedded thick sphere, with a certified failure of its literal phase isometry

## The exact physical object and scope

Take precisely the first 24-step/14-accepted physical word of [R1437](R1437-a-closed-material-map-with-certified-diameter-and-cylindrical-marks.md). The complete C² map has the true arclength oval cylinder |s|≤.025, the two R1421 analytic polar caps, and both complete quintic Hermite shoulders with the fixed 16×13 vector cubic-spline corrections. Its 208 three-component control vectors are the original 624 binary64 values returned by the preserved `weak_variable_cylinder_fit.run({steps:24})`. Root independently regenerated that entire original budget. For identification, SHA256 of its unspaced JSON array is eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2. The array is runtime data and is not stored in Git.

For this particular map, the following are now proved on the complete continuous surface:

* It is an embedding of the material sphere.
* Its exact image diameter is D=1.58.
* Its reach is at least .158=.1D.
* The literal quarter-phase family keeps this same embedded image, and retains R1437's rigid-quotient material displacement >.38901327>.24621D.
* That literal phase family is quantitatively nonisometric: relative Gram error against its own initial metric exceeds .1088 at one exact material point. Its unmarked image change is zero.

These facts apply to this first physical word. The two other R1437 words do not receive this embedding or reach certificate.

The exact D and material witness were proved in R1437; this result supplies the previously missing embedding and whole normal tube. The diameter proof is rechecked by the driver on the same controls. Its four base Bernstein squared-norm upper numerators over2^80 are 622265076073670418035905,675342082548927284692088,635985086152483967140053,544002672817644834417424, all below .75². The largest exact rounded-up control squared norm is 143039104775405499780923301176048022970171392/2^160<.04². Positive partition weights and the exact cap bound put the entire image in the radius .79 ball; the actual two poles attain ±.79 on one axis. This certifies the continuous diameter, without replacing it by sampled distances.

## Directed interval evaluation of the actual map

The pure modules `weak_verified_strip.js`, `weak_focal_cells.js`, `weak_focal_cover.js` and `weak_thick_sphere_certificate.js` are in computations/reverse_6b811939/circle_front. All parents of the original fit and diameter/mark proofs are already published there.

The interval kernel rounds every four-operation bound outward using x±(1+|x|)2^−49. For finite binary64 arithmetic the construction leaves more than one rounding unit after the preceding operation and its own rounding. Fixed decimal conversions and small integer reciprocals are widened as well. Every interval square uses multiplication, with a zero lower endpoint when the interval crosses zero. Square-root guesses are accepted only after their endpoint squares have been enclosed separately. Thus no asserted bound depends on an unverified library square-root error.

Half π is enclosed using an independent 100-bit Machin computation and comparison to the actual binary64 endpoint values. Trigonometric endpoint values use thirteen correction terms and a bilateral 10^−23 Taylor remainder; extrema at zero and half π are explicitly included where needed. The arguments stay in the verified quarter-angle range. All nonpolynomial cap jets are differentiated analytically within this arithmetic.

The true waist clock is q=∫ρ/r, with r=.47 and the exact R1437 positive radius function .2≤ρ≤3.5. Riemann enclosures cover every angle-cell integral; the map from normal angle to q is strictly increasing. The source never substitutes the finite fitting grid for this entire curve. On each radial spline knot interval, the complete shoulder, its s derivative and its ss derivative are represented as actual Bernstein polynomials. All q derivatives through order two are enclosed by the exact mirrored cubic basis and the rotating Cartesian frame. Dyadic subdivision covers full cells in both variables. The polar caps, central cylinder, material mirror lines and C² seams are all included. No finite differences enter this certificate.

## A uniform directional support bound

Let Q=diag(.139,.790,.071), using exactly the three displayed binary64 weights; all are positive. Put τ=.158, X=F(s,q), n=F_q×F_s and N=n/|n| on the upper shoulder. Reflection symmetries provide the other quarters and lower shoulder. The source proves

```
(QX)·n − τ (n·Qn)/|n| > 0.
```

Its original complete 1024-angle×256-radial cover consists of262144 shoulder boxes, all accepted. The certified minimum is greater than .00680746627515. The separate entire-cylinder and entire-cap bounds, now written with their actual unit normals, are respectively greater than .04445574442948 and .04485861217888. Those checks use1024 waist integral panels and96×128 cap panels.

In particular n never vanishes on the shoulder: the test explicitly requires a positive lower bound on |n|². The cylinder and caps are already regular from their analytic formulas. This proves immersion and, for every |h|≤τ,

```
Q(F+hN)·N > 0.
```

The strict inequality is global and continuous, including all seams. It is stronger than a point-cloud support test.

## The whole focal bound

For each true shoulder cell put E=F_s·F_s, F=F_s·F_q, G=F_q·F_q and l=n·F_ss, m=n·F_sq, k=n·F_qq. Both matrices

```
|n| [[E,F],[F,G]] + τ [[l,m],[m,k]]
|n| [[E,F],[F,G]] − τ [[l,m],[m,k]]
```

are certified positive definite by positive diagonal and determinant lower bounds. This is equivalent to every absolute principal curvature being strictly less than1/τ. Either sign convention for the second form gives the same paired test.

The corrected complete adaptive run starts from zero with angle256, radial8 on each of19 radial knot segments, fine integral table131072, and original maximum level8. It terminates naturally at level7 with no unresolved cells. No earlier result from an older trigonometric kernel is used.

| Angle cells | Radial subdivisions per knot | Accepted cells at this level | Cells requiring refinement |
|---:|---:|---:|---:|
|256|8|32094|6818|
|512|16|8898|18374|
|1024|32|41746|31750|
|2048|64|92263|34737|
|4096|128|78422|60526|
|8192|256|138974|103130|
|16384|512|405952|6568|
|32768|1024|26272|0|

The final cover has824621 accepted leaves. The smallest downward bound among all accepted tests is greater than6.1349e−9>0. A negative lower endpoint at an earlier unresolved cell is only an interval overestimate and is never labelled an actual curvature violation. Each unresolved box is replaced by all four angular/radial children; already accepted boxes remain in the cover.

On the exact cylinder |κ|≤1/.2=5<1/τ. The entire positive cap has a simpler independent analytic bound. Write E₀=diag(.91,1/.91), σ=tr E₀, y=(x₁,x₂), d=|y|²≤.435², k₀=1−d, T=E₀y and W=1−σ y·E₀y. Its metric is4k₀²/2.66 times the identity, and, for outward S=dN, its second form is4[√W E₀+σ TTᵀ/√W]/√2.66. Therefore

```
|S| ≤ √2.66/k₀² (√W |E₀| + σ |T|²/√W)
     < 1.632/.81² (1.1+2.01·.23/.76)
     < 4.3 < 1/τ.
```

Here k₀>.81, |E₀|<1.1, σ<2.01, |T|²<.23 and .76<√W≤1 follow directly on the full disk. The formula includes the pole, where polar coordinates themselves degenerate. Thus the focal bound holds on the whole C² sphere.

## Why the whole normal tube is embedded

For any positive definite Q, each orbit of the linear flow x'=Qx in R³ with the origin removed meets the unit sphere once. Let π_Q be the resulting smooth projection onto that sphere. Its derivative has kernel the line RQx.

At h=0 the global support inequality implies QF is transverse to the immersed surface. Hence π_Q∘F is a local diffeomorphism from the compact connected material S² to the unit S². It is a covering, and simple connectivity of the target makes it one sheet. Thus F is embedded.

The focal bound makes every offset F_h=F+hN, |h|≤τ, an immersion with the same normal N; I+hS is nonsingular and its orientation is unchanged. The strict support inequality makes π_Q∘F_h a one-sheeted covering by the same argument. At a fixed flow direction y, write its unique point as e^(a(h,y)Q)y. Differentiate with respect to h and pair with N. Tangential motion drops out, giving

```
∂_h a(h,y) = 1/[Q(F+hN)·N] > 0.
```

Consequently two distinct offset levels cannot intersect. Each level is already embedded, so the full normal map S²×[−τ,τ]→R³ is injective. Every point at distance<τ from F(S²) has a closest point on this compact smooth surface and lies on its normal segment. Injectivity gives uniqueness of that closest point, proving reach≥τ. This argument handles distinct distant material points as well as local focal behavior.

## A certified limit of the literal phase family

Use the exact material meridian s=.025+.62·(1.5/19). At q=0 and q=π/2, the same interval jets with8192 true waist integral panels give

```
|F_s(s,0)|² ∈ [1.05453556197135,1.05455186868304],
|F_s(s,π/2)|² ∈ [.95104215388352,.95105046427789].
```

Their difference has a certified lower bound greater than .10348509769346. The π/2 material phase exchanges these values using the exact D2 symmetry. Testing the Gram difference on ∂s at q=π/2 gives a relative error greater than .10881136341385>.1088 against the initial metric. This defect occurs at one exact point and cannot be removed by a finer sampling grid.

This excludes the *literal phase on this frozen physical word* from the required fixed-g family. It does not exclude a changed shoulder or a new physical family. Its embedded image is identical at every phase, so its image-change quantity remains zero. The certificate supplies a genuinely thick initial receiver and an exact quantitative limit of its present motion; it does not supply the final closed isometric bending.

## Reproduction

Run `node weak_thick_sphere_certificate.js` from the published circle_front directory. It regenerates the original24-step fit, rechecks the whole diameter and marks, executes the entire support cover and original adaptive focal budget, and evaluates the exact quarter-phase defect. Runtime vectors and interval tables are not inputs and are not committed. The source emits compact numerical receipts only.

Root independently ran the original full fit, all262144 support cells, every corrected focal level from zero, and the8192-panel defect. Both independent corrected focal runs have the same leaf counts and strictly positive minimum. All previously unfinished or failed different physical words remain distinct in HANDOFF and the original complete-return notes.
