# Actual moving-shoulder and unchanged-slab certificates on the 256-span C3 field

The five-time field `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0`, archive `62d0147fd8510044dd7c182b61c4062ec8486e74d30366e6ae859f8b791a2676`, uses the complete metric `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178`. Its own initial diameter is less than 3.67171876221750. At radius r=.36718, the complete R398 inequalities hold on both its moving shoulders, the entire truly stationary marked and inner domains, and an additional normalized active parameter measure 81/32 having identical spatial two-jets to previously certified points. These bounds leave 2469063311333787/703687441776640 of the original eight units of active-domain parameter measure to be verified.

**Two actual moving shoulders.** The world-fixed ambient deformation and all five new Fourier-spline time fibers are evaluated in the true Cartesian positions and derivatives. This is the signed packing and co-rotating evaluation used for the separate 8f19 shoulder result. Here the actual packet has 256 meridian spans, angular degree 22 and 74 active control rows. The verifier reads the precise 3a coefficient values. The accessible Bernstein spans are constructed on demand with the original rational quintic basis conversion, midpoint enclosure and derivative bounds. At each referenced span, `ctrl`, its first three normalized forward differences and their convex hulls are the same expressions as in the eager reader. A comparison across 26 intervals of an eight-span triple-equator fixture, including the equatorial knot, returned 3276 equal binary64 interval endpoints.

The whole two-shoulder product has 48 radial divisions per side, 96 azimuth cells per half-circle and eight time slabs, for 147456 closed cells. Every cell passed. The minima below have been rounded downward.

| Test on the complete two moving shoulders | Lower bound |
|---|---:|
| First Sylvester minors and determinants of (1/r)I±II | .0189633750 |
| Outward support minus r | .8158519612 |
| 2 minus the normal-offset ordering quantity | 1.9999960309 |
| Cylindrical radius minus r | .6528155999 |
| Co-rotating first component minus 69/80 | .1574955999 |

The four material marks, both inner walls and the rest of the two stationary flat pieces have exactly the seed’s complete two-jets. The active q-domain excludes their interiors. The three clamped zero controls kill the position and first two derivatives at the rim endpoints. The seed inequalities on these stationary points were verified with radius .36976, so they apply at the smaller radius .36718.

**Which exterior pieces still change.** The source identifies every nonzero radial row over every time column and angular mode. Its closed quintic support is [kᵢ,kᵢ₊₆] using the actual triple-equator knot sequence. For this 3a archive the union is exactly [0,5/32]∪[27/32,1]. Outside these closed intervals all first and second spatial derivatives of the correction vanish identically at every time. To transfer a meridian interval, the verifier also requires the earlier radius-.36976 scalar seed proof to have cleared the same true meridian interval on both angular halves. It uses directed q intervals from the normalized meridian integral on the outer charts, the linear q formula on the flats and the correct upper-chart reversal. If either support or older coverage is uncertain the entire angular orbit is marked for direct testing.

The true core native/reference/overlay arrays pass the exact D3 harmonic-pair identity checks. The sector warp commutes with the laboratory rotation by 2π/3, which permutes its three bending directions. Both independent spatial phases of every added control and every time coefficient are C3-equivariant. The two forms, normal support, ordering quantity, radius and the co-rotating horizontal first component are therefore identical on the three rotational copies of an active sector. The stationary four marks have separate bounds. The remaining forest has 228 radial rows on the actual fundamental interval 0≤θ≤2π/3. Each such entire true product box represents three equal parameter copies. The regenerated partition satisfies the exact identity

$$
\frac{1379227385882213}{703687441776640}+\frac{81}{32}
+\frac{2469063311333787}{703687441776640}=8.
$$

The first term is the newly evaluated two-shoulder mass. The second is the additional identical and previously covered exterior mass. Each box in the third term needs the complete physical five-time correction unless its own inequalities are independently paid. Mass refers to normalized parameter product measure.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/2f975-closure-lazy-bernstein-panels.py "$native" "$metric" "$a291" "$three_a" /tmp/3a-shoulders.json --kind c3-five --radius .36718
python scripts/2f975-closure-c3-active-support.py "$native" "$metric" "$r436" "$a291" "$three_a" /tmp/e6e2-active.json /tmp/3a-shoulders.json /tmp/3a-active-start.json --radius .36718
```

The own two-shoulder scalar receipt SHA-256 is `14c2664aa1187d12f1f5f8a2bd47d7794b7cf017d4e6316f833201e40951908b`. The lazy Bernstein implementation has SHA-256 `a3dbd584d9d900ceef30b9cb284a66c480f77cac89577311e58a018d2a114b11` and the exact support consumer has SHA-256 `38f34adb6b0bccd6edcd78011aa18f08e690109fe3cc7f0a3b08244689caa6b7`.
