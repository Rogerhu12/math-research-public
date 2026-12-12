# Six synchronized meshes and two simultaneous witnesses on the degree eighteen sphere motion

**Proved.** On the [same 610 ppm sphere motion](./R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) with $D_0<2.98824$, the following lower bounds use the **same time** in each row, with independent minimizations over all rigid isometries including reflections.

|$t$|material|material divided by $D_0$|unmarked|unmarked divided by $D_0$|
|---:|---:|---:|---:|---:|
|$.99962092$|$.89649446581907$|$.3000075180$|$.00013448642$|$.00004500522$|
|$.99965883$|$.89655555348763$|$.3000279607$|$.00012125599$|$.00004057772$|

Separately at the center time the unmarked fraction exceeds $.01458523$. At time one the material fraction exceeds $.30021525$. Throughout time the reach fraction exceeds $.10000267$. The all-time strain upper bound here is still 610 ppm. Neither the one ppm requirement nor refinement to solver accuracy follows from the meshes.

## Time choice and true area and volume computations

Use [the generator and integral calculation](https://github.com/Rogerhu12/math-research-public/blob/c84eb8abac2deb17c72550d124471024ff5391b0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c84eb8abac2deb17c72550d124471024ff5391b0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48978382064, archive 16620315567 SHA-256 fd5878be227eef6f403e6d8b4f8ec8635c735988e027c17c333d2454d17b8deb. Its parent is the unchanged second nineteen-control output of the linked proof. In the physical units of that proof let $Q(u)$ be the second positive intercept, $x_0$ the initial first positive intercept. For $u=1-t$ the first intercept at $t$ is $Q(u)$ by the signed quarter exchange. The opposite pair of first-axis material labels gives the lower bound $x_0-Q(u)$ for material displacement. Compute $Q$ as a degree-eighteen polynomial in $u$ by the order-18 cosine transform and the recursion for $T_k(1-2u)$, enclosing each control intercept by the angular primitive. For $0\le u\le .00037908$,
$$
 x_0-Q(u)\ \ge\ x_0-Q(0)-\sum_{j=1}^{18}|[u^j]Q|(.00037908)^j
                   >.8964720085680 > .3(2.98824).
$$
The first two columns above use direct polynomial evaluation at $u=.00037908$ and $.00034117$.

At each chosen time form the actual physical coordinate polynomials on each of 240 angular panels in a quadrant and 30 radial cells. Evaluate the temporal cardinal weights at the exact indicated rational parameters by Arb. For the late times integrate at the small complementary time, since the exchange preserves volume and area. Use angular Taylor order 17, the whole-panel remainder, and the [radial Bernstein and angular integrations](./R940-a-whole-late-interval-and-five-synchronized-meshes-for-the-sixteen-cubic-time-spans.md) on the determinant integrand $F\cdot(F_\phi\times F_v)$ with factor $8/3$, taking odd interval terms with independent half-interval bounds. Use cellwise Cauchy–Schwarz for area, bounding $\int|F_\phi\times F_v|$ by the product of the two local derivative $L^2$ norms. The initial volume is $8.21019154170138180$ within $10^{-17}$ and initial area is below $24.273393558$. Volume gains exceed respectively
$$
                .00326591109634,\quad .00294448870156,\quad
                 1.21258079915166,\quad .72669183685385
$$
at the two table times, the middle and the quarter. These integrals concern the surface itself. For a rigid-alignment Hausdorff distance $h<R=.298832$ use the [exterior tube bound](./R940-the-full-cubic-volume-and-three-synchronized-meshes-for-the-118-interval-motion.md#from-the-full-shapes-to-both-displacements)
$$
         V_t-V_0\le A_0 h(1+h/R)+4\pi h^3/3 .
$$
The script bisects with the original interval enclosures of area and volume before any rounding. This gives the stated unmarked bounds and the absolute bounds $.0435841718$ at the middle and $.0274185235$ at the quarter. Taking the infimum preserves the bounds since the same strict margins apply to every alignment.

## Reproducible meshes

All six binary little-endian files have the same **91,842** material vertices and **183,680** triangles. There are 320 longitudes and 144 latitude intervals per hemisphere, with one vertex at either pole. The generator preserves the material order by shifting the longitude index and rotating the physical coordinates back for the exchanged times. It checks opposite paired edges, Euler characteristic two, positive polyhedral signed volume and nonzero triangle areas. Each file is **4,592,229 bytes**. Output SHA-256 values are given here rather than storing regenerable binary data.

|file|$t$|SHA-256|
|---|---:|---|
|first.ply|$0$|39044be01cc2ad951bc36fe43738f9e89879fd81e4cbe9319dbd368dc542a777|
|earlier.ply|$.99962092$|a1eb3e87523f764b1129e2574233d31a52f421ff64ddbf80ab245ca6ca21c272|
|witness.ply|$.99965883$|621c08fd587d60c4c8058eef464471f1d5e8c293a224528b17ffcf57a2be411c|
|middle.ply|$1/2$|69476ef25b2383bc7f858b0e9bcbc865fb5bd9bd81fa24a7d9b441f5606746f5|
|quarter.ply|$1/4$|3ab2cf0790c4b1846ea2d430718140b723bb8cf5bdcd100f37f5de972b99578d|
|last.ply|$1$|8e01bf435b46bbe99378062ca4928e816d8c0158f201dec6dd430ef616fc1cb6|