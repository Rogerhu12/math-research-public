# Full-site entropy duals and a certified first normal-foot bracket for the actual exterior projection

**Status: proved for the unchanged analytic entropy surface and the certified native-face domain. Finite projection values and downstream harmonic solves remain numerical work.**

This calculation concerns the projection in the attempted exterior computation 47004183517. Its first stage had saved a prefix of native vertices when the local entropy solver failed its full-site gradient residual. The two directed parent computations are the analytic entropy return 46969789619 and the degree-one normal graph 46988275672. All bounds below concern the unchanged analytic entropy surface, before the genuine shoulder replacement.

## The full-site dual and its value gap

Use the actual sites $c_i$ and squared radii $w_i$, positive $\tau=10^{-8}$, and let $d_i=|c_i|^2/2-w_i$. Set
$
 L(a)=\tau\log\sum_i e^{(a\cdot c_i-d_i)/\tau},\quad
 \pi_i(a)=e^{(a\cdot c_i-d_i-L(a))/\tau},\quad
 m(a)=\sum_i\pi_i c_i,\quad V(a)=\sum_i\pi_i(c_i-m)(c_i-m)^T.
$
Here $\nabla L=m$ and $\nabla^2 L=V/\tau$. The entropy field of these same sites is
$
 S(x)=\max_a D(x,a),\qquad D(x,a)=-|x|^2+2x\cdot a-|a|^2/2-L(a).
$
There is one maximizer $a_x$, characterized by $a_x+m(a_x)=2x$. For every test $a$, strong convexity gives $|a-a_x|\leq|a+m(a)-2x|$. The primal expression at its Gibbs weights is
$
 P(x,\pi)=|x-m|^2+\tfrac12\operatorname{tr}V-\sum_i\pi_iw_i
                 +\tau\sum_i\pi_i\log\pi_i .
$
Substitute $\tau\sum_i\pi_i\log\pi_i=a\cdot m-\sum_i\pi_i d_i-L(a)$ to obtain the exact identity
$
 0\le P(x,\pi(a))-D(x,a)=\tfrac12|a+m(a)-2x|^2.
$
Indeed $D(x,a)\le S(x)\le P(x,\pi(a))$ by the Gibbs variational inequality or by the same square with arbitrary probability weights. Differentiating the optimum gives
$
 \nabla S(x)=2(a_x-x),\qquad
 \nabla^2S(x)=4(I+V(a_x)/\tau)^{-1}-2I,\qquad
 -2I\preceq\nabla^2S\preceq2I .
$
The residual thus directly bounds the absolute gradient error by twice its norm and the value enclosure width by half its square in exact real arithmetic. Floating-point residuals and gaps are diagnostic unless enclosed independently.

## Eliminate the constrained normal foot

For a query vertex $q$ and $|\lambda|<1/2$, the objective $|p-q|^2/2+\lambda S(p)$ has Hessian at least $(1-2|\lambda|)I$. It is coercive and has one stationary point $p_\lambda$. Write $A=1+2\lambda$, $B=1-2\lambda$. The two equations $p-q+\lambda\nabla S(p)=0$ and $a+m(a)=2p$ reduce to
$
 Aa+Bm(a)-2q=0,\qquad p_\lambda=(q-2\lambda a)/B.
$
The first equation is the gradient equation for $A|a|^2/2-2q\cdot a+B L(a)$, whose Hessian is $AI+BV/\tau\succeq AI$. The distance from any test $a$ to the true dual is at most the new residual divided by $A$. After computing $p$ with the displayed formula the original entropy equation has residual $(Aa+Bm(a)-2q)/B$, so it can and should be measured at the original tolerance.

The dual also admits a global three-coordinate bracket. For any fixed other coordinates, each coordinate of its gradient changes sign between
$
 (2q_j-B\max_i(c_i)_j)/A\quad\hbox{and}\quad(2q_j-B\min_i(c_i)_j)/A.
$
First solve coordinate 1, then solve the resulting derivative in coordinate 2, and last solve the derivative in coordinate 3. At each stage partial minimization preserves $A$-strong convexity in the surviving variables. For example apply joint strong convexity to the two minimizers above an interpolated pair of surviving arguments, then discard the nonnegative eliminated-coordinate term in the squared distance. The Hessian along the eliminated variables is invertible, so the envelope derivative is the corresponding component of the original gradient at the minimizing fiber. The claimed bracket therefore applies to each eliminated component and to both successive profile derivatives. This argument allows any ties among sites, even near a cell change. It uses all actual weights.

