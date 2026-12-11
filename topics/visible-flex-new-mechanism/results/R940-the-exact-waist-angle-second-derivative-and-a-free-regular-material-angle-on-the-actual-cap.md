# The waist angle second derivative and a free regular material angle on the physical cap

**Boundary identity and full relative tensor.** Use the [moving horizontal waist](./R940-the-horizontal-cap-forces-a-full-angular-third-area-jet-at-the-moving-waist.md) with coordinates $a,u$ and fixed common metric $df^2/W+W\,d\Theta^2$. Here $C$ is the waist perimeter divided by $2\pi$, $D=z'(0)>0$, $W(0)=C^2$ and $W'(0)=0$. In particular
\[
 f(a,0)=0,\quad f_u(a,0)=CD,\quad
 \Theta(a,0)=S_t(a)/C,\quad S_t'(a)=\rho_t(a).
\]
A clock-dependent spatially constant phase can be subtracted from $\Theta$ without changing the metric. The material displacement calculation uses the prescribed phase.

## The exact mixed derivative

The horizontal support immersion satisfies
\[
 X_a=(h+h_{aa})d(a),\quad
 X_u=h_u n(a)+h_{au}d(a)+z'e_z .
\]
At the waist $h_u=0$ and $h_{uu}=-K_0D^2\rho_t$. Thus $g_{au}=0$ and $(g_{au})_u=-K_0D^2\rho_t(\rho_t)_a$. From the material side,
\[
 g_{au}= f_a f_u/W+W\Theta_a\Theta_u .
\]
It follows that $\Theta_u=0$ there. Since $f_a=f_{au}=0$ on the waist, differentiation gives
\[
 C\rho_t\Theta_{uu}=-K_0D^2\rho_t(\rho_t)_a,\qquad
 \boxed{\Theta_{uu}(a,0)=-K_0D^2(\rho_t)_a/C}.
\]
The argument only needs the indicated waist derivatives. For the prescribed analytic jets they all exist. In particular a direct longitude basis fixing the second derivative to zero would impose a false restriction for a noncircular waist with nonzero $K_0$.

One actual baseline uses the scalar endpoint polynomials
\[
 b_0=1-10u^3+15u^4-6u^5,\qquad b_2=u^2(1-u)^3/2.
\]
Take
\[
 \Theta=a+b_0(S_t/C-a)-b_2 K_0D^2(\rho_t)_a/C+
       \sum_{j=1}^m \psi_j(u,t)\sin(2ja).
\]
Each free $\psi_j$ is a quintic spline with the first three and last two clamped coefficients zero. Thus it vanishes through order two at the waist and through order one at the pole. Reflection across the waist preserves the second-order jets. The retained order-two polar term gives $\Theta=a+O_2((1-u)^2)$, where two angular or radial derivatives have the corresponding bounded Taylor behavior. This term is permitted.

Indeed $f=A-P^2(1-u)^2/2+O_2((1-u)^4)$ with $P>0$, and the physical horizontal part is $P(1-u)n(a)+O_2((1-u)^3)$. In the target polar plane the map $\sqrt{2(A-f)}\,n(\Theta)$ has the same linear part and a remainder of order three with differentiated estimates. In Cartesian polar coordinates its remainder and its first two derivatives are bounded by multiples of $r^3,r^2,r$, respectively. It therefore extends as a $C^2$ local diffeomorphism at the pole. If $f_u>0$ and $\Theta_a f_u-\Theta_u f_a>0$ throughout the punctured cap with $0<f<A$, each level of $f$ is an angular graph. On it the lifted angle has positive derivative and degree one. The registration is then globally invertible on the entire cap and matches the reflected cap.

## Full relative tensor from the two free coordinates

Write $g$ for the physical metric, $q=|df|_g^2/W$, $c=\langle df,d\Theta\rangle_g$ and $z=W|d\Theta|_g^2$. The matrix
\[
 T=\begin{pmatrix}q&c\\c&z\end{pmatrix}
\]
is the Gram matrix of the two target coframe rows in the physical inverse metric. Its determinant is $(\Theta_a f_u-\Theta_u f_a)^2/\det g$. For a positive registration the eigenvalues of the physical metric relative to the fixed target are the reciprocals of the two eigenvalues of $T$. This follows by writing the coframe in any orthonormal physical basis as a matrix $L$ and using the common spectrum of $LL^T$ and $L^TL$.

For covectors $v,w$ on an immersion $X$, let $v^i=g^{ij}v_j$ and $v^\sharp_X=v^i X_i$, with the same conventions for $w$. Then
\[
 \delta\langle v,w\rangle_g=
 w^i\delta v_i+v^i\delta w_i-
 \sum_i(v^i w^\sharp_X+w^i v^\sharp_X)\cdot\delta X_i .
\]
This is the inverse-matrix derivative. Apply it to $df,d\Theta$ and apply the product rule to $W$ to obtain all three rows. The derivative of $W$ includes both the common parameters and the varying value of $f$. Near the pole the [stable combined derivative](./R940-stable-evaluation-and-complete-common-area-derivatives-near-the-actual-cap-pole.md) avoids subtraction of large terms.

For a unit eigenvector $(x,y)$ the eigenvalue variation is $x^2\delta q+2xy\delta c+y^2\delta z$ at simple spectrum. The upper and lower strain prices use $1-1/\lambda_+$ and $1/\lambda_- -1$, whose derivatives are $\delta\lambda_+/\lambda_+^2$ and $-\delta\lambda_-/\lambda_-^2$. At a repeated eigenvalue one may use the two-sided directional spectral formulas, or retain the differentiable three-component squared loss alone. A positive-threshold hinge vanishes near the unit matrix.

The direct angle is no longer required to be the primitive of an approximate one-form. That primitive remains available for initialization from recovered physical arrays. At exact zero strain, the norm and orthogonality equations and positive orientation give the same angular one-form. No trace of the old objective is needed in the three-component loss. The [implicit physical derivative](./R940-corrected-implicit-physical-derivatives-and-normal-matrices-on-the-actual-registered-cap.md) still acts on the same two global integrals.
