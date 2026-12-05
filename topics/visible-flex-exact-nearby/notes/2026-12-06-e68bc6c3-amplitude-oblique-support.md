# Oblique support of the exact visible disk and the budget for an elevated complementary cap

**Proved, intermediate.** A sufficiently thin actual metric transition in [the exact flat shoulder](2026-12-06-e68bc6c3-amplitude-flat-shoulder.md) gives a complete disk-image Hausdorff distance $>.405$ under a quarter turn in its original length units. For any rotational-metric completion using the same spatial rotation, it suffices for the added cap to exceed the disk's support in $x-.4z$ by at most $.183$ when the completed diameter is at most $4.7$. Thus an elevated cap can extend farther in $x$. The alternative $.36$ cut has corresponding bounds $>.356$ and $.141$ for $x-.6z$. These are sufficient cap conditions; an actual gripped closed cap meeting them is still required.

Let $D_0$ denote the flat-shoulder disk, and temporarily let the thin transition width tend to zero as in its proof. Its limit is a convex height graph. On the original disk through $.45$ the Gaussian curvature is positive by the [pole proof](2026-12-06-e68bc6c3-amplitude-regular-pole.md). The [integer supplement](2026-12-06-e68bc6c3-amplitude-oblique-support.mjs) checks $K>.00306268$ on $.45\le r\le.60$, with the same period root and fully enclosed radial Taylor cells. The upward second form is positive at the pole and consequently positive throughout this connected positive-curvature region. The flat continuation has positive semidefinite second form, by the ruling formula, and matches the tangent planes at the limiting cut. The positive-$\epsilon$ transition has $K\ge0$ and positive angular normal curvature, so its shape is also positive semidefinite; its convex projected domain was proved for the whole disk. Positive semidefinite second form with $N_z>0$ means the Hessian of the graph height is positive semidefinite, hence the height is a convex function over this convex planar domain. This argument applies directly to the $.36$ alternative as well.

For $\lambda>0$, symmetry in $y$ and convexity imply $z(x,0)\le z(x,y)$. The segment from $(x,y)$ to $(x,-y)$ lies inside the projected domain. Thus the maximum of $x-\lambda z$ on the entire image is attained on the positive $x$ axis; likewise the $y-\lambda z$ maximum is on the positive $y$ axis. Along each axis the height slope is nondecreasing. At the terminal parallel its limiting meridian inclination has sine $(a+b)/\sqrt E$ on $x$ and $(a-b)/\sqrt E$ on $y$, in the notation $a=h', b=f'$ at the original cut $r_0$. The larger of the two inclinations is on $x$. If $\lambda<\cot\alpha_x$, both oblique linear functions are strictly increasing along their positive axes, so the terminal axis points supply their exact global supports. Reflection symmetry and this strict slope margin persist for small actual transition width.

Write $H_x,H_y$ for the ordinary horizontal supports and $z_x,z_y$ for the heights of those terminal extremities. Along each symmetry ray the material angular coordinate and the straight generator direction are radial. Consequently with $r_1=.83$ the limiting quantity is
$$
 z_x-z_y=2f+2(r_1-r_0)b .
$$
For the quarter turn about the vertical axis, using a unit direction with vertical component $-\lambda/\sqrt{1+\lambda^2}$, the complete-image support difference is
$$
 \Delta_\lambda=
 \frac{H_y-H_x+\lambda(z_x-z_y)}{\sqrt{1+\lambda^2}} .
$$
The period and horizontal support enclosures are the same as in the flat shoulder. Here are downward bounds (and upward/downward labels as specified) from the supplementary integer program.

|Cut $r_0$|$\lambda$|Lower $\cot\alpha_x$|Lower $z_x-z_y$|Lower unnormalized difference|Lower $\Delta_\lambda$|Extra $x-\lambda z$ allowed at $D=4.7$|
|---|---:|---:|---:|---:|---:|---:|
|$.60$|$.4$|$.44298581$|$.30225811$|$.43641052$|$.40519699$|$.18330777$|
|$.36$|$.6$|$.62919741$|$.27156479$|$.41580570$|$.35655045$|$.14175096$|

For the last column subtract $.235\sqrt{1+\lambda^2}$ from the unnormalized difference. Indeed the completed $y-\lambda z$ support is at least the disk value, and the completed $x-\lambda z$ support increases by at most the permitted amount. A difference of support functions in a unit direction is a lower bound on the Hausdorff distance for compact sets, directly from comparison of each point with a nearest point of the other set. The strict inequalities persist for fixed sufficiently small positive transition widths. They also persist for sufficiently small perturbations in the [fixed-width negative belt](2026-12-06-e68bc6c3-amplitude-negative-belt.md) because compact-set support is Lipschitz for uniform spatial convergence, even when that perturbed outer belt is no longer convex. The conclusion about a completion assumes the actual cap satisfies the stated oblique budget in the same placement and that the chosen phase rotates its unmarked image.
