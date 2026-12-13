# A fixed principal operator for the moving belt and a separate inverse for the material angles

**Proved.** The change of characteristic phase in the [two-cycle calculation](R940-the-first-angular-resonance-can-be-controlled-and-two-reversible-orbits-locked-on-thick-half-spheres.md) can be treated as a separate coordinate equation. In the formulation here the prescribed optical length can be irrational relative to $\pi$. We take a negative belt with a **simple** zero of the Gaussian curvature on its outer latitude. The statements apply to smooth fields through that latitude on the one-sided belt, and the scalar differential identity also holds on the positive side wherever the same coordinate form holds.

* In the prescribed coordinates the geometric part of the linearized Codazzi equation reduces to $\partial_t^2+k(t)\partial_z^2$ plus terms of order zero. There is no first-order perturbation in that scalar equation. At the rotational reference specified below the terms of order zero vanish too.
* The change of material coordinates is recovered separately by two scalar transports with fixed speeds. There is exactly one mean compatibility test. A change of the reference optical length controls it at the rotational surface. For $|\sin(j\gamma)|\ge c/j$ on the nonzero even frequencies, the inverse coordinate equation is smooth through the parabolic edge, with a fixed finite loss in derivatives.
* The identities apply to the differential at an approximate solution with explicit residual terms. They separate the transport denominators from the denominators of the geometric equation.

This does not require a prior assertion that a finite-order angular return can be realized. The coordinate form is a restriction on the unknown immersion. Establishing a complete inverse including the positive cap and solving the nonlinear equations at fixed nonzero amplitude are still required.

## Coordinates and the exact equations

Let $t_0\le t\le 0$, with angular variable $z$ of period $2\pi$ and coefficient fields of period $\pi$. Prescribe a smooth function $k=k(t)$, negative before zero, with $k(0)=0$, $k'(0)>0$. Set
$$
              d(t)=\sqrt{-k(t)},\qquad \gamma=\int_{t_0}^0 d(t)\,dt .
$$
Let $G$ be a smooth metric on the material cylinder, with angular variable $\theta$ and longitudinal coordinate $x$. Include an unknown change of material coordinates $Y(t,z)=(x,\theta)$, and write $g=Y^*G$ and $K=K_g$. Require $K/k$ positive smooth across zero with its continuous value there. Use the second form and constants
$$
   I\!I=\rho\big(k\,dt^2+dz^2\big),\qquad
      h=\log(K/k),\quad
      \rho=\sqrt{\det g}\,e^{h/2},\quad s=e^{-h/4}.                         \tag{1}
$$
The angular sign is chosen to agree with the derivative of the outward normal on the rotational examples. Equation (1) gives the Gauss equation identically. The two asymptotic directions on the open negative belt are $\partial_t\pm d\partial_z$, so the return in $z$ is translation by $2\gamma$.

Use Christoffel symbols $\Gamma$ of $g$. For a symmetric tensor $L$ denote by $C_1(L),C_2(L)$ the two expressions
$$
        \nabla_t L_{zz}-\nabla_z L_{tz},\qquad
        \nabla_z L_{tt}-\nabla_t L_{tz}.
$$
Set
$$
 \begin{aligned}
 R_1&=\Gamma^t_{tt}+k\Gamma^t_{zz}+h_t/2,\\
 R_2&=\Gamma^z_{tt}+k\Gamma^z_{zz}+k h_z/2 .
 \end{aligned}
$$
Then $C_i(I\!I)=\rho R_i$. Indeed the first equation divided by $\rho$ gives
$(\log\rho)_t-\Gamma^z_{tz}+k\Gamma^t_{zz}$ and the second gives $k(\log\rho)_z-k\Gamma^t_{tz}+\Gamma^z_{tt}$. Use the two traces of the Christoffel symbols for the derivatives of $\log\sqrt{\det g}$.

