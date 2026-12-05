# The first waist circle alone excludes a three-sixteenths advance on both contracted spindles

**已证明。** Take either of the [two actual contracted initial spindles](R939-two-actually-contracted-spindles-fit-the-entire-diameter-required-by-the-certified-three-sixteenths-waist-displacement.md). Prescribe only the 48 marked positions on the upper native circle at row zero at the terminal time, advancing the index by $180/960=3/16$ of the native period. Even with completely free terminal positions for both shoulders and both caps, no pair of surfaces can meet the thickness requirement and have induced metrics within relative tolerance $.005$ of any common material metric. The statement also holds after any one rigid motion of the prescribed terminal circle. At advance $170/960$, positions on that same single circle exclude $.001$. No normal vectors or tangent planes of the terminal circle enter either of these statements.

| Prescribed terminal data | Advance | Tested relative tolerance | Necessary lower bound on a free terminal chord | Largest allowed upper bound across the two initial bodies |
|---|---:|---:|---:|---:|
| Upper row-zero positions | 180/960 | .005 | 2.42327572 | 2.42179811 |
| Upper row-zero positions | 170/960 | .001 | 2.31025572 | 2.30746507 |
| Both row-zero positions and normals | 160/960 | .000001 | 2.30518425 | 2.30516106 |
| Both row-zero and row-12 positions and normals | 180/960 | .01 | 2.31124403 | 2.30756147 |

The unknown endpoints used in the four rows are the original material marks 17/36, 18/36, 18/36, and 17/35 of initial row 23, respectively. Their existence follows from the material map being defined on the entire closed initial surface. The trial terminal placement of row 23 enters only in choosing a projection direction. It supplies no position, normal or derivative constraint.

## Enclosures at free terminal material points

Fix an error $\epsilon$ and put $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. The two marked distance functions of any putative pair then bound one another by the factor $k$. Write $U_{ij}$ for the verified initial upper distances in the [three-circle path table](R939-three-native-circles-on-the-contracted-spindles-exclude-thirty-advances-and-allow-a-smaller-test-of-independent-polar-poses.md). That table uses the initial reach condition. Denote initial positions by $X_i$, terminal positions of the fixed marks by $B_i$, and an unknown terminal position by $Y$. For every fixed index $i$,
$$
 l_i\le |Y-B_i|\le u_i,\qquad
 u_i=kU_{Yi},\qquad
 l_i=2r\sin\!\left(\min\left\{\frac{\pi}{2},
             \frac{|X_Y-X_i|}{2rk}\right\}\right).
$$
Here $r=.28384$ is below both proved initial lower diameters divided by ten. The upper inequality follows by transferring the initial path. For the lower one, the terminal intrinsic distance is at least $|X_Y-X_i|/k$. If the terminal Euclidean chord is below $2r$, the terminal short-chord theorem bounds that intrinsic distance above by $2r\arcsin(|Y-B_i|/(2r))$. Chords at least $2r$ satisfy the lower inequality directly. Thus initial and terminal reach enter separately, each as a necessary hypothesis on a successful family. The directed verifier further decreases the lower bound by capping the sine argument at 1.55 and using its degree-seven alternating Taylor lower bound.

Choose one fixed terminal point $A$, set $D=Y-A$, $s=u_A$ and $a_i=A-B_i$. Squaring the bounds gives valid half-spaces
$$
   2a_i\cdot D\le u_i^2-|a_i|^2,\qquad
  -2a_i\cdot D\le |a_i|^2+s^2-l_i^2 .
$$
Every unit-ball vector $\nu$ supplies $\nu\cdot D\le u_i-\nu\cdot a_i$. When a true terminal normal $N_i$ is available, the two ordered tangent balls of radius $r$ additionally give
$$
   \pm N_i\cdot D\le u_i^2/(2r)\mp N_i\cdot a_i .
$$
All upper-row-only results omit these normal inequalities.

Write the resulting system as $M D\le b$, with $|D|\le s$. For any nonnegative weights $\lambda$ and any covector $w$,
$$w\cdot D\le \lambda^{\mathsf T}b+
       s\,|w-M^{\mathsf T}\lambda|.$$
A linear program proposes the weights. After rounding, the computation encloses the entire right side, including the norm of the remaining covector. This procedure needs neither a verified optimizer nor a dual equality. For two unknown terminal points use the estimate on $w\cdot D_i$ and $-w\cdot D_j$, and subtract both upper bounds from $w\cdot(A_j-A_i)$. Taking $|w|\le1$ now gives a lower bound on $|Y_j-Y_i|$. The matching upper bound is $kU_{ij}$. Each positive difference in the table is a contradiction.

At advance 150/960 the five tested pairs gave nonpositive differences at one part per million for each tested choice of anchors. That finite observation leaves the smaller advance open. The proved contradictions concern these initial geometries and these prescribed terminal waist marks. Changing the actual waist curve, its assignment to the material marks, or the initial metric gives a different input.

Workflow 47550424934, job 145768609771 used 1.936 scientific seconds and reused the two saved initial path matrices. Archive 15945785818 contains 6,720 bytes, SHA-256 `346cc2e8dc6136f3d4ac91fdf228c467a9a31f9f58ea50881906fd60f4656f9f`. The full summary preserves every winning multiplier, row index, covector and initial path weight for both fields. [Free-point enclosure and directed dual calculation](../scripts/r939_bound_the_two_free_terminal_material_points_from_only_the_retained_waist_or_early_shoulder_and_the_initial_marked_distances.py) · [Input and marked anchor sets](../computations/test_truly_free_terminal_material_points_against_the_two_preserved_early_rims_of_both_initial_spindles_20261205.json)
