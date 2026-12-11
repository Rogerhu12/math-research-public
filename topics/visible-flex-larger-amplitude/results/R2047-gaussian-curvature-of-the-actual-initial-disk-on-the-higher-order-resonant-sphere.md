# Gaussian curvature of the actual initial polar disk on the higher-order resonant sphere

**Status.** Both prescribed checks of the positive-curvature height construction reached their initial curvature guard. On the two grids the minimum Gaussian curvatures of the saved initial polar disk are $-.03548265$ and $-.03528298$, while the minimum upward component of its unit normal exceeds $.43$. These are floating-point measurements. They identify which hypothesis needs a new proof or a different equation before the original convex Dirichlet method can be used. There is no new metric-error bound from these two checks.

## Fixed material input

Use the original analytic initial position of [R2082](R2082-four-successive-orders-at-one-initial-metric-and-fixed-marked-coordinates.md) and its exact material metric $g_0$. Recover the four highest-order spatial sections, the continuous seventeen-knot reference of [R2039](R2039-weaving-four-higher-order-resonant-sections-into-continuous-closed-motions.md), and the fine physical correction of [R2043](R2043-a-simultaneous-position-projection-on-the-whole-resonant-sphere-and-a-uniform-curl-estimate.md). The correction vanishes at the initial time. The selected whole surface had a peak spectral error of 27.4383 ppm on the earlier 69-time readback. Its original polar disk occupies $0\le y\le1$, where the physical material radius is $r=Ry$.

For the actual initial position $P(r,q)$ use the Euclidean reference polar frame and set
$$
 U=P_r,\qquad V=P_q/r,\qquad
 A=P_{rr},\quad B=(P_{rq}-V)/r,\quad C=P_{qq}/r^2+U/r.
$$
Let $D=|U\times V|^2$ and $N=(U\times V)/\sqrt D$. The exact formulas for the sampled functions are
$$
 K=\frac{(A\cdot N)(C\cdot N)-(B\cdot N)^2}{D},
 \qquad n_z=N\cdot e_z.
$$
The polar connection contributions in $B,C$ are tangent and disappear from their contractions with $N$. This computation uses the position and both of its spatial derivatives at the same material point.

A height $h=F\cdot e_z$ of an isometric immersion satisfies, in any one frame,
$$
 \det(\nabla^2_{g_0}h)=K\det(g_0)(1-|dh|_{g_0}^2).
$$
Indeed $\nabla^2_{g_0}h=(N_F\cdot e_z)\,\mathrm{II}_F$, and the squared horizontal projection of area equals $1-|dh|_{g_0}^2=(N_F\cdot e_z)^2$. Consequently the horizontal projection can stay regular where the Hessian of the height is indefinite. If $K<0$ on an open subset and $1-|dh|_g^2>0$ there, the determinant of the height Hessian is negative and a definite elliptic branch on the entire disk is impossible. This implication is exact. A rigorous sign certificate for a point of this particular analytic input would require an enclosure of the displayed curvature formula.

## Original two returns

Each angular grid is uniform. Radial nodes are the mapped interior Gauss–Legendre nodes. The intended correction vanishes at time zero. Both jobs evaluated the entire disk grid at that time before any height fit.

| Radial × angular nodes | Minimum $K$ | Minimum $n_z$ | Minimum $D$ | Scheduled time knots | Height profiles solved |
|---|---:|---:|---:|---:|---:|
| $27\times74$ | $-.03548264686268$ | $.44496192662966$ | $.88084967703233$ | 9 | 0 |
| $40\times110$ | $-.03528297969233$ | $.43746934782408$ | $.88083078225070$ | 17 | 0 |

The planned profile sizes were $(j,m)=(8,14)$ and $(13,20)$. The guard required $K\det g_0>0$ and $n_z>0$ at every node. On both grids the curvature condition stopped the calculation. The output arrays contain zero fitted time rows. The planned later Cartesian reconstruction, interpolation, and full-sphere error reads therefore remain unevaluated in this run. The previously constructed positive-curvature polar disks on other material metrics retain their original scope.

For this input the undivided determinant equation remains well defined right through $K=0$. It permits signed curvature with a positive vertical graph factor. Its local linearization in the Hessian changes type as the two principal curvatures change sign. Imposing the full perimeter height is a new mixed-type compatibility problem. Any computed height still has to produce a single Cartesian disk, match the physical shoulder with two spatial derivatives and pass a fresh full-time three-component test on the assembled sphere.

## Reproduction record

Run 48815371236 produced the following archives. The producer `recover_cap.py` is the 9017-byte literal named `CAP_SOURCE` in the [tracked workflow](https://github.com/Rogerhu12/math-research-public/blob/e7cddd9995fba3ddbdb0754e9592b5654e09ecd7/.github/workflows/larger-6b811939-dirichlet-recovery-on-the-woven-cap.yml). Its SHA-256 is `2e5a43c627f1bf25e0207525e9a30828af170440c7a80dcb31adee1442d292ea`. That workflow restores the exact selected reference and earlier producers, verifies input digests, and pins the dependencies. Each archive contains the producer, its guard report and the state recording the empty fit.

| Level | Job | Archive ID | Archive bytes | SHA-256 |
|---|---:|---:|---:|---|
| 0 | 150089512989 | 16540335001 | 4830 | `23991d400dfaefce0ad6dda6498b838219707cb298b5043e9d5a5941aa7d1ac8` |
| 1 | 150089513438 | 16538542261 | 4858 | `e2fad75ad80f81d91723c48c9f344630e5ee2ba695db3ddc02b93dbcb44bb21d` |

| Level | File | Bytes | SHA-256 |
|---|---|---:|---|
| 0 | `polar-recovery.json` | 304 | `6f1de6f0e1415b369a14465ba436e01001da2ae5fbda7e5fbc02ad992ad15893` |
| 0 | `polar-heights.npz` | 770 | `7e7a59ad6229cbfb7f6789228f57de57be2eb65ca30980dd3c8465c46b6c6dd6` |
| 1 | `polar-recovery.json` | 305 | `cb3391001fa2b99d32298d9983c58fbf203bf2267ca0ec8bdbbfd56b9ec33049` |
| 1 | `polar-heights.npz` | 794 | `89db85c71945b7feccb6d3b229b906eb046f82dd76ebf1b3e897b13774c20f01` |
