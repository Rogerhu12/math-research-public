# Opposite tangent balls of the complete nonreal disk and an independent full-phase short-chord bound

Take the actual twisted disk with κ=0.10+0.04i, 0≤P≤4 and its directed coordinate and normal enclosures from [the midpoint frame calculation](R940-directed-midpoint-frame-transport-encloses-every-signed-tangent-center-of-the-nonreal-donor-disk.md). Write X,N for its position and oriented normal. Every inward open ball of radius 22/25 is disjoint from every outward open ball of the same radius, including pairs based at the complete outer boundary. For every material pair whose world distance d is less than 41/25, the intrinsic distance l in the native disk satisfies

    l ≤ (41/25) asin(25 d/41).

The second assertion holds for every angular rotation of the material coordinate. Both conclusions concern the entire genuine disk. Completing its boundary with a second material patch requires separate geometric and metric conditions.

## Interior first contact

Let B=1.00010042 bound both absolute principal curvatures. The native metric is ds²+P(s)²du² with K<0 and P_s≥1. Continuing P to an increasing convex profile outside the terminal circle realizes the disk inside a complete simply connected nonpositively curved surface. The radial sublevel is geodesically convex, since along any geodesic its radial coordinate is convex away from the pole. A shortest native arc therefore has ambient curvature ≤B.

For distinct p,q put D=X(q)−X(p). The squared distance between the opposite centers at radius t, less 4t², is the concave polynomial

    |D|² + 2t D·(N(q)+N(p)) − t² |N(q)−N(p)|².

The sign of the middle term is interchanged by swapping the two sites. Direct strict positivity at t=22/25 consequently suffices through the whole radius interval when the chord is nonzero. A short material geodesic also has nonzero chord by the tangent-angle estimate below. On approach to the diagonal the leading form divided by arc length squared is 1−t²|S T|² in the unit tangent T. The symmetric normal sum cancels the other quadratic term uniformly by compact C² regularity. This is positive uniformly up to 22/25. Thus a first distinct contact, if any, is attained.

Suppose a contacting ordered pair has an interior foot p and intrinsic distance l<1.56. Invertibility of I±tS makes the difference of the sphere centers normal at p. Its length equals 2t. Project onto the initial unit tangent T of a shortest geodesic. Both normal signs give

    |D·T| = t |N(q)·T|.

The left side is at least sin(B l)/B, by integrating the angle of the geodesic tangent against T. The right side is at most t sin(B l), by the change of the surface normal along that same geodesic. Here B l<π/2 and tB<1, which excludes contact.

## Pairs on the terminal rim

Write s for actual unit-speed distance around the rim, γ for the rim, T for its world tangent and n for its surface normal. The directed final radial cell bounds |n′| by b. The material geodesic curvature is P_s/4. Integrating d(P_s²)/dP=−2PK≤2PB² gives P_s/4≤sqrt(B²+1/16). The two angular harmonics of the true shape operator give |n″|≤2√2 b/4+(P_s/4)b+b², using the derivative of the moving surface frame. Put C²=(P_s/4)²+b² and M equal to this upper bound for |n″|. Schur comparison gives |Δ|²≥l² sinc²(C l/2). To estimate the linear normal-sum term, integrate T(s)·(n(0)+n(l)−2n(s)). Its first-order part is (l−2s)T(s)·n′(s). Subtract the middle value of T·n′ before integrating the zero-mean weight. Its derivative is bounded by Cb+M. Taylor's paired remainder gives the cleaner direct estimate below.

    Δ·(n(0)+n(l)) = ∫∫ sgn(v−s) T(s)·n′(v) dv ds.

Interchange variables in the lower triangle and subtract on the upper one. The absolute integrand difference is bounded by (Cb+M)|v−s|. Hence the absolute result is at most (Cb+M)l³/6. The verified sufficient condition is

    sinc²(C l/2) − t²b² − t(Cb+M)l/3 > 0.

It treats both oriented orders. The kernel finds the largest certified integer-centimeter threshold in its range at t=22/25 and handles remaining rim pairs by projection of directed quad enclosures.

## Short chords through every phase

The same radial metric supplies genuine upper path lengths. Along neighboring true radial stations we intersect Δs≤ΔP with the Schur inverse bound 2 asin(Bd/2)/B using directed consecutive world chords. Linear-in-(s,u) paths with transverse radius bounded by the larger endpoint P give valid integer-rounded diagonal costs. A periodic 65×256 graph then bounds the length between selected stations. Each material box pays an additional radial/angle route to that graph. If the resulting upper bound is below π(41/50), Schur comparison with the larger curvature 50/41 gives d≥(41/25)sin(l/(41/25)). Otherwise the actual position boxes are separated by more than 41/25. Native intrinsic distance is invariant under angle rotation. Every other phase has world chord bounded by this same intrinsic distance. This reaches beyond the nine saved phase samples.

Each disjointness comparison chooses an integer projection direction and verifies the two signed support inequalities with integer dot products and an upper bound for its actual norm. The corner hulls include directed interpolation and original vertex rounding. The underlying input is the 257×1024 native enclosure archive 16032744711, 5739680 bytes, SHA256 44f86b9686c6b5c436cda11dd20b446a49190809d08dd4ddb5f0059ec9e9515f.

| Material product | Initial boxes | Successive unresolved counts |
| --- | ---: | --- |
| Complete disk × disk | 65,536 | 52,632, 78,968, 368, 0 |
| Rim × rim | 256 | 144, 128, 128, 0 |

The rising count includes subdivision of each preceding unresolved box. Run 47762371473, job 146439592681, took 3.058330516 seconds for the two complete tests. Artifact 16035320458 contains the directed integer route costs and classification counts, 1605529 bytes, SHA256 9d4a8007f9a0b47c2221acded08555ded2ca9032bc74205fc1cd6e6911e2ffc3. The [registered input](../computations/registered-all-material-pairs-native-twisted-disk-and-all-phase-short-chord-window-20261207.json) fixes source abcc5da019457a61f7ad6f9f244abc5b3bffd0dc. All three return counts are zero.
