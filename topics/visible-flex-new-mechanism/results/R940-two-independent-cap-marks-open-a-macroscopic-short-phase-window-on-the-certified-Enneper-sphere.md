# Two independent free marks open a short-phase window for the Enneper cap

At the prescribed hard phase $T=0.30$, two free marks on the complementary cap have a finite placement whose single-pair marked lower bound is $1.50683$. The required value for the certified initial sphere is at most $0.3(4.346151)=1.3038453$. An independent pair gives $1.43098$. These are compatible material positions and normals at seven sampled phases. A complete evolving isometric sphere realizing them remains to be constructed. [Initial closed sphere and true native hard disk](R940-a-route-driven-change-of-the-Enneper-cap-produces-a-new-certified-thick-initial-sphere-and-exposes-further-coupled-material-constraints.md)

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
