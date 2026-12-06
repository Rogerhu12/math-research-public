# One Schur direction in every component of the lower shoulder

Use the orthonormal tangent frame of the unmodified physical support surface. Write $p=h_z$, $k=h_{zz}$, $b=h_{z\phi}$, $\rho=h+h_{\phi\phi}>0$, and $a=\sqrt{1+p^2}$. Accumulate the signed ambient normal accelerations and the new Gram into the base symmetric matrix with entries $E,F,G$. Let $t=r\alpha$, where $\alpha$ multiplies the source second form after transporting its unit normal. For $E,t>0$, the first diagonal of the positive focal pencil is $E+t/(a\rho)$. Its Schur complement multiplied by $a^3/t$ is exactly

$$
 (G-F^2/E)a^3/t-k+\frac{(b+aF/E)^2}{\rho+t/(Ea)}.
$$

Indeed the pencil is the base matrix plus $t(1,-b/a)^{\otimes2}/(a\rho)$ minus $tk\,e_2^{\otimes2}/a^3$. For any fixed real $y$, expand the last quotient as $2y(b+aF/E)-y^2(\rho+t/(Ea))$ plus the nonnegative square $(b+aF/E-y(\rho+t/(Ea)))^2/(\rho+t/(Ea))$. A floating-point choice of $y$ interpreted as its exact dyadic value is enough. A tighter interval computation can retain the final square.

The three source second derivatives enter the affine part through one quantity,

$$
 L_y(h)=-h_{zz}+2yh_{z\phi}-y^2(h+h_{\phi\phi}).
$$

This form permits interval evaluation before the individual derivatives have been enclosed. Write $u=A(z)(\cos\phi,\sin\phi)$ for the normalized argument, $\sigma(z)$ for a stopped physical height, $H=|u|\,h(\sigma,\arg u)$, $w=u_z-yu_\phi$ and $\xi=\det(u,w)/|u|^2$. At fixed $(z,\phi)$ one has

$$
 L_y(H)=\nabla h_{\rm hom}(u)\cdot(2yu_{z\phi}-u_{zz})
 -2\sigma' h_z\frac{u\cdot w}{|u|}
 -|u|\big(h_{zz}\sigma'^2+2h_{z\phi}\sigma'\xi+\rho\,\xi^2+h_z\sigma''\big).
$$

Here $\nabla h_{\rm hom}$ is the gradient of the degree-one homogeneous extension at fixed donor height. The term $-y^2H$ cancels the angular-acceleration term because $u_{\phi\phi}=-u$. For a frozen profile the remaining homogeneous Hessian is the single square $\rho\det(u,w)^2/|u|^3$. A positive definite ellipsoidal profile uses $\det(M)\det(u,w)^2/(u^\mathsf{T}Mu)^{3/2}$ in the same place. Every radial weight $c(z)$ contributes $cL_y(h)+2c'(yh_\phi-h_z)-c''h$. These identities also apply to signed differences at a stopped-to-frozen splice.

The native atlas has four third partials on its refined physical cells. Inside a native cell the scalar $h_{zz}C^2+2h_{z\phi}CS+\rho S^2$, for fixed $C,S$, can therefore be enclosed from its center and its two signed derivatives. Allowing independent interval values of $C,S$ throughout that evaluation encloses the quadratic at the desired station and direction. The signed differences and all polynomial weight derivatives are included before applying the final determinant test.

Run 47613280078 first transported that atlas through the original 848,778 remaining cells. It proved 570,291 and left 278,487 to resolve, of which 96,239 meet a final compact correction and 182,248 are outside those corrections. All are in the same positive focal determinant. Six complete physical-height intervals now have every sector resolved. The other focal tests and transverse-flow sign have already passed on every parent cell. This result used 816.099416286 seconds and its archive is 15972593107, SHA-256 695f173ded05d6910f601d1f5012e728d895dcc883e13c031081ce6a124c6320. The new common-direction test operates on the retained residual cells at their previous resolution.

## Result of the common-direction evaluation

Run 47615329904 (job 145974058871) retested all 278,487 remaining cells at their original resolution. The new expression improved 96,005 lower determinant bounds. It proved 14,205 additional whole cells and left 264,282 unresolved, of which 94,186 intersect a compact ambient correction and 170,096 lie outside. No interval certified a negative determinant. The measured computation took 652.316383581 seconds. Artifact 15973826190 has SHA-256 `65f1c261b0be51fa85db97f2eda063ab0429dd3a4d0ee5409aea85e1f86aa5f5` and retains the surviving sectors by physical height, including the isolated limiting cells.
