# The optimal scalar density of a marked torus at prescribed conformal coordinates, periods and area

**Proved.** Fix a degree-one, orientation-preserving smooth diffeomorphism $\Phi:M\to\mathbb R^2/\mathbb Z^2$ of a marked torus, a positive symmetric matrix $H$ with $\det H=1$, and a positive number $A$. Write $C=\Phi^*(H^{-1})$. The target family is
$$
g=(\lambda\circ\Phi)C,\qquad \lambda>0,\qquad \int_{\mathbb T^2}\lambda(z)\,dz=A.
$$
Every member has area $A$ and marked harmonic period matrix $H$. In the $z$ coordinate its conductivity $\sqrt{\det g}\,g^{-1}$ is the constant matrix $H$. Thus the coordinate differentials are the two marked harmonic forms and their Dirichlet inner products are the entries of $H$. All members have the same material chart $\Phi$.

Let $G_t$ be positive metrics continuous in $(p,t)$, for $t$ in a compact interval. At $p=\Phi^{-1}(z)$ define
$$
 a(z)=\min_t\lambda_{\min}(G_t,C),\qquad b(z)=\max_t\lambda_{\max}(G_t,C).
$$
The two functions are continuous and $0<a\le b$. The smallest relative error over **all positive continuous densities** is
$$
 e_* = \max\left\{\max_z\frac{b(z)-a(z)}{b(z)+a(z)},\quad
 \frac{1}{A}\int b(z)\,dz-1,\quad 1-\frac{1}{A}\int a(z)\,dz\right\}.
$$
Here relative error means the smallest $e$ satisfying $(1-e)g\preceq G_t\preceq(1+e)g$ on the whole material domain and time interval.

For $e<1$ the matrix inequalities at $z$ reduce to $L=b/(1+e)\le\lambda\le U=a/(1-e)$. Existence with the prescribed area requires $L\le U$ everywhere and $\int L\le A\le\int U$. These give the three displayed bounds. Conversely a constant convex combination of $L,U$ attains $A$. If $\int(U-L)=0$, then $L=U$ everywhere and this function already has area $A$. For $e\ge1$ only the lower function $L$ remains. The density $L+A-\int L$ attains the area whenever the second bound holds. The other two lower bounds are strictly less than one. This proves the formula in all cases. The infimum over smooth positive densities is the same: periodic convolution preserves the mean and converges uniformly to a continuous positive minimizer; its relative errors converge uniformly because the minimizer has a positive minimum.

The integrals in the formula are in $dz$. On an original material grid in $p$ the weight includes $\det D\Phi(p)$. The argument also gives the exact finite weighted minimax if one replaces these integrals by fixed positive weights of sum one; a quadrature of this type requires separate integration and interpolation estimates for a continuous certificate. No choice of $\Phi$ has been optimized in the theorem.

For a smooth positive implemented density, its intrinsic curvature in the same coordinate is
$$
K=\frac{\nabla\lambda^{\!T} H\nabla\lambda-\lambda\,\mathrm{tr}(H\nabla^2\lambda)}{2\lambda^3}.
$$
On the standard unit torus a nonnegative periodic tensor-product B-spline basis forms a partition of unity with equal basis integrals. Normalizing positive controls by their common mean therefore gives area $A$ exactly. Rational controls together with $H=\left(\begin{smallmatrix}a&b\\ b&(1+b^2)/a\end{smallmatrix}\right)$ for $a>0$ define a globally positive comparison tensor. The admissible curvature of this tensor and the true physical induced metrics remain independent checks.