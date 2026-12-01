# Seven interior changes with a newly selected physical initial metric

The complete sphere solver restored all fourteen accepted changes from [run 46713421710](https://github.com/Rogerhu12/math-research-public/actions/runs/46713421710). That receipt records 208 trials, 36 visits, 1,641,313,625,848 ns and control SHA-256 `711457a4aead844473f7bec77eb752468f9520b31897ff72119fc193f59d17ee`. The new run selected an initial physical surface by varying its second form, then froze its induced material metric. The frozen metric identity is `328acac8db7c5759a88a35f29627fcc5dc09a249af2d24cff97be0b0fe89713d`.

The subsequent optimization accepted seven interior position changes in 169 trials and 28 visits. Both endpoint change counters were zero during those seven updates. The new exclusive computation was 2,091,896,275,783 ns. The returned controls have SHA-256 `78b346039f2f8324c9e36e9f0766abc2805326c3ca83981e111e5e2ee1f3423f`. Here geometric parameter zero is physical time one.

| Quantity across the two observation grids | After freezing the metric | After seven updates | Final physical time of the maximum |
| --- | ---: | ---: | ---: |
| Largest relative Gram error | 1.7551783456898953 | 1.7551783456898953 | 1 |
| Largest absolute principal curvature times .082 | 2.057192092139667 | 2.0542166217010522 | .21 |
| Largest ordered ball ratio at radius .082 | 1.9583529768844876 | 1.9517168573078039 | .1799 |
| Smallest relative Gram eigenvalue | .4579020062310936 | .45788842176091793 | |

At the final metric maximum the two relative eigenvalues were 1.0872444008723043 and 2.7551783456898953. The largest normal ball ratio used the distinct labels `[1,1,-.7411520055740494,-.8980625997680953]` and `[1,1,-.7301520055740494,-.8980625997680953]`.

The endpoint observations compared the same labels against the same frozen target throughout. The following two records come from the work and independent grids respectively. They report signed products of the principal curvatures at the listed samples.

| Material label | Frozen $K$, also actual $K$ at physical time zero | $.082^2 K$ at time zero | Actual $K$ at physical time one |
| --- | ---: | ---: | ---: |
| `[2,-1,.195286195286195,.1008]` | −208.44131877032268 | −1.4015594274116498 | −.00004507427274109027 |
| `[2,-1,.2518862256915055,-.08477501304173529]` | +209.58064021536526 | +1.4092202248081163 | −.000038502506707105025 |

At `[2,1,.8042601615403672,-.17927500000000002]` the terminal product was +91.63575263531067 against the frozen +35.97694444201868. These point readings provide specific inputs for changing both signed curvature regions. A fixed-metric exclusion at finite metric tolerance requires positive-width estimates and an applicable diameter scale.

The directed endpoint bounds give $D_0<.818752$, $\delta_{\rm mat}>.2456264$ and $\delta_E>.0336071$. The exact rational material bound clears $.3D_0$ using the exact recorded diameter upper bound. The full solver returned zero qualifying surfaces. The curvature and contact values above are observations on the two grids. The run supplies no continuous thickness or small metric error certificate.

[Scientific run 46723838077, job 142916210904](https://github.com/Rogerhu12/math-research-public/actions/runs/46723838077/job/142916210904) completed on 2026-12-01 at 19:48:44 UTC. Official artifact 15532019411 contains 321,449 bytes, SHA-256 `0a845cfe5c7e63d24928a9557bc9c7c0f99e0cfbb1ca6bc24f7015582d56c674`.
