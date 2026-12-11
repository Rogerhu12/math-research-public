# R1798. Moving polar disks on the balanced metric with a nonuniform time transition

Fix either physical input of [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md) and its balanced root, or any of the four [R1751](R1751-two-sided-reach-on-four-pairs-of-closed-isometric-jacobi-spheres.md) inputs. In the material coordinates of [R1794](R1794-eight-polar-limits-under-a-one-term-logarithmic-estimate.md) there is a motion of a **whole disk including its actual pole** with the following properties.

* The maps at $t=0,1$ coincide with the two actual embeddings there. The family is continuous in spatial $C^2$ on a fixed sufficiently small disk. Its principal curvatures tend uniformly to zero at the pole.
* With $r=|\xi|$, $\ell=ky$ and the very same fixed metric $g$, the full relative first-form error is $O(r^2/\ell^4)$, uniformly in angle and time. The Hessian determinant error for the actual pole-normal heights is $O(\ell^{-4})$.
* At every fixed interior time the leading height direction at the pole is the mixed quadratic, while at the endpoints it is the two opposite diagonal quadratics. There is no uniform leading expansion in time. This realizes a way around the discrete-limit obstruction in R1794 with continuous second derivatives at the material pole.

The same construction works independently at the southern pole. These estimates let one fix a nonzero disk meeting any one requested tolerance. Shrinking a disk to obtain another tolerance is **not** refinement on a fixed input. The result gives neither an exact local isometry for the intervening times nor a joining annulus to the moving belt.

## The rotating leading term

Subtract the common pole position and use horizontal and vertical ambient coordinates $(H,u)$ at the north end. Keep $A,d_0,d_2$ of R1794 (2). Write $\tau=\log\ell$ and set
$$
 \phi=\arg(\cos(\pi t)+ i \ell^2\sin(\pi t))\in[0,\pi],\qquad
 p=q-\phi/2,\qquad f=A\cos 2p .
$$
For finite $\ell$ this is continuous through both time endpoints. The essential differential equation is
$$
                 \dot\phi=\partial_\tau\phi=\sin 2\phi .
$$
Consequently all fixed-order $\tau$ derivatives are bounded uniformly in time, even though $\phi$ changes on a time scale of order $\ell^{-2}$ near each end. Put $f=e^t M e$ with $e=(\cos q,\sin q)$, $M$ traceless, $\det M=-A^2$ and $J=\operatorname{adj}M=-M$. Use polar orthonormal frames in the material Cartesian coordinate plane. For $g_1=e^t N e$ put
$$
 P_{g_1}=2(Ne\otimes e+e\otimes Ne)+g_1(I-2e\otimes e).
$$
By $r\partial_r\ell=-1+O(1/\ell)$ and $r\partial_r(r\partial_r\ell)=O(1/\ell^2)$,
$$
 D^2(r^2 f/\ell)=2M/\ell+P_{f-\dot f}/\ell^2+O(\ell^{-3}).
$$
Indeed the first derivative of $M/\ell$ in $\log r$ is $(M-\dot M)/\ell^2+O(\ell^{-3})$, and its second is $O(\ell^{-3})$. Using $M^2=A^2 I$ and $M\dot M+\dot M M=0$ gives
$$
 J:P_{f-\dot f}=-4A^2+2f^2-2f\dot f .
$$
The required correction to match the original determinant at order $\ell^{-3}$ in addition to the constant contribution of $d_2$ is
$$
 \begin{aligned}
 2f_0^2-2f^2+2f\dot f
  &=A^2\{(\cos2\phi-1)\cos4p+(\dot\phi-\sin2\phi)\sin4p\}\\
  &= C\cos4p,\qquad C=A^2(\cos2\phi-1).
 \end{aligned}
$$
Here $f_0=A\cos 2q$. Thus the angular derivative incompatibility at the four characteristic rays cancels **before** angular smoothing.

## A periodic correction on both sides of all four rays

For $f=A\cos2p$ let $\mathcal L_f v=fv''-f'v'$ where primes differentiate in $p$. There is an even periodic $C^{1,1}$ solution of $\mathcal L_f v=\cos 4p$ with no second harmonic. Take the unique solution orthogonal to the second harmonic of
$$
       v''+4v=(4\cos2p-\pi\operatorname{sgn}(\cos2p))/A .                  \tag{1}
$$
The forcing is orthogonal to both kernel vectors since $\int_0^{2\pi}|\cos2p|\,dp=4$. Existence follows by integrating the constant-coefficient equation with periodic boundary conditions. The solution has bounded second derivative and is smooth with bounded third derivative on each open sector up to its one-sided edges. In distributions
$$
 (\mathcal L_f v)'= f(v''+4v)'=-4\sin4p .
$$
The jumps on the right of (1) disappear on multiplication by $f$. The mean of $\mathcal L_f v$ is $2\langle f''v\rangle=0$, fixing the additive constant.

Take a nonnegative even smooth convolution kernel of mass one supported on $[-1,1]$, for instance the normalized $\exp(-1/(1-x^2))$ on the open interval extended by zero. Denote the periodic smoothing at width $\delta=1/\ell$ by $v_\delta$. Then
$$
 \|\mathcal L_f v_\delta-\cos4p\|_\infty=O(\delta),\qquad
 \|v_\delta\|_{C^2}=O(1),\qquad \|v_\delta\|_{C^3}=O(\ell).
$$
For the first estimate commute the smoothing past $f,f'$ using their Lipschitz bounds and $v'',v'$ bounded. For the last put one derivative on the kernel. The same second and third derivative bounds hold after any fixed number of $\delta\partial_\delta$ derivatives with the angle fixed, by the bounded rescaled kernel norms.

