# A chiral unit-speed waist with one explicit quarter-phase panel

Keep the [previous two-curvature oval](R940-the-short-axis-geodesic-of-a-large-oval-forces-horizontal-detours-and-excludes-every-mirror-axis-fold-on-the-first-inverse-polar-metric.md) and add a physical tangent-angle perturbation
$$
 .025\,256e^4(1-e)^4,\qquad e=\min(1,\max(0,((u\bmod\pi)-.05)/.30)).
$$
It is zero outside one strong subarc of each half-period. The tangent still reverses after $\pi$, so its centred unit-speed primitive $\Gamma$ closes exactly. Its curvature remains positive. Indeed the maximal absolute derivative of $256e^4(1-e)^4$ is $16(6/7)^3/\sqrt7$, obtained by maximizing $16v(1-v^2)^3$, $v=|1-2e|$. The new curvature is less than $3.12$ and remains exactly $.25$ on the original open arc of length $>2.17759$. The centres of the two long weak arcs constrain any putative reflection of this strictly convex centrally symmetric oval to the original two reflection axes in the arclength parameter. Neither reflection preserves the one-sided perturbation of the intervening strong curvature. The smallness of this waist perturbation imposes no bound on transverse cap bending.

The change in each centred horizontal radius vector has magnitude at most $.30(.025)/2=.00375$. For every starting $u$, the centred radius vector is minus half the primitive of the tangent over $[u,u+\pi]$, and the perturbation occupies only $.30$ of that interval. Hence the long and short material half-chords at $u=0,\pi/2$ differ in length by more than $1.35393-.49637-.0075>.85$. The two opposite material pairs give this lower bound against every orthogonal registration and translation under quarter-phase motion.

## Sufficient installation on a closed carrier

Suppose an upper and reflected lower cap form a closed, embedded, centrally half-turn-symmetric carrier with this waist, vertical cylinder half-height $1/40$, and intrinsic circle of isometries acting by arclength translation on the waist. Suppose its diameter is at most $2.8$ and it satisfies the centred whole-sphere focal and inner radial-support tests for $r=.28$. Then there is an explicit modification yielding the required simultaneous positive unmarked motion, marked motion $>.85>.3D$, and reach at least $.28$ throughout the quarter-phase interval. This is an application of the earlier moving-panel construction to the actual non-mirror waist.

Take $u_0=\pi/2-1$, $w=1/256$, $\alpha=2^{-22}$, and cut an inward normal graph with depth $\eta=\alpha(1-((u-u_0)^2+z^2)/w^2)_+^4$ on the material disk in the cylinder. The whole swept disk $u_0\le u_0+t\pi/2\le\pi-1$ with its width $w$ stays within the true radius-four arc, and its vertical extent stays inside the cylinder. On this disk translate the dent with the ambient rotation through $t\pi/8$ about that circle's axis. On the complement apply the intrinsic circle action. Both definitions coincide on the literal cylindrical collar of the cut. More precisely, take a slightly larger open cut disk on which the zero extension of $\eta$ is used. The material metric equals the original one off the disk and the initial dented induced metric on it. The resulting $C^2$ embeddings have this same fixed metric for every time.

Here are the local geometric checks needed to retain the original whole-sphere tests. For the original convex curve its support is $>1/3.12$: in normal angle the support of an antipodal chord equals half the integral of the radius of curvature times the positive sine kernel on a half-turn. The cylinder graph on the swept disk has $g\succeq(1-\alpha/4)^2 I$, $|D\eta|\le8\alpha/w$ and $\|D^2\eta\|\le56\alpha/w^2$. Its two absolute principal curvatures are bounded by
$$
 \frac{1/4+56\alpha/w^2+4\alpha/w}{(1-\alpha/4)^2}<1.13.
$$
The outward normal varies by at most $8\alpha/[w(1-\alpha/4)]$ from the undented normal. The horizontal points on the cylinder have radius at most $1.4$ by central half-turn; the disk has $|z|\le w$. Throughout the patch the support is therefore larger than $1/3.12-\alpha-(1.4+w)8\alpha/[w(1-\alpha/4)]>.31$. Outside the patch the assumed carrier tests apply unchanged. The dent lies inside the original solid: its short inward normals were embedded up to $.28$. The new diameter is at most that of the original solid, equal to the diameter of its boundary. The radial offset theorem gives the same full reach bound.

The marked witnesses at $0,\pi/2,\pi,3\pi/2$ stay outside the material cut. For unmarked motion compare the centred polar moment of the enclosed solid at the two endpoint phases. Its original horizontal centroid is zero, and reflection in the waist plane gives zero vertical centroid. Each removed shell has volume
$$
 v=\pi w^2(\alpha/5-\alpha^2/72)>0.
