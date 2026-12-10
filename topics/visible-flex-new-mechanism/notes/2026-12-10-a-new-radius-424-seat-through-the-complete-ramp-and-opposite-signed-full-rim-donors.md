# R=4.24 protected seat with a nonconstant shoulder and an actual transverse ramp

**New input and finite calculation; not a closed-metric certificate.** The previous genuine port with d=.5, a=.42 fails the [whole permitted diameter window for the old .8845 witness](../results/R940-two-complete-meridian-lengths-are-linear-in-the-physical-support-of-a-positive-cap-on-the-true-transverse-beta-rim.md). Here both the planar waist and the curvature history are different. Use [the source](../scripts/r940_develop_the_new_424_protected_radius_and_nonconstant_shoulder_to_its_true_terminal_ramp.cjs) and [settings](../computations/20261210-new-protected-424-waist-and-positive-disk.json) with Node, passing the configuration then an output directory. The embedded V8 evaluations used these same belt and price functions.

## Specific profile

In a quadrant let $\theta$ be the planar normal angle, $x=\pi/2-\theta$, $\delta=.84/4.24$, and
$$
 \rho=.322+(4.24-.322)(1-S)+.027 S\sin^6\theta,\quad
 S=S_7((x-\delta)/(u-\delta)).
$$
Here $S_7(t)=35t^4-84t^5+70t^6-20t^7$ on the unit interval, clamped at 0 and 1. Reflect at the axes. Choose $u$ so that
$\int_0^{\pi/2}\rho(\sin\theta-\cos\theta)d\theta=.8845$.
On $\delta<u<\pi/4$ this difference is strictly increasing by direct comparison on the transition region. The midpoints in 8192 normal cells per quadrant give $u=.32713408755$, axes 1.34473302 and .46023302, perimeter 6.16555949. The corresponding protected half-length .84 exceeds $P/8+.012$ by .057305. Unlike a stadium with circular tips, $\rho$ is nonconstant on every open strong-tip interval. The protected radius and full geometry are distinct from the Beta-CDF waist.

Use $d=.7,\ a=.31$, $K=-d^2$ followed by $K=-d^2(1-\tau^4)$ on $\tau\in[0,1]$ over actual depth $1/8192$, in the original Fermi coordinates. The front angular motion is at least $da=.217>\delta$, so the exact circular sector's forced domain ends before the parabolic circle.

The solver uses uniform true arclength, not uniform planar angle, and advances both characteristic variables and all spatial frames and positions by fourth-order central differences and RK4 on the constant negative interval. On the transverse interval it advances $(k,m)$ directly with $n=(K+m^2)/k$ and the original Codazzi system, together with $J,J'$. The last four 3-vectors of the retained row are $X,T,V,N$. This is not a mean-radius approximation of either tip.

## Actual branch measured in V8

Use r=.295, first advancing to .31+1/8192 and then pricing all ordered rim pairs from a reflected quadrant. For $Y=X-rN$, the direct gap is $N_i\cdot(Y_i-Y_j)/(1-\cos(\phi_i-\phi_j))$ with $\phi$ the material angle. The independent calculation integrates $(N(s)-N_i)\cdot Y'(s)$ with $Y'=J[(1-rk)T-rmV]$ in material length, using the shorter arc, and applies the same denominator. This second calculation uses the exact differential identity as a check, not as a correction of the stored positions.

|angles|minimum direct|minimum integrated|maximum position derivative discrepancy|donor $L_x-L_y$|axial-only $L_x-L_y$|
|---:|---:|---:|---:|---:|---:|
|512|−3.25369|.1322140|.00772803|−.12286263|+.42924050|
|1024|−1.96372|.1319905|.00331231|−.12292810|+.42924227|
|2048|−.187995|.1318432|.00065568|−.12292872|+.42924226|
|4096|.1317893|.1317929|.00005020|−.12292837|+.42924225|

