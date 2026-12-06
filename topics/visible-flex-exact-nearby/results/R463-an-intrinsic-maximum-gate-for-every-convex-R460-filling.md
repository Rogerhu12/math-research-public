# R463. An intrinsic maximum gate for every convex R460 filling

For the **new R460 metric**, with $E(1)=17/5$, $f=473/25000$ and $b=5203/50000$, on its entire closed positive disk,
$$
 0<K<.9744,\qquad 4K-\frac{\Delta_gK}{K}<11.666<3.416^2.       \tag{1}
$$
Consequently, for every smooth strictly convex R460 Dirichlet filling, any maximum of the sum $H$ of its positive principal curvatures above $3.416$ is attained on the material boundary. The metric and not the particular boundary height determines (1). This does **not** bound the boundary curvature of an arbitrary perturbation in the R460 ball.

## Why this is the needed interior estimate

The Euclidean Simons and determinant identities and their maximum-point signs were proved in the [original intrinsic note](../notes/2026-12-06-e68bc6c3-fourfold-intrinsic-simons-bound.md), and used in [R449](R449-a-uniform-curvature-bound-on-the-entire-positive-seven-harmonic-dirichlet-path.md). At an interior maximum of $H$, positive definiteness of the second form and the nonpositive determinants of its trace-free covariant derivatives imply
$$
 H^2\le 4K-\Delta_gK/K.
$$
We reuse this general identity. The original metric's numerical estimate is not transferred to the new metric: the computation below is a new observation on the exact R460 root and radial field. The selected twelve-harmonic perturbation still needs its actual boundary estimate and full geometry.

## The exact input and radial observation

Use [R460](R460-a-genuine-smaller-amplitude-polar-donor-and-all-harmonic-dirichlet-ball.md)'s exact period root, in the interval of radius $10^{-47}$ about
$$
1.56691139066994837119375329595063815945235115812352605341661911660735239.
$$
No new period solve is claimed. In the radial variables $y=(p,v,H_0,E)$ of R460, put $\Gamma=E'/(2rE)$ and $K=\Gamma/E$. Here $H_0$ is the radial coefficient of the donor height derivative, and is distinct from the trace $H$. For $r>0$,
$$
 \Delta_g K=\frac{K''+(1/r-r\Gamma)K'}{E}.                   \tag{2}
$$

The [observer](../notes/2026-12-06-e68bc6c3-r460-intrinsic-maximum.mjs) pins both the original exact arithmetic and the final R460 source. It regenerates only the trajectory needed for the new derivative observation, using the same nine rational radial stages and 1500 steps, to order 15. It does not rerun the old angular geometry or period certificates. At each step the Picard enclosure bounds the 15th Taylor coefficient. The preceding exact coefficients and this remainder enclose the actual radial trajectory on the whole cell.

The outer stage has 256 subintervals per step, the next two stages 64, the next three 32, and the last three 16: **92,640 closed subintervals** cover $[.01,1]$ without gaps. Substitute each full subinterval into that interval Taylor polynomial. Evaluate the ODE through order two to obtain the actual total derivatives of $\Gamma/E$, and then (2). Every arithmetic operation enclosing the scientific inequalities uses outward dyadic intervals with denominator $2^{224}$. The maximum upper endpoint occurs in the first radial cell:
$$
 4K-\Delta_gK/K<11.665753,\qquad .5446<K<.97175
       \quad(.01\le r\le1).                               \tag{3}
$$
The final exact interval state is byte-for-byte the same as the R460 state at $.01$.

An initial **coarse enclosing observation was not used for (1)**: the first implementation substituted the broad Picard box directly into the second-derivative expression. Its first cell gave the valid, useless upper bound $1651.454$. The [raw attempt](../notes/2026-12-06-e68bc6c3-r460-intrinsic-raw-attempt.mjs) and its small receipt are retained. The refinement above improves the enclosure through the full Taylor model; it does not discard a failed physical input or use sampled curvature as a bound.

## The pole, including the removable derivatives

Set $t=r^2$, $v=tV$ and $E=1+tW$, $W=H_0^2+tJ$. R460's certified entry at $.01$ and its estimates
$$
 |\Delta\log p|<.000323,\qquad |\Delta\log H_0|<.000523
$$
give throughout $r\le.01$
$$
 .0118<p<.0121,\qquad .985<H_0<.987.
$$
The original period identity for this same fourfold ansatz gives $|J|<.611$: its proof uses only the wider upper bounds $p<.0145$, $H_0<1.02$, $|v|<.002$, already satisfied here. Explicitly, at some angle the exact mean-one yaw integrand equals one, and its identity
$$
 F=r^3p,\quad U=16F^2(1-c^2),\quad Z=r(H_0+tp(4+v)c),\quad
 n=1-\frac{16ZF c}{1-U},\quad E=\frac{n^2+Z^2}{1-U}
$$
bounds the remainder in $E=1+tH_0^2+t^2J$ by $.611t^2$. This is a common algebraic estimate on an enclosing parameter box, not an identification with the old donor.

For $.5\le V\le.8$ the same exact removable identities from that note give
$
 -1.276<V_t<2.131.
$ The actual R460 entry has
$.6018233593<V(.0001)<.6022725505$. Backward continuation cannot exit $(.5,.8)$, because $2.131\cdot10^{-4}<.000214$.

For clarity, the observer differentiates with the variables $(t,p,v,H_0,E)$, rather than dividing by $t$ at zero. First-order interval jets of the vanishing numerators supply their removable quotients. For the second total derivatives it uses
$$
 t y_{tt}=(t y_t)'-y_t.
$$
The two evaluations of $K$, first with jets $[y,y_t,0]$ and then with $[y,r y_t,t y_{tt}/2]$, supply $K_t$ and $tK_{tt}$ all the way to the pole. The exact formula is
$$
 \Delta_gK=\frac{4[(1-t\Gamma/2)K_t+tK_{tt}]}{E}.
$$
On the whole closed pole box the resulting outward enclosures are
$$
 .96987850<K<.97439216,\qquad
 4K-\Delta_gK/K<10.650635.                                  \tag{4}
$$
Analytic regularity of this exact pole was established in R460, so the limiting calculation applies to the actual smooth metric. Equations (3) and (4) overlap at $.01$ and prove (1).

## Source, receipt and exact scope

The successful evaluation used code-mode V8, in six resumable chunks of $2,100,160,300,400,538$ steps. The linked standalone Node source is a reproducible wrapper of the identical driver and pole functions; it has not been rerun after this success. The [receipt](../notes/2026-12-06-e68bc6c3-r460-intrinsic-maximum-receipt.json) preserves the exact dyadic endpoint, extremal bounds, representative radial cells, removable-pole intervals, source hashes and all successful gates. Its displayed binary64 numbers are informational; all final gates compare integers.

For a prescribed true Dirichlet path the remaining positive-disk task is now a boundary bound. No small residual, finite grid, incomplete new collar or approximate closed bridge is certified by this result.
