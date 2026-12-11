# R2010. A three-orbit test of the entire quarter turn with no equatorial mirror

**Proved.** Two convex minimizations in the plane give a lower bound over all rigid motions. Each optimum can be witnessed by at most three material quarter-turn orbits. Two end cases yield the **exact** maximum-norm registration error. The test can use all latitudes, including designs with different upper and lower hemispheres. It does not require planarity of the waist, a radial first form or an unmarked image motion.

## Quarter orbits with arbitrary heights

Take a compact family of actual ordered material quadruples. Each has positions
$$
       (P,z),\quad (Q,w),\quad (-P,z),\quad (-Q,w)
$$
in one common frame with $P,Q\in\mathbb R^2$. Each target is the next position in cyclic order. Repetitions are allowed, so fixed axial poles count too. Suppose $\Delta=\det(P,Q)\ge0$ for every selected orbit. For the full sphere this sign follows, for example, from the two vertical material mirrors of [R1409](R1409-the-exact-whole-surface-material-quarter-turn.md) by its quadrant argument, independently of its third mirror. Define
$$
 u=(z+w)/2,\qquad h=z-w,\qquad
 d^2=|P|^2+|Q|^2-2\Delta+h^2 .
$$
All quantities can depend on the orbit. $d$ is the error on **each** of the four labels when using the spatial quarter turn $R$ about the vertical axis with no translation.

For any orthogonal $A$ and translation $b$ put $t=A_{33}$, $\mu=1-t$. Center both lists on their common mean $(0,0,u)$. The mean squared error of the four labels is
$$
 |b+u(A-I)e_3|^2+|P|^2+|Q|^2-(A_{21}-A_{12})\Delta+\tfrac12(1+t)h^2 .
$$
Indeed the two opposite pairs cancel all horizontal-vertical cross terms, and the centered vertical target is the negative of the centered vertical source. As in [R1364](R1364-exact-six-mark-displacement-of-a-mixed-spatial-waist.md), the horizontal block has singular values $1,|t|$. Its contraction with the plane quarter turn is at most $1+|t|$. For $\mu>0$ project $-b$ onto $(A-I)e_3$, writing that projection as $c(A-I)e_3$. The multiplier $c$ is common to all orbits. Dropping the remaining squared translation and clipping $c$ to the interval $I$ of the minimum and maximum of the $u$ values can only decrease the bound.

## Two convex problems

For each orbit form
$$
 \begin{array}{ll}
 f_+=d^2+\mu(\Delta-h^2/2)+2\mu(u-c)^2,&0\le\mu\le1,\\
 f_-=d^2+2\Delta-\mu(\Delta+h^2/2)+2\mu(u-c)^2,&1\le\mu\le2 .
 \end{array}
$$
The two branches distinguish the sign of the vertical cosine, **not** the determinant of the rigid alignment. For each branch let $B_\pm$ be the minimum over $\mu$ in the specified interval and $c\in I$ of the maximum of the displayed function over the selected orbits. Then the squared maximum-norm material discrepancy modulo all of $\mathrm E(3)$ is at least
$$
                         \min(B_+,B_-).
$$
This holds already on the selected set, since the largest squared error dominates every orbit mean. For $\mu=0$ the dropped translation is simply $|b|^2$. Substitution $v=\mu c$ makes each branch jointly convex, since $2\mu(u-c)^2=2\mu u^2-4uv+2v^2/\mu$. At $\mu=0$ use $v=0$ and the continuous value on the wedge $v\in\mu I$.

For any branch write $a_i+\mu b_i$ for the non-square part of orbit $i$. With weights $\lambda_i$ summing to one on **at most three** selected orbits there is the formula
$$
 B_\pm=\max_\lambda\left[
 \sum_i\lambda_i a_i+\min_{\mu\ \mathrm{in\ branch}}
 \mu\left(\sum_i\lambda_i b_i+2\operatorname{Var}_\lambda u\right)\right].
$$
In particular each proposed set of weights gives a lower certificate, by averaging and then minimizing the common translation, which puts $c$ at the weighted mean. The inner minimum only needs the two endpoints.

To see attainment with three orbits, first consider an optimizer with $\mu>0$. In $(\mu,v)$ the convex hull of the active gradients contains a vector having nonnegative product with every feasible direction of the wedge at this point. Otherwise strict separation of that compact hull from the closed cone of these supporting vectors gives a feasible descent direction for all active functions. Compactness of the orbit family and continuity of the gradients imply strict descent of the maximum: a sequence of maximizing orbits at positive steps tending to zero has limit points among the active orbits, and their directional quotients are bounded above by the largest active directional derivative in the limit. The wedge has linear constraints, so any direction of its tangent cone is feasible for small steps. A convex combination of at most three gradients suffices in the plane by eliminating affine dependencies. Their weighted objective is convex and attains its minimum at the same point. Since they were active, this proves the formula in this case.

At a minimizer with $\mu=0$, take any fixed $c\in I$. The right derivative of the maximum along $v=\mu c$ is
$$
      \max_{i:\ a_i=\max a}\{b_i+2(u_i-c)^2\}\ge0 .
$$
The same compactness argument gives this derivative. Minimize that one-dimensional convex maximum over $c$. At most two active derivatives give a combination supporting its minimum on the interval. For their weights $\sum_i\lambda_i b_i+2\operatorname{Var}_\lambda u\ge0$. Both intercepts equal $\max a$, giving attainment at zero.

If the lesser branch minimum is realized at $\mu=0$, the rotation $R$ attains the bound. If it is realized at $\mu=2$, compose $R$ with the height reflection $z\mapsto 2c-z$ at the minimizing $c$. Its four squared errors are identical on each orbit and equal $f_-$ there. These are exact registrations on the set used in the calculation, including a whole sphere if all its labels were used.

## A direct one-orbit screen with fixed poles

For two additional fixed labels whose difference is $2a e_3$, $a>0$, some squared error is at least $2a^2\mu$ by subtraction. For $0\le\mu\le1$ the orbit bound is at least $d^2-\mu(h^2/2-\Delta)_+$. For $\mu\ge1$ use the poles alone. This proves the convenient lower bound
$$
 M^2\ \ge\
 \min\left(2a^2,\ \frac{d^2}{1+(h^2/2-\Delta)_+/(2a^2)}\right).
$$
Any number of such screens can be maximized before applying the three-orbit test. In particular if an orbit of maximal $d$ satisfies $\Delta\ge h^2/2$ and $d^2\le2a^2$, then $M=\max d$ even when the polar midpoint does not have the height of that orbit. This extends the alternating four-mark calculation to noncardinal labels and nonplanar, asymmetric hemispheres. A full diameter bound on the same image remains necessary for normalization.
