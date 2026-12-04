# A linear matrix bound on horizontal support controls both principal curvatures through a nonconvex annulus

**Proved.** A complete annulus whose horizontal sections are strictly convex admits an affine sufficient condition for both signed physical curvature bounds. Its meridional curvature may change sign. Two original support jets can be used as linear boundary data. No angular slope bound or interpolation of independent spatial two-jets enters the calculation.

Let $n=(\cos\phi,\sin\phi,0)$, $\tau=(-\sin\phi,\cos\phi,0)$, and let $h(z,\phi)$ be a positive $C^3$ periodic horizontal support. Write $\rho=h+h_{\phi\phi}>0$, $a=\sqrt{1+h_z^2}$, and $b=h_{z\phi}$. The actual position and its outer unit normal are
$$
 X=h n+h_\phi\tau+z e_z,\qquad N=(n-h_z e_z)/a.
$$
Each constant-height curve has tangent $\rho\tau$, is strictly convex, and winds once around the vertical axis. The annulus is embedded. Direct differentiation gives, in $(z,\phi)$ and with second form $N\cdot X_{ij}$,
$$
 I=\begin{pmatrix}a^2+b^2&\rho b\\\rho b&\rho^2\end{pmatrix},\qquad
 II=a^{-1}\begin{pmatrix}h_{zz}&0\\0&-\rho\end{pmatrix}.       \tag{1}
$$
Thus the normal curvature of a horizontal section is $-1/(a\rho)$. Its planar curvature is $1/\rho$.

Fix $r>0$. At $a\rho>r$, the exact pair $I\pm rII\succeq0$ is equivalent to
$$
 -a^3/r+\frac{a b^2}{a\rho-r}\ \le h_{zz}\le\
 a^3/r+\frac{a b^2}{a\rho+r}.                                  \tag{2}
$$
At equality $a\rho=r$, use the original two matrices in (1). For a convex sufficient test choose any fixed $a_0\ge1$ with $a\ge a_0$ on the region considered. Impose
$$
 r h_{zz}\le a_0^3,\qquad
 \begin{pmatrix}a_0\rho-r&\sqrt r\,b\\
                 \sqrt r\,b&a_0^2+r h_{zz}/a_0\end{pmatrix}\succeq0 .       \tag{3}
$$
All these conditions are affine in $h$ and its partial derivatives. To verify (3) implies (1)'s bounds, set $t=r h_{zz}$. Both $a\rho-r$ and $a^2+t/a$ are nondecreasing for $a\ge a_0$ since $2a-t/a^2\ge a_0$. Consequently the same matrix with $a$ in place of $a_0$ is positive semidefinite, which gives the first determinant, including its zero diagonal case. The second determinant has the sign of $(a\rho+r)(a^2-t/a)+r b^2$, which is nonnegative since $t\le a_0^3\le a^3$. Its angular diagonal is positive. This proves $|\kappa_i|\le1/r$ everywhere. The universal choice $a_0=1$ needs no slope information. On a steeper fixed cell either affine inequality $\pm h_z\ge\sqrt{a_0^2-1}$ suffices for a larger $a_0$. Its sign and $a_0$ must be fixed before solving that convex subproblem.

The constraint $h>r$ gives $X_h\cdot N_h=h/a>r/a^2=r|N_h|^2$. For a complete closed sphere assembled with two real regular pole caps and an equatorial shoulder, each retained piece must obey the same signed axis-crossing inequality away from its poles and the same curvature budget. If the only vertical normals are at the two regular poles, the [global signed normal-coordinate result](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md) then gives reach at least $r$ for the assembled smooth sphere. The origin-ball constraint
$$
 h^2+h_\phi^2+z^2\le (5r)^2
$$
is also convex at fixed physical height and ensures the diameter requirement when it holds on all pieces. These conditions concern a single physical shape. A common rotational metric on it and a full material family remain separate requirements.

At a horizontal hard boundary, pull the true source to $(z,\phi)$ with $\phi=\arg(N_x+iN_y)$. If the true source is given in material coordinates $(s,u)$, the required inverse uses the actual Jacobian of $(z,\phi)$ and the positive orientation of the horizontal section. The three functions $h_i,h_{i,z},h_{i,zz}$ determine the six spatial boundary traces. Indeed $X$ also contains $h_\phi$, so the full comparison uses their angular derivatives through orders three, two and one respectively. At a slanted boundary, tangential differentiation of a trace mixes in higher $z$ derivatives; three slanted-edge values alone do not establish equality in a common material two-jet. A retained true open collar or separately verified reparametrization can handle those edges. A finite spline approximation of hard functions, finite cone witnesses, and convergence to a smooth hard donor each require their own estimates. The formulas above do not certify a numerical candidate without those checks.

## Reading a $C^2$ support in the true position azimuth

The physical position also admits a gauge needing only $h\in C^2$. At fixed world azimuth $\alpha$ its horizontal radius is
$$
 R(z,\alpha)=\min_{\cos(\alpha-\phi)>0}\frac{h(z,\phi)}{\cos(\alpha-\phi)}.
$$
Indeed the convex section is the intersection of the support half-planes and contains the axis in its interior. At the minimizing normal $\phi$, $\tan(\alpha-\phi)=h_\phi/h$ and $\partial_\phi\alpha=h\rho/(h^2+h_\phi^2)>0$. This gives a single periodic inverse modulo $2\pi$. For $\psi=\log R$ let $k=h_\phi$, $d=h_z$, $b=h_{z\phi}$, with all the support data evaluated at this inverse. The actual gradient is $(d/h,k/h)$. The Hessian in $(z,\alpha)$ is
$$
 \nabla^2\psi=
 \begin{pmatrix}
 h_{zz}/h-d^2/h^2&0\\ 0&R^2/h^2
 \end{pmatrix}
 -\frac{h}{\rho}
 \begin{pmatrix}b/h-dk/h^2\\-R^2/h^2\end{pmatrix}
 \begin{pmatrix}b/h-dk/h^2&-R^2/h^2\end{pmatrix}.             \tag{4}
$$
This is the implicit-minimum Hessian of $\log h-\log\cos(\alpha-\phi)$. Its second derivative in the minimized variable is $\rho/h>0$. Formula (4) yields $R_{ij}=R(\psi_{ij}+\psi_i\psi_j)$ and hence the full Cartesian two-jet of $(R e_\alpha,z)$ using only the actual support two-jet. In this physical gauge, matching the full support two-jet across a boundary gives a $C^2$ join whenever the genuine local inverse exists on both sides. This removes a third-derivative demand that occurs if the Gauss normal angle itself is retained as the spatial coordinate. The original material registration and any proposed rotational reference must still be realized on this one position.
