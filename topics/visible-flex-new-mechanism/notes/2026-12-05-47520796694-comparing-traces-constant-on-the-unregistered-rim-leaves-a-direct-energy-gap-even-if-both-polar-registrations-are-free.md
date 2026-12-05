# Direct energy comparisons independent of one or both polar-rim registrations

[Run 47520796694](https://github.com/Rogerhu12/math-research-public/actions/runs/47520796694), job 145676490126, read the ten retained 9×9 upper and lower forms of [the five true spindle bridges](../notes/2026-12-05-47518907158-releasing-the-native-shoulder-clock-removes-the-initial-focal-spike-and-directly-compares-the-two-boundary-energies-on-five-real-spindles.md). It examined subspaces of traces that are unchanged by any homeomorphism of an entire boundary component. The calculation used 0 new surface evaluations, 0 quadrature integrals and 0 PDE systems.

The first trace has value $+1$ on the lower circle and $-1$ on the upper circle. Four other traces are supported only on the lower circle. On their five-dimensional span the upper boundary is always constant. Consequently prescribing this subspace uses no angular correspondence on the upper circle, including when its angular coordinate is reversed. Interchanging the two circles gives another five-dimensional test with the lower circle free. The one-dimensional span of the first trace requires neither circle's angular correspondence. The two boundary *components* are retained. Subtracting a global constant also leaves the massless energies unchanged.

For each subspace the calculation took the larger of the two generalized Rayleigh quotients, moving lower form against initial upper form and initial lower form against moving upper form. The original finite potentials and streams restricted to each subspace are admissible trials for these exact boundary conditions.

| Time | Upper registration free, 40×128 | Upper free, 80×256 | Lower free, 80×256 | Both free, 40×128 | Both free, 80×256 |
|---:|---:|---:|---:|---:|---:|
| 0.25 | 1.01995777 | 1.02279722 | 1.02018880 | 0.99984309 | 1.00143833 |
| 0.5 | 1.03718218 | 1.04010548 | 1.04232371 | 1.00055973 | 1.00191570 |
| 0.75 | 1.03715521 | 1.04004635 | 1.05834361 | 1.00486140 | 1.00610465 |
| 1 | 1.03350912 | 1.03710385 | 1.06837253 | 1.01387806 | 1.01528234 |

For the terminal frame the scalar forward test gives $r=1.0152823413$ on the fine mesh. If the same integrals are enclosed with a sufficiently small directed error, the two-dimensional conductivity comparison would require $\epsilon\geq(r^2-1)/(r^2+1)=0.01516558$ relative to the actual initial metric. A freely chosen common metric would require $\epsilon\geq(r-1)/(r+1)=0.00758323$. Keeping the lower correspondence and allowing every upper reparameterization gives the stronger finite readings $.03641596$ and $.01821402$. The algebra of the trace restrictions is exact. The physical integrals furnishing these numerical values still require an error enclosure to establish a strict obstruction for the smooth surfaces.

As a separate calculation, rotate only the upper 64-node boundary definition by each of its integer knot shifts and project its dyadic nodal trace into the original nine-mode space. The maximum nodal projection error was 3.442e-15. At the terminal frame the best of these shifts was one knot in both layouts. The fine 9-dimensional ratio decreased from $1.07796943$ to $1.07553864$. The phase-free lower bounds above use the unchanged trace subspaces directly and do not use this projection.

[Source](../scripts/r939_test_the_two_physical_annuli_on_boundary_data_fixed_by_every_possible_registration_of_the_upper_polar_rim.py) blob `16d591139201db49445385b3dde2cd6d5b4bd6b3`; [configuration](../computations/20261205-witnesses-invariant-under-every-upper-polar-rim-reparameterization-on-the-five-released-spindles.json) blob `cb33cdd588d7b78d7c9106ed42804510801b15dd`. Artifact 15932669540, 154301 bytes, SHA-256 `d60eeddbd2feaf75acd09dcad02a881c5a690849dafb3dbc6f1dfdeeddfd6bd2`, carries every subspace's Rayleigh vectors, original matrices and all 64 tested shifts. Scientific time 0.134 seconds.
