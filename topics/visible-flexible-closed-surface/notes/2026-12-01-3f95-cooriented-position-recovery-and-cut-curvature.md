# A closed cooriented recovery and four accepted position steps on the original R395 metric

The reference is the R395 angular mean with its four original material height markers. The retained 216-piece band has SHA-256 `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. The V8 physical parent controls are `bdeab8be6ec9b354522a3d51f0aaa50e0dfd8c6a485f07278babbd73316e323b`. Its initial fitted coefficient table is `13691cc25e1ba7b472141cc606398ad5dd84f79082e71b59f0d9f1c8c1fc7e19`. R445 has another coefficient table and independent proofs.

At the flat radius 1.025, a 1024-angle examination of the 13691c table found two curvatures of opposite signs at 453 material angles, positive pairs at 127, and negative pairs at 444. The target curvature there is positive, about 0.00008804032. The new flat position keeps both physical horizontal components and prescribes the height
$
 Z=\pm[1.196+0.012(X^2+Y^2-1.05^2)].
$
On the two connecting curved walls the exposed height change uses the quintic zero-two-jet taper in `3f95_short_waist_d2_cooriented_graph.cjs`, with outer and inner extents .54 and .55. On the retained band the position is exactly the original field. Each static marker is added after the height change. The positive target flat belts both lie outside the four marker supports.

On this class of actual positions the flat second form is the signed positive horizontal Gram multiplied by $0.024/(1+0.024^2\rho^2)^{1/2}$. The lower bound on either absolute principal curvature is $0.024/(1+0.024^2\rho^2)^{3/2}$. The graph guarantees the same branch throughout each flat positive-curvature belt whenever the physical horizontal Jacobian stays positive. On the independent finite table defined by the final controls below, exact dyadic Bernstein coefficients on all 48 native flat intervals give horizontal Jacobian at least .09592210551178 and radius at most 1.19307630254909. The two bounds include every angle. They prove absolute principal curvatures above .02397 there in every phase. The original marked portions of the surface are outside these belts.

The 180 physical position columns, the two signed Rayleigh derivatives, and the curvature and diameter derivatives are in `3f95_short_waist_d2_cooriented_position_fit.cjs` (8802a012), `3f95_short_waist_d2_cooriented_position_prices.cjs` (a48be983) and `3f95_short_waist_d2_cooriented_cut_prices.cjs` (4a711400). The six-jet variation differed from the centered position finite differences at 12 actual sites by at most $1.57\times10^{-9}$. Three priced steps gave `13ea1e1c5881c0998dab9fa87188423a5ed08f19adccd41b109bd0fefee735b6`. Their independent peak curvature was 2.61785. The half step in these actual controls, `f2f57187ffa3d71ba3d9a7674219215c666bc766d18eafe5a195b0fae54403c4`, gave 2.60437 on the same independent grid.

Starting from the half step, the two complete training grids included extra 192- and 144-angle rings at the observed narrow curvature peaks, including $v=.5319712972085386,.533829010989011,.5341848364888124$. Four more steps passed both original nonlinear position checks. The true control array after these steps is `7dd3bbf3ffe296315337bd8d17b05959303794cd468502fa01277a65388d4557`. The two training peak histories are:

|Step|First grid|Second grid|First curvature|Second curvature|
|---:|---:|---:|---:|---:|
|0|0.11242880791906917|0.11241609184092662|2.605601756607404|2.604897583863551|
|1|0.11036357711592336|0.11022410715488962|2.60507215331892|2.6045829315099627|
|2|0.10624807204903798|0.10625876481304229|2.603641654593346|2.603979701224774|
|3|0.10347801593536873|0.10349017535712014|2.6069659610492133|2.6059550906388917|
|4|0.10161604586348996|0.10159367997047558|2.6046356872116565|2.6048439164111903|

An independent 144-angle, 97-radial six-chart grid measured `0.11251972 -> 0.10167527197121226`, with curvature 2.604802198590529 and diameter sample bound 3.8276698223001175 at the final controls. The independent dense check of the cut neighborhood used 256 angles, 63 radial subdivisions and a different offset. Its final peak was .10168548743307645 and its largest curvature was 2.6049587364036895. These evaluations use the analytic position basis followed by the physical height change. 

To reproduce the independent finite representation of the last controls, call `prefix_finite.build(body,controls,6,17)` on the same 9ac prefix, then apply the graph to the resulting Cartesian six jets. The bare finite table has SHA-256 `aaa21b989d16db89a25b2304fd54b036b41ffe6f70b7577ec5833666b8e01511`. Calling `3f95_short_waist_d2_flat_graph_jacobian.cjs::flatJacobian(field.charts[1])` gives the exact two bounds above. Full surface curvature, reach and the full normalized Gram of this finite graph require independent interval covers. Neither these observations nor this local sign proof establishes the one-ppm objective.

Two further checks evaluated this exact underlying finite Hermite table, including all six physical derivatives, and then the actual graph. On 128 angles, 71 radial subdivisions and independent offsets, the complete six-chart sampled error was .10165523324321908, the curvature was 2.604970010624257 and the diameter sample was 3.82774141035554. On 162 angles, 89 radial subdivisions and different offsets, the corresponding values were .10167645041428283, 2.60453876388481 and 3.827823148461923. Both grids included all original seams. The curvature maxima lay on the outer wall near $v=.529$, and the metric maxima near $v=.496$.
