# The negative Smyth polar dual has an exact whole-disk metric and a reach ceiling for every completion

**Proved.** The already certified positive $W=.15,\ h=1.17$ disk gives a second, regular, nonround disk of strictly **negative** Gaussian curvature all the way through its pole. Its induced polar metric, its two principal curvatures, and its physical positions follow from the same true data. Every signed normal fiber through this disk is injective through radius $.29246$. A material quarter-shift on any extension that is $1.000002$-bi-Lipschitz forces the reach of that extension strictly below $.260$. The hard four-point material displacement for the quarter-swapped two-disk configuration exceeds $.90968$. The stand-alone disk tube and the necessary upper bound on a closed carrier concern different domains.

## A new embedded disk from the existing frame

Use the [true moderate positive disk](R938-two-moderately-curved-smyth-poles-leave-a-certified-diameter-budget-for-their-entire-inward-ball-centers.md), its pole $X_0=(0,0,1.06)$, outward normal $N$, radial arclength $a\in[0,1]$, radius $P(a)$ and regular radial solution $w$. Write $d=e^{-w}$ and $J=\operatorname{diag}(-1,1,-1)$. Place the new pole at height $H$ and set
$$
 Y=He_z+J\big[X-X_0-(N-e_z)/h\big],\qquad N_Y=-JN .
$$
The parallel Christoffel transformation of a constant-mean-curvature surface is classical. With the convention $dN=dX\,S$, the source operator is $S=h(I+dA)$ with $A=A^T$, $A^2=I$, $\operatorname{tr}A=0$. Therefore $dY=-dJ\,dX A$. The new orthonormal frame on the material coordinates is $-J\,dX A$ and its operator is $S_Y=h(I+d^{-1}A)$. In particular
$$
 I_Y=d^2(da^2+P^2du^2),\qquad K_Y=h^2(1-e^{2w})<0 .
