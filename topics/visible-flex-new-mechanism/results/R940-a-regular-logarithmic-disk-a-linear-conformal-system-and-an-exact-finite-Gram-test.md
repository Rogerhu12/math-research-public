# A regular conformal disk with a linear angular equation and an exact full spectral test

**Proved.** Let the physical upper cap have horizontal support $h(u,a)$, height $z=H\sin(\pi u/2)$ and pole coefficient $P$. Use the endpoint expansions of the [horizontal support construction](./R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md). Put
$$
 y=1-u,\quad \rho=h+h_{aa},\quad w=\sqrt{z_u^2+h_u^2},
 \qquad b=h_{au}/w .
$$
Assume $\rho/y$ and $w$ stay positive up to the pole after the indicated cancellation. The physical metric is $w^2du^2+(\rho\,da+h_{au}\,du)^2$.

## Two free regular fields

Use disk radius and angle
$$
 r=y e^{-U},\qquad \ell=-\log r,\qquad \phi=\Theta-\pi t/2 .
$$
At the waist prescribe the normalized arclength $S_t(a)$, with $S_t(0)=0$ and $S_t'=\rho(0,a)/C$. Write $D=H\pi/2$, $\kappa=P\pi/2$, and let $K_0$ be the constant Gaussian curvature of the waist. Use the following ordinary endpoint jets.
$$
 \begin{array}{lll}
 U(0,a)=0,& U_u(0,a)=D/C-1,& U_{uu}(0,a)=-1,\\
 \Theta(0,a)=S_t(a),&\Theta_u(0,a)=0,&
 \Theta_{uu}(0,a)=-K_0 D^2 \rho_a(0,a)/C .
 \end{array}
$$
At the pole take $U=c+O_2(y^2)$, $\Theta=a+O_2(y^2)$, with $c$ a single constant. Here the remainders have the corresponding differentiated estimates up to order two, also after angular derivatives. The degree of the angular field is one. Use a reflected copy on the lower cap. Take the **one fixed comparison metric**
$$
 g=e^{2\lambda(q)}(dr^2+r^2 d\phi^2),\qquad q=r^2.
$$
Put $K_p=H^2/P^4$, $\lambda_0=\log\kappa+c$. Prescribe
$$
 \lambda(0)=\lambda_0,\quad \lambda'(0)=-K_p e^{2\lambda_0}/4,\qquad
 \lambda(1)=\log C,\quad \lambda'(1)=-1/2,\quad
 \lambda''(1)=1/2-K_0 C^2/4 .
$$
Indeed the curvature is $-4e^{-2\lambda}(\lambda'+q\lambda'')$. The circumference factor $J=r e^\lambda$ has zero meridional derivative at the waist. The unit disk with the signed distance from this boundary and the reflected copy give a regular $C^2$ metric. The metric in Cartesian coordinates at the center is $e^{2\lambda(q)}$ times the Euclidean metric. A convenient interpolation is
$$
 \lambda=\log(2C/(1+q))+(B+Gq)(1-q)^3+
 (1-K_0 C^2)q^2(1-q)^2/8 + f(q),
$$
where $B=\lambda_0-\log(2C)$, $G=1+3B-K_p e^{2\lambda_0}/4$ and $f$ vanishes to orders two and three at 0 and 1. The constant, linear and quadratic coefficients at the two ends give the stated jets.

The waist formulas give $\ell_u=D/C$ and $\ell_{uu}=0$, so inversion in signed distance and angular correction fit through second order. The angular second jet is the [necessary angular correction](./R940-the-exact-waist-angle-second-derivative-and-a-free-regular-material-angle-on-the-actual-cap.md). At the pole $r=e^{-c}y+O_2(y^3)$. Viewed in disk Cartesian coordinates the physical horizontal map is a rotation and scaling by $\kappa e^c$ plus a remainder of order three, with derivatives of orders two and one. The height is $H-H\pi^2 e^{2c}r^2/8+O_2(r^4)$. These are regular charts with exact matching metric at the waist and pole, including the limiting directions. Uniform estimates and continuous fields in these norms give the same $C^2$ continuity in time. If smoothness of the comparison metric across the waist beyond $C^2$ is desired, choose an even smooth function of signed $\ell$ for $\log J$ near zero with the same jets.

## Stable scalar tests on the entire cap

Define the four entries
$$
 C_1=yU_a/\rho,\quad D_1=y\Theta_a/\rho,\quad
 A_1=(1+yU_u)/w-b C_1,\quad B_1=y\Theta_u/w-bD_1,
 \qquad m=A_1D_1-B_1 C_1 .
$$
Assume $1+yU_u>0$ and $m>0$. This makes $\ell$ strictly increasing from zero to infinity at fixed $a$, with strictly increasing angle on each interior level because $\ell_u\Theta_a-\ell_a\Theta_u=mw\rho/y^2$. The degree and endpoint conditions give a global registration. Use the two exact linear conformality equations for fixed support,
$$
 A_1-D_1=0,\qquad B_1+C_1=0 .
$$
The unknowns in them are $U,\Theta$, including the common $c$. For finite errors put
$$
 \alpha=(A_1-D_1)/\sqrt m,\qquad \beta=(B_1+C_1)/\sqrt m,\qquad
 l=2\operatorname{arsinh}(\sqrt{\alpha^2+\beta^2}/2),\qquad
 e=2(\lambda(q)-U)+\log m .
$$
The physical metric relative to $g$ has eigenvalues **exactly** $\exp(-e+l)$ and $\exp(-e-l)$. To verify this, express the comparison coframe $(J\,d\ell,J\,d\phi)$ on the orthonormal physical directions $(\partial_u-h_{au}\partial_a/\rho)/w$ and $\partial_a/\rho$. The resulting matrix has columns $(A_1,B_1)$ and $(C_1,D_1)$ times $e^{\lambda-U}$. The ratio $\sigma_1/\sigma_2\ge1$ of its singular values satisfies
$$
 \frac{\sigma_1}{\sigma_2}+\frac{\sigma_2}{\sigma_1}-2
 =\frac{(A_1-D_1)^2+(B_1+C_1)^2}{m},
 \qquad \sigma_1\sigma_2=e^e .
$$
The logarithm of the ratio is $l$. Taking the reciprocal squares gives the assertion, including zero splitting. Thus the exact maximum absolute error at a point is
$$
 \max\{\operatorname{expm1}(-e+l),-\operatorname{expm1}(-e-l)\}.
$$
There is no derivative of a numerically fitted metric residual in this formula. The normalized area and the waist-to-pole length used in the four physical constraints are
$$
 A_*=\int_0^1 r e^{2\lambda(r^2)}\,dr,\qquad
 L_*=\int_0^1 e^{\lambda(r^2)}\,dr.
$$
The remaining global mean curvature target stays independent. These identities supply the analytic transformation for the [physical solver](../scripts/r940_solve_a_regular_logarithmic_disk_chart_and_a_shared_scalar_density_on_the_four_root_physical_cap.py). They do not assert that a computed family has passed the inequalities.
