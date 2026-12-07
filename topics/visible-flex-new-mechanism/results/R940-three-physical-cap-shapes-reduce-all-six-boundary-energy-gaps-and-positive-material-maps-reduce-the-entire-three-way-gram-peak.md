# Three physical cap disks and a common material metric on their whole exact partition

Use the initial, middle, and terminal surfaces of [the three-state calculation](R940-twenty-two-actual-cap-shape-steps-reduce-the-endpoint-energy-gap-and-the-complete-middle-disk-selects-a-different-active-pair.md) at parameters 1, 0.51, and 0.02. Keep all three true incoming open collar samples fixed. The remaining disk interiors have separate physical triangulations and separate interior material coordinates.

## A common partition for all three physical fields

The material triangles have integer vertices on a common scale. Pairwise strict separating-axis tests first identify all positive-area pairs. For a terminal–initial intersection, clip its oriented rational polygon successively by the three halfplanes of each candidate middle triangle. Count a three-way cell when its rational signed area is strictly positive. Sum the exact polygon areas separately for each parent face in all three states. Each sum equals its parent triangle's exact area. The same collar triangles belong to all three materials. This gives 15,920 complete three-way cells before the later coordinate changes. The partitions affect only where the three physical metrics are compared.

On each cell, form seven positive weighted means of the three actual metrics. In the coordinates of each mean, take the smallest and largest eigenvalues of all three metrics and rescale that mean to balance their deviations from one. The smallest resulting error is an upper bound on the best common metric for that cell. Applying the same calculation to each arithmetic pair mean gives the exact best pair error and hence a lower bound for all three. At the overall worst entry and exit cells the upper and lower bounds coincide to the displayed digits. Percentiles and means below weight each retained cell equally.

## Changes to all three physical states

Eighteen accepted physical steps use the six directed energy responses for the same sixteen hard-rim boundary modes. The displacement basis includes screened physical energy gradients in each disk. Nearly active initial diameter pairs receive the Euclidean norm constraint on their complete finite displacement. Each actual trial also checks the entire current vertex-cloud diameter, both signed unit-ball tests, areas, hinge estimates, pairwise metrics, and a common metric on the whole three-way partition. Diameter and hinge data are diagnostics of these finite geometric fields.

The largest registration-independent directed energy lower bound on the relative error drops from 0.30160861 to more than 0.20725210. In the reference mesh coordinates the full metric peak changes from 0.95397823 to 0.95465106, the 95th percentile from 0.84809651 to 0.85061208, and the mean from 0.61862702 to 0.56785647. The maximum and the mean respond differently to these physical moves.

| Physical disk | Directed area, rounded | Sampled diameter | Unit-ball penetration | Largest hinge curvature estimate |
|---|---:|---:|---:|---:|
| Initial | 103.06984884 | 9.99951989 | 0.07618191 | 2.01881117 |
| Middle | 102.20392399 | 14.55872578 | 0.07113761 | 1.69050834 |
| Terminal | 111.67293256 | 15.46904734 | 0.07107964 | 6.00525037 |

| Stream disk | Potential disk | Directed energy ratio exceeds | Common relative error exceeds |
|---|---|---:|---:|
| Initial | Middle | 1.52262618 | 0.20717543 |
| Initial | Terminal | 1.52236916 | 0.20709465 |
| Middle | Initial | 1.52287014 | 0.20725210 |
| Middle | Terminal | 1.13504457 | 0.06325140 |
| Terminal | Initial | 1.52273963 | 0.20721109 |
| Terminal | Middle | 1.13677909 | 0.06401180 |

The signed integrals use 144-bit enclosures and fixed dyadic trial fields on these particular PL disks. The mean and pointwise mesh statistics are floating evaluations.

## Changes to material coordinates on the same surfaces

A second calculation fixes every physical vertex and energy field. At a point of a positive material overlap, write the pair pencil as $Q=(G_j-G_i)/2$ and $M=(G_j+G_i)/2$, with $Qv=uMv$ and $v^TMv=1$. If the two interior charts move by vector fields $V_i,V_j$, the first derivative of the eigenvalue is

$$
 (1+u)(G_i v)\cdot(DV_i v)-(1-u)(G_j v)\cdot(DV_j v).
$$

Each disk receives two free coordinates per interior vertex. The finite proposal limits all four entries of each triangle's displacement gradient and holds the entire collar boundary fixed. At an actual trial, quantize the moved coordinates to one common integer scale, verify every face orientation, reconstruct every positive-area overlap, and check all parent-area identities again.

All four successive updates lower the worst actual three-state error. The final partition contains 16,525 cells. The maximum falls from 0.95465106 to **0.88215197**, the 95th percentile from 0.85061208 to 0.74520799, and the mean from 0.56785647 to 0.54351947. The active worst parent face triple moves from ((1188,568,452)) to ((137,137,195)). The six signed energy bounds apply unchanged. The independently paid all-phase geometry belongs to the incoming annulus; the three finite cap disks still require physical curvature repair, a continuous completion, and a single refinable common metric.

The physical source and configuration blobs are `20fb8b2f1ea845badc07ffe652c4a813307b5ee0` and `cb16d26944bbacbbd1617f3f2b42aa5dfa146b62`. Run 47722154888, job 146312041623, took 68.785592504 scientific seconds. Artifact 16018192005 has 900881 bytes and SHA-256 `64d49e67895c7721aa19871b875d31968a6c0f589697fd980e74e3e442ff4cdb`. The material source and configuration blobs are `9bd9520c6750b2b37eb26d754ae7f5696f13f3fb` and `56d1a30f64cfea7e619e19414936ca683c1444de`. Run 47722384582, job 146312777873, took 55.490310104 scientific seconds. Artifact 16018301378 has 899447 bytes and SHA-256 `8fc8542b51730185a6b1563706f448fba677c55dbcb6e31afd2e733b804f82cd`. Both archives retain their full physical vertices, material fields, and intersections.
