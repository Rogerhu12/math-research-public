# An exhaustive phase test for the original marked-motion mechanism on the fixed nonreal sphere

For the fixed relatively smoothed $C^4$ initial sphere, **no phase in $[0,\pi/4]$ can deliver the required $0.3D_0$ displacement using marks on the prescribed hard disk while admitting a thick one-ppm completion**. Two different statements cover the interval.

| Continuous phase interval | Independently verified conclusion |
| --- | --- |
| $0\le t\le13\pi/64$ | Some spatial rigid motion keeps **every** hard material point within 2.37879444 of its initial position. The required displacement is at least $0.3D_0\ge2.4242496643$. |
| $13\pi/64\le t\le\pi/4$ | The metric and thickness requirements exclude a final position for a registered free material point. This conclusion applies to every choice of the final closing surface. |

The first row bounds the infimum over all rigid motions of the supremum over the entire hard disk. It covers every choice of finitely or infinitely many hard marks. A closing cap could contribute its own marked displacement in this earlier interval. The result does not place an upper bound on that independent mechanism. Distinct initial closing metrics also require their own estimates.

## The upper bound holds on a continuum of material points and times

Split the first interval into 13 slabs of length $\pi/64$. On each slab choose one rotation about the native vertical axis by a rational tangent half-angle. The candidate angle merely selects the rigid motion. Its sine and cosine are verified as rational numbers. Apply it to the initial bank of 257-by-1,024 native positions. Directed bounds include the original world-coordinate uncertainty before and after transformation and the rounding of the rotated vector.

At either temporal endpoint the complete material rectangle is filled by bilinear interpolation. The directed bounds for the two pure second derivatives of each signed center separately bound those of the native position by averaging the two signs. For the difference of the moved and rotated positions, a cell pays $(h_P^2 B_{PP}+h_u^2 B_{uu})/4$. The norm of a bilinear combination is bounded by the largest of its four vertex norms. Inside the time slab linear interpolation of the actual hard position adds at most $24 h_t^2/8$, since $|\partial_{tt}H_t|=|H_{uu}|<24$ throughout the disk. The rotation stays fixed over the slab. The proof uses the larger full native domain $P\le4$, which covers every point of the preserved disk $P\le3.999$.

## No position in three-space on the upper three slabs

The remaining three slabs have endpoints $104,112,120,128$ in units of $2\pi/1024$. For each slab the verifier used its middle station and increased the necessary upper distance radii by $4$ times the maximum phase offset. It decreased the material lower exclusion radii by the same amount. This accounts for the full intervening motion of each hard point, whose speed is at most 4. The open normal-ball exclusions use genuine interior hard points; the unlabelled hard-disk image is constant over this particular phase motion, so the same physical normal balls apply over the entire slab.

The input distances and both signs of rolling are those of the [independent single-point terminal obstruction](R940-one-free-material-point-rules-out-every-thick-completion-of-the-fixed-nonreal-sphere-at-the-prescribed-quarter-pi-hard-phase.md). The three complete space covers replayed 311 strict integer leaves. At each phase the endpoint metric distortion was allowed to be as large as 1.000002 in distance, and the working radius was rounded down from the true two-point initial diameter bound. The slabs meet at their closed endpoints.

## Cost of changing four initial material distances

The terminal five-ball certificate survives a simultaneous change of 0.03 in world-length units. Enlarge both upper metric balls by 0.03, shrink both distance-exclusion balls by 0.03, and retain the same native negative normal ball at working radius $4/5$. A second closed binary cover has 345 leaves. Its smallest strict squared slack is $21,074,612,742/Q^2$. The [standalone integer tree](../computations/independent-three-hundredths-reserve-in-the-five-active-nonreal-endpoint-balls-20261207.json) includes all five relaxed balls. The previous arbitrary-integer replay applies directly.

For example, suppose a different initial metric has $D_0\ge8$, retains the same hard-disk motion, and contains a material point whose two initial upper-distance bounds increase by at most 0.029999 and whose two initial lower-distance bounds decrease by at most 0.029999 relative to the four bounds used in the terminal proof. The new point is also impossible. For the upper bounds the allowed distance distortion costs at most $1.000002$ times their change. For the exclusion radii the clamped sine price is 1-Lipschitz in its length argument. A different cap without such a point is outside this conclusion.

The [five-ball endpoint tree](../computations/directed-closed-cube-tree-for-a-single-impossible-free-material-point-on-the-fixed-nonreal-cap-20261207.json) is also available as standalone integer JSON. The [phase source](../scripts/r940_cover_actual_phase_intervals_by_exact_empty_endpoint_boxes_and_bound_the_entire_nonreal_hard_disk_motion_on_the_remainder.py) and [registered input](../computations/registered-actual-phase-coverage-and-whole-hard-mark-motion-of-the-fixed-obstructed-nonreal-cap-20261207.json) ran in workflow 47799228555, job 146560691281. The complete continuous phase classification took 0.999 seconds after loading and verification. Artifact 16051265272, 6,386 bytes, contains every binary tree, every rational rotation and every individual interpolation allowance. Its SHA-256 is 9833c47e2e640e7bbf8f84c36635cf571591abda8173346e35bd345fe17d4c3b.
