# Eight genuine material stations on the wider Enneper entropy surface retain the motion budget

**Proved for the initial surface and the prescribed trajectories.** Take the analytic closed level surface $S$ of the registered 34,000 centers with $R=U=1/2$ and entropy parameter $\varepsilon=1/10000$. Its reach exceeds $.435189$ and its diameter is below $4.28717$. There exist eight explicitly registered points $p_j\in S$ such that the following prescribed world trajectories start at those points and have endpoint material displacement modulo every rigid motion greater than $1.3047019>.3\operatorname{diam}S$. A realization of the subsequent trajectories by whole-surface isometric embeddings remains to be constructed. [Full positive entropy-slab proof](R940-the-entire-positive-entropy-slab-of-the-broadened-Enneper-reference-has-a-directed-gradient-lower-bound.md)

Write $q=43/40$, $u_j=-3/10+j\pi/4$, and
$$
 E(u)=(q\cos u-q^3\cos(3u)/3,\quad
        q\sin u+q^3\sin(3u)/3,\quad q^2\cos(2u)).
$$
For $0\le t\le .60$, prescribe $p_j+E(u_j+t)-E(u_j)$. This uses the co-rotating upper curve with no additional world rotation. The distinct fixed registration shifts are each shorter than $.000164$. For any $Q\in O(3)$ and any translation, replacing both unshifted endpoints by their respective registered endpoints changes the aligned difference at $j$ by $(I-Q)(p_j-E(u_j))$, of norm below $.000328$. The unshifted sup displacement is greater than $1.305029914$ by the two orientation branches. This proves the asserted lower bound for the registered material stations. [Unshifted orientation and chord proof](R940-two-orthogonal-alignment-branches-and-an-exact-all-time-chord-formula-shorten-the-required-Enneper-motion.md)

Each $p_j$ is the unique nearest point on this *same* analytic surface to the displayed binary world station in the reference archive. Its position lies within $2\cdot10^{-9}$ of that station. Here is a direct certificate. Write $c=b=1/2$, let $x$ be the stored world station and $v$ its stored trial mean. In the entropy dual,
$$
 Q_x(v)=b|v|^2+\varepsilon\log\sum_i
 \exp\big((2(x-bv)\cdot a_i-c|a_i|^2)/\varepsilon\big).
$$
Let $m_v$ be the corresponding weighted site mean. The Hessian of $Q_x$ is at least $2b I$ and $\nabla Q_x=2b(v-m_v)$. Strong convexity gives
$$
 0\le Q_x(v)-\min Q_x\le b|v-m_v|^2,\qquad
 |v-\arg\min Q_x|\le |v-m_v|.
$$
Hence the true level value lies between
$$
 l=(|x|^2-R^2-Q_x(v))/(2R),\qquad
 l+b|v-m_v|^2/(2R).
$$
The directional derivative along $(x-v)/|x-v|$ is at least $(|x-v|-|v-m_v|)/R$. Directed 128-bit ball arithmetic sums *all 34,000* exponentials at each of the eight stations. The level absolute value is below $10^{-9}$ and that directional derivative exceeds $.9$ in every case. The globally bounded Hessian has norm at most $2$, so the two points at distances $\pm2\cdot10^{-9}$ along that line have opposite level signs. The reach bound guarantees uniqueness of the nearest point. The same computation encloses the native trigonometric coordinates at exact material angle $u_j$ and proves $|p_j-E(u_j)|<.000164$ including the projection allowance.

The independent 5,008-station physical field used **47780029470 / 146496477991**. Its full sample had peak curvature $2.088933$, opposite-center margin at roundoff for $r=.435$, and an inward-ball diameter price $4.283613$. The analytic surface itself is independent of these sample prices. Artifact **16041623150**, 3,345,504 bytes, SHA-256 **08eff1094150d139a3e0d71d3f61715cb69f9ee54de73a12ad95039fe02ccd81**, includes all material stations, six-jets, trial dual means and finite sites. The registration verifier was **47781579017 / 146501568692**, artifact **16042982461**, 1,158 bytes, SHA-256 **1cc807b1b73d4729e0e304aee9da180206c7e9cbb6a026061fc90aeff3d35f61**. The surface is preserved exactly at the initial time. An arbitrary later ambient deformation may change its metric and curvature.

[Wider reference configuration](../computations/r940-q1075-whole-variable-shape-reference-entropy-1e-4-20261207.json) · [Directed material registration kernel](../scripts/r940_certify_the_eight_registered_marker_feet_on_the_wider_analytic_Enneper_reference_without_moving_the_initial_surface.py) · [Registration configuration](../computations/r940-eight-true-wider-entropy-marker-feet-20261207.json)

## Two whole-surface continuations at the registered marks

The run [47781742068](https://github.com/Rogerhu12/math-research-public/actions/runs/47781742068) varied the entire initial embedding. At each initial shape it eliminated the velocity and acceleration subject to the eight material trajectories, then took a spatial step priced on the resulting Gram derivatives, focal curvatures and signed balls. On 5,008 independent world stations seven accepted initial-shape steps reduced the peak second-time Gram derivative from 81.78 to 68.11. The peak first derivative changed from 4.602 to 4.585. At $t=.05$ the actual relative Gram error changed from .2522 to .2471 and the peak absolute curvature from 6.15 to 5.78. The final sampled initial curvature and inward-ball diameter were 2.28591 and 4.31731. The global initial tube above concerns the unaltered analytic reference. The two reduced-objective directional derivatives and their finite differences are in the saved fields. Artifact **16042187531**, 7,290,827 bytes, SHA-256 **68f1e8fdee2c1e12bc330ee0dc19b12a76dfafa1dc0d8ac29736ccb667e7fbd7**. [Initial-shape configuration](../computations/r940-wider-enneper-true-initial-and-outer-shape-with-two-projected-velocity-orders-20261207.json)

The independent run [47782395802](https://github.com/Rogerhu12/math-research-public/actions/runs/47782395802) held the original analytic initial metric fixed, integrated new velocities at each step and released the diameter after the initial time. Five accepted steps reached $t=.016301875366875$. The true endpoint and midpoint of each accepted step were sampled against all focal constraints and the two signed normal-center clouds with radius .429. The last endpoint had peak absolute curvature 2.328002, minimum signed-ball margin within $6\times10^{-16}$ of zero, and eight-marker error below $1.1\times10^{-13}$. Its relative Gram error against the initial metric had maximum .0873743 and RMS .0206033. Seven trials were rejected, including a subsequent trial with signed-ball penetration above $2\times10^{-6}$. The Gram error already exceeds the prescribed tolerance on the accepted portion. Neither integration establishes a common-metric movie. Artifact **16043395770**, 1,422,330 bytes, SHA-256 **e065c061943939475bd4f1662fdee7e08377b05b8263027373a7d6787c6d786e**. [Velocity-flow configuration](../computations/r940-fixed-wide-entropy-metric-geometry-guarded-true-marker-flow-20261207.json)
