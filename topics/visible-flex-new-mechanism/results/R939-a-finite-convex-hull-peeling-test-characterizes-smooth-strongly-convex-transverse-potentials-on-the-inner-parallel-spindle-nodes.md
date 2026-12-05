# A finite convex hull test for the existence of a transverse strongly convex potential

Let $p_i\in\mathbb R^3$ be distinct and let $N_i$ be prescribed unit vectors. In the normal tube application these are the actual points $p_i=X_i-rN_i$ of the inner parallel surface. The following three statements are equivalent.

1. Some smooth strongly convex proper $\Phi$ satisfies $N_i\cdot\nabla\Phi(p_i)>0$ at every node.
2. There are $f_i\in\mathbb R$ and $g_i\in\mathbb R^3$ satisfying $g_i\cdot N_i\ge1$ and
   $$
   f_j-f_i-g_i\cdot(p_j-p_i)\ge 1+\tfrac12 |p_j-p_i|^2\qquad(i\ne j).
   $$
3. Starting with all nodes, iteratively remove a node for which $p_i+[0,\infty)N_i$ does not meet the convex hull of the other remaining nodes. This removes all nodes. The removal order can be chosen arbitrarily among the eligible nodes.

A strongly convex solution has strictly positive transverse gradient and strictly positive tangent gaps at these finitely many distinct pairs. Scaling the function by a large positive constant gives (2). Conversely let
$$
q_i(p)=f_i+g_i\cdot(p-p_i)+\tfrac12|p-p_i|^2,
\qquad
\Phi_\lambda(p)=\lambda^{-1}\log\sum_i e^{\lambda q_i(p)}.
$$
The Hessian is the identity plus $\lambda$ times the positive semidefinite weighted covariance of $g_i-p_i$. The function is proper and strongly convex. At $p_i$, the $i$th quadratic exceeds all other quadratics by at least 1. With $D=\max_{ij}|g_i-p_i-g_j+p_j|$, the resulting gradient error is at most $(n-1)D e^{-\lambda}$. A sufficiently large finite $\lambda$ gives (1).

If (2) is infeasible, Farkas's lemma supplies nonnegative multipliers $a_{ij}$ and $b_i$, satisfying
$$
\sum_j a_{ij}=\sum_j a_{ji},\qquad
\sum_j a_{ij}(p_j-p_i)=b_iN_i .
$$
The total edge weight is positive, since with no edges the unit normals force all $b_i=0$. Every node with positive outgoing mass therefore has a convex combination of other positive-mass nodes on its forward normal ray. None of these nodes can ever be removed. Conversely, if removal stops on a nonempty set, choose at every remaining node a convex combination on its ray. The coefficients form a finite stochastic matrix with zero diagonal. Multiplying each row by a stationary probability produces exactly the above nonzero circulation on its recurrent support. Adding (2) against these weights gives zero on the left and a strictly positive number on the right. A singleton is always removable. This proves the equivalence.

Repeated positions may be combined before this test. At a shared position all prescribed oriented normals must admit one common positive dot product direction, equivalently their convex hull must exclude zero. If this fails even an arbitrary differentiable potential is impossible there. Otherwise retain one gradient variable, all its normal inequalities, and replace its single forward ray by the positive cone of its normals translated to that position. In the Farkas identity the right side becomes the corresponding nonnegative combination of normals. Strict common separation prevents a nonzero combination from vanishing when the edge flow is zero. The same elimination argument then applies to the merged positions.

For a continuous verification after fitting a particular $\Phi_\lambda$, let an actual point $p$ have $|p-p_i|\le d_p$ and $|N-N_i|\le d_N$ at a known node. The Hessian bound $\|D^2\Phi_\lambda\|\le1+\lambda D^2/4$ follows from the scalar variance bound in each unit direction. If $|p|\le R$ on the relevant ball, then $\|\nabla\Phi_\lambda(p)\|\le R+\max_i|g_i-p_i|$. Hence
$$
 N\cdot\nabla\Phi_\lambda(p)\ge
 N_i\cdot\nabla\Phi_\lambda(p_i)
 -(1+\lambda D^2/4)d_p-(R+\max_i|g_i-p_i|)d_N.
$$
The factor $1$ throughout can instead be any chosen positive strong-convexity modulus, with corresponding changes to the quadratic supports. If the surface has the independently established curvature bound $B$ and its points are within intrinsic distance $d$ of the selected material grid, one can use $d_p\le(1+rB)d$ and $d_N\le Bd$. If the final regional lower bounds are positive, the strongly convex potential normal-flow criterion applies to that actual surface. A failed finite hull test rules out this class of transverse potentials on the supplied oriented inner nodes. The reach condition itself admits other proofs.
