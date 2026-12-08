# The complete contact tube and its six registered stages

The initial spine of the rational Bour example in [the return construction](2026-12-08-a-complete-torus-return-around-the-actual-Bour-contact-spine-and-a-relative-smooth-splice-preserving-the-exact-annulus.md) has reach at least (625/1000). Its centerline diameter is at most (2.262084). For radius (R=.3132862), the complete circular tube therefore has reach at least (.3117138) and diameter at most (2.888662). The exact hard ribbon at zero pitch has principal curvature magnitudes at most (3.141228).

The certificate uses 128-bit Arb bounds on 4,096 closed parameter intervals. It bounds the speed, the change of tangent, the two principal curvatures on the rotational hard surface and the centerline curvature. Componentwise squared absolute lower and upper bounds enclose each vector norm even when a component crosses zero. The largest centerline curvature bound is (1.571849). If the arc between two stations has length at most (π ρ/2), integrate the turning bound for the unit tangent and apply Schur's chord bound to obtain the ordinary normal-ball inequality of radius (ρ=.625). For larger arc length, an integer lower bound on the chord first removes chords of length at least (2ρ). The remaining 976,955 cell pairs satisfy the squared chord versus tangent cross-product inequality at both ends. Every coordinate and tangent error from the full interval is included. The final scan has zero undecided pairs. The raw tube inherits both sides by nesting tubular coordinates within the injectivity radius of the centerline.

The splice of this tube with its exact ribbon has a strict geometric margin at sufficiently small widths. The preceding numerical constants for the raw tube do not transfer unchanged to a particular splice. In the second experiment we used one actual smooth splice with a fixed cutoff and a degree-64 angular registration. Its slope at the contact is (b(u)). Its circle derivative is (1+(b-1)(h-̄h)/(1-̄h)) with (h=cos^{128}(q/2)), so it concentrates the correction near the contact and preserves a positive circle derivative. The two work resolutions were (2048/4096) longitude source stations and (128/256) material longitudes, with independent meridian sampling. Every six-jet and both normal-ball signs were evaluated on the full material torus.

| sampled quantity | coarser work | finer work |
| --- | ---: | ---: |
| largest actual two-time relative-metric log | .796552 | .796635 |
| largest hard-ribbon log | (2.79,10^{-11}) | (2.06,10^{-12}) |
| marked displacement lower bound from an actual chord | .20567076 | .20567089 |
| largest physical absolute principal curvature | 3.678316 | 3.678316 |

The six pitches range from zero to (-.18) through (-.02,-.05,-.09,-.135). All use the same lift of the extremizing longitude, from zero to (-.006035). The finer worst relative metric occurs on the return at (u=5.2523502, q=2.1271200), far from the retained hard collar. The observed focal radii of the particular splice fall below the target. The actual marked lower bound does not establish the requested amplitude. The observed whole-metric defect remains far above one part per million.

## The branch error in the first trial

The earlier work at 1024 and 2048 source longitudes selected an extremum modulo (π) before taking the sign of (sin(u-u_*)). At pitch (-.12) the two resolutions returned (-.00261) and (π-.00261), respectively. Their signed heights lie on opposite branches. The earlier values (1.0321) for the marked lower bound and (19.1713) for the metric log are withdrawn as evidence for any continuous family. The original data are retained for reproducing this branch error. Its first directed worker stopped before returning an interval result.

The initial unwarped tube, the smooth cutoff theorem, and the experimentally evaluated whole spliced surfaces have different conclusions. The complete common metric on the returning annulus remains open.

- Initial directed proof and the new six registered stages, run **47997183986**. Job **147243298839**, artifact **16138788211**, 445 bytes, SHA-256 `fd0257bf5af9a8835371bc707d6fdc83c85fb6812b6414825011f9789e52c80d`. Job **147243299192**, artifact **16139174697**, 36,325,110 bytes, SHA-256 `a6052e16bf6ed5779d7aa9216b16117ff2454cb6135e413d979619a3083f4916`. Sources `1d76f92e46b112b1047a8885937b13eaaff26ab9` and `e63ac84c9167992fd3f219e5c9129f2f3e5885f6`, trigger `f445f7c1395a8d0c02f6e287c7ee0d20d698680b`.
- Original sign-ambiguous fields, run **47996469779**, job **147240907350**, artifact **16138169644**, 33,198,690 bytes, SHA-256 `210cff88a473a77b01c70fd0dfb5146808bc8cf526d634a71f25206f555d96e6`. The earlier installation-token restoration attempt **47996289976** exited before scientific computation.
