# Converting short-line control into a uniform pointwise metric change near a C¹ compact set of poses

**Proved.** Let $K$ be a compact family of $C^1$ embeddings of a compact material surface with positive continuous $g$, with fixed mirror symmetries allowed. Fix finitely many spatial amplitudes $b_i$ as in the [normal perturbation construction](./R940-normal-perturbations-with-short-line-control-and-a-bounded-spatial-Hessian.md). Each has a closed set of allowed poses $\mathcal F_i$ in the $C^1$ space. Assume that on
$$
  \{(Y,Y(p)):Y\in K\cap\mathcal F_i,\ Y(p)\in\operatorname{supp} b_i\}
$$
the two stretch eigenlines of $Y$ relative to $g$ are simple. Use bounded continuous time weights $c_i(t)$ of absolute value at most one which can be nonzero only when the current pose belongs to $\mathcal F_i$, with the prescribed symmetry. Let $Q_t=\sum c_i^2 b_i^2 d\phi_i^2$ with the fixed linear spatial phases. Allow a bounded finite combination $W_t$ of fixed smooth compactly supported spatial vector fields with continuous coefficients and the same symmetry.

Fix a positive lower bound $R$ for reach. For any $0<\rho<1$, $\epsilon>0$, there is a **fixed $C^1$ neighborhood** $\mathcal U$ of $K$ with the following property. Take any $C^2$-continuous movie of embeddings with the given reach bound, in a fixed ball, with $c_i$ and $W_t$ zero outside $\mathcal U$ in pose space. For every sufficiently small $h>0$ it admits spatial modifications
$$
                     z\longmapsto z+D_t(z)+h^2(\rho W_t(z)+Z_t(z))       \tag{1}
$$
continuous in time and smooth in space. Write $B_t$ for their total displacement. Then
$$
   \|B_t\|_\infty=O(h^2),\qquad \|DB_t\|_\infty=O(h),\qquad
             \|D^2 B_t\|_\infty\le C\sqrt\rho+o(1),                    \tag{2}
$$
where $C$ is independent of $\rho,\epsilon$. The estimates, neighborhood and allowed upper bound on $h$ are independent of the time modulus and of every bound on material second derivatives. With $Y$ the old pose and $z=Y(p)$, on all unit **spatial** tangent vectors $u$,
$$
 h^{-2}(|(I+DB_t)u|^2-1)
       =\rho(2u\cdot DW_t u+Q_t(u,u)) + F_t(z)(u,u)+o(1).              \tag{3}
$$
The spatial symmetric tensor $F_t$ is uniformly bounded, and is zero on the image outside a uniformly simple region. On each of the two unit spatial images of the eigenlines,
$$
                      |F_t(z)(u_j,u_j)|\le\epsilon .                   \tag{4}
$$
The terms $D_t,Z_t$ vanish if the scalar weights are all zero. The modification can retain all imposed mirror symmetries.

## Short primitive at a fixed orthogonal pair

Use the preceding normal construction with tolerance $\epsilon/10$, or a smaller constant multiple if using component norms. Write $E$ for its fluctuating tensor, so that
$$
      |E|+h\,\operatorname{Lip} E\le C_1,\qquad
        \left|\ell^{-1}\int_0^\ell E(z+s u)\,ds\right|\le\epsilon/10,
                                   \qquad \ell=Lh                       \tag{5}
$$
for all spatial unit vectors. Mollify in space at scale $\gamma h$ for fixed sufficiently small $\gamma>0$. The resulting $\bar E$ satisfies the same average bound, $|\bar E-E|\le\epsilon/10$, and its derivatives of orders one and two have bounds $C_1/h$ and $C_\gamma/h^2$. The selection of $L,C_1,\gamma$ is made before any choice of spatial frames for (4).

