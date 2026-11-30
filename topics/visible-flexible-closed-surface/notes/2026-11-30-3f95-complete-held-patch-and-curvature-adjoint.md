# Entire true held-patch complement and the actual curvature adjoint

The fixed target remains the complete R397 metric, the exact native48-phase arithmetic mean on the moving patch and the actual static first form elsewhere. The actual16/48/6 base archive is `6441dafe61526a54dc10207b3de802e13e1b5d3373d1eb3e52812eed05556e1c`. On negative $x$ its correction extends by the original Cartesian reflection $(-\Delta X,\Delta Y,\Delta Z)$. All its old literal controls remain intact.

## Complete physical support

Add an independent quintic spline correction on the entire signed rectangle $[-.374,.374]\times[-.03,.03]$. Its first and last three control layers are zero. Triple interior knots at $x=\pm.108$, $y=.00479,.00521$ retain $C^2$ regularity. A control is allowed precisely when its full tensor-product support is disjoint from the interior of this padded grip rectangle: its $x$ support lies wholly to either side, or its $y$ support lies wholly above or below. This fixes the actual open grip $|x|<.1079999$, $.0048<y<.0052$ through the full second spatial jet. No reflected negative-$y$ grip or fixed central strip is imposed. X/Y retain even temporal harmonics and Z odd harmonics, as in the physical seed.

The three finite observers include every actual longitudinal and transverse knot interval midpoint, both $y=\pm.005$, the original pulse joins, the known6-packet hot point and neighboring coordinates, and distinct temporal grids. They are finite observations, not a whole-domain proof. Fits and each observer execute in separate processes to bound live memory. Each saved field is an actual full-position increment on the same complete metric; parameter redesign is not used.

## Exact principal-curvature differential and a corrected implementation

For a simple principal curvature $\kappa$, take its tangent-coordinate unit eigenvector $v=(v_x,v_y)$ with $v^T I v=1$. Put $T=v_xP_x+v_yP_y$ and $P_{vv}=v_x^2P_{xx}+2v_xv_yP_{xy}+v_y^2P_{yy}$. If the tangent projection of $P_{vv}$ is $a_xP_x+a_yP_y$, then
$$
\delta\kappa=n\cdot\delta P_{vv}-a_x n\cdot\delta P_x-a_y n\cdot\delta P_y
-2\kappa T\cdot(v_x\delta P_x+v_y\delta P_y).
$$
Multiply by the sign of the selected curvature for its absolute value. These are true position derivatives, appended to all three normalized Gram equations.

The v4 `reshape` scatter silently copied non-C-contiguous first-derivative force arrays. A true whole signed-grid test separated the three blocks: Gram and Hessian adjoint relative discrepancies were $7.57\times10^{-15}$ and $2.64\times10^{-15}$; the curvature block discrepancy was $3.16\times10^{-5}$. The solver correctly exited before any fit. The earlier tiny fixture had contiguous arrays and did not expose this case. v5 uses explicit unravelled coordinate assignment on the original arrays. On the full actual problem the scaled-adjoint discrepancy is $7.55\times10^{-16}$ at the first step and $1.22\times10^{-14}$ at the second. The analytic forward curvature formula was unchanged; the earlier true finite-difference check was $1.79\times10^{-9}$. Old finite candidates are not relabeled or given new identities.

Frozen v5 SHA-256 is `c1f78499e0d33f08854a34a073cac0e2cd6eb121f64402e5f26717aed785cce7`; the full-held v2 source SHA is `678585a8f49913ab425ec3f69d952f29b3cfce47898f82297517fa8830bd876b`. v4 and the failed full-held v1 remain available as distinct source versions.

## Actual first accepted field

At24 longitudinal spans,32 nominal transverse spans and6 temporal modes, the full tensor has93,093 entries and46,180 active physical controls. The first fit uses93×209×24 true material samples,180 actual LSMR iterations, exact Gram diagonal scaling, Hessian smoothing $3\times10^{-7}$ and active curvature weight $10^{-4}$. All three subsequent observers pass the same new candidate at step fraction .02. The actual new archive is `fa675968c95ba1efd5ef403b7034ff513aae31280a8ccc0482e36df36a89ef77`.

The three-grid union changes from $4.836049830215189\times10^{-6}$ to $4.747891475846682\times10^{-6}$. Largest sampled absolute curvature is9.379927888816368; complete correction C0 control bound is $3.1348441987473283\times10^{-6}$. That displacement is in addition to the literal base, not a bound on the total change from the analytic bare sphere. The second fit has547 active curvature rows. Neither this finite improvement nor its sampled curvature is a continuous metric/reach proof.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_root_packet_whole_held_complement.py --parent packet-root-16-48-6-guard938/position-02.npz --out packet-root-true-held-midpoints --steps 5
```

The exact parent replay uses saved v3 with16/48/6, the actual42c parent,420 iterations and smoothing3e-6; its two accepted fields were already recorded in HANDOFF. Runtime data stay outside Git.


## Actual terminal and the subsequent signed spectral solve

The corrected full-held run accepted exactly three new positions: fa675968,5828c048 and9c7daa0b. Their three-grid suprema were4.74789147585e−6,4.65075005242e−6 and4.63511027123e−6. The fourth direction was generated, but no common accepted improvement existed among its actual candidates; no fourth position is claimed.

The new producer `3f95_root_packet_whole_held_green.py` (SHA-256 b0472389ffd43f15efc4f920c95c0e8eec20540f8997661886bb79577fdd41f0) starts from literal9c7daa0b on the same6441 physical base and same exact48-phase complete g. It forms both signed generalized eigenvector supports at true positions, builds positive physical elasticity Green directions on all46180 allowed coefficients, and solves finite spectral exchange problems before re-evaluating the nonlinear positions. The exact spatial mass products use six-point Gaussian integration on each quintic interval. This is a new search direction on the same fixed problem; its finite observations still require separate whole-domain certificates.

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_root_packet_whole_held_green.py --parent /tmp/base6441/position-02.npz --current /tmp/fullheld/position-03.npz --out /tmp/fullheld-green --steps 6
~~~
