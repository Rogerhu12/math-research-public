# Two entire spindle transition rings of positive width have a directed curvature bound for the whole movie

**Status. Proved for the explicit material sphere of run 47495688726.** Set \(\theta=(s_{\rm pole}-|s|)/S\) using that sphere's exact meridional constants. On each of the two closed annuli
\[
       .7538\leq\theta\leq .7542,\quad u\in\mathbb R/2\pi\mathbb Z,
\]
at every \(0\leq t\leq1\), the sphere is an immersion and both physical principal curvatures have absolute value strictly below \(1.38749\). These annuli lie inside the true transition, between the exact spindle cap and the Fourier body. They include a positive meridional width on both sides of the sphere. The separate pure-core and cap certificates still apply on their registered domains. The other transition latitudes and the full normal injectivity radius remain open.

## Directed enclosure

Use the true cap frame \((C_s,C_u/P,N_C)\), \(P=S\sin\theta\). Retain the control points of the difference between the moving Fourier body and the cap, including the shared polar translation, and differentiate in time, meridian and longitude. The quintic joining factor and the saved compact physical corrections act on this difference before the normal and fundamental forms are evaluated. In the normalized meridional and angular basis the true physical tangent pair \((p,v)\) gives \(N=(p\times v)/|p\times v|\). Subtracting the two cap connection terms from the corresponding physical accelerations changes them by tangent vectors, so their projections on this physical normal give the true second fundamental form. The same construction encloses the derivatives of the moving orthonormal frame. In particular, the reference normal does not replace the physical normal in the curvature test.

For each sign enclose all three entries of \(1.38749\, I\pm II\) at the parameter-box midpoint and bound their changes by the sums of the three directed first-derivative bounds times the corresponding half widths. Test positive diagonals and the strictly positive determinant with outward-rounded interval arithmetic. The two positive forms imply positive physical metric and the asserted operator inequality. The code also checks the cross product interval before dividing by its norm. Bounds use the stored true control data, 120-bit Arb arithmetic, rational meridional endpoints, and dyadic outer enclosures of the exact angular endpoints \(2\pi j/n\).

## Coverage and reproducibility

| Official run and job | New boxes checked | Result |
|---|---:|---|
| 47512339356 / 145650232865 | 4,096, then 16,384 | 3,986 certified leaves, 12,398 unresolved leaves archived |
| 47512721437 / 145651419772 | 24,796 children of those unresolved leaves | 24,429 certified, 367 unresolved on the positive side |
| Same continuation | 734 children of the 367 leaves | All 734 certified; no unresolved address |

The initial enumeration intersects the two exact meridional bands with each active spline span and partitions every time span and the complete longitude circle. Each subsequent split replaces exactly one unresolved parent by its two children. The final list therefore consists of 29,149 certified leaves covering both bands. The first run's configuration SHA-256 is `d3269fa59635b0bc59a73c5a61537613d8879474d6151c7a1c8b4286d65496da`, summary `21389af95d00608ce5de5192bbcbc3fc18ae27df78957c87269638befaa7b81b`, archive 15929580928 with SHA-256 `c85413f543ff2ee812623d48dddb391b7dc3fb7fcf502543b673e7f87a88009e`. The continuation used source blob `c16ba16d0a0a594d1cf6ac09804a4676d08bc295`, configuration SHA-256 `63e66d581965d28ba73c261882b2ff736a685d1b0e76649936ac734e639ce7e3`, and summary `f224602501dcfc666e4fa6be4c0a7ed04784c4609d4bf836b1120b66ee3ad3ec`. Its archive 15928639838 has SHA-256 `e9d787aebe6050337797952f77d8d75472f7047cb43b576f723967f2f19d96b2` and retains the full proved-leaf list and empty unresolved list. The two scientific steps took 130.469 and 107.116 seconds including imports.

[Original enclosure source](../scripts/r939_bound_both_signed_shape_form_deficits_on_complete_angular_and_temporal_rings_inside_the_two_spindle_transition_belts.py) · [Continuation source](../scripts/r939_complete_the_unresolved_parts_of_two_spindle_transition_rings_by_splitting_the_dominant_signed_curvature_variation.py) · [First official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47512339356) · [Continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/47512721437)
