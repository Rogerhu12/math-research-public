# Exact spherical midpoint corrections are dense with the whole mirror jet fixed

## A finite search for the residual shear

**Proved.** Use the material unit sphere and let $E$ be the three coordinate great circles. Give the sphere the area form $\omega=\kappa\,dA_{\rm round}$ with constant $\kappa>0$. Let $G_t$ be a family of metrics continuous in space and time, all with this area form. Suppose a first material registration has already matched the full tensor on $E$ to one fixed metric $h$ of the same area form, as in the [area and mirror prescription](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md).

Consider the remaining registration problem in the following class. A continuous path in spatial $C^2$ starts at the identity, preserves $\omega$, commutes with the three reflections, and fixes $E$ pointwise. For any such path $T_t$ on $[0,1]$, one can approximate $T_t$ uniformly in spatial $C^1$ by a **finite composition** of explicit spherical midpoint maps given below. Each generating function has the form
$$
                 H(m,t)=(m_1m_2m_3)^3 P(m_1^2,m_2^2,m_3^2,t),           \tag{1}
$$
where $P$ is a polynomial with rational coefficients and $P(\cdot,0)=0$. The approximating family is smooth in space and time, fixes every mirror point and its first derivative exactly, and preserves the area form everywhere.

In particular the infimum of
$$
 \max_{m,t}\|h^{-1/2}(T_t^*G_t-h)h^{-1/2}\|_{\rm op}
$$
is unchanged by restricting the search to these finite compositions. Every **strict** error threshold attainable in the indicated path class is attainable by one such composition, keeping all input physical shapes, time range, area, mirror jets and the comparison metric fixed. This holds also when $h$ is subsequently optimized over fixed metrics satisfying the same hypotheses.

For a three-mirror equivariant path starting at the identity, preserving the area form and continuing to match the full tensor to $h$ on $E$, the requirement of fixing every mirror point is automatic. The six crossings cannot move under the continuous path. The tangential equality makes the increasing map of each edge an isometry of that edge with its fixed length element, hence the identity. At each mirror the derivative is diagonal in tangent and transverse directions by equivariance. Its tangential entry is one, so area preservation forces its transverse entry to be one as well. Thus the registration class above includes all these paths.

This result concerns the remaining material freedom **after** the area and mirror constraints. It gives no guarantee of a small optimum. It also gives no rate for the number of factors, their degrees or the convergence of physical position refinements.

## A single step without a flow integrator

