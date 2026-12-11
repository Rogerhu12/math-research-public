# Common arclength fits for both physical mirror geodesics of two raised saddle placements

**Status.** All four original computations returned. None satisfied endpoint closure, curvature and clearance together. They concern two linear schedules for the actual saddle centers, with genuine belt and disk tangents and a single material arclength on each mirror. The higher, smooth placement of R1879 is a separate physical input.

The upper disk of radius $6/5$ is centered at $H(t)=4.35+ut$, with $u=.45$ or $.77$. Its principal axes remain the two fixed vertical mirrors of the actual upper shoulder. In either mirror measure the horizontal coordinate along the ray of the corresponding rim point and the height upwards. Let $A_t,B_t$ be the true belt and saddle rim positions, and $\theta_0(t),\theta_1(t)$ their true tangents, both taken towards the center of the disk. A smooth symmetric completion has a planar geodesic in each mirror. Its material length $L$ is independent of time under a fixed first form.

For each axis independently use normalized arclength $s\in[0,1]$. The intended physical position and return are
$$
  \Gamma_t(s)=A_t+L\int_0^s(\cos\theta(\sigma,t),\sin\theta(\sigma,t))\,d\sigma,\qquad
  \Gamma_t(1)-B_t.
$$
This gives physical speed $L$ and signed curvature $\theta_s/L$. On the initial short interval the tangent is exactly the plate tangent. On the final short interval it is that of the genuine disk extension. For principal curvature parameter $d=a(t)$ or $b(t)$ the latter is the direction of $(-\sqrt{1-(1/36+d^2)r^2},-dr)$. The radius is obtained from $\int_{6/5}^r\sqrt{1-v^2/36}\,dv=(1-s)L$. Nonzero position return prevents attachment even when those tangents agree. The numerical reconstruction used trapezoidal integration, with an independent spatial and temporal refinement in every result below.

The optimizer varied one bounded global $L$ and a nine-by-nine tangent field for each axis and word. Each of the two geometric resolutions included two L-BFGS-B passes with frozen nearest active ball centers, followed by an independent audit including all sampled candidate hard centers and the physical poles. The support target asked only for positive radial support. The radius ceiling was imposed at the initial time. Both signs of the actual hard normals at radius $.997$ contributed to the clearance diagnostic. A sampled clearance is an upper bound on the minimum over the inspected arclength and hard points at that resolution.

| Word | Axis | $L$ | Worst endpoint return | Largest curvature | Minimum support | Nearest hard center | Initial maximum radius |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| raise45 | $0$ | 5.430 | .01390 | 1.574 | -.1080 | .9201 | 4.756 |
| raise45 | $\pi/2$ | 7.935 | .12303 | 3.165 | -.5730 | .6758 | 5.443 |
| raise77 | $0$ | 5.531 | .00829 | 1.310 | -.0545 | .9783 | 4.824 |
| raise77 | $\pi/2$ | 8.209 | .14318 | 3.288 | -.6219 | .7078 | 5.437 |
| wide45 | $0$ | 5.316 | .02934 | 1.934 | -.1477 | .7441 | 4.683 |
| wide45 | $\pi/2$ | 7.864 | .06377 | 2.400 | -.3073 | .5321 | 5.505 |
| wide77 | $0$ | 5.341 | .02831 | 1.768 | -.1165 | .7898 | 4.702 |
| wide77 | $\pi/2$ | 8.092 | .07081 | 2.639 | -.3364 | .4611 | 5.513 |

Each line uses 33 times and 289 arclength points. Every final return was nonzero and every final maximum curvature exceeded $1/.997$. On the second axis all four initial traces also exceeded the sufficient radius ceiling $4.981$. These finite failures leave the existence of other curves on either of the two schedules open. They leave the two-dimensional free sectors and their global tube unverified.

All jobs in native run 48738154194 completed. The [reproduction record](../notes/2026-12-11-r1875-raised-physical-geodesics.json) gives the original word, iteration receipts, artifact bytes and SHA-256 digests for both levels on both axes. The [literal restorer](../scripts/r1839/restore_workflow_sources.py) extracts the exact three sources from the recorded workflow revision.
