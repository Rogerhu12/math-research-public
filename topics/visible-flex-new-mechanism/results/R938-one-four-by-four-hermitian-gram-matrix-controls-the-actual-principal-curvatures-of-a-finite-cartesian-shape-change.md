# One four-by-four Hermitian Gram matrix controls the actual principal curvatures of a finite Cartesian shape change

**Proved.** Let $X$ be a $C^2$ immersed surface and let $Y$ be a competing $C^2$ position in the same material coordinates. At each point there is a convex sufficient test for $|\kappa_i(Y)|\le B$ using one Hermitian matrix of order four and the two-jet of $Y$. It agrees with the true directional curvature bound at $Y=X$, for the actual induced metric of any such $X$. It can therefore be used before the material metric is close to its target.

## The finite shape inequality

Write $C=DX$, $J=DY$, $G=C^\top C$ and $\Gamma=\Gamma(G)$. Freeze $C,\Gamma$ during the finite change. Put
$$
L=C^\top J+J^\top C-G,\qquad A_{ij}=Y_{ij}-\Gamma^k_{ij}Y_k.
$$
For prescribed $B>0$ and $L\succ0$ impose, in every real tangent direction $v$,
$$
                         |A(v,v)|\le B\,v^\top L v.                 \tag{1}
$$
In coordinates $L$ and the three symmetric vector entries $A_{ij}$ are affine in the new two-jet. The conditions transform as tensors under a change of the common material coordinates. Indeed $A$ is the covariant Hessian of the three Cartesian coordinate functions using the frozen connection. The identity $J^\top J-L=(J-C)^\top(J-C)$ implies that $Y$ is immersed and $J^\top J\succeq L$. The normal component of $A_{ij}$ is the actual second fundamental form of $Y$. These observations prove the curvature conclusion.

At $Y=X$, $A_{ij}=II_{ij}(X)N_X$ and $L=G$. Along a differentiable two-jet variation, at any fixed nonzero $v$ with $II_X(v,v)\ne0$, the derivative of $|A(v,v)|/(v^\top Lv)$ equals the derivative of the absolute actual normal curvature in direction $v$. Indeed the tangent part of $A(v,v)$ is first order in the displacement and the difference of the two denominators is second order. At a zero normal curvature the finite implication still holds.

For an ambient update $Y=\Phi(X)$ the expression needing control is
$$
 A_{ij}=D^2\Phi(X)[X_i,X_j]+D\Phi(X)[II_{ij}(X)N_X].
$$
This form cancels the original tangential coordinate acceleration analytically, including along a sharply reparametrized bend.

## One auxiliary matrix for every direction at the point

For $b\in\mathbb R^3$ let $\sigma(b)=\left(\begin{smallmatrix}b_z&b_x-i b_y\\ b_x+i b_y&-b_z\end{smallmatrix}\right)$, which has eigenvalues $\pm |b|$. Set
$$
 H_{ij}=B L_{ij}I_2+\sigma(A_{ij}),\quad
 Q=(H_{00}+H_{11})/2,\qquad T=(H_{00}-H_{11})/4-iH_{01}/2.
$$
Then (1) holds if and only if there is a Hermitian $2\times2$ matrix $S$ such that
$$
                        \begin{pmatrix}S&T\\T^*&Q-S\end{pmatrix}\succeq0.       \tag{2}
$$
For $v=(\cos\theta,\sin\theta)$ the matrix $H(v,v)$ is $Q+zT+\bar zT^*$, $z=e^{2i\theta}$. Testing (2) on $(w,zw)$ gives its positivity for every $z$ on the circle. For the converse, first add $\epsilon I$ to $Q$ and call the result $Q_\epsilon$. The block Toeplitz matrices with diagonal $Q_\epsilon$, upper adjacent diagonal $T$ and lower adjacent diagonal $T^*$ are bounded below by $\epsilon I$, by integrating their symbol against vector polynomials on the circle. Their successive end Schur complements satisfy
$$
 S_1=Q_\epsilon,\qquad S_{n+1}=Q_\epsilon-T^*S_n^{-1}T.
$$
Each is bounded below by $\epsilon I$ by minimization over the eliminated variables. This sequence decreases in the Hermitian order from $S_1$, so its limit gives $Q_\epsilon-S_\epsilon=T^*S_\epsilon^{-1}T$. This proves (2) for $Q_\epsilon$. Since $0\preceq S_\epsilon\preceq Q_\epsilon$, a convergent subsequence as $\epsilon\downarrow0$ proves the assertion including equality cases. This is the degree-one matrix Fejér–Riesz argument. For the general factorization theorem see Michael A. Dritschel and James Rovnyak, *The operator Fejér–Riesz theorem* (2009), Theorem 2.1. [Author manuscript](https://arxiv.org/abs/0903.3639)

## Ordered normal balls on the same position variables

For two distinct labels let $d=X_j-X_i$, $D=Y_j-Y_i$ and $\eta=(C_i^\top C_i)^{-1}C_i^\top d$. At radius $r>0$ the additional convex constraint
$$
        |D-J_i\eta|\le (2d\cdot D-|d|^2)/(2r)                      \tag{3}
$$
implies both ordered signs at source $i$. The absolute normal component of $D$ is at most the left side and $|D|^2$ exceeds the numerator by $|D-d|^2$. At the base position both estimates are equalities. For a nonzero chord active at the base position the normal component is nonzero, so again the two estimates are first-order exact. Swapping the labels supplies the reverse order. Registered rigid motions and reflections may be applied to their respective labels before forming these expressions. Sampling (2) or (3) only controls the sampled sites or pairs. A whole closed tube requires the corresponding global control and an embedded position.

The [earlier prescribed-metric acceleration inequality](R938-a-six-dimensional-linear-matrix-inequality-controls-all-material-covariant-accelerations-of-a-single-cartesian-surface.md) uses a fixed target connection and a lower metric budget. Here the frozen induced connection, the affine lower bound for the new Gram matrix, and (2) give the finite test tangent to the actual base curvature.
