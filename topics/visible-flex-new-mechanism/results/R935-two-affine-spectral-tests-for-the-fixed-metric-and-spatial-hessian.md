# R935. Two affine spectral constraints for the tangent vectors and covariant spatial Hessian

Let $g$ be the fixed metric of a material surface. Write $T=[X_1,X_2]\in\mathbb R^{3\times2}$ for the two derivatives of a $C^2$ spatial map in a $g$-orthonormal frame. Write $H_{ij}=\operatorname{Hess}_g X(e_i,e_j)$, using the connection of $g$ on each Cartesian component. Assume $g$ has a classical Gaussian curvature $K$ at the point. Suppose the desired isometry has both principal curvatures of absolute value at most $1/\tau$, where $\tau>0$. First require $|K|\leq 1/\tau^2$ and put $c_+=1/\tau+\tau K$, $c_-=1/\tau-\tau K$. Both numbers are nonnegative.

Then every desired spatial two-jet satisfies the following two inequalities, including when either constant is zero:
$$
 \left\|[c_+T, H_{11}+H_{22}]\right\|_{\rm op}\leq c_+,
 \qquad
 \left\|[c_-T,H_{11}-H_{22},2H_{12}]\right\|_{\rm op}\leq c_- .
$$
The matrices have sizes $3\times3$ and $3\times4$. At $c_+=0$ the first enforces $H_{11}+H_{22}=0$, and at $c_-=0$ the second enforces both trace-free components to vanish. The constraints use one fixed connection in every candidate.

**Proof.** For an isometry, $T^\top T=I_2$. With either choice of unit normal $n$, the Gauss formula gives $H_{ij}=S_{ij}n$, where $S$ is the corresponding signed second fundamental form in this frame. Its eigenvalues $k_1,k_2$ satisfy $k_1k_2=K$. The products $(1\pm\tau k_1)(1\pm\tau k_2)$ are nonnegative with either sign at either factor. Group the two equal-sign products and the two opposite-sign products to obtain
$$
 |k_1+k_2|\leq c_+,\qquad |k_1-k_2|\leq c_- .
$$
The two eigenvalues of a symmetric two-by-two matrix also satisfy $(k_1-k_2)^2=(S_{11}-S_{22})^2+4S_{12}^2$. In the spatial frame $[T,n]$, the two singular values belonging to the tangent plane in each displayed matrix equal its constant $c_\pm$. The remaining singular value is $|k_1+k_2|$ in the first matrix and $|k_1-k_2|$ in the second. This proves the inequalities.

Conversely, assume the true first derivatives are isometric, $T^\top T=I_2$, and both block inequalities hold. Squaring a block gives $c^2 TT^\top+ZZ^\top\preceq c^2 I_3$. Evaluating on either unit tangent vector shows that every column of $Z$ is normal. This also holds when $c=0$ since $Z=0$. The three $H_{ij}$ are thus normal. The resulting signed symmetric matrix $S$ obeys the two scalar trace and difference bounds. Consequently $\max(|k_1|,|k_2|)=(|k_1+k_2|+|k_1-k_2|)/2\leq1/\tau$. The equations for a complete isometric surface still include the Gauss and Codazzi compatibility conditions. The two convex inequalities, applied to arbitrary independent jet variables, do not themselves prescribe $\det S=K$.

**All directional Hessian tests.** Let $Q$ be any real symmetric two-by-two test matrix, with eigenvalues $q_1,q_2$. The sharp upper bound on $|Q:S|$ over symmetric $S$ with $\det S=K$ and $\|S\|_{\rm op}\leq1/\tau$ is
$$
 c(Q)=\frac12\big(c_+|q_1+q_2|+c_-|q_1-q_2|\big).
$$
Indeed decompose the pairing into its trace part and its trace-free two-dimensional dot product. The preceding bounds and Cauchy–Schwarz give the upper estimate. For equality, in an eigenframe of $Q$ choose the two principal curvatures $1/\tau,\tau K$, interchanging them or reversing both signs as needed. These choices realize either relative sign between the trace and trace-free contributions and observe the prescribed determinant.

For positive $c_\pm$ the block tests are equivalent to demanding $\|[c(Q)T,\sum Q_{ij}H_{ij}]\|_{\rm op}\leq c(Q)$ for all $Q$. In fact each block implies, for a unit spatial test vector $w$, a common remaining factor $\sqrt{1-|T^\top w|^2}$ on the trace and on the Euclidean length of the pair of trace-free components. Applying the preceding decomposition gives every $Q$. Conversely take $Q=I$ for the trace block and all unit trace-free directions for the second block, then take their supremum in the two-dimensional trace-free plane. At zero constants interpret the corresponding conditions as the direct spatial equalities already stated. The other block always bounds $\|T\|_{\rm op}$.

**Finite spatial steps.** For a registered update $X+\sum_j v_j f_j$, where $v_j$ are Cartesian vectors, $T$ and $H$ are affine functions of the *finite* controls. Both spectral constraints with fixed $g$ and $\tau$ therefore define a convex feasible set at every material point. A largest singular pair $(u,v)$ at a violating trial gives the valid linear cut $u^\top Bv\leq c$ on all subsequent steps. The lower metric bound can be modeled independently by a frozen tangent polar factor. A trial receives new finite estimates of its Gram tensor, its actual shape operator, and all ordered ball and image constraints on the complete surface. Small $C^0$ error in the metric alone supplies no control of its connection; these affine blocks describe the exact target and a route to it, not an exclusion test for arbitrary near-isometries.

If the required radius varies as one tenth of the actual initial diameter, one may use a proved common lower radius in this convex construction. On the range $|K|\tau^2\leq1$ each $c_\pm$ is nonincreasing as $\tau$ increases. The final physical tests use the candidate's own initial diameter. No local two-jet inequality supplies the global nonlocal part of reach.
