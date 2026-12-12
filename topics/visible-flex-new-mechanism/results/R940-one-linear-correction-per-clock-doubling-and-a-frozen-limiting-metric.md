# One linear correction per time doubling with a fixed limiting metric

**Proved, conditional criterion.** The following is a way to pass from discrete thick configurations to an isometric motion without inverting a continuum linearization in the time variable. It only requires estimates for one specific right side at each level. It permits increasing loss in the linear solve, separates the first and second spatial derivative budgets and gives a comparison with a single metric for the entire time interval. The estimates required of the solves have not yet been established for our physical controls.

## Finite tests

Work on a fixed compact connected closed material surface with a smooth auxiliary metric $m$. Use invariant sup norms of the spatial derivatives, taking operator norm for forms, and full $C^j$ norms including all lower derivatives for positions. Let the initial time grid be any finite partition of $[0,1]$. At each level bisect every interval. Denote the positions at grid points by $X_{n,j}$, the piecewise affine position by $X_n$, and a positive tensor common to the nodes by $g_n$. Write $G(X)=dX^t dX$.

Fix $h>0$ and take
$$
 \max_j\|X_{0,j+1}-X_{0,j}\|_{C^1}\le h,\qquad
 \max_j\|G(X_{0,j})-g_0\|\le h^2.
$$
On the doubled grid let $Y_j$ be the evaluations of $X_n$ and $R_j=G(Y_j)-g_n$. Choose corrections $W_j$ and one form $H$ so that
$$
 \max_j\|R_j+2\operatorname{sym}(dY_j^t dW_j)-H\|
                           \le h^2 4^{-n}/8 .                    \tag{1}
$$
Set $X_{n+1,j}=Y_j+W_j$ and $g_{n+1}=g_n+H$. The same rule can include new spatial modes in $W$ and $H$ at each step, with evaluation and error bounds on the **entire** material surface.

For prescribed $\alpha>1$, $\gamma>0$, constants $U,V,B$ require
$$
 \max_j\|W_j\|_{C^1}\le U h^2 2^{-\alpha n},\quad
 \max_j\|W_j\|_{C^2}\le V 2^{-\gamma n},\quad
 \|H\|\le B 2^{-\alpha n},\qquad
 4Uh\le1-2^{1-\alpha}.                                      \tag{2}
$$
Require $g_n\ge c\,m$ uniformly for some $c>0$. The cost per unit squared step in the first estimate can grow like $2^{(2-\alpha)n}$. In particular the required estimate can lose almost one power of the time mesh. There is no estimate required of the inverse on arbitrary time-oscillatory data.

## Bootstrap and same metric

If $l_n$ is the largest $C^1$ separation of adjacent positions then
$$
 2^{n+1}l_{n+1}\le 2^n l_n+4U h^2 2^{(1-\alpha)n},
 \qquad l_n\le2h\,2^{-n}.
$$
At the new nodes, expansion of the Gram polynomial leaves (1) plus $G(W_j)$. Since $Uh\le1/4$, this is bounded by $h^2 4^{-(n+1)}$. Hence the node estimate propagates. For any adjacent pair $X,Y$ the full segment obeys
$$
 G((1-u)X+uY)=(1-u)G(X)+uG(Y)-u(1-u)G(Y-X).
$$
It follows that $\sup_t\|G(X_n(t))-g_n\|\le 2h^2 4^{-n}$, so the same bound applies to the entire next right side. These estimates justify the bootstrap, including the first level.

The series $g_*=g_0+\sum H_n$ is a single tensor determined by the entire specified correction rule. For every level, before any further correction,
$$
 \sup_t \|g_*^{-1/2}(G(X_n)-g_*)g_*^{-1/2}\|
 \le \frac1c\left(2h^2 4^{-n}+
                    \frac{B\,2^{-\alpha n}}{1-2^{-\alpha}}\right).
$$
The change of the **positions** on the whole time interval is bounded in spatial $C^2$ by $V2^{-\gamma n}$ by affine interpolation. The limit is continuous in spatial $C^2$ and is an immersion with Gram $g_*$ everywhere. This comparison requires actual tail bounds. Decreasing errors against a different unbounded sequence of reference tensors would not justify it.

## Passing the physical tests from nodes

Suppose every nodal position is embedded with reach at least $.1D(X_{n,0})$. At one common nodal time per level suppose the two displacement bounds hold against that level's initial position, with the unmarked displacement bounded below by one fixed positive number. The witnessing times may depend on the level. Only the node estimates are needed here to prove the statements for the limiting family.

For any fixed time take adjacent grid times tending to it. The corresponding maps converge in $C^2$, with the initial diameters converging to the positive initial diameter of the limit. To see injectivity, suppose two different labels have limit distance zero in space. For all sufficiently large levels the short segment joining their images lies in an arbitrarily small part of the certified tube. Project it continuously by nearest point, using uniqueness and compactness. The projected path lies within twice the chord length of the first image. Pull the path back by the embedding. It must leave a fixed small coordinate disk about the first label missing the second. Its image on the boundary of this disk stays a fixed positive distance away by local injectivity of the limiting immersion and uniform convergence, a contradiction.

For each distinct pair of labels the normal chord inequalities
$$
  2R\, |n(p)\cdot(X(q)-X(p))|\le |X(q)-X(p)|^2
$$
pass to the limit at $R=.1D(X_0)$, since the immersion normals converge locally up to sign. These are the rolling-ball inequalities for the embedded nodes. In the limit they imply uniqueness of the nearest point at any smaller distance by comparing the squared distances from a candidate normal center to the two labels. Finally pass to a convergent subsequence of the witnessing times. Both optimized distances vary by at most the sum of the uniform changes in the two maps by the triangle inequality before taking the infimum over rigid motions. This proves the simultaneous displacement tests.

The criterion asks for genuinely uniform solvability on every doubled grid. A right inverse on one patch of one finite family is insufficient. It also does not certify that the affine interpolants themselves retain the tube threshold. That needs an independent all-time test for a reported numerical interpolant, or quantitative room in a stability estimate.