Let $g_\lambda=\nabla S(p_\lambda)$ and $H_\lambda=\nabla^2S(p_\lambda)$. Differentiation gives
$
 p_\lambda'=-(I+\lambda H_\lambda)^{-1}g_\lambda,\qquad
 \frac{d}{d\lambda}S(p_\lambda)=-g_\lambda^T (I+\lambda H_\lambda)^{-1}g_\lambda.
$
The level is strictly decreasing whenever $g_\lambda\ne0$. If $g_\lambda=0$ for some $\lambda$, then $p_\lambda=q$ and $\nabla S(q)=0$ and uniqueness forces $p_\mu=q$ on the entire parameter interval.

## A uniform scalar bracket already follows from the two actual directed parents

The actual degree-one return bounds the distance of every point of every native face to its unique normal foot $y$ on $\Sigma=\{S=0\}$ by
$
 b=3196430562109/70368744177664 <0.046 .
$
The gradient estimate **in the proof of the [analytic entropy return](an-entropic-analytic-skin-with-an-exact-genuine-ribbon-replacement.md)** bounds $|\nabla S(y)|$ below by twice the quantity $492373503017/2199023255552>0.22$ for $y\in\Sigma$. In particular $|\nabla S(y)|>0.44$. This uses the directed common-level gradient bound and its entropy perturbation leading to the returned half-gradient bound. The exact source is that theorem's corridor identity $R_c^2=\min_{0\le S\le\delta}|\nabla S|^2/4$ and its zero-homotopy bound $|\nabla S_t|\ge2(R_c-\sqrt{2\delta})$. The actual directed calculation in `scripts/torsion_helix_entropic_true_ribbon_graft.py` (Git blob `ce8a7fe7eeef15b3dbe0a1af3d6a3b8298a15248`) returns a lower value for this last half-gradient, before using it for reach. An abstract reach lower bound alone would not imply this fact for a given level-set function.

Since $q-y$ is normal at the nearest foot there is a $\lambda_*$ with $q-y=\lambda_*\nabla S(y)$ and $|\lambda_*|<0.046/0.44$. Uniqueness of the unconstrained minimizer yields $p_{\lambda_*}=y$. The gradient cannot vanish elsewhere on this parameter interval, since that would force $g_{\lambda_*}=0$. Consequently the very first symmetric bracket $[-1/8,1/8]$ used by the recovery has a unique zero for **every native vertex**.

A quantitative sign reserve is available. On the bracket,
$|g_\lambda'|\le (8/3)|g_\lambda|$, so $|g_\lambda|\ge|g_{\lambda_*}|\exp(-2/3)>0.22$ by Gronwall and $\log2>2/3$. The eigenvalues of $I+\lambda H_\lambda$ are at most $5/4$. Both endpoints are at distance greater than $1/8-0.046/0.44=9/440$ from $\lambda_*$. Thus
$
 S(p_{-1/8})>\tfrac{9}{440}\tfrac45(0.22)^2>0.00075,
 \qquad S(p_{1/8})<-\tfrac{9}{440}\tfrac45(0.22)^2<-0.00075.
$
An observed failure to bracket in floating arithmetic would identify a solver or model-identity issue. It would not imply a missing analytic foot. For newly created vertices during a later local refinement, this native-face proof applies when the query really belongs to the certified native complex. Other physical queries keep the explicit bracketing and original gates.

## Checkpoint scope

The recovery authenticates the failed attempt's ZIP, its exact summary and the unique saved projection member. It checks the native faces, original site and degree signatures, stored done count, finite prefix arrays, residuals and displacements. The native successor starts at that count. The solver retains the old batched fast path and checks the full-site gradient after the fallbacks. A second fallback solves the scalar physical foot above. The first rejected batch, any unresolved native index and the new prefix are recorded. These computations yield numerical physical projection samples even though existence, uniqueness and first bracketing of the actual feet are proved above. Exterior cutting, the Dirichlet solve and a successful global metric or reach test remain distinct downstream questions.
