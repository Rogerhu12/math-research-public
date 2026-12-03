# A simultaneous first-variation test for the material objective, normal curvature and ordered normal chords

**Status: proved for first variations and finite convex selection. Numerical samples, finite trials and continuum reach remain distinct assertions.**

Use a single lattice of genuine, clamped ambient convex-combination fields from the [diameter-preserving deformation theorem](clamped-convex-combinations-preserve-the-true-diameter-during-whole-complement-shape-search.md). For each support cube $j$ that passed the true open-ribbon clearance, allow several genuine core anchors $Y_a$, with weights $w_{ja}\ge0,\ \sum_a w_{ja}\le1$. The field is
$
 V(x)=\sum_{ja} w_{ja}B_j(x)(Y_a-x).
$
The convex-hull, open-collar, and global invertibility conclusions of that theorem continue to hold. Its derivative upper bound uses the largest distance among supports and anchors with positive weights, or any valid common upper bound for the entire tested dictionary. This allows whole smooth geometry and harmonic material responses to be selected jointly.

## The shape rows

The finite harmonic objective has the full nodal derivative $F_i$ from the [clamped physical adjoint](whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md). Its derivative on one column is $\sum_i B_j(x_i)F_i\cdot(Y_a-x_i)$. If only the larger-rim exterior adjoint exists, this row is the exterior contribution for the posed Dirichlet problem. The whole protected-complement adjoint instead differentiates its own global criterion. The Dirichlet boundary *value* stays fixed on each moving material rim; the material weak variation still has homogeneous trace for these ambient deformations.

Let $n$ be the oriented normal, $t$ a unit principal direction with nonzero simple signed curvature $k$, and use $II(X_i,X_j)=n\cdot X_{ij}$. Under $T_\epsilon=I+\epsilon V$, the first-order eigenvalue response is
$
 \dot k=n\cdot D^2V(t,t)+k[n\cdot DV(n)-2t\cdot DV(t)] .
$
Indeed the transformed normal is the normalization of $DT_\epsilon^{-T}n$, so $\dot n=-\operatorname{proj}_{TM}(DV)^Tn$. In the normal curvature numerator the tangential part of $X_{tt}$ cancels against $\dot n\cdot X_{tt}$, leaving the displayed normal acceleration and $k n\cdot DV(n)$. The unit tangent length denominator contributes the last term. Simplicity of the eigenvalue identifies this Rayleigh derivative with the principal derivative. At coinciding principal curvatures, controlling the two diagonal entries in an arbitrary basis is insufficient; one must control the full symmetric restricted form or all tangent rays. Finite diagnostic rows at near-repeated eigenvalues must say which rays were used.

For a column $B=B_j$ write $B_t=\nabla B\cdot t,\ B_n=\nabla B\cdot n,\ B_{tt}=D^2B[t,t]$. The response becomes
$
 \dot k=[(B_{tt}+k B_n)n-2kB_t t]\cdot(Y_a-x)+kB .
$
A positive target improvement in the logarithmic absolute curvature corresponds to $-\dot k/k$.

For an ordered pair $x,y$, let $d=y-x,\ q=n_x\cdot d\ne0,\ R_{xy}=|d|^2/(2|q|)$, and $d_T=d-qn_x$. Put $w=2d/|d|^2-n_x/q$. Then
$
 \dot{\log R}_{xy}=w\cdot(V(y)-V(x))+\frac{(DV_x)^Tn_x\cdot d_T}{q}.
$
This follows by differentiating the nonzero normal dot product and its absolute value. For one column the last numerator equals $(\nabla B_j(x)\cdot d_T)\, n_x\cdot(Y_a-x)$. This formula applies to every nonzero ordered normal-chord quotient. A pair in such a finite list need not be a true doubly normal bottleneck, and increasing all listed quotients does not certify the reach of the surface.

Each improvement, including the negative normalized material derivative, therefore has the form $G_{kja}=u_{kj}\cdot Y_a+c_{kj}$, where $k$ now indexes the finite list of tests. The curvature and chord rows are sparse in $j$, since only supports containing the measured points can contribute. The material row uses all the available physical nodes through its single saved adjoint.

## Finite minimax selection and actual reevaluation

The achievable vector of finite first-order improvements is a compact convex polytope. Its support function at $\lambda\ge0,\ \sum_k\lambda_k=1$ is
$
 s(\lambda)=\sum_j\max\!\left(0,\max_a\left[
    \Big(\sum_k\lambda_k u_{kj}\Big)\cdot Y_a+\sum_k\lambda_k c_{kj}\right]\right).
$
Indeed each support has its own simplex of admissible weights. It selects a maximizing anchor or the zero column independently. Maximizing the minimum improvement over the product of these simplexes equals $\min_\lambda s(\lambda)$, by ordinary finite-dimensional LP duality. Alternatively this equality follows by separating the achievable vector polytope from a strictly higher diagonal orthant.

A restricted primal over the convex hull of finitely many whole-field proposals gives an achievable lower value. Any nonnegative, normalized row multiplier yields an upper value by the full support function. A new maximizing field is a column-generation proposal. Repeating a field or exhausting the iteration budget leaves the recorded gap. Floating LP values and rounded anchor coefficients are numerical bounds for the displayed finite linearization subject to their arithmetic errors. They neither certify a strict continuum margin nor imply that nonlinear values improve. Normalizing the nonnegative mixture weights as exact rationals preserves the genuine convex design regardless of this numerical selection.

For post-step probes use the actual full field once, not separate shapes for the different targets. At every stored labelled position the exact transformation laws are
$
 \tilde X=T(X),\quad \tilde X_i=DT(X)X_i,\quad
 \tilde X_{ij}=D^2T(X)[X_i,X_j]+DT(X)X_{ij}.
$
These give both principal curvatures and the oriented normals for recomputing all selected ordered normal-chord quotients using their actual new endpoints. The harmonic criterion is evaluated by a new Dirichlet solve on the deformed physical triangulation. The earlier baseline solve and closure shooting are not part of this step. Holding the final nonlinear values, the initial geometric source accuracy, active-point selection, fixed-g refinement and an all-space reach certificate remain separate checks.
