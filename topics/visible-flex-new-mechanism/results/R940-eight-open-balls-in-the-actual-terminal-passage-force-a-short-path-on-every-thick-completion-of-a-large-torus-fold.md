# Eight actual position neighborhoods force a short terminal path on every thick completion

Consider the post-fold perimeter-normalized endpoint with $k=.63,c=.68,b/a=.12$ in the [complete large fold](R940-a-complete-large-fold-of-the-short-nonplanar-torus-changes-its-enclosed-volume-and-contracts-two-opposite-material-wings.md). Its two registered wings initially have chord $6.4$. No closed surface of reach at least $.64$ can realize a common $1$ ppm metric between such initial wings and terminal wings within $.0281$ of the two endpoint sites below if the terminal surface also meets all six intermediate balls of that same radius. The intermediate sites can belong to any material points of the surface.

Take the axis parameter $t=2\pi i/120$ and the original ellipse support **normal angle** $v=2\pi j/1048576$. The eight ordered pairs $(i,j)$ are
\[
(0,0),(3,137223),(7,255474),(14,299370),(46,299370),(53,255474),(57,137223),(60,0).
\]
The independent checker encloses every true world site, including the entire post-fold fibre perimeter factor. It integrates the ellipse normalization over 16384 angular intervals and each required folded circumference over 8192 intervals with outward Arb arithmetic. Parameter selection is separate from this verification.

If a closed surface has reach at least $r$ then any two of its points with chord $d<2r$ have intrinsic distance at most $2r\arcsin(d/(2r))$. For each consecutive pair the certified center distance plus $2(.0281)$ is below $1.28$. The sum of the seven arc bounds is below $6.398727$. A common relative metric error at most $10^{-6}$ would require the terminal intrinsic distance to be at least $6.4\sqrt{(1-10^{-6})/(1+10^{-6})}$, larger by more than $.0012674$. With exact terminal sites, a different six-site chain already bounds the same distance by $5.993590$, leaving more than $.406404$.

[Directed checker](../scripts/r940_certify_a_sparse_chain_of_actual_wing_passage_points_against_every_thick_fixed_metric_completion.py), source ff75f73f11838b287060c3bccbb4ab500932678f, [run 47963918468](https://github.com/Rogerhu12/math-research-public/actions/runs/47963918468), job 147132945944. Artifact 16125670457 has 861 bytes and SHA256 3403ea2fe0118833151db4f0d32bbcd120daeb38cff15da2c7395e2735ea0e95. It retains support-angle labels, directed world intervals, per-edge upper bounds and both summed witnesses.

## A material passage changed in all three world coordinates

A separate [physical shape fit](../scripts/r940_solve_a_transversely_varying_bend_and_open_the_actual_short_material_passages_between_opposite_torus_wings.py) uses variable bend curvature $q(x)+q(y)$, a changed convex fibre, and $y\mapsto y+h d\tanh^3(y/1.3)$. It fits actual marks, both longitudinal passages, and the worst sampled curvature and three ball conditions. After 97 full evaluations the finite objective fell from 7.02622 to 1.10164. On the held 144 by 192 endpoint the registered surface graph route was 7.38140. The two directions across 24 complete material meridians had discrete prices 6.50109. These graph prices are diagnostics. The changed endpoint area was 122.19389 against the initial 87.43104, its initial-referenced Gram interval was $[.183999,4.467833]$, the marked amplitude was 1.79470, maximum absolute curvature was 2.29360 and the opposed-ball margin at the target radius was $-.21030$. The independent coarser layout agreed in the maximum curvature to $7\cdot10^{-10}$. This input does not pass the full conditions.

[Run 47963419454](https://github.com/Rogerhu12/math-research-public/actions/runs/47963419454), job 147131265999, source 8ce50d6c4e4a7d4a6649851bdd00d6f3a8df552f. Artifact 16124865875 has 1,522,578 bytes and SHA256 c2ba4f6cbbced664d52b4c0296aac6db266dfc74481fd5b6bfe6580ace355e66.
