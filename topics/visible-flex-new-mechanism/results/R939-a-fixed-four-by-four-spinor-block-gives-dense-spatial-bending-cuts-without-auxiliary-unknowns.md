# A fixed four-by-four spinor block gives dense spatial bending cuts without auxiliary unknowns

**Proved.** This is a sufficient affine test on the actual Cartesian two-jet, with a separation row that can be computed at every retained material point without storing the derivative of every matrix at every point. It specializes the [finite covariant bending criterion](R938-one-four-by-four-hermitian-gram-matrix-controls-the-actual-principal-curvatures-of-a-finite-cartesian-shape-change.md). Unlike the auxiliary matrix in that result, the block below is fixed by the spatial two-jet. It is not claimed necessary at a changed surface.

## The matrix and its exact base value

Let $X$ be a $C^2$ immersion on a regular material chart, with $P=DX$, $G=P^TP$, and its induced connection $\Gamma$. For another $C^2$ position $Y$, put
$$
 J=DY,\qquad L=P^TJ+J^TP-G,\qquad
 A_{ij}=Y_{ij}-\Gamma^k_{ij}Y_k .
$$
Take any real matrix $W$ satisfying $WGW^T=I_2$, and set $\widehat L=WLW^T$ and $\widehat A_{ij}=W_i{}^p W_j{}^q A_{pq}$. The matrix $W$ is frozen with $X$ during the spatial change. For $a\in\mathbb R^3$, write
$$
 \sigma(a)=
 \begin{pmatrix}a_3&a_1-i a_2\\a_1+i a_2&-a_3\end{pmatrix}.
$$
At radius $r>0$ form the Hermitian block
$$
 \mathcal M_X(Y)=
 \begin{pmatrix}
  \widehat L_{11}I_2+r\sigma(\widehat A_{11})&
  \widehat L_{12}I_2+r\sigma(\widehat A_{12})\\
  \widehat L_{12}I_2+r\sigma(\widehat A_{12})&
  \widehat L_{22}I_2+r\sigma(\widehat A_{22})
 \end{pmatrix}.                                      \tag{1}
$$
If $\mathcal M_X(Y)\succeq0$ and $L\succ0$, then $Y$ is immersed at the point and both its actual principal curvatures have magnitude at most $1/r$.

Indeed test (1) on every vector $v\otimes z$ with $v\in\mathbb R^2$ and $z\in\mathbb C^2$. Positivity for all $z$ says that the two eigenvalues of
$$
 (v^T\widehat L v)I_2+r\sigma(\widehat A(v,v))
$$
are nonnegative. Hence $r|\widehat A(v,v)|\le v^T\widehat L v$. Undoing the real change of tangent basis gives the finite directional inequality. Also
$$
 J^TJ-L=(J-P)^T(J-P)\succeq0.
$$
Thus $J$ has rank two when $L\succ0$. Its actual normal annihilates the connection term in $A$, so its second fundamental form is bounded by $|A(v,v)|$, proving the curvature statement.

At $Y=X$, $\widehat L=I_2$ and $\widehat A_{ij}=\widehat{II}_{ij}N$. A unitary change of spinor basis diagonalizes $\sigma(N)$ to $\operatorname{diag}(1,-1)$. After reordering coordinates, (1) becomes the direct sum
$$
 I_2+r\widehat{II},\qquad I_2-r\widehat{II}.
$$
Its four eigenvalues are exactly $1+r\kappa_1$, $1-r\kappa_1$, $1+r\kappa_2$, $1-r\kappa_2$. There is no extra constraint at the base surface. Away from that base, (1) can be stronger than the all-real-direction test; a failed block does not prove an actual curvature violation.

The partial trace over spinors is $2\widehat L$. In particular a strict bound $\mathcal M_X(Y)\succeq\eta I_4$ with $\eta>0$ already implies $\widehat L\succeq\eta I_2$ and supplies the immersion condition. When testing a non-strict block numerically, the lower eigenvalue of $\widehat L$ must still be checked separately.

## A support row at any newly detected point

Suppose $Y(a)=X+\sum_{m=1}^n a_m V_m$, where every $V_m$ is an actual Cartesian $C^2$ displacement in these same material coordinates. Equation (1) is affine:
$$
 \mathcal M_X(Y(a))=M_0+\sum_m a_m M_m.                 \tag{2}
$$
At a trial $a_*$ choose a unit complex eigenvector $z$ of its lowest eigenvalue at any material point. Every feasible $a$ satisfies the real linear inequality
$$
 -\sum_m\operatorname{Re}(z^*M_mz)a_m
 \ \le\ \operatorname{Re}(z^*M_0z).                  \tag{3}
$$
If the eigenvalue at $a_*$ is negative, this row separates $a_*$ from the feasible set at that point. Both $M_0$ and the $M_m$ are evaluated using the same frozen $P,\Gamma,W$. The row is not a derivative of an eigenvector, and repeated or crossing eigenvalues cause no ambiguity: any selected unit vector gives a valid linear row. Positive lower-metric rows may similarly be formed from $\widehat L$.

For $N$ spatial points, a dense scan needs only the base six-jets, the trial six-jets and batches of $4$-by-$4$ matrices. The coefficients $M_m$ are needed only at the selected separating points. Thus one need not allocate an $N$-by-$n$ array of matrix derivatives. The new row uses the exact six-jets of each $V_m$, including all derivatives of a spatially varying normal field when such a field is used. The normal may not be treated as constant unless it actually is constant in that column.

This allows a full scan after each quadratic proposal, then new supports at the new spatial bending peaks before testing a physical amplitude. It specifically addresses the [47477330360 return](../notes/2026-12-05-47477330360-six-small-finite-cone-world-steps-retain-the-global-node-balls-but-do-not-resolve-the-capacity-metric-defect.md), where selected all-angle cones were zero at a trial whose actual curvature peak was greater than five.

## Continuous scope and retained data

A scan of all stored nodes certifies only those nodes, even when every tangent angle is controlled at each one. For a continuous chart cell, keep a fixed whitening matrix on that cell. If an enclosure gives
$$
 \|\mathcal M_X(Y)(p)-\mathcal M_X(Y)(p_0)\|_{\rm op}\le e
$$
throughout it and the center matrix has minimum eigenvalue at least $e+\eta$, then the whole cell satisfies $\mathcal M_X(Y)\succeq\eta I_4$. This follows directly from the variational characterization of the smallest eigenvalue. An analogous enclosure handles $L$ when $\eta=0$. These are bounds on continuous two-jets and the frozen induced connection; they do not require claiming that a general $C^2$ surface has third derivatives. Analytic pieces, actual interval two-jet enclosures and separate Cartesian pole charts may be used to produce the bounds.

The matrix controls local curvature. Global reach still requires an embedded complete position and control of all ordered normal-ball pairs. The operator norm enclosures, actual same-metric error, all-time coverage and polar gluing remain separate requirements. No new finite scan by itself supplies them.
