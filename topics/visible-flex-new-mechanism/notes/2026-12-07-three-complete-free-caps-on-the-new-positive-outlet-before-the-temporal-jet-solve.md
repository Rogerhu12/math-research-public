# Three complete complementary disks on the physical positive outlet

The retained upper disk has $C=.31$, $d=.27$ and $P_b=1.5794045777437096$. Its prescribed upper trajectory uses material azimuths $u+t$ and a common Euclidean motion that can be removed while comparing Gram matrices.

**Finite computation.** Run **47768960556**, job **146460575804**, tested complementary disks at $t=0,\pi/8,\pi/4$. Each complementary chart includes a smooth Cartesian pole. For Fourier mode $n$, the three outer traces are imposed by $r^{|n|}[a_n+b_n(1-r^2)+c_n(1-r^2)^2]$; the free physical coordinates multiply $(1-r^2)^3$. Reversing the donor meridian gives $F_r=-L F_s$ and $F_{rr}=L^2F_{ss}+a F_s$. Complete position and tangent jets agree up to the angular interpolation and the retained physical data. The 60 seed choices used four $L$, three $a$, and five pole displacements. The selected $(L,a,h)=(1.5,2,.9)$. The solver used the actual mean Gram of the three spatial maps.

| Phase | Largest whitened Gram component | Largest absolute principal curvature | Minimum two-center distance minus $2r$ | Sampled inward-ball diameter lower bound |
|---|---:|---:|---:|---:|
| 0 | 1.6809555 | 54.9978664 | -0.03731023 | 2.92441677 |
| $\pi/8$ | 0.9947743 | 5.9936710 | -0.00795122 | 2.93125632 |
| $\pi/4$ | 1.6691027 | 19.5316824 | -0.03729905 | 2.90679595 |

The actual squared objective fell from 48780.8088 to 564.80851 in 24 evaluations of 243 scalar coefficients. The reported held grid has 37 radial stations and 96 azimuths. At work radius $.29137046$ the first phase already requires diameter greater than $10r$. The first-seed combined residual finite-difference check differed by 0.103369 relatively from the assembled Jacobian. It includes changing nearest-contact branches. The output gives a complete physical cap at each registered state with excessive strain and curvature. The middle physical shape has the smallest residual focal/ball errors of the three and can be independently chosen as a new initial reference, with its measured metric.

[Full physical solver](../scripts/r940_fit_a_whole_free_polar_cap_to_the_new_positive_disk_with_its_marked_rim_and_a_regular_material_pole.py) · [Configuration](../computations/r940-complete-free-cap-new-positive-outlet-20261207.json)

The artifact `16037476977` contains `complete-cap-summary.json` and `all-three-entire-cap-states.npz`, 1820154 bytes, SHA-256 `3227ab628f1f0e06954d4f1a37b9df7b947fcc2839e833a5502f2543024f75b7`. The fields give the six polar Cartesian jets, the material polar coordinates, actual first fundamental forms, and phase coefficients. The remaining problem is a continuous closed isometric movie on one fixed material metric passing the uniform reach and amplitude requirements.
