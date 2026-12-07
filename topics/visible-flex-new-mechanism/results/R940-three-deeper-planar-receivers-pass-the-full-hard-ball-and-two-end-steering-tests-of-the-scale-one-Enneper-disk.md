# Three deeper planar receivers for the scale-one Enneper disk

The scale-one Enneper disk through $q=23/20$ admits three new hard placements at working radius $r=.49$. On the full continuous domains, the upper disk and each lower disk clear both signed rolling balls and both orders of opposite centers. The diameter of the convex hull of their inward balls stays below $4.8400$. Each pair of hard sites also permits two separate curvature-bounded paths that stay more than $2r$ apart, for any prescribed starting tangents. A complete isometric shoulder would have to realize all those paths on one surface.

## Three actual placements

The upper hard surface and its outward normal are
$$
F(z)=(z-\bar z^3/3,\Re z^2),\qquad
N=( -2p\cos u,2p\sin u,1-p^2)/(1+p^2),\qquad z=p e^{iu}.
$$
The receiving disk has radius $.12$, center $L$, axis $e$ and outward normal $-e$. The figures below give a lower bound on the signed-ball clearance, a lower bound on the steering expression beyond $4r$, a lower bound on ordinary point separation, and an upper bound on the diameter of all hard inward balls. All bounds cover both entire disks.

| $L$ | $e$ | Boxes / leaves | Signed clearance | Steering excess | Bare distance | Hard diameter |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| $(0,0,-2.70)$ | $(0,0,1)$ | 1024 / 514 | $>.2023815$ | $>.0603818$ | $>1.4419156$ | $<4.8388692$ |
| $(.12,0,-2.70)$ | $(-20/101,0,99/101)$ | 1590 / 797 | $>.2040426$ | $>.0601786$ | $>1.4413798$ | $<4.8398454$ |
| $(.90,0,-2.44)$ | $(-8/17,0,15/17)$ | 2896 / 1450 | $>.2023597$ | $>.0600412$ | $>1.3893274$ | $<4.8399945$ |

For each upper parameter box write $P=F(z)$ and $V=P-L+i rN+j r e$ with $i,j\in\{-1,0,1\}$. The nearest and farthest distances to the translated receiving disk are exactly
$$
\sqrt{(V\cdot e)^2+(|V\times e|-.12)_+^2},
\qquad
\sqrt{(V\cdot e)^2+(|V\times e|+.12)^2}.
$$
The certificate uses all four rational quarter-circle charts, outward-rounded 70-bit dyadic arithmetic, and all necessary choices of signs. The within-upper and within-receiver inward-ball diameters are respectively below $4.617$ and equal to $1.22$. The diameter of a convex hull agrees with the diameter of its generating set. Rotating the upper image about $L+\mathbb R e$ while applying $z\mapsto e^{i\tau}z$ to its material preserves these hard geometric inequalities for every phase. The previous nine marked upper sites still give the independent all-$O(3)$ displacement lower bound $1.666443295447$ at $\tau=\pi/4$. [Integer certificate](../scripts/r940_enclose_two_genuinely_deeper_enneper_receivers_against_all_hard_rolling_balls_and_every_two_tangent_pursuit.js) at commit `df607130b03ace598ed173d7f025e1c26cdc48e1`, blob `472e526a06d28cc3e77151c41b3fa64509c281a6`. [Upper disk and marked sites](R940-the-scale-one-radius-twenty-three-twentieths-Enneper-disk-passes-full-phase-movement-two-focal-balls-and-two-flat-receiver-windows.md).

For the steering bound, fix two sites $P,Q$, their surface normals $N,M$, and any unit initial tangents. For each unit $w$, one can turn one path toward $w$ and the other toward $-w$ along radius-$r$ arcs, then continue along straight lines. The largest adverse displacement along $w$ for the first path is at most $r(1-|N\cdot w|)$, with the analogous bound for the second. Maximizing the lower bound on their projected separation gives
$$
\max_{i,j\in\{-1,1\}}|P-Q+r(iN+jM)|-2r .
$$
The table evaluates a lower bound after subtracting another $2r$. It takes the maximum of the four lower bounds valid for every $Q$ on the receiving disk. Consequently each hard pair can evade a forced distance less than $2r$ at any two stopping times. This addresses the earlier obstruction from the original disk at height $-2.50$. [Original placement and universal obstruction](R940-two-short-initial-geodesics-rule-out-every-completion-of-the-large-enneper-and-original-lower-disk-at-the-required-diameter-scaled-radius.md).

## A full rotation of any two upper material labels

For $z,w$ on the hard disk set $d=z-w$, $m=(z+w)/2$, $a=|d|$. Write $b$ and $B$ for the smallest and largest physical chord over the full material rotation. Expanding the horizontal and vertical chord components yields
$$
 b^2=a^2\left(1-a^2/6+2|m|^2+|m^2+d^2/12|^2\right),
 \qquad B^2-b^2=a^4/3.
