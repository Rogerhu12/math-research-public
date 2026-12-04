# A common center support restricts the length of an upward mirror even after a quarter turn of the true polar cap

Let a physical mirror arc be parametrized by arclength from a shoulder towards a polar cap. In its vertical plane write the point as $(R,z)$, the unit tangent as $(\sin\theta,\cos\theta)$ and the outward normal as $(\cos\theta,-\sin\theta)$. Suppose $z_0>0$, $R_0>r>0$, $R>0$, height is nondecreasing and the support relative to the world origin satisfies
$$
 R\cos\theta-z\sin\theta\ge r .
$$
This support condition is one sufficient route to a global tube when combined with the strict principal-curvature bound. It is an additional geometric condition on the world.

Choose $p>0$ with $R_0-z_0p<r\sqrt{1+p^2}$. Every point of the arc then satisfies
$$
 R-R_0\le p(z-z_0),\qquad \theta\le\arctan p,
 \qquad L\le(\sqrt{1+p^2}+p)(z_1-z_0)-(R_1-R_0).                 \tag{1}
$$
Indeed, at any first upward crossing of $R-R_0-p(z-z_0)=0$, a nonnegative derivative requires $\theta\ge\arctan p$. For $\theta$ from $\arctan p$ to $\pi/2$, the support is decreasing because $R,z>0$. Its value at $\arctan p$ on that line equals $(R_0-z_0p)/\sqrt{1+p^2}<r$. The same argument at the initial point gives strict entry into the lower half-plane, so no crossing occurs. At points below the line the bound on $\theta$ follows from the same support inequality. Throughout $[-\pi/2,\arctan p]$ one has $1+\sin\theta\le (\sqrt{1+p^2}+p)\cos\theta$, with equality allowed at the inward horizontal endpoint $\theta=-\pi/2$. Integrating proves the length bound, including horizontal segments. The tangent value $p_*$ obtained from equality at $(R_0,z_0)$ follows by decreasing $p$ to $p_*$. Applying the same argument from any intermediate point gives further necessary constraints on the remaining part.

## The true quarter-turned hard disk at cut $.69$ and height $1.45$

Take the larger negative shoulder with $R=1.17$, $d=.37$, depth $.30$, and rotate the actual $S=.94,h=.47$ polar disk through $\pi/2$ in the world. At every common material mirror the true shoulder endpoint intervals from [the all-extrema calculation](../notes/2026-12-04-47389807244-the-complete-upward-meridian-lengths-of-the-true-larger-shoulder-exclude-the-original-polar-alignment-and-admit-quarter-rotated-pairs.md) apply. Only the following weaker rational bounds are needed. On the long axis $R_A>1.6206$, $z_A<.30001$ and $\theta_A>0$. On the short axis $R_B<.47372$, $z_B>.29555$. The spatial antipode on the long axis gives $D/10>.328$. Put $r=.328$.

For the short axis $p=.42$ satisfies $.47372-.29555p<.328\sqrt{1+p^2}$. The true cap lands at horizontal radius $.94E(.69\mid .47^2)>.617$ and height $1.45-.4418(1-\cos .69)<1.350$. For the radius bound one may use $E(a\mid h^2)\ge a\sqrt{1-h^2\sin^2a}$. Thus (1) gives the explicit bound
$$
 L_B<(\sqrt{1+.42^2}+.42)(1.350-.29555)-(.617-.47372)<1.445 .
$$

On the long axis the terminal radius is $.4418\sin(.69/.47)<.4418$ and the terminal height exceeds $1.050$. Its heading is $.69/.47-\pi/2>-.105$. Project the displacement on the fixed unit vector $w=(-.8,.6)$, whose heading is $-\arctan(4/3)$. This pays at least
$$
 w\cdot\Delta X>.8(1.6206-.4418)+.6(1.050-.30001)>1.392 .
$$
The angle from $w$ to the initial tangent is greater than $.92$ and that to the terminal tangent is greater than $.82$. A mirror fixed by a spatial reflection is a geodesic of the induced metric. A closed surface of reach at least $D/10$ has absolute normal curvature at most $1/r$, so its mirror has turning speed at most $1/r$. In initial and terminal arclength intervals of respective lengths $.92r$ and $.82r$, the angle loss in that projection costs at least $r(.92-\sin .92)$ and $r(.82-\sin .82)$. The intervals are disjoint since the chord already exceeds $1.392$. Consequently
$$
 L_A>1.392+.328\,[.92-\sin .92+.82-\sin .82]>1.460 .
$$
All numerical inequalities here follow, for example, from the alternating sine and cosine series up to degree ten, using their next terms for the remainder and $3.14159<\pi<3.14160$.

A rotational material metric with the two physical symmetry arches as its registered meridians gives both reference lengths the same value. If its relative quadratic-form error were $\epsilon$, the lengths would have ratio at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. The true bounds give $\epsilon>(1.460^2-1.445^2)/(1.460^2+1.445^2)>.0103$. Hence at this actual rotated disk and height no upward mirror pair with that registration, centered support at least $D/10$, and the required reach can fit the target metric at one part per million. This statement covers every possible set of curvature reversals and every angular extension with those properties. It leaves the general two-sided tube without a centered support condition open. The earlier constructed rotated arcs had negative short-axis support, so they lie outside this new exclusion.
