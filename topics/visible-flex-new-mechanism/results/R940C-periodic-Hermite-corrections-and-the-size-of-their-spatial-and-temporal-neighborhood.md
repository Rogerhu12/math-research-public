# Periodic Cartesian Hermite corrections with an active spatial and temporal neighborhood

On the marked material sphere let $s\in S^2$ and let the time angle $b$ have period $2\pi$. This construction corrects an existing spatial family $Y(s,b)$, measured in the same material labels and the same fixed metric. Both ends of a material comparison are evaluated after the correction.

## 1. Six independently prescribable spatial jets

Fix $\ell,w>0$. On $S^2\times S^1$ use
$$
k((s,b),(p,a))=\exp((s\cdot p-1)/\ell^2+(\cos(b-a)-1)/w^2).
$$
At each distinct point of this product choose a round orthonormal tangent pair. The six functionals are value, the two directional derivatives, and the three symmetric entries of the round covariant Hessian. Scale first derivatives by $\ell$ and second derivatives by $\ell^2$. There are no time derivatives in the interpolation data. If labels from two charts represent the same spherical point at the same time, first transport the data to one tangent pair and specify its physical jet once. Equal spatial points at different times are independent.

For completeness $k$ is positive definite by the power series of the two exponentials of scalar products, with nonnegative coefficients and with every tensor degree present. For a finite linear combination of the evaluation and derivative functionals, its squared kernel norm is a sum of squares of its evaluations on tensor monomials in $s$ and in $(\cos b,\sin b)$. The series and its derivatives up to four converge uniformly on the compact set. Zero norm implies annihilation of all such polynomial restrictions. These restrictions separate all the specified jets. Indeed, at a chosen node multiply a polynomial in the two tangent coordinates by $\prod_{i\ne j}(|s-s_i|^2+|e^{ib}-e^{ib_i}|^2)^3$. This vanishes to spatial order at least three at every other node and is nonzero at the chosen one. In round normal coordinates the linear tangent coordinates have invertible first differential and zero Hessian at their centre, so the six coefficients through degree two can prescribe any desired jet after multiplication by this positive factor. Hence the six functionals at each distinct space-time point are linearly independent.

Write $J_\alpha$ for these functionals. The symmetric Hermite matrix is $(J_\alpha^x J_\nu^y k(x,y))$. The unique least kernel-norm correction $Z$ with prescribed raw Cartesian jet differences is the linear combination of the centre derivatives of $k$ with coefficients obtained by solving this matrix against the converted jet differences, one column per world coordinate. At a centre $p$ write $q=s\cdot p$, $v=s\cdot e_1/\ell$, $u=s\cdot e_2/\ell$. The six representers are $k$ times $(1,v,u,v^2-q,vu,u^2-q)$. The two $-q$ terms use the covariant centre derivative on $S^2$. At an actual chart seam or pole the geometric jet is expressed in a regular tangent chart. The time kernel is periodic, including its derivatives. A finite list of float centres may be ill conditioned. The executable reports the spectral floor, the residual against the original requests and the applied norm scaling.

For this C family the target metric is the fixed metric of the explicit C reference immersion. Changing the actual initial body in a spatial update leaves that metric fixed and requires measuring a new initial diameter and both ends of any material displacement. As an additional choice one can preserve the entire current initial body. Write $k=k_s k_t$ and replace the time factor by $k_t(b,a)-k_t(b,0)k_t(0,a)$. This is the reproducing kernel of the scalar time subspace perpendicular to the evaluation at zero, since $k_t(0,0)=1$. Every resulting correction vanishes at time zero for every material point, together with all its spatial derivatives. The interpolation problem at distinct nonzero times remains strictly positive definite: multiply the earlier separating polynomial by $1-\cos b$, which vanishes at zero and is positive at each node of interest. At time zero only a zero jet is compatible. Projecting the time factor to a closed subspace can only decrease derivative evaluation norms, so the bounds below apply to both choices.

## 2. Control between nodes

Write $B^2=\sum_{d=1}^3\|Z_d\|_k^2$. For $a=\ell^{-2}$ define $m_1=\sqrt a$, $m_2=\sqrt{a+3a^2}$, $m_3=\sqrt{a+15a^2+15a^3}$. The norms of the first three diagonal covariant derivative functionals in any unit spatial direction are exactly $m_1,m_2,m_3$. Restrict the kernel to a great circle and differentiate $\exp(a(\cos(x-y)-1))$ at $x=y$ once, twice or three times in each argument. A scalar test vector in the target followed by the reproducing inequality gives $\|Z\|\le B$, $\|d_s Z\|\le Bm_1$, and $\|\nabla_s^2 Z\|\le Bm_2$ in bilinear operator norm. For the Hessian bound apply the diagonal bound to each scalar component in an arbitrary unit target direction before using the scalar spectral theorem.

For a parallel transported tangent frame, a safe bound on the whole covariant third derivative is $BM_3$, where $M_3=9m_3/2+2m_1/3$. The real trilinear polarization identity bounds the fully symmetric part by $(3^3/3!)Bm_3$. The covariant third derivative is symmetric in the final pair. Its three different permutations differ from a chosen ordering by at most $Bm_1$ each, by Ricci commutation and the unit sphere's curvature operator bound. Subtracting the average of these three therefore costs at most $2Bm_1/3$. The time-derivative norms of the value, spatial gradient and spatial Hessian have bounds $B/w,Bm_1/w,Bm_2/w$ by the product formula. Thus in a product box of spatial distance at most $d$ and time distance at most $h$, the changes in the correction's three tensors after spatial parallel transport have respective bounds
$$
 B(m_1d+h/w),\quad B(m_2d+m_1h/w),\quad B(M_3d+m_2h/w).