$$
Because $a\le2.3$ and $a^2/12<1$, the triangle inequality in the last square gives $b\ge b_0=a(1-a^2/12)$. If $b<1$, then $a<1.2$ by taking the minimum of $b_0$ on $[1.2,2.3]$. The image of the straight real material interval $[-a/2,a/2]$ has arclength $A=a+a^3/12<\pi/2$, endpoint chord $b_0$, and spatial curvature at most $2$. The curvature comparison for curves gives $b_0\ge\sin A$. Now $(\arcsin b)^2-b^2$ is increasing, and $A^2-b_0^2=a^4/3$. It follows that $B\le\arcsin b$ whenever $b<1$. This proves the entire radius-$.5$ short-chord necessary inequality for upper sites at any two phases, and therefore also the radius-$.49$ version.

## Both strong crests include their actual highest points

At each of the two strong rim labels use the physical planar frame $T,N$ and let $X'=T$, $T'=kN$, $N'=-kT$. Initially $k_0=2/(1+q^2)^2$. Over $\delta=.018$ change $k$ from $k_0$ to $-1/R$ with $S(t)=10t^3-15t^4+6t^5$ on the rescaled interval, and then keep it constant. The initial position and two radial traces match the true donor. For either $R=.501$ or $R=.510$ the tangent begins at angle $2\arctan q$ and has passed horizontal by arclength $.90$. Indeed $2\arctan q=\pi/2+2\arctan(3/43)<1.712$, and its later angle is $2\arctan q+k_0\delta/2-(s-\delta/2)/R$.

The actual inward centers follow $C'= (1+rk)T$. Their displacement through the first highest point is bounded by
$$
 \delta[1+r(k_0-1/R)/2]+(.90-\delta)(1-r/R).
$$
This is less than $.031$ at $R=.501$ and less than $.046$ at $R=.510$. The two old strong inward centers are less than $2.27$ apart. Adding both complete strong curves and all their inward balls therefore costs a total convex-hull diameter below $4.871$ at $R=.501$, or $4.886$ at $R=.510$, for each of the three receivers. These bounds include the centers at the new highest points. The regions between strong and weak material meridians have their own geometric constraints.

## The complete first $.90$ of the shoulder

The entire new collar has world position $Y=F+A T_0+B N_0$ at every angle. The path variables obey $(A_s,B_s)=(\cos\phi,\sin\phi)$, so each path has true unit speed. Write $v=\sin^{12}u$. Start with $\phi_s=2\cos(2u)/(1+q^2)^2$. Change smoothly over $.018$ to $(2v-1)/.510$ and over $s=.44$ to $.54$ add $-(1.75+1/.510)v$. Both transitions use the quintic above. The starting values $A=B=\phi=0$ recover the upper position, both tangents and the three second traces. Differentiating the integrated frame with respect to $u$ supplies $Y_u,Y_{su},Y_{uu}$ on the whole annulus.

The independent $116\times384$ collar includes 44,544 points, alongside 21,888 upper and 2,304 receiving samples. Its largest sampled absolute principal curvature is $2.02530521$, its least area density exceeds $2.6708749$, and each of the three finite point sets has inward-ball diameter $4.87729812$ or less. The worst ordinary and opposite-ball deficits are below $4.5\cdot10^{-16}$. The two strong heights reach $1.91391454$, with $T_z=-.03360998$ at the end. These are finite evaluations of one genuine annulus.

A second test follows from the metric and reach of a possible completion. For a new point reached from the hard rim label $P$ by its known length $s$, and another hard label $Q$, the intrinsic distance at the initial time must be at least $\xi\max_t|P_t-Q_t|-s$, where $\xi=\sqrt{(1-10^{-6})/(1+10^{-6})}$. The resulting short-chord lower bound gives zero sampled excess for the coaxial and slightly tilted receivers. It gives a positive excess $.13216152$ for the far-offset placement. The four axial paths alone miss this conflict. The far-offset disk remains eligible for a different first annulus.

This physical initial shape has $E=1$ and the held ranges $-.978449<F<.978449$, $7.133573<G<25.560791$. A global metric invariant under all material angle shifts would require a change to this field. A $64$-angle orbit comparison already finds a $.19647$ short-chord deficit on the last circle. The three hard receiving windows and the analytic result for the upper disk do not assume a particular extension past the rim.

The two meshes, all six world derivatives and four separately integrated high/low curve pairs are retained in run `47750453550`, job `146401832951`, artifact `16029178298`, 6,035,719 bytes, SHA-256 `3f22c3463dfa95c5c60af3629572331d3031b8194711da76478172a21687be34`. The full fine field is `entire-new-annulus-held.npz`. [Full collar evaluator](../scripts/r940_continue_every_material_meridian_of_the_large_enneper_rim_past_both_high_apices_with_a_twelfth_angular_power.py) at commit `39d3e5af1acce83ca85e84080c6de558e8134d94`. [Independent axial integrations](../scripts/r940_continue_four_actual_enneper_axis_meridians_through_the_forced_high_apex_and_a_low_counterturn_against_two_deeper_receivers.py) at commit `1cc01c9019078d6a92fbe02b15b60a8ba6db172c`.

