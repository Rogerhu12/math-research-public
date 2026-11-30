# A shared coefficient Gram matrix and finite three-dimensional shell updates

## 1. One coefficient matrix for every material point and time

Let $X(x,t)$ be a candidate on the entire closed material surface, with a fixed positive material metric $g(x)$. Choose $k$ real scalar fields $\phi_j(x,t)$ with the same spatial two-jet compatibility as the surface, and collect them in the column $\phi$. Take a constant real $3\times k$ matrix $U$. Then $Y=X+U\phi$ is a single physical family. A field supported in an open wing and extending by zero with both derivatives leaves all previously prescribed collar data fixed. In the registered Cartesian space one may use different scalar fields on the two wings, and zero outside the selected wing. The fixed input and the charts are common to all the choices of $U$.

For any material tangent $v$ and phase set $z(v)=(dX(v),d\phi(v))$. Describe the new Gram tensor by
$$
 Q(U)=\begin{pmatrix}I_3&U\\U^T&U^TU\end{pmatrix},\qquad
 |dY(v)|^2=z(v)^T Q(U) z(v).
$$
Polarization also gives the mixed tensor entry. More generally, $Q=\left(\begin{smallmatrix}I_3&U\\ U^T&H\end{smallmatrix}\right)$ is positive semidefinite exactly when $S=H-U^TU\succeq0$. Block elimination gives $\operatorname{rank}Q=3+\operatorname{rank}S$. Consequently the simultaneous pointwise linear matrix inequalities
$$
 (1-\eta)g\preceq z^TQz\preceq(1+\eta)g
$$
and $\operatorname{rank}Q=3$ characterize the exact finite metric tolerance in this coefficient family, at every tested point, time and tangent direction. Here $z$ denotes the matrix with the two material derivative columns. Omitting the rank condition gives a convex relaxation in $U,H,\eta$, including when all angles and times are quantified. Certified infeasibility on a subset of tests excludes this coefficient family at the indicated tolerance. A numerical optimizer reporting infeasibility does not by itself certify the premise.

The physical tangents of $X+U\phi$ differ from the relaxed tensor by the explicit positive form $d\phi^T S\,d\phi$. The relaxed upper bound therefore holds for the physical mean field. For the lower bound, the additional debit in normalized operator norm is exactly $\|S^{1/2}d\phi\,g^{-1/2}\|_{\rm op}^2$. This distinction matters near a compressed material direction, where the semidefinite optimizer can replace missing physical length by a positive residual $S$.

## 2. A finite ensemble of real three-dimensional fields

Write $S=L^TL$ with $L$ of size $r\times k$ and $r=\operatorname{rank}S$. When $r=0$, use the mean field itself. Otherwise take a Walsh matrix of order $m=2^a\ge r+1$, with entries $1,-1$. Drop its constant column and take $r$ remaining columns. Their rows give signs $\epsilon_{ij}$ whose means vanish and whose cross moments are $\frac1m\sum_i\epsilon_{ij}\epsilon_{il}=\delta_{jl}$. Fix any real unit spatial vectors $e_1,\ldots,e_r\in\mathbb R^3$. Form the $3\times r$ matrix $W_i$ with columns $\epsilon_{ij}e_j$ and physical coefficient matrices $U_i=U+W_iL$. The vectors $e_j$ may repeat, and $r$ may exceed three. Direct multiplication gives
$$
 \frac1m\sum_i U_i=U,\qquad
 \frac1m\sum_i U_i^T U_i=H.
$$
Each member defines a single admissible three-dimensional Cartesian formula on the whole material surface at all times. At every material point and time simultaneously, the mean of the members' actual Gram tensors equals the relaxed tensor, including the off-diagonal entry. The same identity holds for a squared material chord by replacing $z(v)$ by the two endpoint differences of $X,\phi$. Adding the negatives of all the rows gives an antipodally paired ensemble with the same two moments.

For an individual member let $T=d(X+U\phi)g^{-1/2}$ and $B=L\,d\phi\,g^{-1/2}$. Its deviation from the normalized relaxed metric is exactly
$$
 T^T W_iB+B^TW_i^TT+B^T(W_i^TW_i-I)B.
$$
In particular, if $r\le3$ one can choose orthonormal $e_j$ and the last term vanishes in every member. The estimate by $2\|T\|_{\rm op}\|W_i B\|_{\rm op}+\|B^T(W_i^TW_i-I)B\|_{\rm op}$ is an individual bound. The mean identity supplies no uniform guarantee that a single member realizes all angular or phase targets. Candidate selection must retain the same member throughout the surface and time interval.

For choosing the directions $e_j$, fix a normalized tangent matrix $T$ for the mean field and put $w_j=(L\,d\phi\,g^{-1/2})_{j,:}^T$. The contribution of column $j$ to the mean squared Frobenius norm of the term linear in $W_i$ is twice
$$
 |w_j|^2|T^T e_j|^2+\big(e_j^TTw_j\big)^2.