The underlying step is the single-sphere specialization of the spherical midpoint method of R. I. McLachlan, K. Modin and O. Verdier, [Geometry of discrete-time spin systems](https://arxiv.org/abs/1505.04035), equation (2). We give a direct determinant proof and use its converse, the reflection conditions, and uniform polynomial approximation for the registration problem here.

Let $w$ be a tangent field and set
$$
 c=\sqrt{1-|w|^2},\qquad X_\pm(m)=c m\pm w(m).
$$
Require $|w|<1$ and $\|\nabla w\|_{\rm op}<c$ everywhere in the round metric. Write $L_\pm=cI\pm\nabla w$. The projection of $dX_\pm$ onto $T_m S^2$ is $L_\pm$. Hence
$$
       dX_\pm(v)=L_\pm v\mp\frac{\langle w,L_\pm v\rangle}{c}\,m .
$$
Orthogonal projection from $T_{X_\pm}S^2$ onto $T_m S^2$ has oriented area factor $m\cdot X_\pm=c$. Consequently
$$
 \frac{X_\pm^*\omega}{\omega}=\frac{\det L_\pm}{c},
 \qquad \frac{X_+^*\omega-X_-^*\omega}{\omega}=2\operatorname{div} w.       \tag{2}
$$
The two determinants are positive, and each $X_\pm$ is a local diffeomorphism of a compact sphere, hence a diffeomorphism. The map $X_+\circ X_-^{-1}$ preserves area precisely when $\operatorname{div}w=0$. Take $w=m\times\nabla_{S^2}H$ with $H$ as in (1). This yields an equivariant divergence-free field with $w=\nabla w=0$ on $E$. In fact each coordinate reflection reverses orientation and changes the sign of $H$. At time zero this field is zero.

For a polynomial one may compute $w$ by taking the ordinary ambient gradient and crossing with $m$. No derivative of the inverse map is required to check the metric for one step. Evaluate the two forms at the same $m$,
$$
       A=(dX_+)^\top G_t(X_+)\,dX_+,\qquad
       B=(dX_-)^\top h(X_-)\,dX_- .
$$
Their determinants are equal. For a desired relative threshold $\epsilon\ge0$ the exact two-sided spectral test is
$$
               -\det(A-B)\ \le\ \frac{\epsilon^2}{1+\epsilon}\det B.      \tag{3}
$$
Indeed the relative eigenvalues are $\lambda,1/\lambda$ with $\lambda\ge1$. The left side divided by $\det B$ is $(\lambda-1)^2/\lambda$, increasing on $[1,\infty)$. This test uses the small entries of the difference directly. For a composition one can chain the pairs of points and their tangent vectors by imposing $X_{j,+}(m_j)=X_{j+1,-}(m_{j+1})$ and equality of the corresponding differentiated vectors. Apply (3) to the resulting two end forms. The intermediate points and vectors are unique once the starting data are given.

## The local converse

Let $R$ be an area-preserving equivariant $C^2$ diffeomorphism sufficiently close to the identity in $C^1$, fixing $E$ pointwise. Its midpoint map
$$
                        M(x)=\frac{x+R(x)}{|x+R(x)|}
$$
is well defined and $C^1$ close to the identity. It too is a diffeomorphism. With $x=M^{-1}(m)$, define $w(m)=(R(x)-x)/2$. This is tangent at $m$ and satisfies $x=X_-(m)$, $R(x)=X_+(m)$, with $w$ small in $C^1$. Formula (2) forces zero divergence. The area-dual one-form is closed and the sphere is simply connected, so there is a mean-zero $C^3$ function $H$ with $w=m\times\nabla H$. The construction depends continuously on $R$ in spatial $C^2$ with $H$ in $C^3$, using the fixed additive normalization.

Equivariance of $w$ and the orientation sign imply that $H$ is odd under each reflection. Since $R$ has identity derivative on all of $E$, both $w$ and $\nabla w$ vanish there. Thus $H$, $dH$, and the entire Hessian of $H$ vanish on every mirror. This includes the six crossings.

## Approximation preserving the whole first jet

For a compact family of the local functions just obtained, cut off $H$ by a product of three smooth even factors, one for each $m_i$. Make the factors zero for $|m_i|\le\delta$ and one for $|m_i|\ge2\delta$, with derivative bounds $C_k\delta^{-k}$ through order two. In the union of these strips the original derivatives of order $k\le2$ are $O(\delta^{3-k})$, by the vanishing two-jet at a nearest mirror and the bounded third derivatives. This estimate includes intersections. The product rule gives an error $O(\delta)$ in $C^2$ uniformly in time.

Only after this cutoff divide by $(m_1m_2m_3)^3$ and extend the quotient by zero at the mirrors. It is even in each coordinate, continuous in time with spatial regularity $C^2$. Extend off the sphere by radial projection and a smooth radial cutoff supported away from zero. On a containing cube it can be approximated in spatial $C^2$, uniformly in time, by polynomials in the three variables and time. One elementary construction first uses Bernstein interpolation in time with values in $C^2$, then tensor Bernstein polynomials on the cube at its finitely many coefficient functions. The spatial derivatives through order two converge because differentiation replaces values by scaled first and second finite differences. Those are local averages of the corresponding continuous derivatives, up to factors tending to one, and the Bernstein weights concentrate uniformly at the argument.

Average over the coordinate signs, subtract the value at time zero if the family is zero there and approximate the finitely many remaining coefficients by rationals. Multiplication by $(m_1m_2m_3)^3$ gives (1) with arbitrarily small $C^2$ error on the original family. This is $C^1$ approximation for $w$. The strict smallness conditions above are retained, and inversion and composition of these diffeomorphisms are continuous in $C^1$.

Finally choose a time partition $0=t_0<\dots<t_N=1$ so fine that
$$
 R_{j,t}=T_{\min(t,t_j)}\circ T_{\min(t,t_{j-1})}^{-1}
$$
are all in the small neighborhood used in the converse. Uniform continuity and compactness give a common choice. These are continuous $C^2$ paths, all starting at the identity, and their ordered product is $T_t$. Apply the preceding approximation to each of the finitely many factors. Their product converges uniformly in spatial $C^1$. The metric objective is continuous in that topology by compactness and the uniform continuity of the tensors. Conversely every prescribed finite product of (1) obeying the strict smallness conditions is in the admissible class. This proves the assertion about the infimum.

Only the first jet of the material map is fixed by (1). If the original competitors fix the second jet as well, the same cutoff argument and division by $(m_1m_2m_3)^5$ give approximation in spatial $C^1$ by maps fixing the second jet too. The first jet already suffices to keep the entire metric tensor on the three mirrors unchanged.