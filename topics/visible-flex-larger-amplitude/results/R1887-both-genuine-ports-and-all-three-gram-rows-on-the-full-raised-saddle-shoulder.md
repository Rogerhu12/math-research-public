# Both genuine ends and all three metric rows on the full raised saddle shoulder

**Status.** All four complete Cartesian searches on the $6.05$ placement in [R1879](R1879-a-raised-saddle-sphere-with-two-genuine-isometric-strips-and-all-hard-rolling-balls.md) returned. Both hard positions matched, and the full material formula preserves the true two-jets at both ports. Every word failed the complete metric tests and the sampled normal-chord bound. The exact longitudinal-coefficient existence construction in R1883 uses different free shapes.

Use the true positive and negative polar disks, the full four-turn belt and the original twelve-tenths disk radius. On the upper shoulder start with a Cartesian Hermite segment for every fixed material longitude $q$. Its end positions are the actual belt and disk positions. The outer slope in the interior uses angular Gaussian smoothing of the genuine belt tangent; the protected mouth uses the physical belt formula on $Y\le1.0416$. At the disk end the segment blends to the actual saddle extension. The blending equals the true extension on open end collars, and its first two derivatives agree at the cutoffs. Cartesian radial, angular and vertical controls have zero support on those collars. The two vertical mirror reflections and the lower quarter-turn reflection give the whole closed material map. An immersion and global reach are tested separately.

Write $A(s,q,t)$ for accumulated arclength from the belt and $L(q,t)$ for its value at the disk. With $c$ a fixed smooth step up to the needed spatial order, zero near $u=0$ and one near $u=1$, set
$$
 A(s(u,q,t),q,t)=u+(L(q,t)-1)c(u).
$$
The right side has positive derivative because the physical straight-line end distance already exceeds two. On the belt collar $A=u$, so registration leaves the true physical distance from the belt fixed. On the disk collar $L-A=1-u$, so the backward physical distance is fixed there too, even for finite controls with different lengths between phases. These two collar identities put both material contacts on the exact hard extensions. The two global coordinates are $u,q$ through all phases. Only the analytic construction in R1883 enforces the complete common $L(q)$ exactly.

The optimizer used the three entries of the Cartesian Gram tensor after whitening by the common pointwise mean. Its objective included curvature, the initial-radius ceiling, positive support, material length and the most active ordered normal chords. The closed cloud consisted of both shoulders, the complete hard belt, both sampled disks and their poles. The independent audits checked all ordered pairs in that sampled cloud. In addition, 24 fixed material angles selected from the true smoothed turn layers at three times were followed through five different times. A separate cubic world interpolation, Gaussian arclength integral, inverse length and small two-sided position differences supplied all three Gram entries, physical normals and the curvature on these traces.

| Word | Maximum three whitened entries | Maximum length disagreement | Initial sampled shoulder radius | Minimum support | Maximum regular-grid curvature | Maximum ordered chord ratio | Microangle maximum curvature |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arc | .4341, .4867, .4884 | .1952 | 5.0324 | -1.3650 | 2.4288 | 3.3910 | 2.6984 |
| fair | .5452, .5129, .4132 | .2814 | 5.0331 | -.0924 | 1.8088 | 2.5742 | 2.4836 |
| dense | .4460, .5021, .3991 | .1917 | 5.0301 | -1.6568 | 2.3436 | 2.7811 | 2.9248 |
| long | .4959, .5151, .3008 | .2508 | 5.0547 | -1.2301 | 1.7812 | 2.4010 | 2.9664 |

The finest regular audit used 13 times, 64 full-circle angles and 49 material meridian points. Its endpoint discrepancy was zero in all four words. The chord ratio is $2(.997)|N_P\cdot(Q-P)|/|Q-P|^2$, whose sufficient ceiling for this chosen radius is one. A coarse differential can misestimate a normal. In particular the separate true-microangle checks give different extrema and provide additional independent failures, without purporting to certify the continuous reach. The manifold maps do not meet the common-metric tolerance on either the ordinary or microangle samples.

Every word completed the original two resolution stages in native run 48740765595. The [reproduction record](../notes/2026-12-11-r1887-raised-closed-cartesian-shoulder.json) identifies each literal producer, parameter word, complete output and SHA-256. Use the [literal extractor](../scripts/r1839/restore_workflow_sources.py) to recover the recorded sources.
