# Two independent free marks open a short-phase window for the Enneper cap

At the prescribed hard phase $T=0.30$, two free marks on the complementary cap have a finite placement whose single-pair marked lower bound is $1.50683$. The required value for the certified initial sphere is at most $0.3(4.346151)=1.3038453$. An independent pair gives $1.43098$. The listed placements pass the sampled rolling checks. A complete-surface geodesic test below excludes both specified terminal normals. [Initial closed sphere and true native hard disk](R940-a-route-driven-change-of-the-Enneper-cap-produces-a-new-certified-thick-initial-sphere-and-exposes-further-coupled-material-constraints.md)

## The material pairs

The initial source contains 34,355 centers and the continuous hard disk of native radius $43/40$. Its relative smoothing admits reach at least $0.4359$. The positions below initially come from the physical zero-set graph used for the material measurements. Initial material IDs refer to the dense reference surface and stay fixed as the free marks move. We use $r=0.435$ in the numerical reach tests.

| Initial material IDs | Initial chord | Terminal chord | Half the chord change | Terminal signed squared slack |
|---|---:|---:|---:|---:|
| 28,688 and 17,920 | 3.90992099 | 0.89625411 | 1.50683344 | 0.04452827 |
| 29,777 and 3,933 | 3.74908441 | 0.88712006 | 1.43098217 | 0.21990263 |

Every translation and every orthogonal transformation preserves the distance between two points. If the endpoints can be realized on the full moving surface, at least one of the two material displacements after any rigid alignment is at least half the change of their distance. The second pair and eight hard marks together gave a numerical weighted Procrustes lower bound of $1.43725595$.

## Which constraints were paid

We reused the frozen graph paths of the 34,355-center surface and selected 180 actual free material sites from 2,122. At each site the terminal constraints included the 448 hard path upper balls, all hard lower chords obtained from initial bare distances and inter-hard triangle inequalities, and the two signs of the hard rolling balls. Independent ray intervals gave 36,283 candidate terminal positions at 136 sites. The search priced 17,208 pairs against their mutual path ceilings and reach chord floors. A common unit normal at each mark was then checked against all sampled hard marks and the other free mark, including both orders of the opposite normal balls. Among 110 high-displacement pairs tested at this stage, 22 had feasible sampled normals.

For both pairs in the table, the same two material IDs and a position and normal at all five intermediate times passed the signed-ball and chord checks. At time zero the initial shape supplies the normals. The achieved endpoint separation allows headroom for adjustment of the paths. For the first pair its terminal chord could increase by $0.4059$ before its single-pair marked bound reaches $1.3038453$. No complete comparison metric or evolving cap field has yet been obtained from these data. The discrete graph and native samples still require independent geometric validation before being used as a continuous certificate.

The two trajectories and their labels are in the summary's `best_normal` entries in `two-free-mark-work.json`. The initial registration array is `complete-new-thick-cap-material-distance-audit.npz` in archive 16057296324. The new archive 16061312332 has size 303,179 bytes and SHA-256 `25b8a5e175d0e2fc81d7667568aa62f430e52705a33fb99a28ab69adad888b99`. [Actual samples and pair pricing](../scripts/r940_move_two_independent_actual_free_cap_marks_inside_their_full_hard_sphere_windows_and_price_both_orthogonal_branches.py) · [Run and saved trajectories](https://github.com/Rogerhu12/math-research-public/actions/runs/47824064164)

## A complete-surface obstruction for the two specified terminal normals

Neither pair of terminal directors in the table can occur on a complete common-metric motion of the stated thickness. This conclusion uses a geodesic launched from a free material point and concerns the specified directors. The independent finite search allowed the normal at a mark to point almost orthogonally to the chord toward its partner.

Write $P,Q$ for the terminal positions, $N$ for the first unit normal, $d=|Q-P|$, and $b=\sqrt{d^2-((Q-P)\cdot N)^2}$. From $P$ launch a unit-speed terminal geodesic along the normalized tangent projection of $Q-P$. If the surface has reach $r$, the acceleration of the geodesic is at most $1/r$. Integration gives
$$
 |\gamma(s)-Q|\le\sqrt{d^2-2s b+s^2}+\frac{s^2}{2r}.