$$
The polar coordinate singularity causes no world singularity since $d>0$ and the original Cartesian differential at the pole has full rank. The circumferential radius $dP$ is strictly increasing in its true arclength $s=\int_0^a d\,da$. This follows from $P'>0,\ w'<0$. The full principal interval lies inside $(-.189347,2.529347)$. For the classical transformation see [Kinoshita and Rossman, §2](https://www.math.kobe-u.ac.jp/HOME/wayne/RossmanKinoshita-OCAMI.pdf).

Put $A_1=\sinh(.15)/.15$. The source lower polynomial for $w(q)$ is decreasing, and $q(a)\le2ha$. Integrating it and using the secant line of $e^{-w}$ on $[0,.15]$ gives
$$
 s(1)\le 1-(1-e^{-.15})
 \left[1-\frac{A_1(2h)^2}{12}+\frac{A_1(2h)^4}{320}
                   -\frac{A_1^2(2h)^6}{16128}\right]<.912835 .
$$
Every two material points admit a length-minimizing path in the disk of length at most $2s(1)$. The strict positivity of $(dP)_s$ gives geodesic convexity of the boundary in a short continuation, so the minimizer obeys the geodesic equation. Write $k=h(1+e^{.15})$. Project its chord onto its midpoint tangent. The unit tangent travels at spherical speed at most $k$, giving $|D|\ge2\sin(kl/2)/k$ since $kl/2<\pi$. For $l\le\pi/(2k)$ its endpoint normal displacement is at most $(1-\cos kl)/k$. Thus its two ordered normal balls have radius at least $1/k$ in this range. On the remaining range $|D|/2\ge\min(\sqrt2/(2k),\sin(ks(1))/k)>.2795$ from the midpoint estimate alone at the **lower** endpoint. To retain the sharper $.29246$, continue the short-chord argument to a cut $l_0$ with $kl_0>\pi/2$: the bound $|N(0)\cdot T(t)|\le1$ for $kt>\pi/2$ gives
$$
 |N(0)\cdot D|\le [1+kl-\pi/2]/k,\qquad
 \frac{|D|^2}{2|N(0)\cdot D|}\ge\frac{1-\cos(kl)}{k(1+kl-\pi/2)} .
$$
Take $kl_0=1.70$. The right side is at least $1/[k(1+1.70-\pi/2)]>.349$ throughout the short extra interval. Thereafter $\min(\sin(.85),\sin(ks(1)))/k>.29246$ by the scalar certificate. The resulting ordered inequalities are strict away from the diagonal at $.29246$. They also give injectivity of all signed normal segments up to that radius, since a normal-ball center at a strictly smaller radius has its unique closest point at its own base. The same chord bound proves injectivity of the disk position itself.

A height check independent of any grid is available. With $m=h(e^{.15}-1)$, a radial unit tangent satisfies $T'_z=-n(N_Y)_z$ for $-m\le n\le k$ and $(N_Y)_z\ge\cos(ks)$. Hence $T_z'\le m+k(-\cos(ks))_+$. Twice integrating and using the initial horizontal tangent gives $Y_z-H<.104670$. Integrating the bound on downward speed $\sin(ks)$ up to $\pi/(2k)$ and one thereafter gives $Y_z-H>-.687165$. In particular at $H=1$ both reflected disks together have their full $.29246$ signed tube, by vertical separation. Their positions alone satisfy $D<2.867$ from the unit radial speed and the height bound.

## Material amplitude and the cost of continuing past the strong boundary

At the strong and weak mirror rays write $\theta_\pm=ha\pm h\int_0^a d$. Their new tangents have physical headings $\theta_+$ and $-\theta_-$ from the respective horizontal directions, with downward taken positive in each plane. The absolute difference of their two planar displacement vectors is
$$
 \left|2\int_0^1 d(a)e^{ih\int_0^a d}\sin(ha)\,da\right|.
$$
Project onto phase $h\int_0^{2/3}d$. The cosine factor is at least $1-h^2(a-2/3)^2/2$. Also $d\ge .85+.15(1.178)a^2-.15(.471)a^4$ by the positive-disk upper bound on $w$ and $q(a)\ge2he^{-.15/2}a$. Integrating the product with $2(ha-(ha)^3/6)$ gives the strictly positive lower bound $7277505374216961/8000000000000000>.90968$. All three lower factors are nonnegative on $[0,1]$. For the quarter-swapped pair the four antipodal displacements give exactly this lower bound after arbitrary Euclidean registration, by the [four-point calculation](R938-two-exact-positive-smyth-disks-with-negative-outer-collars-supply-the-quarter-turn-amplitude-before-the-waist-is-chosen.md).

At its strong mouth the reflected physical radius is $\sin\theta_+/h-R_+$ and the outgoing tangent still makes angle $\theta_+$ downward. The old true two-dimensional enclosures imply $.30480<R_s<.311748$, $2.229<\theta_+<2.24$, and $R_w>.902672$ for the new weak radius. Suppose a closed carrier with the registered quarter shift has reach at least $r=.260$. Apply the [unrestricted two-geodesic support bound](R938-one-smyth-disk-bounds-the-reach-of-every-registered-completion-without-any-spatial-mirror-on-the-free-surface.md) to both opposite strong points up to $s=r(2.229-\pi/2)$. Its needed monotonicity $R_s-.62s/\sqrt{1-.62^2}>0$ holds. Half of the resulting chord is at most $R_s+r(\sin(2.229)-1)<r$. Its induced distance is then at most $\pi r$. The shifted points are at Euclidean distance at least $2(R_w-1.000002s)>1.000002\pi r$, a contradiction. The argument allows arbitrary asymmetric extensions and uses no derivative transfer from a small bilipschitz error. Hence any such thick closed carrier has $D<2.60$.

At every radius the circumferential normal curvature is $h(1-e^w\cos 2u)$. It vanishes on four rays of that circle. More generally, on any regular negatively curved disk the two asymptotic lines admit continuous unit lifts in a global oriented tangent trivialization. On a simple smooth circle enclosing a subdisk, the tangent has winding one in that trivialization; a unit field defined on the whole subdisk has winding zero. The relative direction map has nonzero degree, so the circle has tangencies to each asymptotic field. A noncharacteristic Cauchy evolution based on dividing by the normal curvature of a single enclosing circle cannot start everywhere along that circle. Patchwise continuation and changes of type are distinct possibilities.

## Certified two-disk placements

The [source](../scripts/r938_transfer_the_certified_positive_smyth_disk_to_its_complete_negative_polar_dual.py) uses the previous 129-by-129 integer quadrant pair $(X,C=X-.29N)$. Its affine combination $J[X+(r-1/h)(X-C)/.29]+(H+1.06-1/h)e_z$ is exactly the new center $Y-rN_Y$, with $r=0$ giving the position. Original node errors are bounded by $.002811+2/2^{30}$ for position and $.008510+4/(.29\,2^{30})$ for the reconstructed unit normal. Between nodes the new position speed in both original coordinates is at most one and the new contracted position speed at most $1+.189347r$. The finite support witnesses give lower diameter bounds after subtracting twice their node error. Every upper bound adds twice the continuous coverage and divides by the cosine lower bound $1-1/18^2$ for the direction net.

| Pole height | Quarter-swapped hard position diameter | Quarter-swapped hard inner-center diameter plus $.51$, $r=.255$ | Aligned hard position diameter |
|---|---:|---:|---:|
| $.80$ | $(2.2105,2.2781)$ | $(2.3596,2.4183)$ | $(2.4795,2.5478)$ |
| $.88$ | $(2.3302,2.3981)$ | $(2.4309,2.4898)$ | $(2.5923,2.6610)$ |
| $.96$ | $(2.4553,2.5236)$ | $(2.5456,2.6049)$ | $(2.7099,2.7790)$ |
| $1.00$ | $(2.5197,2.5882)$ | $(2.6057,2.6651)$ | $(2.7701,2.8394)$ |

Thus the diameter alone excludes the aligned $.96,1.00$ arrangements, before any free annulus is fitted. Small-position-diameter rows do not establish cross-disk normal separation at the required closed-carrier radius, much less a common-metric bridging annulus. The H=1 signed-tube statement above refers to the hard union itself. Both kinds of statements remain valid independently.

[Run 47432140172, job 145387887429](https://github.com/Rogerhu12/math-research-public/actions/runs/47432140172/job/145387887429) used trigger `fb0575023b06df79778fd8f752d90dd0937ca9b5`, [configuration](../computations/complete-negative-smyth-polar-dual-from-the-certified-native-disk-20261204.json) SHA-256 `5ef6bfa26bbe51450cf952cbc50adf55352f5452369366c907af2dbff9682e9b`, and 3.532749108 s of new test time. The 23,271-byte summary SHA-256 is `68a0a719af5333a322a0b076dae4edaab2e90e31c0da49e57f1b2f979e26912b`. Artifact 15892754055 has 3,827 bytes and SHA-256 `45cd8e17c0635853f01ac061b01f34291a5974db48cb58fb4db9740c77d78fc2`. No polar differential equations were reintegrated.
