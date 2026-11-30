# Whole-circle Cauchy shooting and nine Cartesian changes on the retimed shell

This branch began with the sixteen-change shell on fixed material `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. The public run measured 25 complete starting shapes, comprising the unchanged position field and 24 shooting-section-amplitude combinations. Four different whole-circle integrations were shared among these combinations. The run then tested 130 finite Cartesian steps and accepted nine by the two-grid training criterion. The meridional endpoint-moment branch starting from the same sixteen-change parent has a separate history. [Public run 46413428504](https://github.com/Rogerhu12/math-research-public/actions/runs/46413428504)

| Independent observation on this branch | Selected starting shape | Final |
| --- | ---: | ---: |
| Peak relative Gram eigenvalue error | 0.95255319 | 0.96282322 |
| Peak absolute principal curvature times required radius | 2.80924941 | 2.71217824 |
| Least squared normal-ball clearance | −0.05047144 | −0.05308953 |
| Antipodal sampled-source to entire opposite-mesh separation | 0.78968868 | 0.80537224 |
| Reference-phase whole-shell diameter | 3.18479258 | 3.17954511 |

The final signed radial error was $+0.96044454$, the mixed error $-0.59372711$, and the angular error $-0.22596350$. The final macroscopic separation remained below $0.3D$ and the normal balls and curvature failed their bounds. The seam error was below $4.55\times10^{-13}$, with zero observed duplicate vertices. The two signed derivative checks on the vector Laplacian, tangency and weak rows had maximum normalized error $5.853\times10^{-9}$. The finite output does not certify a continuously isometric embedded shell. The selected initial shooting recipe and the recorded stopping intervals are in the artifact; the public terminal summary prints the seed measurements and final readings without those selection fields.

Job `141829944512` on commit `49072475f627bf85f65c795e1fd42ca572b12a88` completed at 12:01:35 UTC on 2026-11-30. It recorded 11,471 new scientific units and 453,666,538,575 exclusive scientific nanoseconds. Artifact `15376420083` contains 1,719,069 bytes, SHA-256 `fdb52e37cfe3ff90b59444fc3b022c44ad5ce8d347250b7b350d5105fd385588`.
