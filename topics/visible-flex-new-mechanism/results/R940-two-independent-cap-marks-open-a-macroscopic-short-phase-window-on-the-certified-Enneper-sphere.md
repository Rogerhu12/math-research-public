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

For each of the four material IDs the continuous initial defining field has a unique transverse zero on a specified rational segment. The endpoint values have opposite signs and the directional derivative has a positive lower bound. An independent allowance of $3\times10^{-6}$ is included for relative smoothing of the initial position and normal. This gives conditional marked displacement bounds greater than $1.50579$ and $1.42891$ if the released full motion realizes the same endpoint positions. For each isolated pair the opposite and ordinary rolling tests against the complete analytic hard disk passed for all $0.05\le t\le 0.30$. The mutual rolling tests passed at every time from $0$ to $0.30$. For three marks the first hard interval is being refined. The geodesic contradiction above accounts for the stronger restriction imposed by a complete surface. [Exact initial transverse brackets](../scripts/r940_certify_the_actual_initial_free_marks_and_their_outward_normals_on_the_continuous_Enneper_cap.cpp) · [Continuous rolling tests](https://github.com/Rogerhu12/math-research-public/actions/runs/47825708307)
