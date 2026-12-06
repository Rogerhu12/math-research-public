# A larger directional lower lid preserves the diameter budget and raises the unmarked endpoint gap

Take the raised upper core, the two true rims, the reflected inner quarter and the stationary lower lid with \(q=.865766,\ H=2.15,\ a=1.04,\ \ell=1.041,\ r_s=.5002,\ \tau=.0005,\ e=.002,\ \delta=.0002,\ R=.4999,\ r=.4997\). In the lower planar support function \(h(\theta)=\ell+\eta_\delta(c\sin\theta)\), increase the fixed positive parameter from \(c=.05\) to **\(c=.15\)**. The complete new parallel bodies at the two prescribed phases satisfy
\[
 D_0<4.9963,\qquad D_1>5.06461,\qquad
 \delta_E>.034155,\qquad \delta_{\rm mat}\ge1.499101533512>.3D_0.
\]
The complete hard cover through material radius .8662 is included. The physical upper rim and the four motion witnesses here use material radius .865766. [The stationary shape and the physical radial footprint](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md) [The original raised full-body diameter and normal-ball proof](R940-all-lower-core-normal-balls-clear-the-whole-core-and-the-complete-initial-parallel-body-keeps-the-strict-diameter-budget.md)

## Reuse of the original directed partition

In the original hard diameter proof the \(c\)-dependent quantities consist of the static diameter envelope and the upper-to-lower cross terms. For an upper point or inward-ball center with horizontal norm \(\rho\) and horizontal component \(Y\) along the lower protrusion, the latter terms use
\[
 d_c=\sqrt{\rho^2+c^2+2c|Y|}.
\]
This is the larger horizontal distance to the two points \(\pm c e_y\). The reverse triangle inequality yields \(|d_c-d_{c'}|\le |c-c'|\). Taking the norm after adding the nonnegative roll bound and including the unchanged vertical separation preserves this estimate. The static envelope \(\sqrt{(2(\ell+\tau+\delta)+c)^2+(e+2\tau)^2}+2r_s\) has the same Lipschitz bound. Thus any originally certified parameter rectangle with upper bound \(D\) supplies the new bound \(D+.10\) at no additional physical evaluation. All original diameter terms independent of \(c\) keep their old upper endpoint on every child rectangle.

Of the original 222 directed leaves, 197 passed this direct transfer. Seventy-three new evaluations on the 25 remaining parents and their children yielded a disjoint total of 246 retained leaves, exact total parameter area 1 and zero unresolved leaves. Their maximum hard-hull upper bound was \(4.995419323696022<4.9955\). The underlying positive-square-root endpoint routine was pinned to the already corrected source blob `eab134d8f93188b88bfc747ff91c229c1d7b4fe2`. The larger support has the same \(\ell\) lower bound and the same quarter, hole, and occupied heights, so the six lower-hard separation estimates and the two upper-core floor gap tests, whose formulas contain no \(c\), already apply.

For the complete body, the enclosure by the convex hull of the hard inward balls plus the true raised-floor balls applies directly. Hard radii increase from \(r\) to \(R\) with the same center change bounded by \(R-r\), costing at most \(4(R-r)=.0008\) in diameter. The lower hard inward centers now obey
\[
 \rho<\ell+c+\delta+\tau+r_s-r<1.193,\qquad -.504<z\le0.
\]
Here the meridian bound \(w-r\sin\gamma\le\tau+(r_s-r)\) follows on the upper quarter from its accumulated speed defect and on the lower quarter by reflection. The unchanged raised-floor centers have \(\rho<1.58,\ .5<z<1.8\). The new floor-to-lower far diameter is consequently below \(\sqrt{2.773^2+2.304^2}+1<4.61\). The other two floor diameter tests keep the previous bounds \(4.42\) and \(4.93\). The diameter of the full convex enclosure is therefore below \(4.9955+.0008=4.9963\). In particular \(.1D_0<.49963<r\). The core interfaces and any remaining edge-pair calculation within the raised upper body refer to exactly the same two spatial curves for either fixed \(c\).

## A terminal diameter from two physical inward balls

The planar top contains \((0,\ell+c,0)\) since its footprint contains the radius-\(\ell\) disk centered at \(ce_y\) and \(\ell+c>a\). Its inward radius-\(r\) center is \((0,\ell+c,-r)\). At phase \(\pi/2\) the positive real upper rim position gives the inward radius-\(r\) center \((0,-X,Z)\) where
\[
 X=q-q^3/3+2rq/(1+q^2),\qquad
 Z=H+q^2-r(1-q^2)/(1+q^2).
\]
The core contains the corresponding two inward \(R\)-centers, so its radius-\(R\) parallel body contains both entire radius-\(r\) balls. The exact squared margin is
\[
 (X+\ell+c)^2+(Z+r)^2-(5.06461-2r)^2
 =
 \frac{2363434927455160720411260758609527351543841}
 {61507644143765625000000000000000000000000000000}>0.
\]
The terminal diameter bound follows for the complete boundary. Every translated orthogonal image of the initial boundary has its same diameter, and diameter changes by at most twice Hausdorff distance. This gives the claimed quotient bound. The four true upper material witnesses retain \(2q^2=1.499101533512\) from their initial and terminal configurations. A modification of the two endpoint images within \(\epsilon_0,\epsilon_1\) in Hausdorff distance retains the unmarked bound \(.034155-\epsilon_0-\epsilon_1\). The uniform common metric on the entire moving surface requires a separate construction.

## Directed computation

Run **47639009508**, job **146048821391**. The [new source](../scripts/r940_enclose_the_changed_initial_diameter_after_extending_the_stationary_lid_toward_its_actual_terminal_witness.py) recovers the [fixed geometry](../computations/r940-directional-lid-increase-with-the-same-four-raised-core-patches-20261206.json) and original NPZ member `aef9ed3eab0cd56e97e846735694c69fc0202794251cf96b0fff6bb6aed6f58a`. The new artifact **15983610139** contains 3613 bytes, SHA-256 `1052abcebdbf1b0b02f520fb2dd2f5a0556e2c9c70b886731107824a60da39e8`. Its complete partition member `all-diameter-rectangles.json` has SHA-256 `834835514eb5ba4595c365d77c140eb15cf75cf48fb99c2d3bd39520091450c9`.
