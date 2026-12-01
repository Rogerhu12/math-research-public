# R435. Third complete strict refinement of the closed waist at the fixed 53d metric

The complete relative Gram error of the new 256-span field lies between 49.18203 and 50.96396 parts per million. Its predecessor has a certified single-point error above 50.96677 parts per million. Both use the frozen R434 six-chart material metric on the full torus and all phases from 0 through π/3. The new field has reach at least .370, initial diameter below 3.690130 and material displacement above .195975665, including alignments by reflections. Its image separation modulo Euclidean isometries is positive. This gives a third strict complete-domain decrease after the two in R434. The lower bound still exceeds the one-part-per-million target.

| Object | Coefficient SHA-256 | NPZ SHA-256 |
| --- | --- | --- |
| R434 reference and fixed metric | `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d` | `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5` |
| R434 parent | `c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78` | `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f` |
| New position | `2117465492947440a44832401980f6aac3fb2ea481d4039fb8cec9e3f60c9101` | `480121af50b3558c8ec1f4859a3cd09f252cf7f941366ca10d5ca2d8dccfccaf` |

## Physical refinement and complete error

The R434 parent has 128 quintic meridian spans and 49 angular modes. The new field has 256 spans and 85 modes. Each search step prices positive and negative Rayleigh directions at actual material points using the coupled normal operator across all 22,102 allowed Cartesian coefficients. The radial block half-bandwidth is five. Twelve steps passed the three nonlinear observation grids. Positions and the original Hölder marks use the same definition and exact roots as R434.

The complete certificate uses the signed three-component Gram difference, a radial mean-value enclosure and an angular Bernstein bound for every unit Rayleigh direction. The exact radial metric is the Fourier average of the literal reference in the active charts. Its mixed component vanishes by reflection parity. Rotation through the full material angle covers every phase on the active charts. The stationary region carries its exact registered metric. At 768, 1024, 1536, 2048 and 3072 angular nodes, the successive forests examined 4104, 1976, 2498, 2800 and 166 radial cells, leaving respectively 988, 1249, 1400, 83 and zero unresolved. The completed mass is four active chart units. The terminal upper bound is 50.963954258181364 ppm. The literal parent point gives 50.966779380038764 ppm. The complete child receipt has SHA-256 `3994178869d2dae8748b2cfec2920babc3173ca6aaeb581615c28678be482ddb` and the parent point receipt `b12a6d732fffa1c63dfff5e4a19d05d644b54d11716118c77a5f71fb59ce090c`.

## Embedded motion and alignment

On this actual child the independent whole two-jet geometry forest has 44, eight and zero unresolved radial rows at 1024, 2048 and 4096 subdivisions. The final forest combines all paid leaves and includes the original stationary two-chart and marked collar attachments. The two curvature Sylvester tests have margin above .01862129, support exceeds .37030838, the normal-offset ordering quotient is below .06195819, and the squared position norm is below 3.404264463. The squared distance from the initial witness to every final moving point exceeds .03422657. Its horizontal distance to the static remainder exceeds .56370902. The degree-one normal-offset argument of R398 gives the embedded .370 tube on the closed surface at every phase. The four distinguished marks fix an affine frame, so the initial-to-final image witness gives positive quotient separation. The final geometry receipt has SHA-256 `f224338f171bf45b125e9e3faeca91a253f031d022ee18e4142e451eea353679`.

The equatorial material triangle's RMS radius difference gives the rational lower bound 195975665301167041295463/1000000000000000000000000 for the displacement under all rigid alignments. Its receipt has SHA-256 `d0818dfb3d94c192331897f105f4604e0bcf90e239fe5c6780e9d8c576d3c72c`. Thus reach/D exceeds .10026747 and material displacement/D exceeds .05310806.

## Three embedded meshes

Each of the following actual field evaluations contains 6120 vertices, 18360 edges and 12240 faces. Exact arithmetic on the STL decimals verifies the face orientation, positive facet transversality and a regular ray of degree one.

| Phase | Bytes | STL SHA-256 |
| --- | ---: | --- |
| 0 | 3616994 | `c0d104ec4b453d3a49b595b33c785fc1e7fbadc3ad167bdb09ee33e0d22359b4` |
| π/6 | 3622757 | `e228d8205b91bea96e1bee440275ddb577cb289923f46d50409c516a2f563e81` |
| π/3 | 3624295 | `c1216faafec50c46154ba561a26f0b28f06bce50398fb72565d4e81221654cee` |

The solver and its coupled contact operator are frozen at `50497e25d491b43e1770202c45423d6c50bc35b3`. The accompanying archive includes the literal input, child, proof receipts, meshes and reproducible commands.
