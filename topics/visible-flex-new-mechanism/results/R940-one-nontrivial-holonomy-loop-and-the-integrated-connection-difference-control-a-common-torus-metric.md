# Controlling a registered metric using a holonomy loop and connection transport

Let $H,G$ be positive $C^1$ metrics on a connected compact oriented surface. Only loops with defined parallel transport are used. Set $A=\nabla^G-\nabla^H$. For a piecewise smooth path $\gamma$, put

$$
a(\gamma)=\int\|\operatorname{sym}_{G}(A_{\dot\gamma})\|_G.
$$

For an $H$-parallel vector $V$, the derivative of $\log G(V,V)$ is $2G(A_{\dot\gamma}V,V)/G(V,V)$. Integration compares the transported endpoint forms by factors $e^{\pm2a(\gamma)}$. Let one loop at $p$ have $H$-holonomy rotation angle $\theta$, with $\sin\theta\ne0$. Write $b=\tfrac12\log(\lambda_{\max}/\lambda_{\min})$ for the two eigenvalues of $H_p^{-1}G_p$. The transported and original forms at $p$ have equal determinant. Direct rotation of $\operatorname{diag}(e^b,e^{-b})$ in an $H$-orthonormal frame gives $\cosh d_T=1+2\sin^2\theta\sinh^2b$, where $d_T$ is the largest absolute log relative eigenvalue. Hence

$$
b\le\operatorname{arsinh}\!\left(\frac{\sinh a(\gamma)}{|\sin\theta|}\right).
$$

Suppose every point can be reached from $p$ along a path of cost at most $D_A$. If $c_p=\frac12\log\det(H_p^{-1}G_p)$, then all log eigenvalues of $H^{-1}G$ lie in $[c_p-b-2D_A,c_p+b+2D_A]$. Parallel transport of the determinant alone gives $|\tfrac12\log\det(H_x^{-1}G_x)-c_p|\le2D_A$. The area ratio $|M|_G/|M|_H$ is the $H$-area-weighted average of the density ratios. Therefore

$$
\sup_x d_T\!\left(G_x,\frac{|M|_G}{|M|_H}H_x\right)\le b+4D_A .
$$

Equal connections plus equal total area characterize equality of the metrics under the displayed nontrivial holonomy assumption. For a smooth nonflat orientable metric a sufficiently small loop about a point of nonzero curvature has such holonomy. For a flat torus with identity holonomy the anisotropy at one base point must instead be supplied. This is a sufficient bound for uniform metric error. Small uniform metric error alone need not control any connection difference.

For a registered immersion $X$, the full calculation uses only its two spatial jets. In an $H$-orthonormal frame form the world differential $T$, the covariant Hessian $D=\partial^2 X-\Gamma^H dX$ (transformed in both lower indices), and
$$
E_{abc}=\tfrac12(D_{ab}\cdot T_c+D_{ac}\cdot T_b)=\tfrac12(\nabla^H_a G)_{bc}.
$$
The symmetric part of $A$ is exactly $G^{-1}E$ in the last two components. Whitening those components with $G$ and taking the full Frobenius norm bounds $a$ per unit $H$-arclength. For a physical variation $V$, the complete derivative is $E(dV,D)+E(T,\nabla_H^2V)$, with the corresponding $dG=dV\,T^T+T\,dV^T$. The accompanying kernel computes these tensors and their derivatives. It does not discretely replace a transport integral by a maximum without a continuous enclosure, nor does it imply the time-dependent existence of isometric embeddings.
