# A finite-amplitude reciprocal solution and its two actual curvature defects

Use the family of physical oscillator metrics in [R647](../results/R647-a-harmonic-oscillator-sphere-with-a-fixed-open-patch-through-degree-two.md), with integer $J\ge12$. Here the material error is estimated for a whole interval of deformation parameters, without a Taylor truncation. We use rescaled coordinates $z=\sqrt J\,s$, $x=J\theta$ and measure curvature variables by $U=H$, $V=\sqrt J\,L$. Set $g=1-z^2$ and let $r=r(z/\sqrt J)$ with the notation of R647, so $r_{zz}=-g r/J^2$.

The true Gauss equation eliminates the remaining radial shape component at every point where $1+bU>0$. The exact two Codazzi equations from R647 are
$$
 U_z-V_x=-(rr_z/J)D_b,\qquad
 V_z-gU_x=\partial_x(bD_b),\qquad
 b=1+Jr_z^2,\qquad D_b=(V^2-gU^2)/(1+bU).
$$
All the input variables here refer to the same rotational metric. In particular $b$ differs from one on both polar tails.

Take an actual smooth real solution $h_{zz}=g h_{yy}$, $2\pi$ periodic in $y$, made from the even regular Hermite modes of indices $k=4l+1$:
$$
 h(z,y)=\sum_{k}h_k e^{iky}e^{-|k|z^2/2}
           \mathrm H_{2l}(\sqrt{|k|}z)/\mathrm H_{2l}(0)
$$
with conjugate negative frequencies understood. The disk interpolation in R647 provides nonconstant $h(0,\cdot)$ vanishing on an open arc, still with rapid Fourier decay. Then $h_z(0)=0$; finite speed on $|z|<1$ keeps $h=0$ on a smaller open diamond. For every fixed number of derivatives $h$ is bounded by $C e^{-z^2/5}$ uniformly in $y$. Indeed the differential equation and harmonic oscillator energy bound the normalized data at $z=\pm3$ polynomially in $|k|$; comparison against $e^{-|k|(z^2-9)/4}$ on the two exterior rays gives the estimate after summation and a strict decrease of exponent for derivatives.

For every sufficiently small but fixed $|\lambda|\le\lambda_0(h)$, form the real circle diffeomorphism $x=X(z,y)=y+\lambda h(z,y)$ and set
$$
 1+U=1/X_y,\qquad V=-X_z/X_y
$$
at its inverse $y=y(z,x)$. The material curvature imprint $U(0,x)$ varies nontrivially with $\lambda$. Both $U,V$ vanish on the protected diamond, and all their fixed finite derivatives are $O_h(|\lambda|e^{-z^2/5})$, reducing the exponent by an arbitrarily small amount if needed. These fields solve the following finite system exactly:
$$
 U_z=V_x,\qquad V_z=\partial_x[(V^2+gU)/(1+U)] .
$$
In fact $\mu=1+U$ and $v=X_z$ satisfy $\mu_z+(\mu v)_x=0$, and
$(\mu v)_z+(\mu v^2-g/\mu)_x=0$, by the linear equation for $X$. The latter identity uses $v_z+v v_x=X_{zz}=g X_{yy}$ at fixed material label and $(g/\mu)_x=gX_{yy}/X_y$. Thus the nonlinear change of variable is exact for every indicated parameter. Both fields decay at both ends and satisfy the genuine angular closure at the middle. In normal angle $\phi=y/J$ the closed plane waist has radius of curvature $d\theta/d\phi=X_y$ and length $2\pi$. Its two closure moments vanish because $X_y$ is $2\pi/J$-periodic in $\phi$; on the open unchanged arc the waist can be normalized to the same position and tangent.

For the actual physical metric, substituting this profile leaves precisely the two residuals (left side minus prescribed right side)
$$
 E_1=(rr_z/J)D_b,\qquad
 E_2=-\partial_x\left[{(b-1)(V^2-gU^2)\over(1+bU)(1+U)}\right] .
$$
Both rows are in physical rescaled material variables. The Gauss row itself is zero identically because the remaining shape component is chosen by the actual algebraic equation.

The following whole-line estimate gives explicit dependence on $J$ and $\lambda$. Positivity of $r$ and its equation imply $r\le e^{z^2/(2J)}$: up to $z=1$ the function is concave and no larger than one, and beyond that point the positive supersolution starts above it with a larger slope. Evenness gives the other half. Direct integration of the $r_{zz}$ equation yields, with $P=|z|+|z|^3/3$,
$$
 |rr_z|/J\le J^{-3}P e^{z^2/J},\qquad
 0\le b-1\le J^{-3}P^2e^{z^2/J}.
$$
Choose $\lambda_0(h)>0$ so that $|bU|\le1/2$ uniformly for $J\ge12$ using the displayed envelope and the Hermite decay. After differentiating once in $x$, the denominator derivatives involve $bU_x,U_x$, also uniformly bounded. Thus
$$
 \sup_{z,x}e^{z^2/8}(|E_1|+|E_2|)
       \le C(h)\,J^{-3}|\lambda|^2 .
$$
There is room in the exponent since $2/5-1/12>1/8$. Every fixed number of $x$ derivatives obeys the same estimate with a constant depending on its order and $h$. Derivatives in the original physical $\theta$ cost $J$ per derivative. In the true polar frame the three nonconstant shape increments are continuous and vanish at the poles: dividing $U,V/\sqrt J$ by $qw,w^2$ costs at most a polynomial times $e^{z^2/J}$ by the polar estimates, and the exact quadratic part has two Gaussian factors. The estimated Codazzi defects concern prescribed shape data. A closed immersion realizing those data exactly would require both defects to vanish or a polar-compatible correction. The estimate by itself does not supply that correction or a displacement of order the diameter.
