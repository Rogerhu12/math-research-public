# Free finite polar disks through two slope drops on the fixed sphere

The [polar disk theorem](../results/R1616-free-polar-disks-with-a-certified-curvature-budget.md) supplies the complete two new isometric caps on the actual R1594 sphere. Each family keeps the full terminal pole-separation increase $4.71$. Closing the two developed annuli at the material waist remains a separate condition. A stopping event is recorded at its actual radius and never used as a waist match.

## Cartesian polar data

[free_cartesian_polar_disk.py](../scripts/r1511-explicit-outer/free_cartesian_polar_disk.py) first studied independent Cartesian Cauchy data on $y=0$ for $A=II_{xx}$ and $B=II_{xy}$. The six coefficients perturb their first three derivatives, retaining the prescribed finite principal curvatures at the origin. The two finite paired inputs specify lower/upper axis ratios $(1.20,1/1.17)$ and $(1.115,1/1.085)$. The four fits used up to twelve evaluations each. For each pair, spatial degrees 20 and 28 used 12 and 18 propagated angular modes, respectively, 56 and 80 angular nodes, and three and five time slices. Both halves were integrated independently from their own actual polar positions and frames. Differentiation of the developed Cartesian positions supplies the sampled metric and curvatures at the attained stations.

Of the 32 half developments, eight at zero time reached the waist (two pairs, two resolutions, two halves). All 24 positive-time developments met a curvature or denominator guard. In the finer terminal audit the original-pole-value pair ended at $r=1.56447,1.58266$; the changed-pole-value pair ended at $r=3.01275,3.13751$, after penetrating the second slope drop. Their actual whole-cap Gram diagnostics were below $1.9\,10^{-13}$. The data from this Cartesian line and the complex initial lines of R1616 are independently prescribed physical fields. [Source and original fields](https://github.com/Rogerhu12/math-research-public/actions/runs/48594204048/artifacts/16427394484).

## Convergent complex data and exact transfer over the first cone

[complex_goursat_polar_disk.py](../scripts/r1511-explicit-outer/complex_goursat_polar_disk.py) constructs the homogeneous coefficients of the exact two-variable series in the theorem. At phase $h\in[0,1]$ each terminal axis ratio $\lambda$ is raised to $h$, and the three complex coefficients of $w,w^2,w^3$ are multiplied by $h$. The mass of their weighted absolute values is strictly below $.0195$ for all six fitted disks. This places every intermediate input in the same proven finite disk and tube budget. The terminal lower constant terms are real and nonzero; each of the six fitted linear coefficients is nonzero. The upper material phase is $h\pi/5$. The material pole chord prescription is
$$
 d(h)=d_0+4.71h^3-.03901h^2(1-h).
$$
Its deviation below $d_0$ is less than $.006$, and R1599's lower bound $d_0>2(.16875+.297(2.9561-1.25)+1.45)>4.25$ leaves $d(h)>4.24$. The numeric shooting value of $d_0$ is $5.492192501013241$.

The fitting objective includes the entire first cone, with $r_0=1.25$, $r_1=3.2061-.25$ and $p=r_s$ constant positive. At its entry label $q_0$ put $u=m/n$ and $a=u/\sqrt{1+u^2}$, using the true circumferential and mixed second forms. The flat Gauss and Codazzi equations give $u_t-u u_q=-p(u^3+u)$ with $dt=dr/(rp)$. Hence $u/\sqrt{1+u^2}=r_0a/r$ along a ruling and
$$
 q=q_0+\{\arcsin(r_0a/r)-\arcsin a\}/p,\quad
 J=\frac{\partial q}{\partial q_0},\quad
 n=\frac{r_0n_0}{rJ}\frac{\sqrt{1-(r_0a/r)^2}}{\sqrt{1-a^2}}.
$$
The last formula follows by integrating $(rnJ)_r=nJu^2$ along that ruling. A trial with a nonmonotone material map incurs a penalty. On the small nonlinear fitting grid the curved material intervals use a regularized denominator. The independent physical integrations use the actual unregularized Gauss quotient up to their positive-$n$ and curvature guard, directly developing the frame and position on every interval including the cones. The code's denominator safety floor $.008$ is below its $.020$ stopping value; the full-grid integration reports the first guard and samples the actual Cartesian fields through that station. This distinction matters near an asymptotic material latitude.

The six terminal fits each consumed fourteen function evaluations. Each of three pairs was run at degrees 24/40, 12/20 angular modes, 56/88 angular points and 3/5 times for the independent physical development. All twelve zero-time half developments reached $r_W=5.71714837$. On the finer grid their registered waist positions differed by at most $4.45\,10^{-9}$, their conormals by $2.93\,10^{-7}$ and their pole-distance difference by $6.4\,10^{-14}$. All 36 positive-time half developments met their stated guard. The table gives **terminal** values on the finer grid, in lower/upper order.

| Finite axis ratios | Final material radii reached | Peak normalized Cartesian Gram errors | Sampled peak Cartesian curvature | First sampled radii with fitted principal curvature above $10/11.386$ |
|---|---:|---:|---:|---:|
| $1.20,\ 1/1.17$ | 1.36170 / 1.60919 | .0001854 / .0002890 | 1.86575 / 1.42868 | 1.123 / 1.164 |
| $1.115,\ 1/1.085$ | 3.49239 / 4.71073 | .0002231 / .0001264 | 1.00335 / 2.79825 | 1.205 / 4.52886 |
| $1.065,\ 1/1.052$ | 4.96761 / 4.92282 | .0003396 / .0002968 | 2.80027 / 2.79993 | 4.81394 / 4.82051 |

On the last pair both independently developed halves traversed both slope drops and both cones. Their obstruction in this search occurs on the final turn, still short of the material waist. Finite truncation and physical integration errors apply to these development diagnostics. The hard-cap bounds and the material and image witnesses for a possible completion follow from the convergent analytic construction. The full six control vectors, their independent cone-transfer audits, station fields and all 48 half developments remain in the [original source run and result archive](https://github.com/Rogerhu12/math-research-public/actions/runs/48595988625/artifacts/16429046819).

## A whole-circle position test before the waist

Fix a pair of pole-centered finite position rings $x_j,y_j$, at common material angles on a circle of radius at least $r$. Write $c_x,c_y$ for the two arithmetic means. Every exact remaining meridian between corresponding rings has length at most $2(S-s(r))$; a normalized meridian Gram error $\le10^{-6}$ multiplies this upper bound by at most $1.0000005$. Averaging these chords and allowing arbitrary rigid poses and translations of either cap gives the necessary condition
$$
 d(h)\le |c_x|+|c_y|+1.0000005\,2(S-s(r)).
$$
This test uses the fixed material labels, the two poles and true remaining path lengths. A stronger numerical diagnostic subtracts the minimal centered squared mismatch over the full orthogonal group from the squared remaining length before taking its square root.

The [finite-ring audit](../scripts/r1511-explicit-outer/registered_polar_ring_centers.py) reads the original two archives without recomputing a fit or spatial development. It represents each stored binary64 position as its exact dyadic rational and averages over the full finite set of angular nodes. It rounds each centroid norm upwards by integer square root, uses $S<6.941$ from R1608 and the same result's pole-chord bound $d_0>4.9984514$. For the lower bound on $s(r)$ it starts with $.774$ at $.75$ and integrates the lower bounds $1.043$, $1.012$ and $1$ for $ds/dr$ up to $2.9561$, $4.364$ and the selected radius. These follow from the corresponding slope lower bounds $.297$ and $.16$ in R1599. The tested radius is rounded down after subtracting $10^{-6}$. Thus the remaining length is bounded conservatively even when the two stored station radii differ in their last bits.

All 40 time-and-resolution cases returned. At the terminal material circle $r=2.9561$ the two finer complex-data rings violate the bound by more than $.20550$ (intermediate pair) and $.20709$ (mild pair), even after allowing one ppm in the meridian entry. At the next fixed join radius $3.4561$ the intermediate pair's excess exceeds $.98950$ on the finer grid. For the mild finer pair the stored world centers have norms below $1.186831$ and $1.187681$ at the numerical last-turn station $4.5694078687$; imposing those finite points on a circle of radius at least $4.569406$ would cost more than $2.86226$ of remaining length. The earlier Cartesian finite field with the changed pole values also fails by more than $.20211$ at $2.9561$ on its finer grid. The exact-number comparisons concern the stored spatial point registrations. The unvalidated numerical continuation does not establish that every exact extension of a convergent cap realizes those particular positions. These margins identify a position change required before fitting a terminal waist. [Complete original audit](https://github.com/Rogerhu12/math-research-public/actions/runs/48597505798/artifacts/16429648984).
