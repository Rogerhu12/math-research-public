# A nonplanar R395 equator, its closed physical extension, and six position steps

## The retained numerical annulus

The new central space curve is prescribed by its planar support and height. Its horizontal radius of curvature is c+.2842 cos(2θ)+.083 cos(4θ)+.001 cos(6θ) and z=.003 sin θ+.0002 sin(3θ). The mean three-dimensional speed is set equal to the original R395 equatorial f. Use the integral of that actual speed as the material parameter. The equator is centrally symmetric, and its Frenet curvature is positive. Its nonplanarity follows, for example, from the nonzero harmonic seven in each planar coordinate and its absence in the height.

The initial meridian velocity is the Frenet binormal. Using ν=B_F×T, the Cauchy values are N=κ_curve, M=−τ_curve, L=(K+M²)/N. The second half of the active band is the central inversion of the first at angle u+π. The equator has odd Cartesian position, even meridian velocity and odd second arclength derivative. The projection in `3f95_short_waist_d2_full_complement.cjs` preserves these identities for the finite field. In the original v chart keep the (400/391) P_v term in P_vv. This gives the common geometric two-jet across the equator.

The production source `3f95_short_waist_nonplanar_inversion_cauchy.cjs` advances the Gauss–Codazzi equations and the Cartesian positions and frames through v∈[.55,1]. At 224 radial steps and 64, 80, 96, 112, 128 angular grid points, direct angular differentiation of the actual positions gives sampled Gram peaks 9.031e−9, 1.109e−8, 1.158e−9, 6.676e−10, 1.425e−8, respectively. The maximum sampled principal curvature over these integrations is below 2.64411, the largest sampled diameter of the antipodally paired band is below 3.772142, and the equatorial marked chord witness divided by that sampled diameter exceeds .0502436. Each angular order regenerates a different numerical field. None of these observations is a continuous certificate for that band or for the closed extension below.

## Closure and optimization of the complement

Use a single 32-angle, 120-radial-step Cauchy source for all subsequent observations. Interpolate its Cartesian P, P_v and P_vv by a periodic Fourier polynomial in the angle and by quintic Hermite interpolation in v. The complement runs from the lower v=.55 trace through both flat annuli and the inner wall to the upper v=.55 trace. Its reference meridian arclength is approximately 4.547679882424518. Transfer both position endpoints and their first two meridian derivatives to the arclength chart. At each point write the three Cartesian correction components as the corresponding reference radius or height times a scalar. Endpoint factors for these scalar values and derivatives come from the product rule applied to the full Cartesian traces. Interpolate the two endpoint traces with the clamped Hermite polynomials, damping the first- and second-derivative basis terms with zero-slope Gaussian factors at the prescribed end. The full defining position is periodic in the angle. It connects all six original material charts. The four isolated fiducials are added using their original material coordinates.

The position steps use actual Cartesian corrections in a moving cylindrical basis. Each spatial mode and its first two meridian derivatives vanish at both cut circles. The first space has 63 coefficients. Its three accepted increments are embedded in the 126-coefficient space, with three further accepted increments. The second space adds modes concentrated close to the two cut circles. The objective uses the original same metric, with curvature and size as additional proposal criteria. The material fiducial derivatives are reinstated in the sampled true induced form.

| Same frozen source | Sampled complement Gram peak | Sampled peak absolute principal curvature | Twice largest sampled norm |
| --- | ---: | ---: | ---: |
| Initial field, shifted independent spatial grid | .115556514 | 2.943285 | 3.807004 |
| Final field, fitting grid | .066830986 | 2.894129 | 3.802336 |
| Final field, shifted independent spatial grid | .067105244 | 2.919098 | 3.803164 |

The independent grid uses 64 angles with angular offset .231 of one step and 50 samples per curved chart with radial offset .31. Its flat charts use 48 radial subdivisions. It retains the same 32×120 Cauchy archive and the same 126 real coefficients. At phases 0, .273 and π/2 the complement peak is attained off the small fiducials. An additional audit places 108 points inside the four true fiducial discs at each of these phases. The maximum Gram peaks there are .042735, .050480 and .050492. The maximum principal curvatures there are .383442, .470318 and .435725. At these samples the absolute vertical component of the actual normal is above .99175. No continuous fiducial lower bound is inferred from these samples.

The actual 1008-byte little-endian binary64 coefficient vector in this V8 execution has SHA-256 `0097a5d07f86e3af9278572f3be9d58e71a323c7d1c3aa820a06883279ec1bf0`. Reproduce with

    node scripts/3f95_short_waist_d2_closed_position_steps.cjs /tmp/d2-fitted.bin
    node scripts/3f95_short_waist_d2_closed_mark_audit.cjs /tmp/d2-fitted.bin

The source reports the hash actually produced by the runtime. The ordinary 10% reach criterion remains open for this closed field. In particular the independent complement curvature and size already give an unfavorable sampled product for a centered diameter estimate. The separate small exact moving annulus with a proven positive common width in the preceding note retains its own conclusions. The reported six optimization steps give a finite nonlinear improvement for the new joined position.