## A radius-independent obstruction for the far-offset disk with this first annulus

A single true meridian gives a stronger conclusion for the specified initial band and the far-offset placement. Take the hard upper label with $(\cos u,\sin u)=(9/41,-40/41)$, its new point $Y(7/8,u)$, and the static lower rim point $Q=(.90,-.12,-2.44)$. At $s=7/8$, the two material labels with angles $\pi/4$ and $5\pi/4$ on the new annulus are more than $4.50683$ apart. Thus every proposed completion must have normal radius greater than $.45068$. Use the smaller radius $.45$.

The initial chord $|Y(7/8,u)-Q|$ is less than $.86241<2(.45)$. The short-chord theorem would give its intrinsic distance less than $\pi(.45)<1.415$. At $\tau=\pi/4$ the hard label $F(q,u)$ is more than $3.14183$ from $Q$. Metric comparison between the two times and the actual initial unit-speed arc would give
$$
 d_0(Y(7/8,u),Q)\ \ge\ \sqrt{(1-10^{-6})/(1+10^{-6})}\cdot3.14183-7/8>2.2668 .
$$
This contradiction excludes every completion containing this initial annulus out to $7/8$, the specified moving hard disk, and the far-offset static receiver, including nonrotational common metrics. For the two other placements, the general hard-window results and the finite first-annulus tests above continue to apply.

The certificate integrates each actual meridian using 128 equal midpoint panels. Its true unit tangent obeys $|T'|\le2$, so the Euclidean integral error is at most $(7/8)^2/256$. All frame operations, the two elementary harmonics and the two square roots for the terminal rotation use outward-rounded 70-bit intervals. [Integer enclosure](../scripts/r940_certify_one_actual_interior_meridian_and_a_true_diameter_pair_of_the_far_offset_Enneper_collar.js) at commit `1d31fd7a5d61d3f05c853ac48b74ea2e0b38ef0e`, blob `f7b536ad39472120316a153cb87264045a5a5aed`.

## Two initial geodesics exclude the same fixed band at both remaining placements

Let $A=Y(.90,\pi/2)$, $T=Y_s(.90,\pi/2)$ and $Q=L+.12e_y$ on either of the first two disks. $T$ and $e_y$ are genuine unit tangents to the two initial pieces. From $A$ follow the complete surface's unit-speed geodesic with initial tangent $T$ for $u=.15$. From $Q$ follow the geodesic with tangent $e_y$ for $v=.25$. The previous diagonal pair still forces $r>.45$. The two endpoint positions therefore lie within $u^2/(2\cdot.45)$ and $v^2/(2\cdot.45)$ of their respective tangent-line predictions. The resulting upper bounds on their initial chord are $.833833$ and $.844014$. Both are below $.90$, so their initial intrinsic distance must be below $\pi(.45)<1.415$.

At the last phase the original upper rim label at angle $\pi/2$ is more than $3.10680$ and $3.16584$ from $Q$, respectively. The triangle inequality and one-part-per-million metric window give a lower bound on the distance between the new geodesic endpoints of $\xi\cdot3.10680-.90-.15-.25>1.8067$, a contradiction in both cases. Thus none of the three disks can complete **this prescribed initial $.90$ annulus**. The rigorous hard-pair windows in the first table allow a physical change to the outgoing annulus. The calculation includes the true tangent in the 70-bit enclosure. [Extended certificate](../scripts/r940_certify_one_actual_interior_meridian_and_a_true_diameter_pair_of_the_far_offset_Enneper_collar.js) at commit `7dfdae7d3bca9b9c95eb39b750bb4172aad588db`, blob `1b7a0d67c186012be7c051c6031c7149f340098d`.

A full two-boundary Cartesian experiment retained the fixed $.90$ annulus and fit the remaining material tail. The five-source shortest-path objective used only true world points and the conditional upper edge cost $2r\arcsin(d/(2r))$. Its centered derivative checks agreed to $2.1\cdot10^{-8}$. The two fine surfaces had maximum absolute curvatures $13878.5$ and $4655.8$, inward-ball diameters $5.07346$ and $5.11204$, shortest-path deficits $.96327$ and $.77614$, and 844 and 946 nonadjacent triangle intersections, respectively. Their endpoint jets matched within $2.4\cdot10^{-13}$. All four initial cuts and the retained complete fields are in run `47751444183`. Pose zero is artifact `16029729227`, 3,797,851 bytes, SHA-256 `bc7bc7e9673381cca1c179d17d13c421a687f4bbb30b9ed678529840fc2cf336`. Pose one is artifact `16029084900`, 3,813,018 bytes, SHA-256 `73b8e6d66c5f218f5c581577991725c44ff29d3d16a7864baaee2af9eeca5121`. [Physical complete-tail evaluator](../scripts/r940_close_the_full_twelfth_power_Enneper_collar_with_a_genuinely_relocated_receiver_and_differentiate_its_shortest_physical_paths.py). [True shortest-path derivative](../scripts/r940_differentiate_the_five_registered_short_chord_graph_distances_from_a_complete_physical_receiver_to_every_upper_hard_label.py).
