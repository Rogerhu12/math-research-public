# Shorter paths on the two contracted initial spindles exclude the prescribed terminal shoulder

**已证明。** For each [contracted initial spindle](R939-two-actually-contracted-spindles-fit-the-entire-diameter-required-by-the-certified-three-sixteenths-waist-displacement.md), the original row-23 shoulder advanced by $3/16$ of its material period is incompatible with the requested reach and a common metric at one part per million. Both initial bodies have a small enough diameter for that same advance to supply the required waist displacement. This obstruction uses two points on the terminal native shoulder. The upper cap pose and the entire terminal free bridge can vary.

| Initial field | Required reach is at least | Length upper bound for marks 17 and 35 under the reach hypothesis | Terminal chord lower bound | Necessary relative metric error |
|---|---:|---:|---:|---:|
| First nonlinear contraction | .2838496393 | 2.284444322810 | 2.320014863028 | $>.01544955$ |
| Second nonlinear contraction | .2838584439 | 2.284600081854 | 2.320014863028 | $>.01538138$ |

## One curve and two fixed terminal marks

Use $r=887/3125=.28384$. It is smaller than one tenth of the proved lower diameter of each body. Thus any putative successful input of either type must have reach at least $r$. On its initial surface, if an edge connects actual points whose Euclidean separation is $d<2r$, its intrinsic length is bounded above by $2r\arcsin(d/(2r))$ by the short-chord theorem. Concatenation gives an actual initial path of length at most $U$. If the initial and final induced metrics are both between $(1-\epsilon)g$ and $(1+\epsilon)g$ for a single material metric $g$, the terminal chord $d_1$ between the same marks satisfies
$$d_1^2\leq \frac{1+\epsilon}{1-\epsilon}\,U^2,
\qquad
\epsilon\geq \frac{d_1^2-U^2}{d_1^2+U^2}.$$
This comparison applies to any common metric. It also applies to any smoother surfaces with the same marked chain vertices and terminal endpoints that satisfy the stated diameter and reach hypotheses.

Both 16-edge paths use original certified vertex IDs
$$113,\ 211,\ 308,\ 453,\ 502,\ 551,\ 600,\ 649,\ 650,\ 651,\ 604,\ 557,\ 462,\ 367,\ 272,\ 225,\ 131.$$
At the terminal shoulder, index $j$ on the 48-point upper rim becomes $j+9\bmod48$, a shift by exactly 180 out of the 960 native cells. The old vertex boxes numbered 122 and 140 enclose those two genuine terminal positions. Their unchanged squared separation is bounded below by
$$\frac{6986844174107879785783682370601081}{1298074214633706907132624082305024}.$$
The integer upper weights for the initial edges, each measured in $2^{-30}$ length units, are

| Edge | First field | Second field |
|---:|---:|---:|
| 1 | 243727035 | 243969226 |
| 2 | 139459276 | 139387541 |
| 3 | 165006288 | 164915556 |
| 4 | 103258282 | 103210128 |
| 5 | 134922473 | 134896816 |
| 6 | 186608797 | 186588081 |
| 7 | 180469616 | 180485345 |
| 8 | 135878061 | 135922765 |
| 9 | 110492642 | 110531422 |
| 10 | 145470586 | 145466938 |
| 11 | 124447239 | 124417635 |
| 12 | 126671531 | 126624719 |
| 13 | 154100486 | 154088747 |
| 14 | 144621034 | 144597372 |
| 15 | 132548645 | 132530321 |
| 16 | 225221423 | 225438047 |
| **Sum** | **2452903414** | **2453070659** |

The upper bound carried forward solely by nonexpansion had weight 2491419357 on this pair. Re-evaluation on the new bodies reduces it by more than .0357. The mere survival of this pair on the older table therefore did not carry over.

There is also a quantitative positional neighborhood. Keep the two terminal and the corresponding two initial hard points fixed. Allow each of the 15 interior initial vertices to move by at most .001 in space, on a new surface still of reach at least .28384. Each original chord is no longer than its tabulated length upper bound and thus shorter than .228. After motion every chord is shorter than .230. Throughout this interval the derivative of $2r\arcsin(d/(2r))$ is less than $1.10$, as follows by squaring at $d=.230$. The sum of all chord increments is at most $30(.001)$, because only interior vertices move. The new path is therefore at most $2.284601+.033=2.317601$. This still excludes one-part-per-million agreement with the same terminal chord. More generally the same proof allows each of the two terminal marks to move by at most .001 in space since $2.320014863028-.002>1.000002(2.317601)$. The neighborhood result assumes that the new surface contains the specified 17 points in the same material endpoint correspondence. The construction does not require an interpolation or a tangent estimate at the 15 interior vertices.

## Transport through the actual deformation

The [original 3,168 smooth-surface position boxes](R939-the-certified-initial-native-shoulder-excludes-its-material-quarter-turn-for-every-terminal-cap-pose-and-free-bridge.md) were retained. At each nominal point the new horizontal coordinate is obtained by integrating $\cos(A+B t^2)$ on $0\le t\le1$ and multiplying by the original signed coordinate, where $B$ includes the squared transverse radius factor. The degree-16 expansion of $\exp(iBt^2)$ has integrated remainder at most $|B|^{17}/(17!\,35)$. The vertical speed is integrated over 1,024 panels on each native spline span with the midpoint remainder bounded by the interval second derivative. The same bound on the last partial panel applies at arbitrary heights. The global Lipschitz constant one of each spatial map transfers the original Euclidean enclosure radius to the transformed point. The operator uses the exact rationally reclosed controls of each body.

A neighbor search proposes short edges. Each accepted edge is independently checked with outward coordinate differences and a positive arcsine series with a geometric tail bound. Every predecessor equality on the integer graph is checked before the marked paths are accepted. There are respectively 293,454 and 293,494 eligible undirected edges. These calculations change the geometry under the old 3,168 position boxes and use new weights throughout. The table covers 192 initial marks and the terminal test compares 96 native marks from both halves. Marks 36 and 17 give independent lower bounds $.01421265$ and $.01414535$ on the two required errors.

Workflow 47549155794, job 145764610072 completed both bodies in 3.137 scientific seconds. Archive 15944294124 contains 448,209 bytes, SHA-256 `1ccf00de4891d821ad9ffe9e600e8d3a4cf9eb8f5e6d5b50cb29f39bcf0414bf`. It includes both transported vertex sets, the two full marked distance tables and the witnessed integer chains. Attempt 47549049315 stopped before its first vertex or graph calculation when its polynomial object rejected division by a Python integer. [Directed position and path calculation](../scripts/r939_price_the_marked_paths_on_both_contracted_initial_spindles_at_the_first_waist_advance_which_pays_the_diameter.py) · [Exact input pins](../computations/price_the_new_three_sixteenths_marked_shoulder_paths_on_both_nonlinearly_contracted_initial_spindles_20261205.json)
