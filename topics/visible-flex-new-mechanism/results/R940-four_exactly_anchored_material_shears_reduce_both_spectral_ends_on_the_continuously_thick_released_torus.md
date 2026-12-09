# Four exactly anchored material shears on two moving tori

The first input is the six-step affine physical family with the released initial surface. Each time slice has four new degree-five periodic scalar shears, acting in coordinates 1, 2, 1, 2 in order. Each layer fixes the ten given material labels. Its 211 free coefficients are dyadic with denominator $2^{35}$. Exact rational elimination supplies the remaining ten coefficients. Between the 73 time nodes use the cubic weight $v^2(3-2v)$, with the two endpoint control arrays combined by convex interpolation.

The one-dimensional Jacobian in the changed coordinate is at least $1+N\min\Delta c$. Every accepted control satisfies this bound strictly above $3/5$; failed steps contribute the identity. Rational anchor residuals vanish before the file is written. Convex interpolation preserves both facts. Each spatial layer has degree one, so it is a global diffeomorphism of the torus. The composition stays continuous in the spatial $C^2$ topology. Its initial and terminal values can change away from the ten labels. Its images at all times and the ten labelled positions at both ends are exactly the ones used in the physical certificates.

On 226 independent times with 2,539 material sites, the actual complete relative spectra on the six-step family were

| fixed spatial tensor | minimum | maximum |
|---|---:|---:|
| earlier registration | 0.53115928 | 1.48739326 |
| four new material layers | 0.56087852 | 1.45673201 |

The defining nodes accepted 282 nonidentity shears. The product of the four all-space lower bounds gives determinant $>0.37803$ at every material point and time. The independent calculation evaluates both physical tangent vectors at the moved point and applies the complete chart Jacobian. The cubic interpolation of the metric on a fine grid is used only for constructing trial coefficients. The new family retains the strict full-time reach $>0.2655971124>D_0/10$, both same-time signed bounds $>0.30452463D_0$ and $>0.46971112D_0$, and the absolute unmarked bound $>0.07803047$. The finite common-tensor error is still about $0.456732$.

The same algorithm also evaluated the distinct six-control period-return family with 46 area-neutral normal supports. Its independent spectral interval changed from $[0.51444394,1.50626505]$ to $[0.54613191,1.48865520]$ in 288 accepted shears. The chart determinant is everywhere $>0.37552$. This re-registration preserves its own endpoint bounds and its measured physical curvature and ball excesses.

Native 48303595258, job 148302059223, artifact 16283049433 (303891 bytes), SHA-256 `a0b379b5ec33f12cc9f4dd95b65eb81cfc1ce20532176c0894c8fd325504c36e`. Source `scripts/r940_reduce_the_full_common_metric_error_on_the_thick_released_torus_and_its_period_return_by_four_exactly_anchored_material_shears.py`, blob `d83ec287e143b0e9039bf9c1d2fbf484cb97f8e1`. The archive retains all free dyadic integers, pivots, accepted control arrays, defining times and independent extrema for the two physical inputs.
