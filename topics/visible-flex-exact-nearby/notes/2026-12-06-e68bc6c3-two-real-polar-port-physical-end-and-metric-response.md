# Physical Dirichlet and radial metric responses for two independent polar caps

Use the [nonlinear two-port solve](2026-12-06-e68bc6c3-two-real-polar-port-positive-middle.md) and the fixed $.86$ donor of R460. The lower input here comes from the negative shoulders of scales $.18$ to $w=1.88$ and $.82$ to $w=1.93$. The upper input is physical cut 42 of the separate [$1.56$-shoulder continuation](2026-12-06-e68bc6c3-amplitude-early-fourfold-physical-cuts.mjs). The two material reflection axes align. Interpolating angular shape at one end allows the upper mean correction; both mixed shapes must still match. The base middle has $k_L=.025,k_R=.04,K_0=5,d=12,e=0$ in the preceding note.

The [boundary response source](2026-12-06-e68bc6c3-two-real-polar-port-boundary-response.py) computes the Jacobian of the fully nonlinear discrete equation at its actual solution. It accepts independent complete changes of both boundary $Q$ profiles, and returns the changes in the two predicted $P$ profiles and the free upper mean-$Q$ correction. For a measured cap variation, the seam derivative therefore includes the cap's own actual change in $P$. At the upper end use the negative of its outward $P$ as in R462. On a grid with $n$ half-period cells, the supplied matrices map $2n$ values at $\phi_j=(j+\tfrac12)\pi/n$, $\phi=4\theta$, to $2(n-1)$ interior values at $\phi_i=i\pi/n$, plus the upper scalar. The full sampled $Q,P$ arrays at 1024 material angles are also exported. The output arrays and matrices are regenerable.

For the base inputs a $96$-angle, $84$-radial grid gives rms $P$ discrepancies $1.02410$ and $.71817$, upper mean correction $.0470611$, and sampled middle curvature $4.10048$. On $64/56$ they are $1.02185,.71719,.0470429,3.92086$. On the latter grid, perturb the lower and upper physical $Q$ by respectively $\varepsilon(.65\cos4\phi-.28\cos3\phi)$ and $\varepsilon(.33\cos2\phi+.2\cos\phi)$. A new nonlinear solve, compared with the boundary Jacobian, has maximum residual $3.06\,10^{-9}$ at $\varepsilon=10^{-4}$ and $7.65\,10^{-10}$ at half that step, with linear changes approximately $1.1281\,10^{-4}$ and $5.6404\,10^{-5}$.

## An independently refilled lower disk

A physical twelve-column fit with its original complete weighted budget selects $b_4=-.0007125$ on the lower disk, all other $b_j=0$. Its weighted size $.0114$ is inside R460. The existence of the actual convex filling and the computed rim of that filling have different statuses: existence is exact, the new radial response used below is floating. Independent nonlinear reruns of the positive disk and both negative shoulders give the new complete lower $Q,P$. Substituting them and solving the middle again on $96/84$ yields
$$
 {\rm rms}\,\Delta P_- = .902991,\qquad {\rm rms}\,\Delta P_+ = .724001,\qquad
 \Delta q_+=.0411163,\qquad \max_{\rm cells}|\kappa_i|=3.65293 .
$$
The $64/56$ values are $.901765,.722978,.0411070,3.51817$. Vertical constant comparison for the positive Darboux equation gives $|z_b-z_0|\le .0007125$ on the whole donor. Consequently the earlier pole-depth window changes by at most $.0007125$. This particular new input has its own sampled whole-double-cap local witness $.326217$, permitting $D<6.52434$ if the new middle and upper cap preserve the witness ball. The older witness of a different cap cannot supply this numerator.

## Varying the actual radial metric

