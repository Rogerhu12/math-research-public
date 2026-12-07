# A fixed relative smoothing of the complete Enneper sphere has computable physical two-jets

Use the actual $q=43/40$ source $A$, the complete signed scalar $f=f_A$ and $S=f^{-1}(0)$ from the continuous-source proof. This specifies one $C^4$ embedded initial sphere with the complete native hard disk, reach at least $.4299$ and diameter below $4.285080$. It also supplies the defining function for its free Cartesian graph jets. Neither the finite 34,000-site surface nor an eight-label entropy approximation defines this initial metric. The material metric throughout the required time interval remains to be realized. [Continuous source, full tube and topology](R940-the-entire-analytic-Enneper-disk-and-two-real-path-barriers-belong-to-one-certified-thick-initial-sphere.md)

## The physical surface

Write $\epsilon=2^{-100}$. Let $\phi$ be the radial kernel $c(1-|z|^2)^6_+$ of integral one on the unit ball in $\mathbb R^3$. Set $g(x)=\int f(x-\epsilon z)\phi(z)\,dz$. Globally $\operatorname{Lip}(\nabla f)\le2$, $|g-f|\le\epsilon^2$, $|\nabla g-\nabla f|\le2\epsilon$, and $\|\nabla^2g\|\le2$. The evenness of $\phi$ cancels the first derivative in the value estimate. Differentiating the compact kernel gives at least five continuous derivatives.

On the original zero set $|\nabla f|\ge.86$. For every $x\in S$ take the unique root $h(x)$ of $g(x+hN_x)=0$ in $[-2\epsilon^2,2\epsilon^2]$. The function has opposite endpoint signs and derivative above $.85$ on this interval. These roots form one sphere in the normal tube of the original one. The normals of this surface differ from the original normals by at most $5\epsilon$, using the gradient bounds at the corresponding zeros. Differentiation in an original unit tangent direction (almost everywhere in a $C^{1,1}$ chart) gives $|dh|<6\epsilon$. Here the original normal derivative has norm at most $1/.430$. The selected component is locally an ordinary regular zero of $g$.

Multiply $h$ by a cutoff $\chi$. It equals zero up to hard radius $q$, one from $q+10^{-9}$ onwards, and transitions on the middle half of the intervening analytic ring. Use the increasing degree-nine step with derivative $630t^4(1-t)^4$ in $t=(p-q-10^{-9}/4)/(10^{-9}/2)$, clipped to $[0,1]$. The integral of this derivative is one and its first three derivatives vanish at both ends. Use $\chi=1$ throughout the rest of the surface. The announced surface is
$$
 \Sigma=\{x+\chi(x)h(x)N_x:x\in S\}.
$$
The lower end and the actual disk $p\le q$ retain all their physical jets. Outside the transition, $\Sigma$ is either the analytic donor or the selected regular sheet of $g$. Near each transition endpoint both formulas are $C^4$ on their charts. The complete map is an embedded normal graph, onto one sphere.

Here are uniform geometric bounds with this cutoff. Relative to the initial metric its directional derivative is less than $10^{10}$ and its second derivative along unit geodesics is below $10^{21}$. Indeed the radial coordinate $p$ on this ring has $|dp|\le1$ and $|\operatorname{Hess}p|\le4$ from the conformal metric $(1+p^2)^2|dz|^2$. The resulting height has $|d(\chi h)|<7\epsilon$. All tangent lengths in the normal-graph map change by a factor in $[1-10\epsilon,1+10\epsilon]$, and the resulting normals differ by less than $10\epsilon$. The diameter increases by at most $4\epsilon^2$.