$$
The orthogonality of the Walsh columns cancels the cross terms for different $j$. Summing these expressions with fixed nonnegative quadrature weights over the chosen samples, each direction minimizing this linear fluctuation is a least eigenvector of the real three-by-three matrix $\sum(|w_j|^2TT^T+(Tw_j)(Tw_j)^T)$. Orthonormalizing three chosen directions is an alternative that removes their quadratic cross terms. Each choice preserves both ensemble moments. Neither rule minimizes the supremum of the complete Gram discrepancy by itself.

## 3. Physical selection

For a fixed set of scalar columns the normalized two-by-two metric inequalities have affine separating cuts. At a violated largest or smallest eigenvalue, use its current material unit eigenvector $v$; $z(v)^TQz(v)$ remains affine in all coefficients of the relaxed problem. A negative eigenvector of $Q$ similarly supplies one valid positivity cut. An outer linear program and actual separation on the registered nodes thus generate candidates without a separate matrix unknown at each node. The discrepancy between the returned matrix and its positive projection, every eigenvalue of the projected residual $S$, and the actual finite metric of each retained member can be recorded. Clamping a numerical negative eigenvalue defines a new matrix, with its own relaxed metric error.

Full six jets of every physical member follow by applying the same coefficients to the scalar two jets. On this actual field one must evaluate the complete closed-shell Gram, curvatures, both normal-ball signs and orders, initial diameter, rigid-registered material displacement over both components of $O(3)$, and image change. A finite coefficient model or a favorable ensemble average alone establishes none of the continuous qualification. The existing measured-tangent curvature inequalities can be added for the mean Cartesian field, and can screen each rounded field separately before whole-shell replay. These tests require the actual physical output and retain their original hypotheses.

## 4. Two rigid components and variable diameter in the same moment problem

For $d$ arbitrary spatial control directions, even when their basis fields point in varying ambient directions, write all positions on the shell as $A_i z$ at time zero and $B_i z$ at the chosen comparison time, where $z=(1,q)$. Each $A_i,B_i$ is a real $3\times(d+1)$ matrix at one material label. The two matrices of material derivatives have the same form. Use a single symmetric matrix $W\succeq0$ with $W_{00}=1$. Rank one is equivalent to $W=zz^T$ with $z_0=1$, since one may choose the sign of the factor. For any material tangent vector $v$, its normalized squared length is the linear measurement $\operatorname{tr}(D_vA\,W (D_vA)^T)$ for the initial field, with the corresponding matrix for every other time.

To impose a sufficient lower bound on registered motion, fix one set of nonnegative weights of sum one for each component $h=\pm1$, on matching labels at the *same* time. Center $A_i,B_i$ by subtracting their respective matrix means with those weights. Denote the centered matrices by tildes. Set
$$
 C_h(W)=\sum_i w_i\widetilde B_i W\widetilde A_i^T,\qquad
 m_h(W)=\sum_i w_i\operatorname{tr}\big(\widetilde A_i W\widetilde A_i^T+
                         \widetilde B_i W\widetilde B_i^T\big).
$$
Both terms are affine in $W$. For all pairs of initial vertices require
$$
 Z\ge\operatorname{tr}\big((A_i-A_j)W(A_i-A_j)^T\big).
$$
For both rigid components require the four-by-four inequalities
$$
 (m_h(W)-\gamma^2 Z)I_4-2{\cal K}(C_h(W)J_h)\succeq0,
 \qquad J_h=\operatorname{diag}(1,1,h),
$$
where ${\cal K}$ is the quaternion matrix in the result on finite material-displacement constraints. For rank one, eliminating the rigid translation by centering and maximizing the covariance pairing over the unit quaternion sphere proves that each weighted minimum squared mismatch is at least $\gamma^2 Z$. Since the largest pointwise squared mismatch dominates every weighted mean, this suffices for the finite material discrepancy divided by the actual finite initial diameter to reach $\gamma$. Each component can use its own weights. Failure for a prescribed pair of weights does not give an upper bound on the optimally registered discrepancy.

For general positive $W$, these are linear matrix inequalities together with the earlier metric conditions. Write $W_{1:d,0}=\mu$ and $W_{1:d,1:d}-\mu\mu^T=\sum_{j=1}^r a_j a_j^T$. For $r>0$, the $2r$ actual parameters $q=\mu\pm\sqrt r\,a_j$, each with weight $1/(2r)$, have this mean and covariance. They recover the relaxed metric measurements, squared chord measurements and the full two *matrices* $m_h I_4-2{\cal K}(C_hJ_h)$ by averaging. This last statement holds before taking the least eigenvalue or optimizing over a rigid motion. It grants no material-displacement guarantee for an individual member. For $r=0$ the mean itself realizes all these measurements. Any bound on the coefficients or a nonlinear physical requirement must be checked on each member actually selected; a common contraction of the centered directions defines a different covariance which is directly computable.

This construction can jointly vary the initial and comparison placements in the same physical field while imposing the three Gram rows and comparing the whole initial cloud. It uses every entry of the second moment of the shared real coefficients. A bound on a continuous surface additionally requires control between the measured points and a genuine upper bound for the continuous initial diameter. The closed shell's curvature, ordered normal-ball tests and positive change of image remain separate requirements on the actual three-dimensional realization.
