# An initial completion must leave one of seven specified world balls

The fine nonradial tangent-ball skin admits a material shortcut. The obstruction can be stated independently of how an initial surface is built. On the true native rim, keep the two material labels
\[
 (P,u)=(4,31\pi/32),\qquad (4,0).
\]
At terminal phase \(\pi/4\) their world separation is greater than 5.1557 after the directed source error. The seven intermediate centers in the phase-8 record of `directed-world-corridor-and-hard-orbit.json` are fixed rational world coordinates. **No admissible initial completion can meet every open or closed ball of radius \(0.100\) about these seven points and realize this terminal pair.** The certified discrepancy still exceeds 0.54099078597. The source material labels and coordinates are part of the reproducible input, so the statement makes no assumptions on the candidate cap's chart, topology, symmetry, sphere-filling prescription or shoulder solver.

## Proof

Put \(r_0=727/1000\). For each of the two possible outward orientations of the hard disk, take the pair of radius-\(r_0\) interior centers at one of the true antipodal angular pairs \((\pi/4,5\pi/4)\), \((3\pi/4,7\pi/4)\). The directed lower bound for their distance minus \(8r_0\) is greater than 0.0003812402755 for both choices. For any \(0<r\le r_0\), the quantity \( |p-q-r(N_p-N_q)|-8r\) is at least its value at \(r_0\), since the norm term changes at a rate of at most two. But two interior radius-\(r\) balls in a closed completion require \(D\ge 2r+|p-q-r(N_p-N_q)|\). Taking \(r=D/10\) rules out \(r\le r_0\). The two endpoints' initial and terminal positions and the two forcing-normal pairs have outward coordinate enclosures on an independent native grid.

Now choose one initial boundary point in each of the specified balls and include the two exact original material endpoints. The triangle inequality gives an upper bound \(d_i\) for each successive Euclidean distance from the rational intermediate centers, endpoint errors, and the chosen \(0.100\) radii. All eight bounds are strictly below \(2r_0\). The short-chord theorem for sets of reach at least \(r_0\) yields an initial intrinsic route of length at most
\[
 \sum_i 2r_0\arcsin(d_i/(2r_0)).
\]
The shared relative-Gram error bound of one part per million can increase this by at most \(\sqrt{1000001/999999}\) at the terminal state. The terminal Euclidean chord is a lower bound on the corresponding terminal intrinsic distance. Substitution of the recorded outward numbers proves the contradiction. The proof requires only that each intermediate ball meet the initial boundary; the chosen points need not have any prescribed ordering in a surface parameterization.

The earlier phases also have forbidden corridors. Measured in the same world length units, their station count includes the two true hard endpoints.

| Phase \(j\pi/32\) | Total stations | Common radius of intermediate balls | Strict remaining discrepancy |
|---:|---:|---:|---:|
| 2 | 12 | 0.009 | \(>0.00617\) |
| 3 | 11 | 0.038 | \(>0.01802\) |
| 4 | 11 | 0.063 | \(>0.00499\) |
| 5 | 9 | 0.100 | \(>0.05278\) |
| 6 | 10 | 0.100 | \(>0.15341\) |
| 7 | 10 | 0.100 | \(>0.33089\) |
| 8 | 9 | 0.100 | \(>0.54099\) |

Each intermediate center was also checked against the actual rational 17,507-site zero surface. A feasible exact probability and an exact dual nearest-site distance bracket \(H\) and its gradient. Testing both directions along the proposed gradient, using the global Lipschitz bound, encloses an actual zero. The endpoint shifts into that particular rounded skin are recorded independently of the exact physical hard endpoints.

## Reproducible geometry and limitations

The complete CGAL skin extraction on the stored generic finite centers used weight \(2R^2\), shrink factor one half, and disabled extra input-ball growth. Run 47758244072, job 146426418915, gives 1,789,308 vertices and 3,578,612 triangles, Euler characteristic 2 and zero edges of nonmanifold incidence. Independent primal/dual evaluation after one normal update bounds the ambient distance of individual projected vertices to the finite implicit surface numerically by \(4.18\,10^{-9}\). Forty-seven highly slender triangles have reversed orientation relative to the local mean normal after this projection. The proof above uses the actual surface and pointwise root enclosures and does not use this triangulation as a differentiable chart. The full archive is 16033543702, 192886286 bytes, SHA-256 74e0525bf0ffdb55053ae6135208b7786b300cef068808681c9632713e4b0d62. The C++ and Python sources have blobs 1a6a98a9fd57ff82115a18551b316664d8202a32 and 07af5ad9bcfb5a07be9c16bf2cb84e571dd32b81.

The true native source bank is from run 47759615833, job 146430795531. Its entire 257-by-1024 grid has Euclidean position error at most 0.00001569 and normal error at most 0.00000927. The grid is a common source for the initial and terminal angles. Artifact 16032744711 is 5739680 bytes, SHA-256 44f86b9686c6b5c436cda11dd20b446a49190809d08dd4ddb5f0059ec9e9515f.

The final integer/Arb route verification was run 47760249262, job 146432821629. The complete world-coordinate lists and all stated strict gaps are in artifact 16033379499, 4140 bytes, SHA-256 3255e0a3f8d03c1f7f35143716abd565fc8e80fc4e1cc8ce5668ab1cddff7000. Source blob 75e6936e5236751f7699381972c4e433fed8c2bc and configuration 4597fe367b8ec96b784837ea3cfc10ab38ca9e01. On the hard disk alone, a nine-phase screen of 4,194,304 sampled ordered pairs per phase with longest chord exceeding 0.25 had no positive exclusion; its closest sampled case has directed excess less than \(-0.0006514\). This does not certify the complete continuous bare-disk comparison. A different initial cap avoiding the forbidden corridors remains possible.

[Directed global thickness of the rounded finite body](R940-an-exact-spatial-dual-certificate-bounds-the-thickness-of-the-entire-nonradial-skin-and-nearby-continuous-sources.md)
