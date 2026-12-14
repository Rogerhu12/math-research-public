# One angular coordinate change keeps every image and beats the 76.36529 ppm material bound

**Proved with interval verification.** On the [seven-change sphere of 16831d120](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) there is a continuous family of material diffeomorphisms giving a relative spectral error **strictly below 76.3 ppm** against a single smooth comparison metric over all space and time. Before registration the [two real directions at the same label](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md) require over 76.3652913 ppm for every comparison. The new input has the same physical images, the same initial and final maps, and the same material marks on an open neighborhood of the mirror network for all times.

In particular the registered family is continuous into spatial $C^2$ embeddings, with $D_0<2.9864602$ and reach at least $.298749$ throughout. At the simultaneous time for the original registered axis marks the unchanged half-chord gives $\delta_{\rm mat}>.30018D_0$, and the image discrepancy is still positive. This improves the uniform material estimate. The one ppm and fixed-input refinement problems remain open.

## One explicit material map

Write $x=480\phi/\pi$ on the positive octant. Let $v_k$ be the original meridian knots. Use the same $Q$ as in the [radial-coordinate proof](./R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md#construction-and-parameters). It is one between $v_{76}$ and $v_{77}$, zero outside $[v_{73},v_{79}]$ and quintic on the intervening intervals with both jets through order two prescribed by these constants. Write $B$ for the centered cardinal cubic spline with integral one. In the first half use the clock $\tau\in[0,71]$ of the original 71 links and put
$$
 \begin{aligned}
 b(\tau)&=\max\{0,\min(1,\tau-34,37-\tau)\},\\
 w(v,\phi,\tau)&=1100\cdot10^{-10} b(\tau)Q(v)
      \sum_{i=57}^{61}\frac{i-59}{150}B(x-i),\\
 T_\tau(v,\phi)&=(v,\phi+w(v,\phi,\tau)).
 \end{aligned}
$$
The registered embedding is the original one composed with $T_\tau$ on the right. Extend by the three spatial reflections and the original second-half rule of time reversal and exchange of horizontal coordinates on both sides of the map. The support is interior to an octant, and $T_\tau$ is the identity near the initial and middle times. In the scaled coordinate basis $\partial_v/L,\partial_\phi/C$ the differential equals $I+P$ where
$$
             P=\begin{pmatrix}0&0\\(C/L)w_v&w_\phi\end{pmatrix}.
$$
The absolute spatial Bernstein controls of $w$ are below $2\cdot10^{-7}$ and of both nonzero entries of $P$ below $8\cdot10^{-5}$. These are included in the interval tests below and extend between clock vertices by affine interpolation. Hence each angular fiber is mapped strictly increasingly onto itself, the maps have matching jets through order two across the knots, and the claimed $C^2$ statements follow.

## Numerical input and reproducibility

The [program](../scripts/r940_one_material_angle_on_the_true_last_two_time_contact_of_the_seven_change_motion.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/fca94b55fc12795d010d2aaa8f53dc589a5549e9/.github/workflows/angular-projection-at-seventeen-spheres.yml) at fca94b55fc12795d010d2aaa8f53dc589a5549e9 give [run 49297255391](https://github.com/Rogerhu12/math-research-public/actions/runs/49297255391), job 151679839646. The first trial $(0,1100)$ is the one used in the whole support sweep. This pair specifies the angular coefficient at clock vertex 2, then the common coefficient at vertices 35 and 36. The trial selection has no role in the subsequent proof.

The base array of the forty-interval input has SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. On the support and immediate angular neighbors the only further physical change is the original field centered at 55 with parameters $(55,4,73,76,77,79,.275425)$ and integer scale $10^{-10}$. The [four secondary fields](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#seven-simultaneous-changes-and-two-remaining-pairs-at-765) end at or before $v_{69}$, and 97 and 111 are outside the angular region on either side.

| Object | SHA-256 |
|---|---|
| Input archive 16748972983 | c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c |
| chosen-55.json | 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c |
| Output archive 16756840609 | c0f3b877061881cf05120ead0eb2155190056df2fcd73696e41c841763aaf226 |
| angle-59.json | 5ef6f6ca762dd69a872ddfefecac00cad96b6c70a807313035d589be8209c459 |

## Proof of the error over the continuum

Use the [joint physical tensor enclosure](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion). For the representative panel $j<120$ of a pair $(j,239-j)$ only the first half is changed, since the angular reversal reads the other side in the second half. The exchanged material representative is covered by the same test under time reversal and reflection. In the constant scaled basis, with the common physical scale canceled, let $G$ be the original metric at the label and time in question, and put
$$
 M=G(v,\phi+w),\qquad H=\int_0^1 G_\phi(v,\phi+\lambda w)\,d\lambda .
$$
The registered metric is exactly
$$
             G+wH+P^TM+MP+P^TMP .                                  \tag{1}
$$
The argument shift in (1) can cross a panel boundary.

Here are details of the two sweeps in the program.

1. For $j-1,j,j+1$ and each of the six spans, form the original metric controls for all 142 time links, with time degrees two and six and spatial degrees six in angle and ten in the meridian. To enclose $G_\phi$ use the full angular derivative of each Cartesian first derivative **before** the cubic coefficient enclosure. Divide by the half panel width $\pi/960$. The same Taylor remainders through the second derivative as in the curvature check apply. Indeed an angular Taylor remainder represented by its last coefficient from the derivative hull has this property on differentiating the formal polynomial through order two, by applying Taylor's formula separately to each derivative with the same last derivative hull. Apply the product rule to both factors in the metric controls. Take the componentwise hull over these controls before subtraction of the reference. The half width is checked above $10^{-6}$. The bound on $w$ therefore makes the three-panel hull valid for $H$. The code also takes the hull over the immediately adjacent meridian spans within the support. Let $I_\phi$ be this angular hull and $I_v$ the analogous derivative hull from radial Bernstein differences. To enclose $M$ enlarge the full original box by
$$
       [-.00000021,.00000021]\,(I_v+[-1,1] I_\phi).
$$
   This includes every $wH$ since both interval factors include the needed zero or unit choices and the outer interval contains the checked shifts with slack. The same enlargement is used for $M-C_*$ below.
2. On a panel or its angular restriction, let $C_*$ be the bilinear interpolation of the four corner reference controls. Subtract its elevated coefficients from the original metric controls to bound $G-C_*$ and hence $M-C_*$. In the two linear terms of (1) use $M=C_*+(M-C_*)$. For the $C_*$ parts multiply each entry of $P$ by each bilinear corner weight before degree elevation. The products have angular degree at most four and radial degree at most six. Elevate to six and ten, and elevate the affine clock functions at the weights $i/n$ on each link of degree $n$. Their sum over the four weights represents the original $P$ for use with the interval $M-C_*$. The term $wH$ uses the elevated shift and the angular derivative hull. The quadratic term in (1) uses the hull for $M$ and absolute entry bounds for $P$ from both time endpoints. At any fixed material point and time the actual $H,M-C_*$ and quadratic term may be held constant across this expansion. Thus there exist control values in the computed intervals whose Bernstein average gives (1) at that point. Subdivision by nonnegative de Casteljau weights preserves this inclusion.

The final verification uses the two strict matrix tests of the [knot 45 enclosure](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md#material-and-time-coverage), with one comparison tensor for all temporal controls and temporal subdivisions at each spatial control. The test succeeds on **all 48 closed pairs** $55\le j<63,\ 73\le k<79$ at 76.3 ppm. For the complement use the quoted seven-change enclosure, in which the only pair lacking this threshold was $(59,76)$. The spatial Bernstein averages provide common pointwise comparisons. Strictness and compactness in time allow each local tensor to extend to a neighborhood, and a finite smooth partition of unity yields one common smooth positive tensor by linearity of both signs in the comparison.