The first three direct minima fail on very short pairs. The two prices agree to 4e-6 at 4096; neither is a continuum enclosure. The finest sampled maximum of $r|\kappa|$ is .916150 or less, position norm 1.387426 or less, and rim center norm 1.106381 or less. The ordinary minimum $N\cdot Y$ is negative (−.052879), but the sampled minimum with the vertical weight .05 over the whole belt is +.165233.

Use symmetric center donors $(0,\pm b,z)$ at 161 possible heights from .515 to 1.04. Intersect the center ball of radius 1.4705−.295 with all sampled rim support half-spaces recessed by .002; keep positive widths passing the independent reflected check. In the simpler comparison use only the axial point $(0,0,1.04)$. Support is .295 plus the maximum of the center linear functionals including the actual rim centers. At 4096 angles, 3072 latitude midpoints, the first support gives lengths 1.7548974052 and 1.8778257756, the second 1.7548974052 and 1.3256551569. The finite linear equality therefore takes weight .7773724891 on the first. Equalizing these two meridians does not impose the [common-depth curvature constraint](../results/R940-two-physical-mirror-meridians-must-share-a-positive-turning-measure-at-the-same-material-depth.md), and an unsmoothed maximum is not a submitted cap.

## Full-angle continuation data

At the actual computed exit $L=PJ/(2\pi)=1.00449214417$ with meridional derivative $.15027696308$. In conformal depth $dt=dz/L$ let $\ell=\log L,\ \eta=(1+L_z)/L^2,\ r_0=\eta L^2-1$. The interior system to be corrected on this same boundary is
$$
 \ell_t=r_0,\quad \eta_t=-K-2r_0\eta,\quad
 k_t=m_\phi+r_0(n-k),\quad m_t=n_\phi-2r_0 m,\quad n=(K+m^2)/k .
$$
There is only one positive $K(t)$ for every angle. A regular polar truncation asks for $2\eta\simeq K$, $k\simeq a+b\cos2\phi$, $m\simeq-b\sin2\phi$. The reconstruction must develop actual angular jets and physical Gram errors and check pole convergence; these conditions are not evidence of an exact solution.

## Directed scalar check of the new waist itself

The separate integer function `boxes()` in the same source gives a rigorous bracket for the *continuum* waist. In the increasing variable $x$ integrate $(\rho\cos x,\rho\sin x,\rho(\cos x-\sin x),\rho)$ on $[0,\pi/2]$. With 32768 equal panels, endpoint half weights, the computed values at $u=.3268,.3275$ are respectively
$$
 (1.34410581,.46005963,.88404618,1.54073901),\qquad
 (1.34541994,.46042305,.88499689,1.54210274).
$$
These displayed trapezoidal values are enclosed by adding and subtracting $2\cdot10^{-8}$. Indeed the integer scale is $10^{21}$, the half-pi truncation loses less than one unit, and node truncation at most two units. The alternating Taylor recurrences through powers 28 and 29 have first omitted terms below $4\cdot10^{-26}$. Each signed division truncates by less than one unit and successive term ratios after the first are below .21. Thus $10^{-17}$ covers each trigonometric evaluation. The transition denominator exceeds .128, the clamped polynomial has derivative at most 2.188, its displayed integer evaluation uses only one final truncation, and the remaining powers, products and integer divisions cost less than $10^{-13}$ per integrand including the angle errors. Conversion of the nonnegative integer sums to binary64 and the last displayed roundings fit the stated allowance.

Each panel's integration error against its endpoint mean is at most half its width times the variation on that panel, by the two endpoint differences. The decreasing radius has variation at most 3.918. For either individual coordinate the variation is at most $3.918+4.24$, for their difference at most $3.918+2(4.24)$. Thus the difference integral error is below .000298, leaving strict opposite signs relative to .8845. The quarter perimeter is between 1.54064 and 1.54220, so $.84-P/8-.012>.05689$. These enclosures certify the waist parameter and its available arc, not propagation on the full belt.