## An actual height with the prescribed end values

Put
$$
 u_t^*=r^2\left\{\frac f\ell+
 \frac{d_0+d_2\cos2p+C v_{1/\ell}(p)}{\ell^2}\right\},\qquad
 u_t=u_t^*+(1-t)(u_+-u_0^*)+t(u_--u_1^*).
$$
The endpoint remainders have order $O(r^2/\ell^3)$ with scaled spatial derivatives through three by the explicit reference functions of R1794. In particular the extra affine horizontal-to-vertical term has the smaller order $O(r^3/\ell^3)$. Since $C=0$ at either endpoint and the sign of $\cos 2p$ reverses, the endpoint values are exact. For the order $\ell^{-2}$ Hessian coefficient, the correction uses the ordinary homogeneous Hessian with $\ell$ fixed: differentiating a coefficient radially costs one extra factor $1/\ell$, including derivatives of the angular shift and the smoothing width. Moreover $\mathcal L_f(d_0+d_2\cos2p)=4Ad_2$, independent of the phase. The determinant expansion and the smoothing estimate now give, uniformly,
$$
 \det D^2u_t-\det D^2u_\pm=O(\ell^{-4}),\qquad
 |du_t|=O(r/\ell),\quad |D^2 u_t|=O(1/\ell),\quad |D^3 u_t|=O(1/(r\ell)).
$$
The last bound allows the factor $\ell$ from differentiating the smoothed second angular derivative. This is also where retaining a finite transition width around each characteristic matters.

## Recovering the horizontal components, including the mixed entry

For a row one-form $a$ on the material plane define
$$
 \mathcal P a(\xi)=\int_0^1 a(s\xi)\cdot\xi\,ds .
$$
Then $d\mathcal P a-a$ has length at most $r\int_0^1 s|\operatorname{curl}a(s\xi)|\,ds$ by differentiation and integration by parts. More precisely its $j$th component is the integral of $s\xi_i(\partial_j a_i-\partial_i a_j)(s\xi)$ with summation over $i$. Differentiating this remainder costs a term involving the curl and one involving $r$ times its first derivative with another factor $s$ inside the integral.

Use ordinary Cartesian derivatives and let
$$
 E=\tfrac12((1-t)du_+^{\otimes2}+tdu_-^{\otimes2}-du_t^{\otimes2}),\qquad
 c_i=\partial_1 E_{i2}-\partial_2 E_{i1}.
$$
Here $E$ is a symmetric matrix, $c$ is interpreted as a one-form. The curl of $c$ is
$$
 \partial_{11}E_{22}+\partial_{22}E_{11}-2\partial_{12}E_{12}
 =\det D^2u_t-(1-t)\det D^2u_+-t\det D^2u_-=O(\ell^{-4}).
$$
This cancellation follows by the product rule. Put
$$
 \omega=\mathcal P c,\qquad
 B=E+\omega\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 W_i=\mathcal P(B_{i\cdot}).
$$
The two row curls of $B$ are exactly $c-d\omega=O(r/\ell^4)$. Thus $DW=B+O(r^2/\ell^4)$, whose symmetric part realizes the desired $E$ to this order.

For regularity, $E=O(r^2/\ell^2)$ and $DE=O(r/\ell^2)$ by the height bounds. One has $D(\operatorname{curl}c)=O(1/(r\ell^2))$ directly by differentiating the determinant expression. The differentiated radial remainder formula first gives $D(c-d\omega)=O(\ell^{-2})$ and then $D(DW-B)=O(r/\ell^2)$. In using the integral formula one may start at a positive lower cutoff and take its limit, since the displayed bounds with their radial weights are integrable. Also $\omega=O(r^2/\ell^2)$ and $d\omega=O(r/\ell^2)$. Consequently $DW=O(r^2/\ell^2)$, $D^2 W=O(r/\ell^2)$ and the construction extends strongly in $C^2$ at zero, uniformly in time.

Let $A_0=DH_\pm(0)$, the common invertible horizontal block of the actual endpoint tangent. Define
$$
 H_t=(1-t)H_++tH_-+A_0^{-\top}W.
$$
At either endpoint $E=0$ identically, so neither horizontal map is changed. From the polar estimates,
$DH_\pm=A_0+O(r/\ell^2)$, including the tilt term from the common vertical profile. Squaring the differential of the linear interpolation subtracts $t(1-t)(DH_+-DH_-)^\top(DH_+-DH_-)$ from the averaged horizontal metric, a term $O(r^2/\ell^4)$. The added field contributes $2E+O(r^2/\ell^4)$ including its square. This cancels the full vertical deficit, giving
$$
      (DH_t)^\top DH_t+du_t^{\otimes2}=g+O(r^2/\ell^4).
$$
The fixed $g$ is uniformly positive in the Cartesian chart. The same order therefore holds for the operator norm of the relative error and against every material unit direction.

On a sufficiently small disk $A_0^{-1}H_t$ has derivative uniformly close to the identity. Segment integration gives injectivity, and the graphs have second derivatives tending uniformly to zero at the pole. Continuity in time on compact punctured annuli together with the uniform bounds at zero proves continuity in the strong spatial $C^2$ norm on the whole disk. The change of limiting coefficient at $t=0,1$ is compatible with this norm because the unscaled curvatures vanish. Nothing here permits matching just positions at a future cut. Both spatial derivatives and the second derivatives must agree for an actual merged movie.