In particular the Codazzi system for $Y$ can be written
$$
  Y_{tt}+kY_{zz}+\Gamma_G(Y)(Y_t,Y_t)+k\Gamma_G(Y)(Y_z,Y_z)
                   +\tfrac12 h_tY_t+\tfrac12 k h_zY_z=0.                 \tag{2}
$$
This follows by applying $dY$ to $(R_1,R_2)$ and the transformation law of the connection. Here $h$ uses the composition of the prescribed curvature with $Y$. At a simple zero the quotient is smooth under the fixed latitude condition $x(0,z)=x_b$ when $K_G$ has its simple zero there and the change is transverse with the indicated sign. The factorization follows by integrating the $t$ derivative from zero.

For example take the [coordinates of the rotational calculation](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md), translated so $t=x-x_b$, $z=\theta$. Use a smooth profile with $f''=k f$ and $f>0$, putting $A^2=1+(f')^2$. Then
$$
     G=A^2 f^{-4}dt^2+f^{-2}dz^2,\qquad
     K=k f^4/A^4,\qquad
     \rho=1/(A f),\quad s=A/f .                                         \tag{3}
$$
The angular and meridian entries of the actual second form are $\rho$ and $k\rho$. The profile is freely prescribed near a waist with $f(0\text{ in }x)=1$ and $f'(0\text{ in }x)=0$, subject to positivity on the strip. In the following calculations $k$ can also extend to a smooth positive function on a further interval. The principal operator in (2) and below always uses that same fixed $k$.

## The geometrical differential

First fix the metric and vary the second form subject to the differential of Gauss. Its most general symmetric variation is
$$
               L=s\big(-k p\,dt^2+2q\,dt\,dz+p\,dz^2\big).
$$
Indeed the determinant condition is $L_{tt}+k L_{zz}=0$, also at the parabolic point. Define
$$
  a=k\Gamma^t_{zz}+\Gamma^z_{tz}+h_t/4,\qquad
  b=\Gamma^t_{tz}-\Gamma^z_{zz}-h_z/4 .
$$
Directly,
$$
 \begin{aligned}
       C_1(L)/s &=p_t-q_z-a p-b q,\\
      -C_2(L)/s &=q_t+k p_z-(k b+R_2)p+(a-R_1)q .                         \tag{4}
 \end{aligned}
$$
For example the coefficients of $p,q$ in $C_2(L)/s$ after the two leading derivatives are $k h_z/4+k\Gamma^t_{tz}+\Gamma^z_{tt}$ and $h_t/4+\Gamma^t_{tt}-\Gamma^z_{tz}$. These are exactly $k b+R_2,-a+R_1$. The signs in (4) use the different order of the two covariant derivatives in our definitions of $C_i$.

Write the inhomogeneous equations in the form
$$
     p_t=q_z+a p+b q+F,\qquad
     q_t=-k p_z+k b p-a q+H .                                            \tag{5}
$$
For (4) the residual terms $R_2p+R_1q$ are included in $H$ when present. Differentiate the first equation in $t$ and substitute the second and the undifferentiated first equation. The $p_z$ terms $k b p_z$ and $-k b p_z$ cancel, as do $-a q_z$ and $a q_z$. The result is
$$
 \boxed{\
   p_{tt}+k p_{zz}=
       (a_t+a^2+k b_z+k b^2)p+(b_t-a_z)q
                  +F_t+H_z+aF+bH .}                                    \tag{6}
$$
There is no division by $k$. At an exact solution $R_i=0$, so $F,H$ can be the prescribed right sides alone. At (3) one has
$$
  \Gamma^t_{zz}=f'f/A^2,\qquad
  \Gamma^z_{tz}=-f'/f,\qquad
  h_t/4=f'/f-k f'f/A^2 .
$$
Thus $a=b=0$ identically, even if the prescribed function $k$ varies with $t$. For $k$ affine across a simple zero the Fourier equations of (6) at the reference are the Airy equations.

Conversely (6) and the second equation of (5) suffice when the first is imposed at one boundary. In fact the defect $p_t-q_z-a p-b q-F$ has derivative equal to $-a$ times itself by (6). Alternatively use the first equation to recover $q$ with angular parity. For $p,F,a$ even in $z$ and $b$ odd, the equation
$$
             q_z+b q=p_t-a p-F
$$
has a unique odd $\pi$-periodic solution if and only if the right side integrated over $[0,\pi]$ against $\exp(\int_0^z b(t,\xi)d\xi)$ is zero. This follows by the integrating factor and $q(t,0)=0$. If (6) also holds with $H$ odd, the second defect $q_t+k p_z-k b p+a q-H$ satisfies $(\partial_z+b)$ applied to it equal to zero, and oddness gives its vanishing. Thus one must keep the indicated mean constraint when using this latter scalar reduction. At a boundary where $q=0$, the first equation gives $p_t=a p+F$.

## Recovering the coordinate change

We give the differential for the formulation in which (1) holds identically on the negative belt. Work at an arbitrary admissible $Y$. Write its variation as $dY\,\zeta$, $\zeta=\xi\partial_t+\omega\partial_z$. Let $g_1$ denote any direct material metric variation pulled back by the original $Y$. Suppose the curvature latitude stays fixed and the direct variation
$$
              m=\tfrac12\delta_{\rm direct}\log(|K|\det g)
$$
extends smoothly through zero. This holds, for example, if the metric variations are zero near that latitude. The full metric variation is $\mathcal L_\zeta g+g_1$, with $\mathcal L$ denoting the Lie derivative. Decompose the full second form variation as
$$
            \delta I\!I=\mathcal L_\zeta I\!I +m I\!I+L.                 \tag{7}
$$
The remaining $L$ satisfies the fixed-metric linear Gauss condition by naturality of determinant and curvature, first where $k\ne0$ and then by continuity. For (7) to preserve (1) we need its mixed entry to vanish and its $tt$ entry to be $k$ times its $zz$ entry. These two equations imply the full required change of $\rho$ by Gauss on the open belt and continuity at the endpoint. With $\chi=s/\rho$ they are precisely
$$
 \begin{aligned}
       \omega_t+k\xi_z&=-\chi q,\\
       \xi_t+\frac{k'}{2k}\xi-\omega_z&=\chi p .                           \tag{8}
 \end{aligned}
$$
Indeed the mixed Lie derivative is $\rho(\omega_t+k\xi_z)$, and the $tt$ entry minus $k$ times the $zz$ entry of that derivative is $\rho(k'\xi+2k(\xi_t-\omega_z))$. In particular the direct scalar $m$ cancels.

For clarity, at a moving metric the differential of the Codazzi tensor is obtained by adding to $C(L)$ the direct variation from $(g_1,mI\!I)$ and the Lie derivative of the original Codazzi tensor. This is a tensor statement before taking the two components and follows by differentiating the pullback under the flow of $\zeta$. Consequently the coordinate recovery enters the Codazzi differential only through the current residual and its first derivatives. At an exact solution this coupling vanishes.

Prescribe the waist and the parabolic latitude as fixed material levels, so
$$
                        \xi(t_0,z)=\xi(0,z)=0.
$$
At the waist angular registration is free with odd parity. If the material angular coordinate has zero $t$ derivative there, its linearized version also has zero $t$ derivative for $q=0$ on that boundary. Indeed $\omega_t=0$ there by (8), since $\xi_z=0$, and the other terms in the variation of that derivative vanish by the boundary conditions. This is the corresponding first-order condition for an orthogonal material meridian at the waist.

Assume $\chi,p$ even, $q$ odd, all smooth of period $\pi$, and
$$
        |\sin(j\gamma)|\ge c/j\quad(j=2,4,\ldots).                        \tag{9}
$$
There is a unique smooth solution of (8) with $\xi$ even and $\omega$ odd if and only if
$$
                 \int_{t_0}^0 d(t)\,\langle\chi p\rangle_z\,dt=0.          \tag{10}
$$
For each integer $r\ge0$ it obeys the estimate
$$
     \|\xi\|_{C^r}+\|\omega\|_{C^r}
      \le C_r\big(\|\chi p\|_{C^{r+4}}+\|\chi q\|_{C^{r+4}}\big).          \tag{11}
$$
The constants depend on the fixed strip, $k,c$ and $r$. In particular none depends on the unknown angular speed in material coordinates.

To prove it put $U_\pm=\omega\pm d\xi$. Then
$$
          (\partial_t\mp d\partial_z) U_\pm=-\chi q\pm d\chi p.
$$
Take $U_+(t_0,z)=U_-(t_0,z)=l(z)$ odd. The two solutions satisfy $U_-(t,z)=-U_+(t,-z)$. Integrating the positive equation gives at the endpoint
$$
 U_+(0,z)=l(z+\gamma)+
   \int_{t_0}^0 (-\chi q+d\chi p)
                    \left(t,z+\int_t^0 d(\tau)\,d\tau\right)dt .          \tag{12}
$$
Equality of the two endpoint traces requires this expression to be odd. Its mean is precisely (10). At every nonzero even frequency the cosine term determines the sine coefficient of $l$ by division by $\sin(j\gamma)$. This proves uniqueness and smoothness in angle. For example its angular derivatives through order $r$ are bounded by a constant times the angular $C^{r+3}$ norms of the two inputs: integrate by parts $r+3$ times and sum $j^{-2}$ using (9). The characteristic integrals give the same bound for $\omega=(U_++U_-)/2$ uniformly in $t$.

The endpoint identity gives $d\xi\to0$ at zero. Hence on the open strip
$$
      \xi(t,z)=-\frac1{d(t)}\int_t^0 d(\tau)(\omega_z+\chi p)(\tau,z)\,d\tau .
$$
Write $d(t)=\sqrt{-t}\,d_0(t)$ with $d_0$ positive smooth. Substitution $\tau=ut$ gives
$$
      \frac{\xi(t,z)}{t}=
              \int_0^1\sqrt u\,\frac{d_0(ut)}{d_0(t)}
                          (\omega_z+\chi p)(ut,z)\,du .
$$
Thus $\xi$ extends continuously with value zero and the required angular bounds using one more derivative of $\omega$. The first equation of (8) and the second written as
$\xi_t=\omega_z+\chi p-\big(tk'/(2k)\big)(\xi/t)$ give the remaining derivatives inductively. In increasing the number of $t$ derivatives by one at fixed total order at most $r$, the integral for $\xi/t$ uses at most the previous number of $t$ derivatives and one more $z$ derivative. This proves smoothness and (11), without any loss growing with $r$.

Finally, take a direct variation among the rotational profiles (3), with $k_{\rm mat}$ changing at fixed $x$ away from the zero latitude and with the original reference $k$ in (1) retained as the target coordinate form. For the direct rotational solution the material second form is $\rho_{\rm mat}(k_{\rm mat}\,dx^2+d\theta^2)$. At the base point, subtract its $tt$ variation from $k$ times its $zz$ variation in (7) before changing coordinates. The result gives
$$
        \chi p=-\frac{\delta k_{\rm mat}}{2k},\qquad q=0.
$$
Consequently the left side of (10) is minus the variation of $\int_{t_0}^0\sqrt{-k_{\rm mat}}\,dt$. A smooth nonnegative nonzero variation of $k_{\rm mat}$ supported in the open belt gives a nonzero value. This shows the transversality of that one mean equation for the rotational metric variation. The remaining task is to treat the geometry and the positive-side boundary response with estimates compatible with (9), (10) and the single resonance used for the input.