$$
For two induced metrics each within one part per million of the same metric, put $C=\sqrt{(1+10^{-6})/(1-10^{-6})}$. The terminal intrinsic distance from $\gamma(s)$ to $Q$ is at least the initial Euclidean separation of the marks divided by $C$, minus $s$. If this is greater than $\pi r$, the reach chord theorem forces $|\gamma(s)-Q|\ge 2r$.

Use $s=0.25$ and $r=0.435$. For the first pair $d<0.89626$ and $b>0.88797$, giving terminal distance less than $0.72130$. For the second pair $d<0.88713$ and $b>0.88698$, giving less than $0.70903$. The initial registered separations exceed $3.90$ and $3.74$, respectively. Both contradictions have margin greater than $0.14$ below $2r=0.870$. The terminal positions with different normals, and an interpolating cap with released terminal positions, are distinct feasibility questions.

## Directed local checks on the isolated marks

For each of the four material IDs the continuous initial defining field has a unique transverse zero on a specified rational segment. The endpoint values have opposite signs and the directional derivative has a positive lower bound. An independent allowance of $3\times10^{-6}$ is included for relative smoothing of the initial position and normal. This gives conditional marked displacement bounds greater than $1.50579$ and $1.42891$ if the released full motion realizes the same endpoint positions. For each isolated pair the opposite and ordinary rolling tests against the complete analytic hard disk passed for all $0.05\le t\le 0.30$. The mutual rolling tests passed at every time from $0$ to $0.30$. A separate computation refined the full continuous hard-source distances at four exact dual points. The four initial normal brackets then sufficed on the entire first time interval as well. All six signed rolling orders hold for both proposed pairs throughout the full time interval and over the entire native hard disk. [Refined initial directions and complete first intervals](https://github.com/Rogerhu12/math-research-public/actions/runs/47827182186). The geodesic contradiction above accounts for the stronger restriction imposed by a complete surface. [Exact initial transverse brackets](../scripts/r940_certify_the_actual_initial_free_marks_and_their_outward_normals_on_the_continuous_Enneper_cap.cpp) · [Continuous rolling tests](https://github.com/Rogerhu12/math-research-public/actions/runs/47825708307)

## The old terminal coordinates exclude every possible normal

A search over directions is unnecessary for this conclusion. At a terminal mark $P$, let $v=P-H$ for a true native hard point $H$ with outward unit normal $m$. If $n$ is the unknown unit normal at $P$, the two opposite rolling-center inequalities imply, for each sign $\sigma$,
$$
 (2r\sigma v-2r^2m)\cdot n
 \le |v|^2-2r^2-2r\sigma(v\cdot m).
$$
Write the selected rows as $a_i\cdot n\le b_i$. For any nonnegative weights, the support bound in direction $e$ is
$$
 e\cdot n\le\sum_i\lambda_i b_i+
 \left|e-\sum_i\lambda_i a_i\right|.
$$
Two rows suffice for $e=Q-P$ and two for $e=P-Q$ at each chosen terminal mark. The calculation uses native radii $1.075 i/12$, physical angular argument $j\pi/64$, the actual world rotation through $-0.30$, and decimal rational multipliers. It computes trigonometric values with outward-rounded integer arithmetic and a Machin enclosure of $\pi$.

Even with $r=0.434$, the resulting upper bound on the arrival distance is $0.798241$ using the first point of the first pair and $0.854984$ using the second point of the second pair. Both are strictly below $2r=0.868$. The calculation also allows both terminal coordinates to vary independently in closed Euclidean balls of radius $\eta$. For each hard row the right side increases by at most $(2|v|+4r)\eta+\eta^2$, and the objective direction changes by at most $2\eta$. The first pair remains excluded for $\eta=0.017$ and the second for $\eta=0.003$. Their corresponding distance upper bounds are $0.866723$ and $0.866145$. These are obstructions to the chosen endpoint neighborhoods and the prescribed native disk motion. [Exact four-point certificates and all multipliers](../scripts/r940_enclose_every_possible_terminal_normal_of_the_two_proposed_free_material_pairs_with_four_true_hard_contacts.mjs)

## Independent changes to positions and tangent planes

Both pairs admit alternative endpoint coordinates on the numerical material graph. The new calculation varied the two world positions and two unit normals independently. It maintained both signs of the rolling balls, the measured upper path lengths, the reach-induced lower chords, and a sufficient test that two prescribed launch directions cannot force a short chord using only a curvature bound and the available lengths. The latter test permits the two comparison arcs to turn away from a common separating plane. For an unrestricted time budget its sufficient condition is
$$
 \max_{\sigma,\omega=\pm1}|Q-P+r(\sigma n_P+\omega n_Q)|\ge4r.
$$
For a limited budget $A$, set $w=(Q-P)/|Q-P|$. If a starting normal is $n$, the largest possible incursion toward the plane by an arc that turns away as fast as permitted is
$$
 h_n(s)=r\left[\sin\!\left(\min\left\{\frac\pi2,\arcsin |w\cdot n|+\frac{s}{r}\right\}\right)-|w\cdot n|\right].
$$
A second sufficient condition is $|Q-P|-\max_{s+t\le A}(h_{n_P}(s)+h_{n_Q}(t))\ge2r$. The maximum is obtained by equalizing the slopes until one of the available durations has been exhausted. Each pair can have its own supporting direction. These conditions describe a comparison test on two individual arcs.

The searches on the two pairs retained positive sampled margins near $0.008$ against 448 native hard labels at seven times. Each gave a single-pair marked lower bound near $1.324$. The subsequent updates to the estimated material distance lower bounds reached $0.0102$ and $0.0115$, respectively, which calls for an independent check on the final fields. Archives 16064410296 and 16063563424 contain the complete registered trajectories, including every final position and direction. [Released material placements](https://github.com/Rogerhu12/math-research-public/actions/runs/47828818345)

## Independent full-disk checks on the released trajectories

The second released pair, 29,777 and 3,933, passes all six rolling-ball inequalities against the entire native disk and against each other at every $t\in[0,0.30]$ for $r=0.435$. Interval subdivision covers the native radius, the azimuth and each of the six time intervals. The terminal positions give a conditional marked lower bound greater than $1.32178227$, including the uncertainties in the genuine initial zeros and the relative smoothing.

On an independent grid of 14,112 hard labels and 97 time stations, the two-sided tangent pursuit comparison had margin $0.00766$. The interpolated trajectories still violated the numerical cross-time material chord test near $t=0.175$ and native angle $5.93412$, with deficit $0.03327$ against the upper enclosure used for the largest chord. The deficit uses an interpolation and initial-position allowance, so this floating check alone supplies no directed exclusion. The second pair therefore supplies a valid continuous rolling-ball subconfiguration and a starting point for a whole-surface solve in which both positions and both normals remain free.

For the first released pair the final geometric audit found an opposite-center distance $0.00575$ below the required value at a sampled interior hard radius near $0.98542$. Its pursuit test also lost $0.06270$. The conditional marked lower bound $1.32288463$ does not remedy these physical failures.

The same audit gives a directed lower diameter for the initial sphere. Its source representatives 22,273 and 33,697 have squared separation $480514901800229/Q^2$, where $Q=6553600$. Each representative lies within $12/Q$ of a true source, whose closed ball of radius $1/2$ lies in the initial body by the single-site trial. The two balls give
$$
 D_0\ge 1+\frac{\lfloor\sqrt{480514901800229}\rfloor-24}{6553600}-2\times10^{-6}
 =\frac{8898191529}{2048000000}>4.34482008 .
$$
The last allowance covers the chosen relative smoothing. In particular the earlier exclusion at $r=0.434$ applies at the original required reach $D_0/10$. The same initial sphere has upper diameter $4.346151$.

The positive rolling margins at the second pair also permit two small open material patches. Choose a continuous rotation carrying the initial outward normal of each patch center to its prescribed current direction. Transport the patch rigidly with this rotation and center translation. Within initial intrinsic radius $\ell$, the position changes by at most $\ell$ relative to the center and the unit normal by at most $\ell/0.4359$. Thus each signed center differs from its central signed center by less than $2\ell$. For the strictly separated compact time and parameter sets above, take $4\ell$ smaller than their least signed gap. This gives the exact initial metric on each of the two moving patches and keeps all cross-piece rolling inequalities. A complete sphere with a common metric would still have to connect the native donor to both moving patches. [Independent continuous audit](https://github.com/Rogerhu12/math-research-public/actions/runs/47829878693)
