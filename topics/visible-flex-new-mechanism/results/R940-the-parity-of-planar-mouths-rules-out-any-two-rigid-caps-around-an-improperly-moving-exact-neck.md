# A planar-mouth parity law rules out a reflected neck between rigid caps at any angle

**Two-cap theorem.** Let two marked poses of a connected closed embedded orientable $C^2$ surface of any genus belong to a continuous $C^2$ isometric family. Suppose the material splits into one connected carrier with two boundary components and two disks along disjoint planar Jordan curves with open planar collars. At the two specified times suppose the carrier is related by a single orientation-reversing Euclidean isometry and each disk by its own orientation-preserving Euclidean isometry. Then a single Euclidean isometry identifies the two **whole marked poses**. The two mouth planes can be parallel, transverse or identical. The annulus can have folds and cusps in any projection, and no interior foliation or curvature hypothesis is required. Only the endpoint pieces have to move rigidly. The intermediate shapes can bend across all the seams.

A necessary condition valid even without a common metric is stronger than the [horizontal section test](R940-a-height-reversing-saddle-neck-with-convex-horizontal-sections-cannot-slide-two-rigid-caps-through-each-other.md): for an exterior-orientation-compatible pair, the annulus must occupy the bounded side of exactly one of its two planar mouth curves. This also gives a useful size test for a carrier with three or more openings.

## Mod-two winding of a disk and its plane reflection

Let the single orientation-reversing carrier have arbitrary genus $g$, with boundary circles $\Gamma_1,\ldots,\Gamma_k$. The rest of the closed surface is a union of $k$ disks $C_i$, each with just its indicated boundary. Denote the carrier by $U$. In the initial pose write $P_i$ for the collar plane, $B_i$ for the bounded planar region inside $\Gamma_i$, and $H_i$ for reflection in $P_i$. Call a mouth inward when the planar portion of **the carrier** is on the $B_i$ side. Let $a$ be the number of inward mouths.

Apply the inverse of the carrier's improper endpoint isometry to the entire final pose. Now the two spatial carriers agree pointwise and the new disks are $H_iC_i$. Indeed the relative disk isometry is improper and fixes the three noncollinear marked points of its planar boundary, so is precisely $H_i$. The material exterior orientations were compatible before this common improper change of world frame. Consequently the two bounded solids $\Omega,\widehat\Omega$ occupy opposite sides of the common open carrier after this change. This exterior-orientation compatibility holds for any connected continuous path of closed embeddings: the orientation induced by the bounded component cannot change along the path.

For each disk let $w_i$ be the mod-two winding of the closed two-chain $C_i+H_iC_i$, equal to zero at infinity. No disjointness between a disk and its own mirror is assumed. Each $w_i$ is constant on the connected interior of $U$, since neither disk there has a foot. The functions may be defined at generic points off these chains by intersection parity along a path to infinity. Addition of the boundary chains of the two solids gives, away from all surfaces,
$$
  {\bf1}_{\Omega}+{\bf1}_{\widehat\Omega}=\sum_i w_i\pmod 2.
$$
The copies of $U$ cancel. At any interior foot of $U$, approach from either side in a small ball avoiding all cap chains. The left side is one, so the sum of the constant values on $U$ is one.

To identify $w_i$ itself, take a point $x\in P_i$ on the open collar inside $U$, generic for orthogonal projection of $C_i$ onto $P_i$. Compute winding along the normal ray out of $P_i$. The intersections with $C_i$ and $H_iC_i$ together count the intersections of $C_i$ with the **entire** normal line above $x$. This parity is the planar mapping degree modulo two of the projected material disk, hence the winding of its boundary $\Gamma_i$ about $x$. It is one at an inward mouth and zero at an outward mouth. Sard's theorem, or a small generic choice of $x$ in the open collar, suffices; the strict embeddedness hypotheses on both poses keep $x$ off both cap chains. It follows that
$$
                        a\ \text{is odd}.                  \tag{1}
$$
This is a statement about closed embeddings and their prescribed exterior sides, independent of the quantitative tube or the intermediate strain. In particular two outward-flaring ends, with the carrier collar inside each planar rim, cannot both be capped this way at the two endpoints. No condition on what the caps do away from their own mouths is needed.

