# An accepted physical change of the second torus

Fix the previously selected common material tensor. At each time the new immersion adds one linear combination of the three saved periodic Cartesian fields, interpolating their dyadic weights on a single continuous clock. All three components of its first fundamental form come from the resulting immersion. The comparison uses the same sites, times, target and signed motion labels on both sides.

| Held measurement | Parent | Accepted field |
|---|---:|---:|
| Maximum lower spectral deficit | .3253835680 | .3257177698 |
| Maximum upper spectral excess | .3355816238 | .3355628494 |
| Focal load | 1.0008189735 | .9999819739 |
| Two signed contact loads | .9716486344, .9938159073 | .9716486344, .9936641569 |
| Marked harmonic-period error | .0905071464 | .0905071464 |
| Harmonic affinity error | .0132525025 | .0132525025 |
| Anchored Jackson density test and upper estimate | .3520953765, .3612285308 | .3516059394, .3607433201 |

The tensor comparison uses 668 times and 8,369 sites, the geometry uses 567 times and 8,594 sites, and the harmonic comparison uses 176 times and 1,677 sites. Candidate 4 lowers the maximum of the two spectral errors by .0000187744. The lower spectral side increases. Interval endpoint accounting gives $D_0<2.589315194$, signed displacement bounds greater than $.3008038132D_0$ and $.5698461950D_0$, and same-time unmarked Hausdorff displacement greater than $.1696292262$ in absolute units. Continuous focal and distant-contact coverage for this changed immersion remains open.

The field is defined by the dyadic weights in native run 48860682514, artifact 16568650016, ZIP SHA-256 `b55beb28fabfe8fea8a143feac80981bb5c82f33507bdb6c9258c4d006b931da`, and the [Cartesian field combination source](../scripts/r940_combine_the_actual_cartesian_world_fields_across_all_times_using_one_fixed_tensor_and_the_anchored_harmonic_half_density.py).

## The enlarged spatial and temporal check

The same retained candidate 4 has lower and upper errors $0.327365257$ and $0.386891597$ on 735 times and 9,667 sites, rounded upwards. On the enlarged geometry grid of 729 times and 14,561 sites, the measured focal load is $1.00104081066$, above the required unit threshold. The two sampled signed contact charges are $0.998492304$ and $0.999164419$ as upper roundings. The 205-time, 1,677-site harmonic checks give marked-period and affinity errors $0.090507147$ and $0.013252503$. None of the tested compact displacements passed the joint geometric check, so candidate 4 remains the last retained physical input. Its earlier endpoint enclosures continue to apply. The focal excess here is a numerical result at the certified upper diameter used in the test.

The returned branch bank is in run 48872963575, job 150294070672, artifact 16586390147, ZIP SHA-256 `3984879028df7941412d726eb61f3f0a63456b965a017d15cf9f01bdd13b1188`. [Whole-surface reconstruction and new Cartesian directions](../scripts/r940_reconstruct_the_second_torus_in_one_explicit_dyadic_quintic_movie_and_improve_its_full_periodic_world_gradients.py).
