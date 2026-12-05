# A balanced vector flow encloses the joint spatial position error on twenty anchored spindle graphs

**Proved for the stored finite inputs.** After the four accepted rotations of [47539107317](../notes/2026-12-05-47539107317-changing-the-whole-spindle-rotation-by-its-binding-circulations-halves-the-position-obstruction-on-the-working-graphs.md), the least possible maximum three-dimensional edge error on each of the twenty marked graphs has the directed enclosure in the [complete output](https://github.com/Rogerhu12/math-research-public/actions/runs/47540372047/artifacts/15941505524). These values optimize over all three components of each free node position simultaneously with the two cap sets fixed.

| Final-time layout | Directed lower bound | Directed upper bound | Previous maximum of scalar optima | Previous Euclidean combination of scalar optima |
|---|---:|---:|---:|---:|
| 0 | 0.08038890522176612 | 0.08038890534284664 | 0.06449568 | 0.10884860 |
| 1 | 0.07964002086043824 | 0.07964002097354644 | 0.06672387 | 0.10976049 |
| 2 | 0.08778154606682669 | 0.08778154616809351 | 0.06878144 | 0.11736687 |
| 3 | 0.08066733152783032 | 0.08066733165911974 | 0.06111773 | 0.10497492 |
| 4 | 0.09678143660829643 | 0.09678143674316092 | 0.07850856 | 0.13194615 |

The largest interval width over all twenty inputs is below $3.32\times10^{-9}$. Within each of the five layouts the four recorded time slices have increasing joint optima. The five final values quantify a property of a prescribed rotation cochain and its stored edge lengths. A different real rotation, quadrature refinement, or a different edge family changes that input.

For an edge $e=(i,j)$ of length $l_e$ and normalized residual $a_e$, the primal variable consists of position vectors $V_i$ at free vertices. The cone radius $s$ satisfies $|a_e-(V_j-V_i)/l_e|\le s$ for all edges. An interior-point solve proposes one set of free positions and a vector of edge multipliers. Each proposed position is interpreted as its exact binary64 dyadic value, with zero prescribed at the anchors. Directed 144-bit evaluations give the upper bound on the maximum edge norm.

For the lower bound, identify the two hard sets to a single vertex and choose a spanning tree. On the other edges, round the proposed flux divided by its edge length to a multiple of $2^{-40}$. Back substitution on the tree cancels every free vertex imbalance using checked integer additions. Writing $f_e$ for this balanced flux, the dual objective divided by its exact mass is
\[
  \frac{\sum_e l_e f_e\cdot a_e}{\sum_e l_e |f_e|}.
\]
The numerator and the positive denominator are interval evaluated on the saved dyadic coefficients and lengths. The conservative lower endpoint follows from [the relative vector duality](../results/R939-the-circulation-of-a-prescribed-isometric-position-form-measures-its-uniform-distance-from-one-physical-primitive-on-both-hard-caps.md). The calculation needs neither a numerical divergence tolerance nor an assumption that the cone solver returned an exact optimum. Each archive entry contains the actual terminal flux integers, positions, edge endpoints, lengths, normalized target data and interval endpoints.

Public [run 47540372047, job 145737065775](https://github.com/Rogerhu12/math-research-public/actions/runs/47540372047/job/145737065775) used the stored true-layout arrays and performed no physical deformation, no scalar LP repetition and no replacement of the initial metric. The [source](../scripts/r939_certify_the_full_euclidean_position_period_of_the_saved_spindle_coframes_with_a_single_balanced_vector_flow_on_each_graph.py) has blob `6d2d3c0f1e9b8413eb72b8d7379c235ef0728138`. The 2,004,450-byte artifact 15941505524 has SHA-256 `1fbbcdd6509aab7b7bc029722b43c2c8b90fe75dade5ece500ecf1f8df25a5a0`. The 9,345-byte summary has SHA-256 `a37a40c534cdac7849b6704f2a50a72d263776ba4543782c21f4d56488fb4116`. Applying any of these lower bounds to the smooth continuum form would additionally require directed enclosures of its true integrals and reference arc lengths on the selected edges.