## Exact-metric and topology consequences

Use continuous normals oriented from the material before the final common reflection. At any point of $U$ with $K>0$, the second form is definite at every time and its sign cannot change. The given improper relative motion on $U$ would change that sign at its endpoints. Thus $K\le0$ on $U$. On each planar boundary the geodesic curvature integral of the positively oriented boundary is $+2\pi$ for an inward mouth and $-2\pi$ for an outward one, by the planar turning number. Gauss–Bonnet now gives
$$
        \int_U K\,dA
          =2\pi(2-2g-k)-2\pi(2a-k)=4\pi(1-g-a).          \tag{2}
$$

Suppose $a=1$, independently of genus. Fill each outward mouth by its bounded planar disk; it glues smoothly as an immersion because $U$ continues to the exterior in its planar collar. The added disks can pass through other portions of the spatial surface without affecting this interior argument. The resulting compact immersed surface has $K\le0$ and its sole boundary is planar. Every compact immersed patch with $K\le0$ lies in the convex hull of its boundary. Indeed, if a linear functional $L$ exceeded its boundary maximum, $L+\epsilon|X|^2$ would still have an interior maximum for small $\epsilon>0$. Its Hessian there is $2\epsilon g$ plus a scalar times the second form, forcing that form to be definite. Apply this argument using both plane normals. The entire filled surface, and hence all of $U$, lies in that single plane. In particular $K=0$ there, and (2) forces $g=0$. Each of its collar planes therefore agrees. All the original disks have the same relative proper isometry, the product of the original improper placement and this one plane reflection. This same isometry agrees with the carrier placement on its whole planar material. It identifies the closed endpoints on every label. For two mouths (1) forces $a=1$, proving the theorem.

A genuine carrier of any genus with any number of rigid disk caps must consequently have at least **three inward mouths** and $\int_U(-K)\,dA\ge4\pi(g+2)$. Each inward-mouth cap has its own geodesic-boundary integral $-2\pi$, and hence $\int_{C_i}K\,dA=4\pi$. With two-sided reach $R$ the carrier and its $a$ inward-mouth caps require in aggregate at least
$$
                 4\pi R^2(g+2a-1)\ \ge\ 4\pi R^2(g+5)
$$
of actual material area. These are necessary conditions for a new multi-mouth geometry, not an existence assertion. The parity and flat-filling argument also works for a separately rigid one-mouth complementary surface with handles: its projected fundamental two-chain has the same mod-two boundary degree. For its separate signed curvature contribution replace $4\pi$ by $4\pi(1-g_i)$ when its genus is $g_i$. The aggregate area bound above is for disk caps.

## Each inward cap must cover the shadow of the entire carrier

Let $\pi_i$ be orthogonal projection onto $P_i$ and $N$ a unit normal on the actual disk. For every inward mouth one has the following cost **for that disk alone**:
$$
 \int_{C_i}|N\cdot n_i|\,dA
 \ \ge\ |B_i|+2\,|\pi_i(U)\setminus B_i|,\qquad n_i\perp P_i,\quad |n_i|=1.    \tag{3}
$$
Indeed $w_i=1$ on the whole carrier interior, so every normal line through its projection must have some intersection with $C_i$; otherwise the reflected disk would miss the line as well and winding would stay zero from infinity. Closure gives the projection inclusion up to the boundary, whose projected area is zero. For almost every point in $B_i$ the projected disk has odd multiplicity; outside $B_i$ it has even multiplicity. Outside the rim but within the carrier shadow the latter is therefore at least two. Integrating projected multiplicity by the area formula proves (3). One can also use the direct containment $U\subset\operatorname{conv}(C_i\cup H_iC_i)$ for every such cap, since mod-two winding vanishes outside the convex hull of a compact cycle. All assertions allow different, oblique or intersecting cap planes.

The assumptions describe one connected carrier and one independently proper rigid disk at each mouth. A physical cap that changes shape, an assembly with additional nonrigid regions, or an interface along only an open arc carries different endpoint data. For the earlier special case of a tilted plane with a planar disk on its exterior side, see the [planar disk maximum argument](R940-an-improper-endpoint-isometry-cannot-be-continued-across-the-tilted-planar-opening-of-the-long-solid-handle.md).
