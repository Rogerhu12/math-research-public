# The physical mass and both marked energy fields on the released spindle bridges

[Run 47520128681](https://github.com/Rogerhu12/math-research-public/actions/runs/47520128681), job 145674366143, restored the five actual physical definitions from [their shoulder-clock and boundary-energy computation](../notes/2026-12-05-47518907158-releasing-the-native-shoulder-clock-removes-the-initial-focal-spike-and-directly-compares-the-two-boundary-energies-on-five-real-spindles.md). It reconstructed the exact quadrature node order of each of the two existing periodic triangle layouts. At every node it evaluated the accepted Cartesian position, its two material tangents, the first fundamental form and its area density. It retained the original nine optimized potentials and the nine independent divergence-free streams with their constant periods. No shape step or PDE system was repeated.

The 40×128 mesh uses 30,720 physical quadrature nodes per body and the 80×256 mesh uses 122,880. The ten copies have 768,000 nodes in total. They reproduce the parent primal matrices within $1.23\times10^{-12}$, their independently optimized lower matrices within $2.49\times10^{-12}$, and all boundary traces exactly at their nodes. The lower matrix check includes the boundary pairing of the actual stream and its constant flux.

| Time | Bridge area, 40×128 | Bridge area, 80×256 |
|---:|---:|---:|
| 0 | 12.90525099 | 12.90531985 |
| 0.25 | 12.91219414 | 12.91212189 |
| 0.5 | 12.87933358 | 12.87939040 |
| 0.75 | 12.92015107 | 12.92026031 |
| 1 | 12.83205818 | 12.83047367 |

On the finer layout the terminal bridge area is 0.57996 percent below the initial bridge area. These are integrals on the two marked bridge boundaries with the accepted registrations. They do not include the polar caps or the reflected second bridge. The cache stores the entire matrix $M_{ij}=\int u_i u_j\,dA$ for the original harmonic potentials and the true areal weight at every individual quadrature point. These are numerical integrals.

[The recovery source](../scripts/r939_restore_the_exact_world_positions_tangents_and_mass_on_both_dirichlet_meshes_of_the_five_released_spindles.py) has blob `4d78c8eb7de94a11bd9db5055dadac831d7e6308`. [The configuration](../computations/20261205-recover-the-complete-polar-spindle-worlds-on-the-marked-boundary-energy-quadratures-and-their-harmonic-mass-products.json) has blob `2fb99b686847b134627c4fdd09d53e5edefaee49`. The scientific computation took 274.728 seconds. Artifact 15932781972 has 157096215 bytes and SHA-256 `d74133fa4cbbbdcdeb45120118ed6dbf20f8ab3cffbac65288ca07de72f032b0`. Each `physical-dirichlet-quadrature-level-frame.npz` contains its actual positions and tangents, the original support and chart, its conductivity, triangles, gradients, potential, stream and period, direct upper and lower forms and the harmonic mass matrix. All ten file lengths and SHA-256 digests are in the [official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47520128681) and its summary `8a827ccdbb61d67350c1254b426a7986f23c08b72ce72e04310dae9d1d9bb5a0`.