For **any** orthonormal spatial pair $a_1,a_2$ define
$$
 Z_{a}(z)=\tfrac12\sum_{j=1}^2 a_j
        \int_0^\ell (1-s/\ell)\,\bar E(z+s a_j)(a_j,a_j)\,ds .          \tag{6}
$$
Its sup norm is at most $C_1\ell$ and its derivatives of orders one and two are bounded by $C_1 L$ and $C_\gamma L/h$ respectively, enlarging constants if necessary. Differentiate the integral along the indicated unit direction and integrate by parts. By orthogonality the other summand disappears, and
$$
  2a_j\cdot DZ_a(z)a_j=-\bar E(z)(a_j,a_j)
        +\ell^{-1}\int_0^\ell\bar E(z+s a_j)(a_j,a_j)\,ds .
$$
Hence $E+DZ_a+DZ_a^t$ has absolute evaluation at most $\epsilon/5$ on each $a_j$. By the fixed gradient bound this remains at most $\epsilon/2$ on unit directions within a fixed angle of either line, with the angle chosen independently of $h$. This is where it matters that $L$ in (5) does not grow with $1/h$.

## Freezing the lines and allowing all times

The finite union of the displayed sets in the hypothesis is compact. On it the ordered pair of spatial lines is continuous as a function of $(Y,z)$ in the relative topology of image points, with uniformly positive spectral gap. This follows from the compact material domain, injectivity and convergence in $C^1$. In particular for any point of this set we can choose a product of a pose neighborhood and a spatial ball in which all nearby image pairs of lines are as close as just required to a fixed orthonormal pair. Keep a uniform lower bound on the spectral gap there. Use finitely many such products and smaller products still covering the compact set.

Choose a finite continuous partition with weights $\omega_a(Y,z)\ge0$ subordinate to the products, smooth in $z$ with uniformly bounded first and second spatial derivatives. Require their sum to be one on the smaller products and at most one everywhere. For example take products of continuous pose cutoffs and smooth spatial cutoffs equal to one on the smaller products, with supports inside the larger ones. Multiply each by the product of one minus all preceding cutoffs. There is a fixed neighborhood $\mathcal U$ of $K$ such that whenever $Y\in\mathcal U\cap\mathcal F_i$ and $z=Y(p)\in\operatorname{supp}b_i$, the pair is covered by the smaller products. Otherwise take a sequence at distance tending to zero from $K$ and pass to a convergent subsequence to contradict the cover, using closedness of $\mathcal F_i$. Products may be taken sufficiently small in pose space for the stated line and simplicity conditions on their supports. If the compact set is empty one can take no products and choose $\mathcal U$ avoiding all those incidences.

Use $Z_t=\sum_a\omega_a(Y,z)Z_a$ with (6) at the current time. Differentiation on the cutoffs contributes $O(\ell)$ to the first derivative. Where $E$ can be nonzero on the image the weights sum to one, and hence the residual on the two actual lines is bounded by $\epsilon/2+O(\ell)$. Elsewhere either there is no contribution or we can add the missing weight times zero, since $E=0$. Derivatives of the weights need no estimate in time. The spatial norm bounds just proved for $Z_a$ imply $h^2\|D^2 Z_t\|_\infty=O(h)$ with constants allowed to depend on the fixed cover. Average the complete correction $Z_t$ over the mirrors if needed. Since the original tensor $E$ is equivariant and each reflected pair of lines obeys the same estimate, the bounds and cancellation survive, with a uniformly simple region enlarged by the finite reflections.

Finally expand the metric in (1). The $O(h)$ derivative of $D_t$ times the $O(h^2)$ derivatives of the other displacements is negligible after division by $h^2$. The sum of the bias and fluctuation in the preceding theorem and $DZ_t+DZ_t^t$, restricted to tangents, gives (3)–(4), setting the bias equal to zero wherever the normal perturbation is inactive. This proves the estimates. They are in spatial coordinates throughout, so a rapidly varying second differential of the material parametrization does not enter the smallness required in (2).
