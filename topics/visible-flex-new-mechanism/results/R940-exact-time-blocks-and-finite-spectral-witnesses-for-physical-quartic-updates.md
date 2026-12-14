# Exact time blocks and finite spectral witnesses for physical quartic updates

**Proved.** At a given material label a quartic Cartesian link admits exact all-time Gram tests with two positive semidefinite blocks of orders $10,8$ per sign. The upper test stays exact and convex in the **physical controls** on increasing the first order to $13$. For an optimization of both the controls and a comparison immersion, there is a convex sufficient test, exact at the expansion point, with the same orders $13,8$ per sign. No subdivision, strict margin or choice of tangent samples is needed for these assertions. The corresponding dual functional on each signed degree-eight matrix polynomial is a sum of at most ten real time-direction evaluations.

This applies on each independent link of the [eleven-change motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md) and after adding piecewise affine position increments, using the induced smaller time intervals. It handles all times on one material label. Space, embedding, reach and displacement still require their own control.

## A finite matrix test with a short proof

For symmetric $m$ by $m$ matrix polynomials of degree at most $2d$, $d\ge1$, write $V_j(t)=(I_m,t I_m,\ldots,t^j I_m)^T$ in block column notation. We use the following interval sum of squares identity and include its proof to specify the dual count and the semidefinite boundary cases. Positivity $P(t)\succeq0$ on $[0,1]$ is equivalent to
$$
  P(t)= V_d(t)^T A V_d(t)+t(1-t)V_{d-1}(t)^T B V_{d-1}(t),
  \qquad A,B\succeq0. \tag{1}
$$
Equality in this display always means coefficient equality.

The cone on the right is closed. The integral of the trace bounds both positive matrix traces from above up to fixed factors, because the two scalar monomial moment matrices for densities $1$ and $t(1-t)$ are positive definite. Thus convergent images admit bounded lifts, and a subsequence gives a lift of the limit.

Let $\ell$ be nonnegative on the cone. On vector polynomials through degree $d$ form the scalar product
$$
 \langle p,q\rangle=\ell((pq^T+qp^T)/2),
$$
taking the quotient by its null space. Call this finite-dimensional space $E$ and let $U$ be the image of degrees through $d-1$. Multiplication by $t$ maps representatives from $U$ into $E$. It descends to a map $T:U\to E$, since
$$
 \|tp\|^2\le\langle tp,p\rangle
$$
by the second term of (1), and the right side is zero on null vectors by Cauchy–Schwarz. The map $2T-I$ is a contraction and its compression to $U$ is symmetric. It extends to a symmetric contraction on $E$. Indeed in $U\oplus U^\perp$ write it as the column $(C,D)^T$. Then $C=C^T$ and $D^TD\preceq I-C^2$. Set $S=(I-C^2)^{1/2}$, and define $W$ by $W Sx=Dx$, extending by zero on $\ker S$. This is a contraction. The matrix
$$
 \begin{pmatrix}I&0\\0&W\end{pmatrix}
 \begin{pmatrix}C&S\\ S&-C\end{pmatrix}
 \begin{pmatrix}I&0\\0&W^T\end{pmatrix}
$$
has the required first column of blocks and has norm at most one because the middle factor is orthogonal.

Averaging this extension with the identity gives a positive contraction $L$ extending $T$. With $J:\mathbb R^m\to E$ the constant-vector map, $L^k Ju=[t^k u]$ for $0\le k\le d$. Pair two such vectors to get every moment up to $2d$. In an orthonormal eigenbasis $e_i$ of $L$ with eigenvalues $t_i$, this proves
$$
     \ell(P)=\sum_i v_i^T P(t_i)v_i,\qquad
     v_i=J^T e_i,\quad 0\le t_i\le1 .
$$
There are at most $m(d+1)$ terms. In particular $\ell$ is nonnegative on every pointwise positive semidefinite polynomial. Separation from the closed convex cone proves (1). If $\ell(P)=0$ for such a polynomial, each nonzero witness has $P(t_i)v_i=0$. This compression is for a functional on the polynomial coefficients. It does not say that ten times chosen in advance suffice to test every input.

