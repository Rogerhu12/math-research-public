# Thin active sets cannot arrest an entire closed motion at a fixed metric

**Proved.** Let $M$ be a compact smooth closed surface, $g$ a fixed positive $C^1$ metric and $F_t$ a continuous family in $C^2$ of immersions in Euclidean three-space indexed by a compact interval or a finite set. Put
$$
 E=\max_{t,x,\ g_x(u,u)=1}
           \left|\,|dF_t(x)u|^2-1\,\right|,\qquad 0<E<1.
$$
Suppose that at each time attaining this maximum the material points attaining it have **area zero**, with no condition on the union over time. Then there are arbitrarily small changes of the positions in $C_t C^2_x$, keeping the entire $g$ and the time set fixed, that strictly decrease $E$. The change can be linear in a small positive parameter and polynomial in time on an interval. One can preserve finite symmetries acting by smooth material isometries of $g$, time symmetries and ambient rigid motions if the corresponding action preserves the family. For general continuous time symmetries the symmetrized variation need only be continuous in time. Strict geometric margins persist.

This works for the full two-sided relative tensor norm, with no conformal constraint, no free tensor variation and no hypothesis on asymptotic lines. The crucial issue is whether a tensile load and a compressive load on different null sets can transfer a force where both eigenvalues are active. We give the argument also for nonrectifiable sets.

## Separation at one time

Fix a maximizing time and omit its subscript. Write $G=dF^t dF$. Consider the compact set of signed unit directions $(x,u,\epsilon)$ with $G(u,u)-1=\epsilon E$, $\epsilon=\pm1$. Seek a smooth vector-valued function $V$ such that on this entire set
$$
                   \epsilon\, dF(u)\cdot dV(u)<0.                  \tag{1}
$$
If there is none, the subspace of these derivatives is disjoint from the open negative cone in continuous functions. Separation and the representation of positive functionals give a probability on the signed directions annihilating all the derivatives. Integrate $u\otimes u$ against its positive-sign and negative-sign parts separately to obtain two positive semidefinite contravariant tensor measures $S_+,S_-$. Their total $g$-trace mass is one. Both are supported on a common material set of area zero by assumption.

Form ambient vector-valued currents of order zero
$$
       J_\pm^i=\partial_jF\,S_\pm^{ji},\qquad
                        \partial_i(J_+^i-J_-^i)=0 .                \tag{2}
$$
The divergence is distributional, tested by ambient vector functions. The measures incorporate their densities, so this formula uses ordinary coordinate derivatives. The identity extends to $C^1$ tests by approximation. Where only one sign is present, (2) gives its separate equilibrium. Consider next any point of the intersection of the supports.

## No transfer between the two signs

Near this point $G$ relative to $g$ has distinct eigenvalues, since both $1+E$ and $1-E$ occur there. The two $g$-unit eigenvectors $a,b$ for the larger and smaller eigenvalues can be taken $C^1$ locally. On the respective supports only the lines $a,b$ can contribute to $S_+,S_-$. The ambient lines spanned by $dF(a),dF(b)$ are orthogonal, by the generalized eigenvector equations. With $P$ the $C^1$ orthogonal projection onto the first line and $J=J_+-J_-$, one has $PJ=J_+$. Consequently the common distribution
$$
                 T=\operatorname{div}J_+=\operatorname{div}J_-
                            =(\partial_iP)J^i                       \tag{3}
$$
is a vector measure dominated locally by a constant times $|J_+|+|J_-|$.

Take $C^1$ coordinates $(x,y)$ on a small rectangle in which the first line field on the material surface is horizontal and the second vertical. Indeed one can use independent local first integrals for the two transverse $C^1$ vector fields, obtained from their flows. Push forward the currents by the coordinate differential and the divergence by the coordinate map itself. This change of variables needs just the $C^1$ test identity. In these coordinates
$$
           J_+=(A,0),\qquad J_-=(0,B),\qquad
                      T=\partial_x A=\partial_y B,                 \tag{4}
$$
where $A,B$ are ambient vector measures supported on area-null sets and the domination in (3) still holds on smaller rectangles.

We detail the measure argument. If a vector measure $A$ and $\partial_x A$ are locally finite measures on a rectangle, disintegrate both over $y$ relative to the projection of the sum of their total variations, working on a relatively compact open subrectangle. Testing against products and using a countable dense set of smooth compactly supported one-variable tests gives for almost every $y$
$$
                  (A_y)'=(\partial_x A)_y
$$
in the open horizontal interval. A one-dimensional distribution whose derivative is a measure is locally a function of bounded variation, as is seen by taking the indefinite integral and adding a constant. Thus $A_y$ is absolutely continuous in $x$. This also gives zero $|A|$-mass to every strip $x\in X$ of Lebesgue-null $X$. If $A$ is supported on an area-null set, its horizontal sections are null outside a Lebesgue-null set $Y_0$ of $y$ values. There both the conditional $A_y$ and its derivative vanish almost everywhere relative to the disintegrating measure. So $A$ and $\partial_x A$ are concentrated on $y\in Y_0$. The argument is local and applies on a countable exhaustion.

Applying the other direction to $B$ gives concentration of $T$ also on $x\in X_0$ for a Lebesgue-null set $X_0$. But $|A|$ gives zero mass to $x\in X_0$, and $|B|$ gives zero mass to $y\in Y_0$. The domination in (3) now forces $T=0$. This is the step that prevents a force at the intersection of two singular populations. Merely knowing that the two populations are mutually singular would not suffice for their derivatives.

Both currents therefore have zero divergence separately on the whole closed surface. Testing each with $F$ gives
$$
             0=\int_M G:S_\pm=(1\pm E)\int_M g:S_\pm .
$$
This contradicts the unit total trace mass, and proves (1).

## All times and an actual step

At each maximizing time a successful velocity stays strictly negative on the active signed directions at nearby times by compactness and continuity. At a time not attaining $E$ there are no active directions in a neighborhood. A finite partition of unity in time gives one continuous velocity family satisfying (1) uniformly on the global compact active set. In the finite case one can simply use the separate velocities. Uniform polynomial approximation of the finitely many time weights preserves strict negativity. Averaging the transformed velocities over a finite group preserves it too.

On a neighborhood of the active set the signed derivatives are bounded above by a strictly negative number. The compact complement has an initial strict gap to the maximum. Expanding the two signed squared norms at $F_t+sV_t$ with the uniform quadratic remainder $s^2|dV_t(u)|^2$ gives $E_{\rm new}\le E-cs$ for some $c>0$ and all sufficiently small $s>0$. Embedding openness is uniform over a compact family. For reach one may keep any strictly smaller tube radius by the two-point normal inequality, using uniform second-order Taylor control near the diagonal and compactness elsewhere. Diameter and the two rigid-alignment displacement tests are continuous under uniform changes of positions. Thus strict margins on these tests are retained.

In particular an unconstrained local minimum of positive error with all geometric inequalities slack would have to saturate an eigenvalue on a material set of **positive area at one time**. No estimate uniform as $E$ decreases is asserted. The possibility of leaving the geometric margins or developing an extended active set is still relevant for refinement.