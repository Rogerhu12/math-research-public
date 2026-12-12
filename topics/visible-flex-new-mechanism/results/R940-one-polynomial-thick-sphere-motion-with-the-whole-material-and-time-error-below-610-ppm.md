# One polynomial thick sphere motion with the whole material and time error below 610 ppm

**Proved.** A single time polynomial of degree at most eighteen, taking values in the $C^2$ embeddings of a closed material sphere, and a single fixed metric $g$ satisfy
$$
    D_0<2.98824,\qquad
    \operatorname{reach}F_t\ge .298832,\qquad
    (1-.000610)g<F_t^*e<(1+.000610)g
$$
on the entire sphere for every $0\le t\le1$. For every $t<1$ sufficiently close to one, the marked displacement exceeds $.3D_0$ for both rigid alignment signs, and the unmarked displacement is positive. This gives a smaller certified whole-motion error than [764 ppm on sixteen cubic spans](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md) with **different** physical data and a different comparison metric. The one ppm target and refinement to solver tolerance on fixed input remain open.

## The same polynomial for positions and all spatial derivatives

Use [the nineteen-control optimization](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48947193270, archive 16614777247 SHA-256 f9c3331cb5892810df7c8d9144b4904f874ade4984d375e2532122bedc94eb9c, arrow-1.npz SHA-256 9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8. Its starting file is the earlier arrow-1.npz of the [118-interval calculation](./R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md). Read the new second output by exactly the packed-vector and material conventions of that proof, with exact dyadic coefficients and the nominal decimal constants of the present checker. In particular use the physical multiplier $\sigma=\exp(x_0)$, here between .95567031716050460190 and .95567031716050460191. Use the seven waist curvature coefficients, the shared logarithmic polar parameter, the middle with its four even-numbered turns and the other nine packed positions with eight turns each. The other nine positions are obtained by the quarter exchange as before. Denote the nineteen **physical** positions by $X_j$, $0\le j\le18$, in increasing time order.

With $L_j$ the degree-eighteen cardinal polynomials for the abscissas $\cos(j\pi/18)$, take
$$
     F_t=\sum_{j=0}^{18} L_j(1-2t)\,X_j,\qquad
     g=.69G_9+\frac{.31}{18}\sum_{j=0}^{18}w_jG_j,\qquad G_j=X_j^*e,
$$
where $w_0=w_{18}=1/2$ and the other weights are one. No temporal chord interpolation is applied. This is a polynomial in the body coordinates themselves after evaluating the oval primitives, reciprocal turns and all polar parameters. The coefficients sum to one. The common spatial first jets at each pole, the compatible quadratic Cartesian polar jets, all mirror matching conditions and the central quarter symmetry follow by linearity in the physical maps and the reflected-node symmetry of the cardinal basis. In particular the polynomial is continuous in spatial $C^2$. The fixed positive weighted metric is invariant under the material action associated with time reflection, so it suffices to check the first half.

## Exact cosine transforms with interval remainders

Use [the full interval calculation](https://github.com/Rogerhu12/math-research-public/blob/69148cc02bfbdcb6bc6d35a0183bcb8dc946a8d8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/69148cc02bfbdcb6bc6d35a0183bcb8dc946a8d8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48973155897, archive 16617709070 SHA-256 c0fbceaa4bad18fee7956dca9f96a47b9fcfd77fb1c891785afba5afd1e1cdf3, disks.json SHA-256 683500c5c2793052e29db2d0d42b205ee94bef09dea39ce84e597bbb5ef318d4. The earlier attempt with the smaller outer radius 1.493391 did not complete its initial radius enclosure. Here the full initial radius is tested at 1.49412 and the corresponding increased tube test is .298832. In particular $5(.298832)=1.49416>1.49412$.

Put $\theta=\arccos(1-2t)$. Use 48 equal slabs on $[0,\pi/2]$, each of angular half-width $h=\pi/192$. For a cosine polynomial of degree at most $n$ the transform from the values at $j\pi/n$ to the ordinary coefficients of $\cos(k\theta)$ is
$$
      T_{kj}=\frac2n\,w_k w_j\cos(kj\pi/n),\qquad 0\le k,j\le n,
$$
using endpoint half weights at this order. This follows by summing the geometric series on the doubled equidistant grid with even reflection. The physical positions and all normalized jets have order at most 18 and each entry of $F_t^*e-g$ has order at most **36**. At the odd half-grid labels $j\pi/36$ evaluate the original positions by the order-18 transform. Form all 37 Grams in the common spatial polynomial frame, subtract the same reference $W$ in that frame and use the order-36 transform for these differences. This preserves cancellation before bounding time variations.

On each slab approximate $\cos(k\theta)$ at the $m$ roots of the degree-$m$ Chebyshev polynomial in the centered variable. Convert the interpolant to Bernstein coefficients of degree $m-1$ in the slab coordinate, by inverting its evaluation matrix in Arb. The uniform remainder is bounded by
$$
                          \frac{(kh)^m}{2^{m-1}m!}.
$$
Indeed the monic polynomial of the roots has norm $2^{1-m}$ on the standard interval and the scaled $m$-th derivative has absolute value at most $(kh)^m$. Enlarge **each** Bernstein coefficient by this symmetric interval before multiplying by $T$. At any fixed time the scalar remainder can be taken equal in all coefficients since the Bernstein basis sums to one. Hence the subsequent interval de Casteljau subdivisions remain valid even though that choice may depend on the time. The checker uses $m=4$ for the positions and jets and $m=7$ for the three Gram differences. It also verifies the polar heights of every enclosed position control against the tube radius before spatial subdivision.

## Joint coverage and geometric consequences

Use 288 equal angular panels per quadrant and the 30 radial quintic intervals. Apply the [odd-order angular primitive enclosure](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) at degree 17 with the five-order center tightening of the reciprocal turn in the sixteen-gap proof. All scaled spatial derivatives and polar divisions have the same polynomial meaning as in that proof. In particular the single reference $W$ in unscaled coordinates is taken in the same frame as each of the 37 samples. The arithmetic uses 184-bit Arb precision, conversion to enclosing binary64 endpoint pairs checked by strict containment, and the outward-padded compiled interval operations of the sixteen-gap proof, with contraction disabled.

On each slab, the kernel tests positive definiteness of
$$
                           .000610 W\ \pm H
$$
for every local degree-six Bernstein coefficient $H$ of the Gram difference with the remainder included. Positivity for all times follows by convexity. It uses $W$ plus the hull of differences for the geometric Gram, and the four position and jet enclosures for the actual cross products, vertical-derivative, cylinder and signed focal tests. More precisely with normalized first derivatives $U,V$, $p=V\times U$, $a=\sqrt{\det G}$ and $R'=.298832/\sigma$ it checks positive area, positive vertical derivative,
$$
       a\,p_{\rm hor}\cdot F_{\rm hor}>R'|p_{\rm hor}|^2,\qquad
                         aG\pm R'(p\cdot F_{ij})_{ij}>0
$$
in the correspondingly scaled frames, including the last-span removable factors as before. The initial radial bound is enclosed separately on the same spatial domain by Bernstein subdivision of the actual squared position norm. No later-time diameter bound is used.

A mask starts with every time slab active on a spatial cell. A slab is cleared only when the entire current cell for that slab succeeds, including both children of every internal time and radial split. For tighter angular subdivision, both children receive separate copies of all slabs still active. A nonzero final mask at the maximum angular depth would be a recorded failure. The four residue classes completed all 288 angular panels, all **8,640** initial radius cells and **539,939,637** accepted joint leaves. Maximum depths were ten in time, twelve in radius and seven in additional angular subdivision. There were no unresolved cells. The [cylindrical two-sided normal tube theorem](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) now gives embeddings and the asserted reach on the entire interval.

## Marked and unmarked at common times

The positive first and second intercepts of $X_0$ are $1.35840902826624585293$ and $.46129378719322047801$ to within $10^{-20}$. Their difference exceeds $.89711524107302>.6(1.49412)$. At time one they are exchanged. The opposite first-axis material labels thus force the required marked bound for either alignment sign at time one and throughout a late neighborhood.

The moving first intercept is a **nonconstant polynomial** since the two endpoint values differ. The material point on this axis stays on it by the two mirrors and remains the positive intercept by injectivity and continuity. There are no other positive intercepts: a point fixed by both reflections must have a material preimage fixed by both since the map is an embedding. Any one static image in the symmetry class therefore occurs at only finitely many parameters. By the [finite-placement result](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class), only finitely many images in the required mirror placement can be congruent to the initial one. The unmarked distance is consequently positive on a punctured late neighborhood, giving the simultaneous assertion.