## Moving the positions and the comparison in the same solve

Fix $0\le e<1$. Write the $3$ by $2$ spatial derivative of a candidate link as $J(t)=\widehat J V_4(t)$, and $H$ for a static positive definite comparison. The upper condition $J^TJ\preceq(1+e)H$ is equivalent to
$$
  (1+e)H=V_4^T A V_4+t(1-t)V_3^T B V_3,\qquad
  \begin{pmatrix}A&\widehat J^T\\ \widehat J&I_3\end{pmatrix}\succeq0,\quad B\succeq0.
 \tag{2}
$$
Indeed take the Schur complement of $I_3$ and use (1). For the lower condition $J^TJ\succeq(1-e)H$, fix a reference $J_0$ of degree at most four and replace $J^TJ$ on the left by
$$
   \mathcal L(J,J_0)=J^T J_0+J_0^T J-J_0^T J_0.
$$
The omitted matrix is exactly $(J-J_0)^T(J-J_0)\succeq0$. Apply (1) to $\mathcal L(J,J_0)-(1-e)H$. This is a sufficient affine matrix test. For evaluating a given link take $J_0=J$ to get the exact test.

If the comparison is itself the induced metric $H=Y^TY$ of a static candidate with derivative $Y$, we can impose the pair
$$
   J^T J\preceq(1+e)\mathcal L(Y,Y_0),\qquad
   (1-e)Y^TY\preceq\mathcal L(J,J_0).
 \tag{3}
$$
Use (2) on the first, and the same construction with constant left derivative $\sqrt{1-e}\,Y$ and polynomial right side on the second. Both pairs of blocks are affine in the true derivative coefficients. The two losses are $(1+e)(Y-Y_0)^T(Y-Y_0)$ and $(J-J_0)^T(J-J_0)$, respectively. Thus the test is exact at the joint expansion point and loses only these explicit squares away from it. Rank two is required for the comparison, or can be imposed by any strict positive lower bound on $\mathcal L(Y,Y_0)$. If the same $Y$ is to be used in a refinement series it must be fixed before that series begins. The observation also applies when only $Y$ is variable and the entire physical history is held fixed.

## Joining the actual middle to a comparison surface

For an affine joining segment the exact test has an especially simple form. Write $J_t=(1-t)J_0+tJ_1$, $G_i=J_i^T J_i$,
$$
 E_i=G_i-(1-e)H,\qquad D=(J_1-J_0)^T(J_1-J_0).
$$
Assume both endpoints meet the spectral budget. The upper test holds throughout by convexity. The lower one holds throughout if and only if, in **every** direction $v$,
$$
   |(J_1-J_0)v|\le \sqrt{v^TE_0v}+\sqrt{v^TE_1v}. \tag{4}
$$
In fact the residual matrix is $(1-t)E_0+t E_1-t(1-t)D$. On $(0,1)$ divide by $t(1-t)$ and minimize the scalar right side $v^TE_0v/t+v^TE_1v/(1-t)$. The infimum gives exactly (4), including a limiting endpoint if a term vanishes. Equivalently there is a real $2$ by $2$ matrix $S$, not necessarily symmetric, with
$$
  \begin{pmatrix}E_0&S\\ S^T&E_1\end{pmatrix}\succeq0,\qquad
  D\preceq E_0+E_1-S-S^T.
$$
To see this take (1) at $d=1$ in the basis $(1-t,t)$ and compare coefficients. If $J_1=Y$ and $H=Y^TY$, the simple bound $D\preceq eH$ is sufficient. In particular a pointwise Frobenius norm at most $\sqrt e$ for $(J_1-J_0)H^{-1/2}$ suffices. At a middle pose satisfying this condition, adding the segment and its reverse visits a pose realizing the comparison exactly while keeping the spectral error bound of the original family. Its geometric tube and the family endpoint conditions remain separate.