$$
These estimates control the correction. Bounds on the original body's tensors and the material chart are independently required to control the entire family's Grams, curvature and rolling pairs. A fit at finitely many nodes supplies no such whole-family certificate. The computed norm and finite cell checks are reported at the precision of the run unless separately enclosed.

## 3. Correcting a measured physical contact

At a marked point let the new tangent rows be a positive-orientation combination of the two old tangent rows. This preserves the actual unit normal. One can set the three normal Hessian entries to the second fundamental form of any chosen bounded self-adjoint shape operator in the new metric. Picking a positive fraction of the polar correction to the target whitening makes the two derivative rows closer to orthonormal there. The tangential components of the three Hessians can be assigned to the desired connection in the same basis. These choices give six genuine Cartesian jet requests, including position.

For a measured ordered pair put $d=X(q)-X(p)$, $n$ the source's fixed normal, $e=Z(q)-Z(p)$ and sign $s=\pm1$. For a chosen radius $r$ the updated defect is exactly
$$
2rsn\cdot d-|d|^2+2(rs n-d)\cdot e-|e|^2.
$$
Its affine upper bound can enforce several finite contacts together while the two endpoint positions change. The same material displacements enter both terms of the true two-component rigid registration. The radius used by the full task is one tenth of the actual initial diameter. The candidate therefore needs a new diameter measurement or a proven conservative bound, plus all other ordered contacts, curvature and label-aligned evaluations. The unlabelled shape distance is a separate quantity.


## Two moving material moments under one norm budget

Take the scalar reproducing-kernel space just defined, or its finite span of the indicated value and covariant derivative representers. A protected finite set of linear jet conditions is represented by a subspace of Riesz vectors $L$. Let $h\in\mathcal H^3$ be an already chosen physical curvature repair. We may add its three scalar component representers to $L$ to retain its squared norm as an additive constant. Write $P$ for orthogonal projection onto $L^\perp$. The new spatial modification $k$ is in $(L^\perp)^3$. A lock on this one proposal leaves other full-space changes available.

Fix physical material labels $p_i$, weights with $\sum w_i=0$, $\sum|w_i|=1$ and a comparison time $b$. The two signed material moment vectors of the repaired body are $X=\sum_iw_i(Y_0+h_0)(p_i)$ and $Y=\sum_iw_i(Y_b+h_b)(p_i)$. The scalar projected representers $r_0,r_1$ for their increments are the projections of $\sum_iw_i k((p_i,0),\cdot)$ and $\sum_iw_i k((p_i,b),\cdot)$. They include both true material evaluations. Set
$$
 a=\|r_0\|^2,\qquad c=\langle r_0,r_1\rangle,\qquad d=\|r_1\|^2,\qquad
 \Sigma=\begin{pmatrix}a&c\\c&d\end{pmatrix}.
$$
For a two-by-three matrix $E$ of requested moment increments, each column must belong to $\mathrm{range}(\Sigma)$. The minimal squared norm of a common spatial field realizing it is $\mathrm{tr}(E^\mathsf T\Sigma^\dagger E)$. This follows by projecting each coordinate onto the span of the two representers and solving its two Gram equations. It remains valid for a fixed initial body ($r_0=0$), identical times or singular projected moments.

For any unit direction $u\in\mathbb R^3$ and a free norm budget $B$, the exact directional optimum is
$$
 \max_{\|k\|\le B}\big[u\cdot(Y+\delta Y)-|X+\delta X|\big]
 =
 \min_{|v|\le1}
 \left[u\cdot Y-v\cdot X+B\sqrt{d+a|v|^2-2c\,u\cdot v}\right].
$$
Indeed $-|X+\delta X|$ is the minimum of $-v\cdot(X+\delta X)$ over the closed unit ball. Restrict $k$ to the at most six-dimensional span above. Both balls are compact convex and the resulting payoff is separately affine and continuous, so finite-dimensional minimax interchanges the two extrema. Equivalently the same equality is finite conic duality for the ellipsoid of feasible $E$ and the epigraph of the Euclidean norm. After the interchange the support of the Hilbert ball in direction $r_1 u-r_0v$ equals its norm times $B$. Every feasible dual $v$ bounds the **one directional optimum in this chosen space** from above. Every feasible physical $k$ gives the full two-component rigid-motion lower bound $|Y+\delta Y|-|X+\delta X|$, by the triangle inequality and invariance of vector length under all orthogonal transformations. Maximizing the directional optimum over unit $u$ would give the optimum of this one signed witness, without making it a complete measure of material displacement.

For a nonzero supporting representer the candidate $B(r_1u-r_0v)/\|r_1u-r_0v\|$ is feasible for any $v$. Report its actual primal value and the dual value, rather than inferring actual optimality from solver termination. There is another explicit candidate if $a>0$ and $|X|\le B\sqrt a$. Start with $-r_0X/a$ so the true initial signed moment becomes zero; spend any remaining norm in direction $(r_1-(c/a)r_0)u$ if that representer is nonzero. This handles a vanishing dual support or a singular $\Sigma$ without division by zero. Reapply the original two physical functionals and the original jet constraints to every numerical reconstruction. If the first shape can move its initial diameter must be evaluated on that same candidate. These comparisons do not control unsampled reach, the other Gram entries, the spatial diameter upper bound or unlabelled image separation.
