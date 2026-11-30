# A spatial step from two normalized harmonic area moments on R937

The independent branch started from physical state 41 on the original eight-angle metric. Run 46373934862, job 141696946739, completed on November 30 at source `ce1c24c8ed1c382f340f7a94cd9f46f502f55e18`. The recorded job ran from 07:28:09 to 07:46:19 UTC. Its scientific step ran from 07:28:46 to 07:46:14 UTC (17 minutes 28 seconds). The workflow recorded wall time without a per-operation CPU accounting field. It read the two potentials saved on that same surface from artifact 15355247114. Their relative residuals on the reassembled Dirichlet and pinned periodic Neumann systems were $1.01\times 10^{-14}$ and $3.21\times 10^{-12}$. The finite-element rule used 16 nominal radial divisions with the material breakpoints added, and 27 equally spaced angles.

The input had scalar trial energy 5.2871765738 and angular trial energy 7.9281512691. Of the twelve measured complex area moments, the magnitude for angular frequency one and radial weight $\sin(2\pi u)$ was 0.1230275399. With constant radial weight the magnitudes at frequencies one and two were 0.0627237982 and 0.0999780262. These values come from finite-element quadrature. Their use as continuum exclusions needs bounds on the harmonic trial errors and the integrals.

Two signed Cartesian directions were checked with centered differences at $10^{-6}$ and $2.5\times10^{-7}$. Relative errors for the two adjoint derivatives ranged from $2.55\times10^{-7}$ to $9.85\times10^{-7}$. The run accepted one spatial proposal, `coupled-moment-1-0.00065`, at scale $1/8$. Its line search re-solved the two potentials on the proposed shape and checked the joint moment objective and the physical gates. The registration retained its original value. This branch therefore reached 42 physical updates. The separate main branch reached 43 from the common state 41.

| Measured quantity | Parent 41 | Independent child 42 |
|---|---:|---:|
| Relative metric peak, original grid 1 | 0.631860421 | 0.629859285 |
| Relative metric peak, original grid 2 | 0.633436214 | 0.631437354 |
| Relative metric peak, original grid 3 | 0.632882176 | 0.630877799 |
| Relative metric peak, 48 angles on material latitudes | 1.044390038 | 1.041070934 |
| Relative metric peak, 73 angles on material latitudes | 1.043830664 | 1.040525109 |
| Sampled geometry selection score | −0.006945000 | −0.025170645 |

On both material latitude grids the largest measured relative error still exceeds one. The full-shell metric and reach conditions remain open. The official output is artifact 15356213173, 54110 bytes, SHA-256 `09f04ac7624f1763b35a56384678b47a7f4e88c32c54d8feff71583a84b99d59`. [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/46373934862)
