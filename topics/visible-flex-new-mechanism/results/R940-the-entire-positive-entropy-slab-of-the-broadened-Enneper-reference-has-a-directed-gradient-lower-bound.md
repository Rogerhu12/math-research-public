# The whole positive entropy slab of the broadened Enneper reference has a directed gradient lower bound

For the original 34,000 floating-point centers of the $q=43/40$ broadened free cap and $R=1/2$, every point with $0\le F\le0.001044$ satisfies $|\nabla F|\ge0.935$. Entropic regularization at $\epsilon=10^{-4}$ gives a complete real analytic initial sphere with reach greater than $0.435189$ and diameter below $4.28717$. The regularization moves the original zero surface. The separate relative construction gives a smooth sphere retaining the exact analytic donor disk. Extending its motion with one common metric remains open. [Original world data](R940-broadening-the-physical-Enneper-cap-removes-the-detected-oblique-material-shortcuts-over-a-macroscopic-motion.md) · [Sphere preserving the entire hard disk](R940-the-entire-analytic-Enneper-disk-and-two-real-path-barriers-belong-to-one-certified-thick-initial-sphere.md)

### The exact slab

Write $H(x,\mu)=|x-b|^2+\tfrac12\sum_i\mu_i|a_i-b|^2$, where $\mu$ is a probability on the finite centers and $b=\sum_i\mu_i a_i$. The raw scalar is $F=(\min_\mu H-R^2)/(2R)$. The stored integer centers are rounded at scale $Q=6{,}553{,}600$. Checking the binary rational coordinates of the original input before rounding puts each true site within $1/Q$ of its integer representative. Each cube center uses an integer probability with denominator $M=65{,}536$ to bound $H$ above and an independently checked integer nearest-site dual to bound it below. The primal is inflated by the site error and the dual distance is decreased by the site error. Their gap gives one vector ball for $R\nabla F=x-b_*$. The inherited Hessian bound is $1/R$ for $F$.

The slab test compares the full cube value interval against $0$ and $.001044$. The alternative interval test bounds $|R\nabla F|\ge3{,}063{,}808/Q=.4675$ on the whole cube. The root is $[-4,4]^3$. Outside the root the distance to the convex hull of the sites exceeds $1-1/Q$, since the integer sites have all coordinates of modulus at most three. There $H\ge\operatorname{dist}(x,\operatorname{conv} A)^2>R^2+2R(.001044)$. The verifier visited $416{,}825$ cubes through depth eleven and left zero undecided. The last level excluded 2,057 cubes below the slab, excluded 130 above it and certified the gradient on 549. [Integer verifier](../scripts/r940_certify_the_strong_uniform_gradient_required_on_the_whole_positive_entropy_slab_of_the_broadened_Enneper_cap.cpp) · [Complete counts](https://github.com/Rogerhu12/math-research-public/actions/runs/47780411770)

### The analytic sphere

Use the same probabilities and physical units for the entropy,
$$
F_\epsilon(x)=\min_\mu\left\{\frac{H(x,\mu)-R^2}{2R}+\epsilon\sum_i\mu_i\log\mu_i\right\}.
$$
The minimizer has all coordinates positive and a positive definite Hessian on the tangent space of the simplex. It depends real analytically on $x$. At any fixed mean $b$, the remaining probability minimization gives a convex function of $b$ after removing $|b|^2/(4R)$. Consequently $b$ is a convex proximal map evaluated at $2x$. Its Jacobian is symmetric with eigenvalues in $[0,2]$, and $\nabla F_\epsilon=(x-b)/R$ has Lipschitz constant at most $1/R$.

Set $\delta=\epsilon\log 34000<.001044$. The entropy range gives $0\le F-F_\epsilon\le\delta$. For $h=F-F_\epsilon$ the gradient has Lipschitz constant at most $2/R$. Taylor bounds at $x\pm tv$ along a unit gradient direction give $2t|\nabla h(x)|\le\delta+(2/R)t^2$. Optimizing in $t$ yields $|\nabla h|\le\sqrt{2\delta/R}<\sqrt{.004176}$. All zeros of $(1-s)F+sF_\epsilon$ lie in the certified slab. Throughout that level homotopy the gradient norm exceeds $.935-\sqrt{.004176}>.870378$. The compact regular levels remain isotopic to the finite sphere. The integer finite sphere and the original floating sphere are themselves joined by the same site-error comparison in the slab verifier, which encloses the full value interval and a common gradient ball for both.

On the analytic zero set the global Taylor inequality gives
$$
|N_p\cdot(q-p)|\le\frac{|q-p|^2}{2R|\nabla F_\epsilon(p)|}.
$$
Thus the reach exceeds $.435189$. The complete sublevel lies inside $\operatorname{conv}(A)+\overline{B}_{\sqrt{R^2+2R\delta}}$, since $F_\epsilon\le0$ implies $F\le\delta$. Relative to the finite inside-ball diameter $\operatorname{diam}(A)+2R$, the increase is strictly below $.002088$. The directed upper bound for the finite centers with the coordinate error included is below $4.285081$.

Run $47780411770$, job $146497737167$, artifact $16040709487$ (485 bytes), SHA-256 `f9beec44e28578f35f70d777661431b1a1b76555a7ffd771581aef8153d66f48`. The source blob is `0866cdc2c4be100849e2ccdf9bf6d3e749841bd3` and the single input commit is `261de8141650a5d93aa91b69a6ac006b96156ac0`.
