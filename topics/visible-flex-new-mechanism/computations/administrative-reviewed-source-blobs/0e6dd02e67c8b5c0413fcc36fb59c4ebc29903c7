# Minimum spatial cost for a finite material displacement at fixed endpoint covariance

Consider the measured initial positions $x_i$ of material labels and one later set $y_i$. For weights $w_i>0$ with $\sum_iw_i=1$, center both position arrays with these weights and use row vectors. The [finite-label rigid-alignment construction](R940B11-prescribed-material-displacement-at-finitely-many-labels-during-a-spatial-metric-correction.md) gives the weighted residual over the full orthogonal group as a lower bound on the maximum labelled displacement modulo rigid motions. The [two Davenport pencils](R935-finite-material-displacement-constraints-for-both-rigid-motion-components.md) apply to finite spatial changes at both endpoints. Here the initial embedding is fixed. We seek the least cost of making a prescribed weighted residual large while allowing the individual later label positions to vary.

Let $W=\operatorname{diag}(w_i)$, $X,Y$ be the two centered matrices and $Dq$ be the centered change in the later array from a linear family of actual spatial fields with real coefficients $q$. Each of the three columns of $Dq$ may depend on all the coefficients. Write $C=X^\top W Y$. The two parity-specific optimal squared residuals are
$$
 s_\pm=\|X\|_W^2+\|Y\|_W^2-
       2\max_{\det Q=\pm1}\operatorname{tr}(Q^\top C).
$$
The maximum uses an SVD, including a zero smallest singular value. Impose the linear equations $X^\top W Dq=0$ and any other chosen homogeneous linear conditions. These impose at most nine scalar constraints from covariance. On their common kernel the change of each optimal squared residual is *exactly*
$$
      2\langle Y,Dq\rangle_W+\|Dq\|_W^2 .
$$
In particular the same scalar raises or lowers both parities, with arbitrary optimizing translation. Weighted covariance at a different uncorrected starting proposal may be different. One can first apply any physical metric repair, recenter that actual proposal, and then construct this constrained change around it.

Choose a positive definite quadratic cost $q^\top H q$ on the coefficient space. It may include the actual tangent and second-jet rows, ordered contacts, or a positive coefficient penalty. Let $q=Lz$ parameterize the specified kernel with $L^\top H L=I$. In orthonormal coordinates set
$$
 b=L^\top D^\top W Y,\qquad B=L^\top D^\top W D L,\qquad
 f(z)=2b^\top z+z^\top Bz .
$$
Here $D^\top W$ denotes the adjoint for the three-component weighted inner product. The matrix $B$ is positive semidefinite. For any real $\lambda\ge\lambda_{\max}(B)$ and vector $z$ satisfying $(\lambda I-B)z=b$, $\|z\|=r$, every $\|v\|\le r$ obeys
$$
 f(z)-f(v)=\lambda(r^2-\|v\|^2)+(v-z)^\top(\lambda I-B)(v-z)\ge0 .
$$
This gives the global maximum at physical cost at most $r^2$. To construct it, diagonalize $B$ with eigenvalues $\mu_i$ and write $b_i$ in that basis. If $b$ has a nonzero projection onto the top eigenspace, then $\sum_i b_i^2/(\lambda-\mu_i)^2=r^2$ has exactly one root above $\mu_{\max}$ for every $r>0$. Set $z_i=b_i/(\lambda-\mu_i)$. If the top projection is zero, use the same rule when $r<\|(\mu_{\max}I-B)^\dagger b\|$. At larger $r$, add any vector in the top eigenspace to the pseudoinverse solution to reach norm $r$. Equality uses the pseudoinverse alone. This also covers $b=0$ and singular covariance, including one or two labels. When the coefficient kernel has dimension zero the only change is zero. In the present construction $B=0$ implies $b=0$ because $B=(W^{1/2}DL)^\top W^{1/2}DL$.

With $s=\min(s_+,s_-)$ the least physical cost of reaching a weighted residual of length $d$ in this subspace is zero if $s\ge d^2$. If $s<d^2$ and $B\ne0$, the maximal $f$ on the ball is continuous, strictly increasing from zero to infinity as its radius grows. Indeed one may choose $b^\top z\ge0$ at a maximizer by reversing it if necessary, and the maximum is already positive at positive radius by the top eigenvector. Scaling that maximizer up strictly increases $f$. Thus there is a unique budget radius with $s+\max f=d^2$. The maximizing $z$ gives an actual finite coefficient vector attaining the threshold. If $B=0$ the target remains unreachable within this kernel. A small or zero accessible kernel does not rule out a spatial field that also changes the covariance.