Off the transition the free sheet has principal curvature magnitude below $2/(.86-3\epsilon)<2.32559$, and the unmodified donor has curvature magnitude at most two. On the transition take any original unit speed geodesic $x(l)$ through the point. Its ambient acceleration has norm at most two. On the donor ring $|N'|\le2$ and $|N''|<100$. For the last bound the direct Cartesian formulas $N=(-2x,2y,1-x^2-y^2)/(1+x^2+y^2)$ have, in unit Euclidean parameter directions on $p\in[1,1.076]$, first and second derivative norms bounded respectively by $2$ and $20$. The unit surface geodesic has Euclidean parameter speed at most one and acceleration at most six by the conformal Christoffel formula. Write $Y=x+hN$. The actual free curvature bound there improves to $2/(1-3\epsilon)$ since $\nabla f=N$ on the entire ring. Thus $|N_Y\cdot Y''|\le 2(1+10\epsilon)^2/(1-3\epsilon)$, $N_Y\cdot N\ge1-5\epsilon$, and $Y''=x''+h''N+2h'N'+hN''$ with $x''$ parallel to $N$. These estimates give $\|Y''\|<2.001$. The interpolated acceleration is $(1-\chi)x''+\chi Y''+2\chi'(Y'-x')+\chi''(Y-x)$. Dividing its normal component by the squared new speed gives a curvature bound of $2.01$ over the transition.

For completeness the nonlocal chord test also survives on this *fixed* surface. For two new points a distance $d\ge .001$ apart, compare normals and positions with their original feet. Twice the absolute normal component of their chord is at most
$$
 (d+4\epsilon^2)^2/.430+20\epsilon d+8\epsilon^2<d^2/.4299.
$$
For $0<d<.001$, nearest projection to $S$ in this tube is Lipschitz with constant $.430/(.430-2\epsilon^2)$. The short-chord bound on $S$ gives the new intrinsic distance at most $(1+10\epsilon)2(.430)\arcsin(d/[2(.430-2\epsilon^2)])<1.000002d$. On a minimizing new geodesic twice the endpoint normal component is at most $2.32559(1.000002d)^2<d^2/.4299$. These are the global two-sided rolling inequalities, including point pairs on opposite patches. In particular the same surface has the specified reach and diameter. The original lower diameter $4.283659973144531$ loses at most $4\epsilon^2$.

## Cartesian derivative evaluation

On the whole free sheet the derivatives of $g$ are the actual derivatives of the following integrals, with the same kernel and physical source, for $|\alpha|\le2$:
$$
 D^\alpha g(x)=\epsilon^{-|\alpha|}\int f(x-\epsilon z)D^\alpha\phi(z)\,dz.
$$
At $g=0$ choose any Cartesian coordinate $d$ with largest $|g_d|$. For the two remaining orthonormal axes $i,j$, let $T_i=e_i-(g_i/g_d)e_d$. The physical graph derivatives are $X_i=T_i$ and $X_{ij}=-(T_i^\top D^2g\,T_j/g_d)e_d$. These local coordinates include the poles. On the transition the graph is given by the displayed explicit map: differentiate the scalar equation $g(X+hN)=0$ on the Enneper chart and multiply its height and derivatives by the fixed cutoff. This definition requires true derivatives of the fixed smoothing wherever a kernel crosses active sets.

There is an exact simplification on certified open mixed cells. Suppose an affinely independent set of actual inward centers lies on the nearest sphere at $y=2x-b$, its center of mass $b$ is in their relative interior, and every other admissible source is strictly further away. Let $c$ be their circumcenter in their affine span, $\Pi$ the orthogonal projection to its direction, and $m=\operatorname{rank}\Pi$. Then
$$
 b=c+2\Pi(x-c),\quad y=c+2(I-\Pi)(x-c),\quad
 \nabla f=(x-b)/R,\quad D^2f=(I-2\Pi)/R,\qquad R=1/2 .
$$
The primal probability and the dual $y$ attain the same value. If these inequalities hold on the entire convolution ball and its neighbourhood, then $\mathbb E z_i^2=1/17$ and exactly
$$g=f+\epsilon^2\operatorname{tr}(D^2f)/34,\qquad Dg=Df,\qquad D^2g=D^2f.$$
This evaluates the true smoothed graph, including the shifted zero, on cells with any number from one through four active affinely independent sites. A nominal nearest-simplex designation on a finite triangulation is insufficient. The integer competitor check includes the continuum donor via its proved barycentric sampling error, all 4,097 true obstacle centers and all 7,374 dyadic free sites. [All-center integer check](../scripts/r940_bound_every_admissible_competing_center_at_physical_mixed_cells_of_the_entire_analytic_Enneper_reference.cpp) · [Directed physical jet evaluation](../scripts/r940_recover_certified_world_jets_on_true_mixed_cells_of_a_fixed_relative_regularization_preserving_the_whole_Enneper_disk.py)
