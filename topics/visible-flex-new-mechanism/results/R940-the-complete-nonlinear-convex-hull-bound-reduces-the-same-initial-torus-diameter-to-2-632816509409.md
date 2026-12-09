# The same initial torus has diameter at most 2.632816509409

Let $K$ be the complete original support surface. Its directed diameter bound is $A=2.634864521179$. The wider initial carrier before applying the five-step physical change is contained in $\operatorname{conv}K$ by its defining positive anchor combinations. The later moving physical terms vanish at the initial time. The relevant map $R$ is the actual sum of 29 active, nonnegative initial $\tanh$ strains. Its symmetric Jacobian lies between zero and the identity. Its vector Hessian operator norm is bounded on the entire convex hull by
$$
 H=\frac{4}{3\sqrt3}\sum_i\frac{c_i}{h_i}<.021711791613081,
$$
using the actual coefficients, $\|n_i\|\le1$ and the maximum of $|\tanh''|$.

The new computation evaluates $R$ on the complete parametrized surface $K$. To bound the transformed parametrization, let $H_i$ bound the original pure second derivative in material coordinate $i$. A centered secant of half-width $s$ gives $|F_i|\le A/(2s)+H_i s/2$, hence $|F_i|^2\le A H_i$. The transformed pure second derivative is at most $H_i(1+HA)$. Directed values and these interpolation bounds cover all pairs of original patches, including their interiors. The eight dyadic levels from 64 through 8,192 processed 9,953,982 patch pairs and used 27,136 directed world nodes. They give
$$
 d=\operatorname{diam}R(K)<2.63269939304342.
$$

For arbitrary barycenters $x,y\in\operatorname{conv}K$, use independent $K$-valued random points with those respective means. The sum of their variances is at most $A^2-|x-y|^2$. Since $R$ is nonexpanding, it is at most $A^2-z^2$ for $z=|R(x)-R(y)|$. The Taylor remainders between each $R$-image of a barycenter and the corresponding mean of the $R$-images are bounded by half the Hessian norm times that variance. The two resulting means belong to $\operatorname{conv}R(K)$, which has diameter $d$. Thus
$$
 z+\tfrac12 H z^2\le d+\tfrac12 H A^2,\qquad
 z\le\frac{2d+HA^2}{1+\sqrt{1+2Hd+H^2A^2}}.
$$
Interval evaluation gives a complete hull upper bound less than $2.63281650940837$. In particular the same actual initial surface satisfies
$$
 2.63131654209005<D_0\le2.632816509409,\qquad D_0/10\le.2632816509409.
$$
The existing 54-time second inspection of the four-step broad world at this sufficient radius has normalized focal and ordered-ball maxima $.99977955$ and $.99838356$. This corrects the radius used for that particular finite inspection. Its rise in common metric error on that inspection remains. Continuous reach still requires bounds between material points and between times. [Complete transformed support and interval hull calculation](../scripts/r940_control_the_complete_convex_hull_after_the_actual_five_nonlinear_initial_strains_by_a_directed_surface_diameter_and_the_second_order_jensen_loss.py) · [Run 48237231287](https://github.com/Rogerhu12/math-research-public/actions/runs/48237231287), job 148075214130, artifact 16253571018, SHA-256 `24f0636f55f128436046a349d310c9c0b428f335b40d948ab9ecad43ffada828`.
