# R2910. Two small matrix inequalities for coupled physical changes of the initial surface and all positions

**Joint physical test.** For the common-reference search in R2890 take any finite Cartesian position dictionary **including changes of the initial surface**. Write its coefficients in chosen Euclidean coordinates $z\in\mathbb R^m$ about the current candidate. Use the same initial variables in every pose and every mesh that is to share the same metric. At one point in any material frame take $J_t(z)$ to be the affine $3\times2$ position differential. Assume $J_0$ stays injective. For $0<a<1$, use the two pairs
$$
 (q,u)=(J_t,\sqrt{1+a}\,J_0),\qquad
 (q,u)=(\sqrt{1-a}\,J_0,J_t).
$$
In each pair write $qv=q_*v+QZ v,\ uv=u_*v+UZv$ with $Z=z\otimes I_2$ and $Q,U$ of size $3\times 2m$. Let $D(z)$ be the constant and linear part of $q^Tq-u^Tu$. Form
$$
 K=Q^TQ-U^TU=K_+-K_-,\qquad L^TL=K_+
$$
by positive and negative spectral parts. Require in both cases
$$
 \begin{pmatrix}
 -D(z)&Z^TL^T\\
 LZ&I
 \end{pmatrix}\succeq0 .
$$
Each matrix has order at most five. The Schur complement gives $D+Z^TK_+Z\preceq0$, so the true form $D+Z^TKZ$ is nonpositive. The two tests bound the **actual relative spectral error against the new induced initial metric** by $a$ in all directions. The reference is frozen after choosing a solution. Since $K$ is nonpositive on $\ker Q$, at most three positive eigenvalues occur. Computation only needs the span of the six rows of $Q,U$. If $Q^TQ=U^TU$ the tests are exact, even for large corrections.

**Cost.** Among replacements $A\succeq0$ with $B=A-K\succeq0$ on the full $2m$-space, $K_+$ simultaneously minimizes $\operatorname{tr}B$ and $\|B\|$. Indeed the compression of $B$ to the negative eigenspace dominates $K_-$ there. Taking $A=Q^TQ$ recovers the one-sided tangent bound and pays $\operatorname{tr}(U^TU)$, potentially much more.

The actual worst overcharge for unit coefficients and directions is
$$
 b(B)=\max_{|z|=|v|=1}(z\otimes v)^TB(z\otimes v).
$$
It obeys $\|B\|/2\le b(B)\le\|B\|$. Reshape a top unit eigenvector into an $m\times2$ matrix. Its larger singular value is at least $1/\sqrt2$, giving a product vector of at least this overlap. Thus $b(K_-)$ is at most twice the best such cost in the stated class. No optimality among tests requiring positivity only on product vectors is asserted.

A convenient alternative for matrix-free searches adds
$$
 (1-\beta^2)^{-1}\big|(U-\beta RQ)Zv\big|^2
$$
to the exact signed error for any orthogonal $R$ and $0\le\beta<1$. The resulting quadratic part is $|(Q-\beta R^TU)Zv|^2/(1-\beta^2)$, giving the same size of matrix test. This permits direct alignment of shared displacements.

All these tests are tangent at $z=0$. On a compact space-time family the excess is uniformly quadratic if the bases are continuous and the chosen bounds bounded. Hence any common strict first-order descent of the active signed forms remains feasible for sufficiently short steps at the old tolerance when the other inequalities are strict. This supplies no lower bound on cumulative progress or thickness.
