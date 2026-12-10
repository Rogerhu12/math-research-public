# Exactly six transverse normal-height crossings at either physical turn

Put $a=V(0)\times V(\pi/3)$, $b=|a|=\sqrt3/2$ and $s=-1$ south, $+1$ north. On a real root of the original spatial closure let
$$
 H=a\cdot N-bu,\qquad H_\theta=-P(a\cdot U)-Q(a\cdot V).
$$
All entries are in the original increasing time. There is exactly one zero inside each consecutive mirror sector. On $0\le\theta\le\pi/3$ the following strict lower bounds apply. The fourth column is the minimum over the whole sector of $\max(|H|,sH_\theta)$, the fifth bounds $sH_\theta$ on every cell allowing a zero of $H$.

|side|$-sH(0)$|$sH(\pi/3)$|clearance|at possible zeros|cells allowing zeros|slope $u$|
|---|---:|---:|---:|---:|---:|---:|
|south|.14367|.12320|.10374|.34756|610|$(.044665,.044671)$|
|north|.04709|.04240|.03894|.15110|923|$(.389550,.389551)$|

Use the [same true spatial frame enclosures](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md), with their full physical allowances and $n=16384$. The [crossing test](../notes/r508_physical_material_integral/r634_normal_crossing.py) runs that program up to the two axis projections, adding the third projection by exactly the same outward operations. The formula for $H_\theta$ is the Weingarten equation. On each cell use the maximum of the three lower endpoints for $H,-H,sH_\theta$. The half-length endpoint cells give the two signs above. Hence every zero crosses in the same strict direction, and there is exactly one by continuity. The margin also proves persistence on sufficiently close strictly positive cuts in the actual collars. Normal longitude increases by the [longitude bound](R634-every-material-parallel-is-a-longitude-graph-of-the-normal.md), so the conclusion holds for normal graphs as functions of longitude. In particular it persists for every positive scaling of the difference from the mean level.

Reproduce locally with CPython 3.12.16, NumPy 2.3.5 and one OpenBLAS thread, passing the original jets directory and the path to r607-wave-clock.json as in the cited frame program. Baseline 0ed0c0a046c5bda3bdc931c1f1db3968e7be20c0, original archives 16274223312 and 16237197415. The verified SHA256 values of meta.json, jets.bin and r607-wave-clock.json are respectively ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b, 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5 and c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599. The crossing test standard output including its final LF has SHA256 a75ff6ce3d7eac2ab8ce6ee7fc4f0b0c721f7a0da180facfbc10596ced82e1bd.
