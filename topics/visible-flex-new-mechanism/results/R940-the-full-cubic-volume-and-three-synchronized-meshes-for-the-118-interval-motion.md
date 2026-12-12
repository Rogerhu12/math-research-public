# A full cubic volume law and three synchronized meshes for the 118-interval motion

**Proved.** On the [entire 914 ppm motion](./R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md) at every time
$$
                0<1-t\le .0911/180
$$
the same pose gives both marked discrepancy above $.3D_0$ for either alignment sign and strictly positive unmarked discrepancy. At the left endpoint of this time interval the respective bounds exceed $.30000027D_0$ and $.00006652D_0$. At the late mesh time $1-.082061/180$ they exceed $.30003135D_0$ and $.00005992D_0$. At the central mesh time the unmarked discrepancy exceeds $.0144297D_0$. The given embedding, tube and relative tensor bounds on the entire motion are unchanged. This still needs a smaller common-metric error and a fixed-input refinement.

## Integration of the physical chord

Use [the integration and mesh script](https://github.com/Rogerhu12/math-research-public/blob/6f63df088b7bf23a752c169a1c70ed7e8d67f622/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6f63df088b7bf23a752c169a1c70ed7e8d67f622/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48952307645. Read annulus/arrow-1.npz SHA-256 d42e47d6f1adba6dd8cfc9d06b4b595509417b6bf1fabe0e03ceaf07a2a23544 from archive 16605520276 SHA-256 61cc56d0a3d5e310147fe5d3c92ef351683bb07794c4a9f2b591ec480200d24c of run 48933451965 in the linked proof. Use the same logarithmic convention at the center, scale, nineteen full physical maps and exact time schedule as there. Let $X$ be the starting position and $X+U$ the next knot at $24/4320$. Put $\lambda=180(1-t)$. On the last chord apply the exact time reflection, material shift and spatial quarter action. This gives the same volume as $X+\lambda U$.

Use the [signed-volume integral and area bound](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md#material-conventions-and-rigorous-integrals) with 320 angular panels per quadrant and order 15. In each cell the radial Bernstein average integrates exactly, with angular Taylor remainders enclosed independently on both half-panels after interval multiplication. The differentiated angular factors use the highest derivative on the panel as there, with the odd-order half-turn primitive. Cauchy–Schwarz bounds the area cell by cell. All formulas use the true maps in the same material coordinates, independently of the meshes.

Write $V(Y)=\frac13\int Y\cdot(Y_\phi\times Y_v)\,d\phi\,dv$ with the oriented disks added. For any $X,U$ the expansion is
$$
 V(X+\lambda U)-V(X)=c_1\lambda+c_2\lambda^2+c_3\lambda^3,\qquad
 c_1=\int U\cdot(X_\phi\times X_v),\quad
 c_2=\int X\cdot(U_\phi\times U_v),\quad c_3=V(U).
$$
Indeed differentiating $V$ and integrating by parts on the closed sphere makes the three terms equal, giving $c_1$, and interchanging $U,X$ reverses the coefficients. Immersion of $U$ is unnecessary. The computation gives the following enclosures, with all central values in the table accurate to within $10^{-16}$.

| quantity | central value |
|---|---:|
| $V(X)$ | 8.32339352835875220 |
| $c_1$ | 0.05311245373381241 |
| $c_2$ | 0.00014304639655993 |
| $c_3$ | −0.00000019982859712 |
| $V(X+.082061 U)$ | 8.32775295258971631 |
| $V(F_{1/2})$ | 9.52421577803566422 |

The area of $X$ is less than $24.339436$. The embeddings and orientations make the positive integrals the enclosed volumes. In particular the volume growth is positive for all $0<\lambda\le .0911$. At $\lambda=.0911,.082061$ and at the middle, respectively, the volume gains exceed $.00483973155,.0043594242309,1.2008222496768$.

## From the full shapes to both displacements

By the same pair of opposite axis labels as in the original proof, including the spatial scale, the marked difference for either sign is bounded below by
$$
                 .89707272448925-.01027343827498\lambda.
$$
These constants round the initial half-chord gap down and the next-knot slope up. Thus even at $.0911$ it exceeds $.89613681426>.3(2.98712)$.

For any rigid alignment with Hausdorff distance at most $h<R=.298725$, the initial exterior tube covers the excess by the [normal tube argument](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md#from-signed-volume-to-an-unmarked-displacement). We can improve the coarse bound in the script without additional numerical data. Integrate $(1+u k_1)(1+u k_2)$ for $0\le u\le h$ over $X$. Use $k_1+k_2\le 2/R$ and $\int K=4\pi$ by Gauss–Bonnet. This gives
$$
            V(F_t)-V(X)\le 24.339436 h (1+h/R)+4\pi h^3/3 .
$$
Substituting the three volume gains proves $h>.0001987110,.0001790022,.04310329$, respectively, using $\pi<3.14175$. Dividing by $D_0<2.98712$ gives the stated bounds. The endpoint $t=1$ itself is congruent.

## Common material mesh indexing

The output archive 16608395091 SHA-256 1824037001376b9d43b02ed1ed10472b8ac90a259dff3c2e8eedd5dae57a053c contains three binary little-endian PLY files of 2,035,428 bytes each. Each has 40,706 vertices and 81,408 faces. There are 256 longitudes and 80 meridian intervals per hemisphere. The first vertex is the south pole, followed by rings from south to north in common material order and then the north pole. The quarter action is applied when evaluating late positions, retaining all material indices. The generator checks opposite directed edges, Euler characteristic two, nondegenerate faces and positive polyhedral volume.

| file | time | SHA-256 |
|---|---:|---|
| initial.ply | 0 | 6d055c2794a9e50290138e033302f7fcdd31ade81fcf3e702492b882641f6ba7 |
| late.ply | $1-.082061/180$ | 2a7d18b0afa1a2c75a075e7249509f9da8cf2b3140b467045e80de2c0e2a7ee8 |
| middle.ply | $1/2$ | 79fe3da627eb1258958ce2277cf0f2d048fd1a989afd6d63c90116b1d9b426d6 |