The [radial response source](2026-12-06-e68bc6c3-two-real-polar-port-metric-response.py) differentiates the full implicit equation, its time normalization and the radial metric. If there are $M$ radial cells, write $d\tau=(u_-+u_+)/\sum_i k_i$. Then
$$
 \delta d\tau=-d\tau\,\frac{\sum_i\delta k_i}{\sum_i k_i},\qquad
 u_{i+1/2}=u_--d\tau(\sum_{j<i}k_j+k_i/2).
$$
At a fixed trial shape $\delta S=\delta k/Q$. The derivative of each radial row uses this term together with $\delta u$ and $\delta d\tau$. Solving the same linearized full equation gives both physical boundary derivatives and every interior $\delta Q,\delta P$. The physical shape constraint uses the corresponding derivative of the positive principal eigenvalue divided by $w$, including $\delta w$. The optional constrained step also uses the two actual axial height intervals. A perturbation $\log k\mapsto\log k+\varepsilon\sin(\pi x)\cos(2\pi x)$ with $x=\tau/T$ on the $64/56$ base changes the weighted output by $.00020359$ to first order at $\varepsilon=.001$. Its recomputed nonlinear remainder is $4.75\,10^{-8}$ and falls to $1.19\,10^{-8}$ at half-step.

For the new $b_4$ lower cap and the same cut 42 upper cap, the metric multiplier is $\exp(\max(-7,\min(7,C(x))))$. $C$ is the natural cubic spline through the two zero endpoint values and twelve coefficients at $(1-\cos(j\pi/13))/2$, $j=1,\ldots,12$. Fit both full mixed-shape discrepancies and the scalar mean with twelve radial directions, using a $36/40$ grid and a physical curvature target $5.24$ and pole-height target $6.30$. Each chosen set of coefficients was then used on $96/96$, with a fresh nonlinear solution.

|Positive middle|Lower / upper $P$ rms|Upper mean correction|Sampled middle peak|Upper cap scale|Sampled common pole-height interval|
|---|---:|---:|---:|---:|---:|
|Earlier selected step, 2|$.77527$ / $.54347$|$.05493$|$4.03684$|$.89606$|about $[6.215,6.666]$|
|Later selected step, 9|$.76148$ / $.50100$|$.05052$|$4.99799$|$.84002$|about $[6.191,6.682]$|

The height intervals are necessary axial windows using the common reference height $.59662$; the selected donor pole change just estimated and the original R460 height uncertainty translate them. The upper intrinsic height and curvature scale with the chosen homothety. The values admit possible pole distances under the new witness diameter ceiling but do not establish a total diameter bound. At step 2, the four largest singular values of the discrete map from upper $Q$ to lower $P$ in normalized real Fourier coordinates are $.021993,.0002982,.00001040,.000000389$. In the other direction they are $.50072,.006119,.0001552,.00000328$. The largest singular values of the same-end blocks are $1.9495$ and $.7161$. This supports separate numerical corrections of the two high angular tails and a joint correction of the low modes. It provides no inverse bound for the nontruncated system.

Reproduce the selected steps with the boundary source, --n 96 --m 96 --peak 5 --power 12 --left .025 --right .04, and the following two values of --metric-log-controls. The physical upper end is the same in both cases.

```
[2.2825243771163497,-0.012599232334899624,-2.629373543263175,-1.9122196464547287,-2.6901367093175095,0.8478493641136977,-2.2870431522177217,-2.5758819036760414,-2.8030806981879333,-2.535115213471465,-2.830313543676951,-1.6645393571159155]
[1.462448322766839,-2.814662491830552,-2.801097990821318,-5.531221880767566,-2.612347535213521,0.9461416064505915,-7.085912838238442,-4.577753335426731,-6.554339023368613,-3.791497422517222,-4.9107398222536744,-3.5284921619313936]
```

These middle fields satisfy the computed nonlinear grid equations on the specified Dirichlet data. The two mixed traces and the mean remain incompatible by the displayed amounts. No closed isometric member, full-image displacement or reach bound results from this calculation.