A positive semidefinite cost can be handled without assigning a small eigenvalue an exact zero. First restrict $H$ to the homogeneous constraint kernel and find its mathematical null space $N$. If $Dz\ne0$ for some $z\in N$, the weighted residual along $t z$ tends to infinity quadratically at zero cost, and continuity reaches every target above the initial residual. Otherwise $D$ vanishes on $N$, including its linear term, and one applies the positive definite construction on the quotient by $N$. A numerical implementation can instead specify a genuinely positive regularization in the cost it actually minimizes. An unresolved numerical rank does not justify a zero-cost or an impossibility assertion.

The sampled weighted residual lower-bounds the unnormalized supremum for every true rigid alignment at that time. A comparison with $0.3$ times a sampled initial diameter gives a finite design target. A certified lower bound for $\delta_{\rm mat}/D$ needs the actual whole-diameter upper bound as well as controlled arithmetic. The metric, the physical normal balls and curvature, and separation of the unlabelled images refer to the updated closed trajectory. A minimum of the chosen physical quadratic cost has no implication that these independent conditions hold.


## Freeing the covariance in at most nine dimensions

Retain the same fixed initial labels and one positive definite cost. Work in cost-orthonormal coefficient coordinates after any desired homogeneous constraints. Write $Aq=\operatorname{vec}(X^\top W Dq)$, decompose the coefficients orthogonally as $\operatorname{ran}(A^\top)\oplus\ker A$ and choose isometric coordinate matrices $P,L$ for the two summands. The number of columns of $P$ is $r=\operatorname{rank} A\le9$. With no additional constraints this exhausts the whole physical coefficient space. For any prescribed reachable cross-covariance change $m$ the minimum-cost coefficient is $q_m=A^\dagger m=Pp$, and all other coefficients in the same slice are $q_m+Lz$. Thus the squared cost is $|p|^2+|z|^2$. At the actual shifted center $Y+Dq_m$ recompute *both* optimal parity residuals before applying the one-dimensional inner solution above. The exact unrestricted minimum cost is the infimum, over $p\in\mathbb R^r$, of $|p|^2$ plus that inner minimum cost. A finite feasible minimum is attained by compactness of a bounded sublevel of the original cost and continuity of the weighted residual. Arbitrarily high targets are reachable when the centered endpoint map $D$ is nonzero and there is no absolute upper bound on the cost: take any line with nonzero $Dq$ and use the reverse triangle inequality against the bounded rigid orbit of $X$. Every position obtained this way still needs its separate regularity and geometric checks.

