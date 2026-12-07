# The actual turning circles and two mean optical inertias of the projected R549 solution

Let $v_0=v_b+q_3+\Gamma a_3$ be the selected $m=3$ field of R540. The solution furnished by R549 has field $v_0+z$ and actual meridional amplitude increment $|\delta\eta|<1.879\,10^{-10}$. At this solution the physical turning circles and their mean inertias satisfy the following **closed-box** inclusions with strict outward decimal endpoints. All radii refer to the conformal metric at the new turn, and $Q=-wB_{22}/\sqrt W$ is averaged against physical material angle.

| Quantity | South | North |
|---|---:|---:|
| Absolute turn displacement below | $2.031946\,10^{-11}$ | $3.691727\,10^{-10}$ |
| Material turning time | $(4.671418214825302,4.671418214865945)$ | $(6.230920330708804,6.230920331447153)$ |
| Radius | $(1.00197095799239,1.00197095845925)$ | $(1.59279251775176,1.59279251894914)$ |
| $k_\tau$ | $(-20.537394080,-20.537394002)$ | $(2.273511186,2.273511341)$ |
| $k_{\tau\tau}/2$ | $(115.57079889,115.57079994)$ | $(47.859630614,47.859630714)$ |
| Mean $Q$ | $(1.00700358263,1.00700490272)$ | $(.91952700763,.91952778467)$ |

The entire real control interval remains inside the two-turn R487 tube. The R540 moderate pulses vanish on the full $\pm.00025$ intervals at both roots. On their support the old lower bound for $-k$ is $.0021$ and their total change is below $5.435\,10^{-7}$; the true R487 neighborhood also gives the two original simple signs for the additional amplitude. In more detail $|(\partial_\eta k)\delta\eta|$ there is bounded by the R487 two-control tube (already allowing $|\eta|\le10^{-5}$), while the interval stays inside the common negative region of that tube.

The calculator uses the exact old root boxes and the same Q160 analytic charts at the physical parameter. The dependence of $u$ and $k$ on $\eta$ is affine. The difference of the $\eta=1$ and $\eta=0$ charts therefore encloses the exact column. Neither root chart has a flat-switch remainder. First bound $|\delta\eta\,\partial_\eta k(t_b)/k_\tau|$ using the complete $4\,10^{-10}$ neighborhood and full parameter interval in its denominator. The bound is strictly smaller than the chosen radius and the derivative has constant sign, so the intermediate value theorem and monotonicity trap the actual root. Reevaluate all Taylor coefficients on the resulting narrower interval. The northern derivatives of $k$ of orders 3 through 6 vanish identically there. For the radius use $|\partial_\eta\log w|<1.235$ at fixed time and $|\partial_\tau\log w|=|u|$ on the displacement window.

The $96$ middle windows in R549 bound the following six variations in the **starting** orthonormal frame. The first derivative entries are divided by $w$.

| Bounds | $|z|$ | $|z_\tau|/w$ | $|z_\theta|/w$ | $|\Delta B_{11}|$ | $|\Delta B_{12}|$ | $|\Delta B_{22}|$ |
|---|---:|---:|---:|---:|---:|---:|
| Southern root window | $9.605\,10^{-9}$ | $9.430\,10^{-8}$ | $1.540\,10^{-8}$ | $3.368\,10^{-6}$ | $5.667\,10^{-7}$ | $1.189\,10^{-7}$ |
| Northern root window | $9.605\,10^{-9}$ | $6.655\,10^{-8}$ | $9.791\,10^{-9}$ | $1.140\,10^{-6}$ | $2.563\,10^{-7}$ | $6.222\,10^{-8}$ |

These are windows 33 and 56, counted from zero, of the public R539 directional majorant for $m=3$, multiplied by $1.607$ as allowed by the endpoint R549 strong estimates. To include the metric, put $\gamma=\Delta\log w$ and note at the same material time that
\[
 C_h+1=e^{-2\gamma}\left(C_0+1+\Delta C_{\rm field}
     +(\partial_\eta u)\delta\eta\,(p+z_\tau)/w^2\right).
\]
The physical gradient of the starting scalar is smaller than $2.106$. Substituting the two frame rows also in $W$ gives $|\Delta W|<4.238\,10^{-7},3.046\,10^{-7}$ and $|\Delta C|<1.229\,10^{-7},6.639\,10^{-8}$. The relative logarithmic change of $Q$ is bounded by $|\gamma|+|\Delta C|/.3869+|\Delta W|/1.259$.

To transport the **baseline mean** from its old turn to the new material time, use $\partial_\tau Q+\partial_\theta(c_0Q)=hQ$ with $h=uB_{11}/B_{22}+Fv_\tau/(B_{22}W)$. The uniform real bounds give $|h|<22$ on the short displacement segment for the old scalar. Hence the logarithmic change of its positive angular mean is at most $22|\Delta\tau|$. Finally the R545 fixed-metric quintic and old locked scalar constant change the original R498 mean by at most $8.287\,10^{-11}/.387+3.488\,10^{-10}/1.259+8.960\,10^{-11}/.629$ logarithmically. This proves the table. These are inputs for a new phase and impedance calculation; the complete R549 phase and its new nonlinear endpoint maps have separate terms.

[Full nonlinear projected solution](../results/R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Original turning means](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json) · [Strong material windows](2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs) · [Physical curvature and nonlinear-state calculator](2026-12-07-e68bc6c3-R549-projected-moving-roots.mjs) · [Complete directed roots and jets](2026-12-07-e68bc6c3-R549-projected-moving-roots-receipt.json)
