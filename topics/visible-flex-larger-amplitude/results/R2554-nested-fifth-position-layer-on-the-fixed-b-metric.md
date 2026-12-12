# R2554. A nested fifth position layer on the same physical B metric

**Measured fifth layer on R2530 B.** Use the actual higher-grid corrections, the same original three layers, and the identical initial embedding at every resolution. The top sampled error at the thirteen times drops from .079495 to **.033529 ppb**. Twelve times improve on the same new grid. The earliest peak rises slightly while its RMS decreases. All seven later peaks, beginning at .735, now occur at a single sampled disk radius $r/R=.7484622745713577$ on $q=0$. At .972 the Frobenius RMS is still above .01 ppb.

Time|Higher B on this grid|New peak|New RMS
---:|---:|---:|---:
.015225383132953851|.010337|.010649|.003428
.31640625|.043136|.018569|.002101
.51953125|.028629|.024202|.001733
.622|.079494|.023181|.002413
.697|.051038|.027024|.002690
.703125|.039471|.026609|.003389
.735|.032281|.024957|.002564
.776|.027175|.026262|.003460
.856|.029927|.028976|.002144
.916|.032043|.030805|.005216
.951|.033269|.032020|.002100
.972|.034119|.032555|.010814
1|.035004|.033529|.008253

The first two errors are the relative spectral norm and the last column is the Frobenius RMS, in ppb and rounded for display. At .51953125, .622, .697 and .703125 the new maximizing radius is on the shoulder at $x=1.8518594215256$. At .622 the part with $x<.095$ or disk $r/R>.94$ peaks below .004685 ppb. The largest measured absolute principal curvature through these thirteen times and zero is 3.019743, rounded up. R2546 applies to the preceding layer. The additions here need their own geometry and continuous-time checks.

**Construction.** Keep every knot of B's higher grid $(434,284,83)$. Try both initial and moving knots of R2354 section 1, R2246 section 3, R2426 section 2, in this order, then the native R2151 knots, then the preceding grid's midpoints in order of decreasing span. Insert only if the distance to both neighbors exceeds .236 of the span being split. Stop at 562 shoulder cells and 388 disk cells and take angular order count 89. All prior grids enter separately at their original physical coordinates.

Start at zero new displacement at each time. Use eight full band solves with the same waist row and the R2366 second quadratic correction. The respective powers are $2,2,2,2.45,3.1,3.95,5.4,7.2$. Train with five radial probes at .5 and 272 interior angles. Reconstruct both physical positions independently on seven probes at .683 and 365 interior angles, with chart ends and axes included. The same new audit grid is used in the two peak columns, which therefore differ slightly from the earlier R2530 measurements.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/2202e77a9018f19115bf973c731c76ac6b90059a/.github/workflows/larger-6b811939-exact-nested-shoulder-and-disk-enrichment.yml) · [Public run 48948465052](https://github.com/Rogerhu12/math-research-public/actions/runs/48948465052). Radial branch only. Parts 0 to 6 use the explicit time pairs in run(), with a singleton in part 2. Position NPZ SHA-256, artifact ID and ZIP SHA-256 in order.

~~~
0 f5352e13ed44627d043d3673edbad039bbd64c22f5cf78e16762f9b02752bc0f 16606940910 46c3d74824298ea5624500c80bfb25f3dc180850d515301ffce7811919946d52
1 52ae74e51c0f90653401d0ac12bbd6a499f22d4f288ad8794ca21d8fe97e1cee 16606501941 6be846f15ac8d1fd86ce1700a148936a9727c5b0c6e7a8df6f98f8241f1f9357
2 2b0776b959323662e4c2d42d8b2c5561837856145e407767d604f0d752926834 16606401152 4d5ace5ea6b5277381257f354e454ab7de3ffef1bf77483e875b954aad4f21dd
3 3cef2baeb6630cd6dc272a6e2562c474668244184ce8e752f459efac185361ec 16606008677 b20a66561c3bb5285912a6cf72ce3e1e48e5b210182502da30f253a3a82f3b02
4 c00f12c66a0f22c6c834fe121fca028597dd9dfbe87f6db3d4e9ccbb81d58b70 16606384245 6674b4e2e1f29b846c6f94585567a3ed6ca33b49790fb3f7ecf7d915e097312c
5 2ae5f467803a2c2633f22ac7e17ea88e21069f288cf20d214c1d91c835fda412 16607695251 c76f64b9b34a4f9c0ec2a0703d520ade38f632b28e5a7101fb3127d57de69749
6 62a86d3dc6588a06b6f0f6571a4a093c9cde1b3ad66668d343bd482e53aadfa4 16607188858 c0443ea43994faa3c9ba943daa0096a252103d00f904a6636abed9056a5e0e4d
~~~