There is a uniform check for a bounded budget. For radius $R>0$, write the upper unit hemisphere as $\xi=(p,u)$ with $p\in\mathbb R^r$, $u\ge0$ and $|p|^2+u^2=1$. Let $M(\xi)$ be the largest weighted residual over the coefficients $R(Pp+uLz)$ with $|z|\le1$. The squared maximum follows from the inner secular solution at radius $Ru$ and the actual shifted covariance. For two hemisphere points use the same $z$: by orthogonality their cost-coordinate distance is at most $R|\xi-\xi'|$. Distance in the weighted position norm to the full compact orthogonal orbit of $X$ is 1-Lipschitz. Interchanging the points and taking suprema gives
$$
    |M(\xi)-M(\xi')|\le R\|D\|_{\rm cost\to W}|\xi-\xi'| .
$$
An $\epsilon$-net of this hemisphere therefore estimates the exact finite-model maximum with additive error at most $R\|D\|_{\rm cost\to W}\epsilon$, in addition to controlled arithmetic. This is an upper bound for the chosen weighted finite-model objective only. The labelled supremum on the complete surface requires its own coverage argument for an upper bound. Finite spatial proposals may instead transfer selected covariance increments from another measured trajectory, always using matched material labels and the actual shifted covariance.

## Free endpoint cross covariance on the same spatial cost ellipsoid

Keep the $w_i$ from one of the measured sets of material labels, with $w_i\geq0$ and $\sum w_i=1$. The initial positions are fixed. Subtract the weighted centroids from both sets of positions and from each displacement column. Write $x_i\in\mathbb R^3$ for the centered initial points and $y_i(c)=y_i^0+J_ic$ for the centered terminal positions. The coefficients can belong to any finite spatial trajectory with these endpoint evaluations. This section applies with a positive definite spatial cost matrix $H$ on the space of retained coefficients. If the original cost is semidefinite, its kernel must be treated separately or an explicitly different coercive cost must be declared.

Set $C(c)=\sum_i w_ix_i y_i(c)^T$, $V_x=\sum_iw_i|x_i|^2$ and $V_y(c)=\sum_iw_i|y_i(c)|^2$. Eliminating the translation and applying the singular value decomposition gives the squared least mean discrepancy over all of $O(3)$,
$$
m(c)=V_x+V_y(c)-2\|C(c)\|_*.
$$
For every proper or improper rigid alignment, the maximum over all material labels is at least $\sqrt{m(c)}$. More weights may be tried independently. A small value on these weights gives no upper bound for the whole material maximum.

For any positive definite $3$ by $3$ matrix $P$ form the quadratic polynomial
$$
L_P(c)=V_x+V_y(c)-\operatorname{tr}P-\operatorname{tr}\big(C(c)^TP^{-1}C(c)\big).
$$
With $Q(c)=(C(c)C(c)^T)^{1/2}$ the exact defect is
$$
m(c)-L_P(c)=\operatorname{tr}\big((P-Q(c))P^{-1}(P-Q(c))\big)\geq0. \tag{1}
$$
Indeed the last summand on expansion is $\operatorname{tr}(P^{-1}Q^2)$ and the two middle traces both equal $-\operatorname{tr}Q$. No commutation is needed. If $Q$ is invertible then $P=Q$ attains equality. In every case $P=Q+\epsilon I$ gives a defect at most $3\epsilon$, by diagonalizing $Q$.

Fix any coefficient center $c_b$ and radius $r$, and denote its closed $H$ ellipsoid by $E_r$. Then
$$
\max_{c\in E_r}m(c)=\sup_{P\succ0}\ \max_{c\in E_r} L_P(c). \tag{2}
$$
The upper bound follows pointwise from (1). The left maximum exists by compactness. At a maximizer choose its $Q+\epsilon I$ and then let $\epsilon$ decrease to zero to obtain the opposite inequality. Thus all nine cross-covariance directions are released. The inner maximum only uses the quadratic maximization in the earlier section, with a possibly indefinite Hessian. More explicitly, in cost coordinates $u=H^{1/2}(c-c_b)$ write $L_P=l+2b^Tu+u^TBu$. A vector $u$ maximizes it on $|u|\le r$ when
$$
(\lambda I-B)u=b,\qquad \lambda I-B\succeq0,\qquad
\lambda\ge0,\qquad \lambda(|u|^2-r^2)=0. \tag{3}
$$
Sufficiency follows by subtracting the two quadratics at $u$ and any competitor $v$. For existence, diagonalize $B$ and decrease $\lambda$ from infinity towards $\max(0,\lambda_{\max}(B))$. The norm of $(\lambda I-B)^{-1}b$ is continuous there and nondecreasing as $\lambda$ decreases. If it reaches $r$, take that solution. Otherwise $b$ is orthogonal to the singular top eigenspace when the endpoint matrix is singular. Take the minimum-norm endpoint solution, augmenting in its kernel to reach $r$ if the endpoint multiplier is strictly positive. At zero multiplier either the interior solution or a permissible nullspace augmentation suffices. Radius zero is direct. This includes a vanishing linear term and the fully negative definite case. The left side of (2) is nondecreasing with $r$, which also gives the infimum cost required for a proposed weighted amplitude. A fixed finite search of $P$ supplies attained directions and lower bounds for that maximum.

There is a uniform finite-dimensional approximation statement. Let $M$ bound $\|Q(c)\|_{\mathrm{op}}$ on the ellipsoid. For example, by Cauchy–Schwarz one can take $M=\sqrt{V_x}\max_{E_r}\sqrt{V_y}$, where the latter can be bounded from the fixed centered coefficient matrices. Take an operator norm net of mesh $\delta<\epsilon$ in the compact spectral box $\epsilon I\preceq P\preceq(M+\epsilon)I$. For every $c$ one of its net points satisfies $\|P-Q(c)\|_{\mathrm{op}}\le\epsilon+\delta$. Since all net points are in the box, (1) is at most $3(\epsilon+\delta)^2/\epsilon$. Maximizing their individual (3) therefore brackets (2) within that error. The dimensions for this certificate are the six entries of a common matrix, independently of the number of spatial columns or material labels. When only a few covariance matrices from actual candidates are used, they are not asserted to be such a net.

For a constructive update the terminal positions, all material witnesses and their covariance are reevaluated after applying the finite coefficients to the same physical field. One may successively take $P=Q(c)+\epsilon I$ and solve (3), or use covariances from separate wide spatial proposals. The positive regularization has units of squared length and is recorded. An improved packet value or an increased lower bound for material motion alone provides no curvature, rolling-ball, or unlabelled image conclusion. If the initial endpoint also varies affinely then $C(c)$ is generally quadratic, in which case (1) remains true but $L_P(c)$ is generally quartic; (3) does not apply to that setting.