$$
Indeed the cylindrical inward Jacobian is $1-q/4$ at depth $q$. The removed shell's horizontal centre is $C+\bar R n(u)$, where $C$ is the radius-four circle centre, $\bar R\ge(4-\alpha)\cos(w/4)>3.99$, and its vertical centre is zero. In the symmetric seed coordinates $n(\pi/2)=(0,1)$, $|C_x|\le.00375$ and $-C_y>3.499$. These follow from the unchanged weak-arc tangents and the bound on the changed primitive. With $u_1=\pi-1$, one has
$$
 C\cdot(n(u_0)-n(u_1))\ge
 3.499[\cos((\pi/2-1)/4)-\cos(1/4)]-
 .00375[\sin(1/4)+\sin((\pi/2-1)/4)]>.071 .
$$
Consequently the squared distances of the two removed centres differ by $>.56$. If the original volume is $V$, the two remaining central moments differ in absolute value by $>.56 Vv/(V-v)$: the removed shell's moment about its own centre is constant under the rigid motion. Congruent unoriented boundary sets enclose congruent bounded solids, so this difference excludes every rigid registration. Compactness of possible rotations and bounded minimizing translations gives $\delta_E>0$ at the same quarter phase.

## Actual complete spatial fields

A first full trial uses the above true chiral waist, the [inverse reference cap](R940-an-inverse-designed-polar-height-mode-and-both-horizontal-components-close-on-a-free-cylindrical-waist-with-a-directed-whole-tube.md), physical rotation of its intermediate elliptic sections by $.95\sin^2(\pi x^2)$, and a polar drop of $.51(1-x^2)^3$. A $C^2$ Cartesian displacement basis permits both sine and cosine components of all allowed half-turn frequencies and holds the two waist jets. The [initial solve](../scripts/r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths.py) accepted seven true position steps. On its independent $8064$ points the fixed original comparison metric had relative spectral defect $5.85731$. The two focal pencils and inner support failed. Run `48399521676`, job `148645045452`, artifact `16332027904`, SHA-256 `2d8bd5cbae1ae6d53c11f4548684a12b9a25abc305f6180253ac66816d9966ee`.

The [next physical solve](../scripts/r940_continue_the_actual_chiral_world_with_a_free_rotational_metric_and_true_generalized_curvature.py) restored that saved field and took 42 further true steps with an enlarged spatial basis, a complete rotationally averaged target and actual generalized principal curvatures. Its own independent $9108$ points give relative Gram defect $.3911041$, RMS $.115173$, and canonical short-meridian horizontal length $.817979$ against the waist half-chord $.495463$. This is a genuine spatial detour on the indicated comparison curve. The same check gives $r\max|\kappa|=2.17076$, minimum offset support $-.042202$, and centred point-diameter bound $2.90311$. The geometry premises of the installation theorem are still open on this body. Run `48400244966`, job `148647647061`, artifact `16333024704`, SHA-256 `d8529be961ebf5e8db771a22c363c50576f36288ecf684627f91744cbf6a75d3`. No proof of a nonlinear fixed metric or of frozen refinement follows from these samples.

## Curvature of the actual comparison tensor and the next 44 positions

For the rotational average in a cap coordinate $t$, put $a=\langle X_t^2\rangle$, $b=\langle X_t\cdot X_u\rangle$, $c=\langle X_u^2\rangle$, $E=a-b^2/c$. Completing the square in the angular coordinate gives
$$
 K=-\frac{c''-(c')^2/(2c)-c'E'/(2E)}{2cE}.
$$
Periodicity gives $c''=2\langle |X_{tu}|^2-X_{tt}\cdot X_{uu}\rangle$ and $b'=\langle X_{tt}\cdot X_u\rangle$. Thus this curvature and its physical derivatives can be evaluated from the same position fields and their two derivatives. The full weak-arc test uses the true radial variation of $\sqrt c$ and the actual meridian element $\sqrt E\,dt$.

The next [joint metric and physical source](../scripts/r940_advance_the_chiral_cap_with_the_exact_rotational_curvature_and_angular_waist_flux.py) continued that 49th world and accepted 44 further positions. On $11781$ independent sites the 93rd cap has relative Gram peak $.285413$, RMS $.092583$, short horizontal path $.978431$, minimum offset support $.0252456$, and centred diameter sample bound $2.823805$. Its independent $r\max|\kappa|=1.313314$ and the angular flux comparison excess $.027002$ remain positive defects; the corresponding training prices were $1.008789$ and $-.098622$. The signed target curvature range on the independent radial grid was $r^2K\in[-.320812,.314725]$. These are finite-grid quantities. Run `48400975858`, job `148650276653`, artifact `16332044228`, SHA-256 `afe2f1f9b605c25aa3e8b83c4d3f1e8c5c72ea4cd582a85ee8e2b7c51daf27f8`.
