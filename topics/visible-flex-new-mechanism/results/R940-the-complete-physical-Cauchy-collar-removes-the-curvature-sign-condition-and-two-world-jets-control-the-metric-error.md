# Full Cauchy data and the metric error on one physical disk

Let $g=e^{h}|dz|^2$ be a positive $C^2$ metric on the closed unit disk. Let $F$ be a $C^2$ immersion on that disk. Write $G=F^*e$, $\sigma=|F_x\times F_y|$, $v=(\log\sigma-h)/2$, and $\Phi=F_z\cdot F_z$ using the complex bilinear Euclidean product. Put $B_{ij}=N\cdot F_{ij}$ with either choice of unit normal. The determinant $\det_g B=\det B/\det g$ is independent of that choice.

## Exact disk with arbitrary curvature sign

Suppose $(\Delta_g F)^\top=0$ in the disk, $G=g$ on its boundary, and $\partial_\nu(\log\sigma-h)=0$ on the boundary. The last hypothesis follows when the physical Cauchy data match through two derivatives to an isometric outer collar. If $\det_g B=K_g$ on the disk, then $G=g$ throughout the disk.

Indeed $\partial_{\bar z}\Phi=2F_{z\bar z}\cdot F_z=0$, while the true boundary Gram gives $\Phi=0$ along the entire boundary. Hence $\Phi=0$ throughout and $G=e^{2v}g$. Writing the conformal curvature change and the Euclidean Gauss equation gives the distributional identity
$$
 (\Delta_0-b)v=e,\qquad
 b=e^hK_g\frac{1-e^{-2v}}{v},\qquad
 e=-e^{h-2v}(\det_g B-K_g).
$$
Use the continuous value $2$ for the quotient at zero. These identities hold for a $C^2$ immersion by smoothing in local charts and passing to the curvature two-form of its continuous connection. A direct two-form computation is given below. Both $v$ and its normal derivative vanish on the boundary. Its extension by zero has distributional Laplacian given by the zero extension of $bv+e$. This belongs to $L^2$, so Fourier transformation gives the zero extension in $H^2(\mathbb R^2)$.

For $\tau>0$ put $w=e^{\tau x}v$. The self-adjoint operator $\Delta+\tau^2$ commutes with the skew-adjoint operator $-2\tau\partial_x$. Their real cross term on the whole plane vanishes. Every horizontal slice of the support has width at most two. The one-dimensional Dirichlet Poincaré inequality therefore gives
$$
 \|e^{\tau x}\Delta_0v\|_2^2
 =\|(\Delta+\tau^2)w\|_2^2+4\tau^2\|\partial_x w\|_2^2
 \ge \pi^2\tau^2\|w\|_2^2 .
$$
The integration identity follows by smooth compactly supported approximation in $H^2$. Poincaré applies to the limiting $w$ itself. With $b_0=\|b\|_\infty$ and $\pi\tau>b_0$, this proves
$$
 \|v\|_2\le \frac{e^{2\tau}}{\pi\tau-b_0}\|e\|_2,\qquad
 \|v\|_\infty\le (2\pi)^{-1/2}
 \left(1+\frac{b_0 e^{2\tau}}{\pi\tau-b_0}\right)\|e\|_2 .
$$
For the second bound use the disk Dirichlet Green function $G_z$, for which $0\le G_z(\zeta)\le (2\pi)^{-1}\log(2/|\zeta-z|)$ and $\sup_z\|G_z\|_2\le(2\pi)^{-1/2}$. The exact determinant makes $e=0$. The argument allows any bounded $b$, including either sign of $K_g$. The [Dirichlet potential criterion](R940-all-harmonic-loads-and-one-normal-Hessian-determinant-test-the-complete-positive-cap-with-its-physical-Cauchy-rim.md) still gives a different bound when the boundary normal derivative is unavailable.

## A computable two-jet estimate away from exact conformality

Take the compatible orientation $E_1=F_x/|F_x|$, $N=(F_x\times F_y)/\sigma$, $E_2=N\times E_1$. In the conformal coordinate plane use $*dx=dy$, $*dy=-dx$. Form the continuous one-form
$$
 \alpha=\langle dE_1,E_2\rangle-\tfrac12 *d\log\sigma .
$$
For a conformal immersion this form vanishes. In general $d\langle dE_1,E_2\rangle=-K_G\,dA_G$ and $K_G\,dA_G=e^{h-2v}\det_gB\,dx\,dy$. Also $d(*df)=(\Delta_0 f)\,dx\,dy$. Thus
$$
 \Delta_0v=e^hK_g-e^{h-2v}\det_gB-\operatorname{curl}\alpha .
$$
These are distributional formulas. Smooth immersion approximations converge in $C^2$, preserve rank on compact subsets, converge uniformly in their connection one-forms and converge uniformly in the curvature densities computed from their two physical derivatives. This proves the stated identities without differentiating a $C^2$ map three times.

Let $|v|\le M$, $A_M=(e^{2M}-1)/M$, with $A_0=2$. For a nonnegative continuous $W$, write $T_W$ for the supremum of the zero-trace solution to $-\Delta_g u=W$. The values for radial data reduce to the one-dimensional integral in the Dirichlet criterion. Let $v_1$ have the boundary trace of $v$ and solve $-\Delta_0v_1=\operatorname{curl}\alpha$. Integration by parts against $G_z$ gives
$$
 \|v_1\|_\infty\le D,\qquad D=\|v|_{\partial}\|_\infty+2\|\alpha\|_\infty .
$$
Here $|\nabla_\zeta G_z|\le1/(\pi|\zeta-z|)$ and the disk integral of $|\zeta-z|^{-1}$ is at most $2\pi$ by symmetric decreasing rearrangement. For $v_2=v-v_1$, Kato's inequality now applies after the distributional curl has been removed. The coefficient of $v_2$ is $K_g(1-e^{-2v})/v$ for the $g$-Laplacian. Comparing with the three nonnegative Green potentials gives, whenever $A_MT_{(K_g)_-}<1$,
$$
 \|v\|_\infty\le D+
 \frac{A_M T_{|K_g|}D+e^{2M}T_1\|\det_gB-K_g\|_\infty}
 {1-A_M T_{(K_g)_-}}.
$$
The factor $v_1$ contributes at most $A_M|K_g|D$ pointwise.

Independently, $\Phi$ has continuous first derivatives and the disk Cauchy transform has $L^\infty$ norm at most two as a map from its right-hand side. Subtract that transform of $\partial_{\bar z}\Phi$ to obtain a holomorphic function and use its boundary values. This yields
$$
 \|\Phi\|_\infty\le\|\Phi|_{\partial}\|_\infty+4\|\partial_{\bar z}\Phi\|_\infty .
$$
With zero boundary trace the direct Cauchy–Pompeiu formula gives coefficient two. The exact two logarithmic eigenvalues of $g^{-1}G$ are
$$
 2v\ \pm\ \operatorname{arsinh}\!\left(2|\Phi| e^{-h-2v}\right).
$$
The preceding two bounds therefore control the actual uniform material metric error using only the world two-jets, the chosen target and boundary data. Finite node evaluations require a separate continuous enclosure. These statements give global sufficient tests on an immersed disk. Existence of such a disk with the required joined physical boundary, reach and amplitude still requires a construction.
