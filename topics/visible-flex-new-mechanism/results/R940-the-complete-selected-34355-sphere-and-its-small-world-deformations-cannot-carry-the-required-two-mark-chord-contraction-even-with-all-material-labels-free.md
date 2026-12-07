# A whole-surface bound for all two-mark chord contractions

Let S be the selected analytic 34355-site sphere. Suppose the initial diameter belongs to [4.34482576334,4.346153], the entire terminal image is B(S), and B differs from some Euclidean rigid motion by a globally 0.015-Lipschitz displacement. For an arbitrary registration of the two shapes and a common metric with relative errors at most one part per million, every initial-to-terminal contraction of a pairwise Euclidean chord is at most **2.588861**. A contraction of 0.6 initial diameters would exceed 2.606895. For B equal to the identity the upper bound is 2.493181. Both statements range over all continuous material positions. They exclude the specified two-mark mechanism. A multi-point rigid-quotient witness and larger physical changes remain separate problems.

## True stations and full spatial coverage

The starting integer sites have denominator 6553600. Multiply the integer coordinates by 64 to obtain a common grid denominator 419430400. Floating arithmetic proposes convex weights, query stations and outward directions. Integer signs validate each proposal.

Write F for the raw field with both radii 1/2, m for the mean of a site probability, and V for its variance. Its defining minimization is F(x)=min(|x−m|²+V/2−1/4). A proposed probability gives an upper bound by evaluation. For any proposed mean m₀, the affine minorant of |m|² at m₀ gives the lower bound

```
F(x) ≥ dist(2x−m₀,A)²/2 − |x−m₀|² − 1/4 .
```

An exact integer nearest-neighbor search evaluates the right-hand side. Feasible rational weights give the upper bound. At a cube center, |∇F(x)|≤2 dist(x,A) because the one-site competitor bounds both the optimal squared normal displacement and its nonnegative variance. The global gradient Lipschitz constant is 2. On a cube of half-diagonal h, either bound can therefore be extended with error at most 2 dist(x,A) h+h².

Opposite exact signs locate a raw zero on an explicit segment about each proposed station. Every such raw zero has a corresponding analytic normal-graph point at distance at most 0.000001. The 25134 resulting stations have individual analytic point enclosures of radius 1301/419430400. An exact integer octree covers every point of S within δ=21390950/419430400 of one of these actual analytic points. Each covered leaf includes its half-diagonal, the station uncertainty and the raw-to-analytic distance. The root encloses the full raw body by its site convex hull and the radius-1/2 offset. The number of spatial leaves was 246436 covered, 117315 positive and 81821 negative, with zero remaining. The deepest level was 9. All 7244 starting station brackets passed and 17890 further brackets were charged to the same sphere. [Normal graph](R940-a-selected-analytic-34355-center-entropy-sphere-has-a-certified-normal-graph-reach-above-0_43571-and-diameter-below-4_346153.md)

## Paths and the metric comparison

For any two directed stations within 0.34 grid distance, increase the Euclidean chord bound by both station uncertainties. For true chord x and r=0.435 rounded downward to the integer lattice, reach gives intrinsic distance at most 2r asin(x/(2r)). For x/(2r)≤0.4 the latter is at most x+1.31x³/(24r²), by integrating the bound for the derivative of arcsine. Every one of the 2686526 retained edges is rounded upward to integer microns. Attach an arbitrary point to its station at cost at most 51039 microns. Dijkstra additions and comparisons are integer operations. An upper path suffices for each station pair.

Let k=1.000002, an upper bound on the length ratio between two metrics within one part per million of a common metric. For two terminal preimages x,y on S and corresponding initial Euclidean chord e₀, a path on S gives e₀≤k(1+λ)d_S(x,y), with λ the displacement Lipschitz bound. The terminal chord e₁ is at least (1−λ)|x−y|. For a contraction of at least 0.6D₀ only e₁≤0.4D₀ can occur. The calculation therefore keeps every pair whose lower chord estimate is at most 1738462 microns. It maximizes the upper bound for e₀−e₁ over every pair of the nearest covering stations, including equal stations. These are the resulting integer upper bounds.

| λ | Bound for e₀−e₁ |
|---:|---:|
| 0 | 2.493181 |
| 0.002 | 2.505865 |
| 0.005 | 2.526418 |
| 0.010 | 2.556846 |
| 0.015 | 2.588861 |
| 0.020 | 2.619640 |

The 0.020 estimate does not decide the required two-mark threshold. The same-image result also applies to expansions by reversing the two times when both images equal S.

Native run 47840597706, job 146702916956, trigger 7f799313202cb418a6c1cd13a2d6aa3d83e21475. Artifact 16069828670, 335666 bytes, SHA-256 18a46f323ae5f7cfa0342f045316011785af6527afa8b30a0e15d07554cc7156. It records all directed station centers and each global bound with its extremal index pair. The scientific kernel is blob 95f4ca54de7f5c2e4035ffcdb4d1dc73504d212f. [Source](../scripts/r940_cover_the_selected_analytic_34355_sphere_and_check_every_possible_two_material_chord_using_exact_source_brackets_and_integer_intrinsic_paths.cpp)

Before the continuous certificate, a distinct physical-field comparison measured all 7244 registered terminal pairs by paths on each of three actual shapes. For physical amplitudes 0, 0.7 and 1, the respective largest upper paths at the actual chord-contraction thresholds were 4.0111221, 4.1977653 and 4.2701065. Those sampled all-pair results used local derivative bounds for each displaced world field. The 0.015 continuous result above uses a global Lipschitz hypothesis and its own spatial coverage. Native run 47838289860, job 146694916832, artifact 16067877074, 10511030 bytes, SHA-256 e82a7bb89203eaaf2463d027fde2d7e04c428bf42a7ed2ae3f38030344229930. [Physical paths](../scripts/r940_measure_the_actual_intrinsic_cost_of_nearly_diametral_chord_contraction_over_all_terminal_material_pairs_on_the_closed_analytic_sphere.py)
