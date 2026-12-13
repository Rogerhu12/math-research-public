# A single shift and a single optical row between two simple turns

**Proved.** In the [full negative annulus](./R940-a-full-negative-belt-between-two-independent-positive-ends.md), both arithmetic conditions of (2) coincide on the actual geometric coefficients. The differential for the material chart has a single scalar obstruction and one angular normalization even in the absence of symmetry across that annulus. The two ends here are the two simple zeros of curvature. In particular the interior cut used for the linear inverse is neither a material marker nor a prescribed shape curve.

## Computing the shift

Use a global negative chart with $B=\rho(k\,dt^2+dz^2)$, $k=k(t)<0$ in the interior and simple zeros at the ends. The length $\int\sqrt{-k}\,dt$ is $2\gamma$. Write $u$ for the signed primitive of $\sqrt{-k}$ centered at the optical midpoint. On the interior $B=\rho(-du^2+dz^2)$. On either half introduce the outward coordinate $t_i$ with
$$
       u=\epsilon_i\int_{-A}^{t_i}\sqrt{-w}\,dw,\qquad
     \epsilon_1=-1,\quad \epsilon_2=1,\quad A=(3\gamma/2)^{2/3}.
$$
It gives $B=\rho(t_i\,dt_i^2+dz^2)$. The outward coordinate is smooth to that simple turn with nonzero endpoint derivative: the remaining integral of $\sqrt{-k}$ is distance to the endpoint to power $3/2$ times a smooth strictly positive function. Conversely one can use the two Airy charts, identifying their middle collars via $u$. The change to $u$ is only used away from the simple turns.

With $g$ the pulled-back metric let $h_i=\log(K/t_i)$ and $s_i=e^{-h_i/4}$. In the $u$ chart use $k=-1$. At the cut
$$
      s_i=A^{1/4}s_u,\qquad
      p_i=A^{-1/4}p_u,\qquad q_i=\epsilon_i A^{1/4}q_u.
$$
Here the last two formulas follow by expressing the very same fixed-assignment variation $L_{zz}=s p$, $L_{tz}=s q$ in both charts. Thus the exact interior traces are precisely (1) of the full-annulus calculation.

Use the [geometric differential](./R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md), with
$$
           a_i=t_i\Gamma^{t_i}_{zz}+\Gamma^z_{t_i z}
                              +\tfrac14\partial_{t_i}\log(K/t_i).
$$
Near the cut $\Gamma^{t_i}_{zz}=\Gamma^u_{zz}/u_{t_i}$ and $\Gamma^z_{t_i z}=u_{t_i}\Gamma^z_{uz}$. At the cut the two derivatives $u_{t_i}$ are opposite. Hence all connection terms and the derivatives of $\log(-K)$ cancel in the sum, leaving
$$
             a_1(-A,z)+a_2(-A,z)=\frac1{2A}.
$$
This uses the matching chart and is valid independently of the Codazzi residual. If the subtracted residual version of $a_i$ is used as in the large closed-sphere inverse, those subtractions likewise cancel: $C_1(B)/\rho$ has one transverse tensor index and hence opposite signs and equal scale. It follows, with $C,D$ defined in the full-annulus proof, that
$$
           D-\frac7{72\gamma}
              = C+\frac{1}{4A^{3/2}}-\frac7{72\gamma}
              = C+\frac5{72\gamma}.                                     \tag{1}
$$

In particular at a rotational solution in coordinates $y,z$ with $f_{yy}=B_0(y)f$ in the convention (3) of the geometric differential, let $y=\psi_i(t_i)$ satisfy $B_0(\psi_i)(\psi_i')^2=t_i$. On the original chart $a=b=0$. The rescaling by $|\psi_i'|$ gives
$$
  p_i=|\psi_i'|^{-1/2}p_y,\qquad
  q_i=\operatorname{sgn}(\psi_i')|\psi_i'|^{1/2}q_y .
$$
Here $p_y,q_y$ label components in the original chart. Differentiating the first relation, or transforming the connection, gives $a_i=-\psi_i''/(2\psi_i')$, $b_i=0$. Consequently
$$
 V_i=-\tfrac12\{\psi_i,t_i\},\qquad
       \{\psi,t\}=\psi'''/\psi'-\tfrac32(\psi''/\psi')^2 .               \tag{2}
$$
The actual shift is thus computable without any singular material endpoint coefficient.

## No additional angular rows

Return to the global increasing coordinate $t$ with endpoints $l_0,l_1$. The material assignment $Y$ is allowed to change on the entire annulus, with each turn kept on its given material parallel. There is no restriction at the optical midpoint. For a variation $dY(\xi,\omega)$ and $\chi=s/\rho$, write $d=\sqrt{-k}$. By (7),(8) of the geometric differential,
$$
   \omega_t+k\xi_z=-\chi q,\qquad
        \xi_t+\frac{k'}{2k}\xi-\omega_z=\chi p,\qquad
                 \xi(l_0)=\xi(l_1)=0.                                 \tag{3}
$$
A direct curvature variation of the permitted type contributes to the common scale of the angular and meridian entries and cancels here. In particular this holds when changing the profile on the interior or with fixed simple-zero latitudes. The compatibility condition is
$$
                        \int_{l_0}^{l_1} d\langle\chi p\rangle\,dt=0.   \tag{4}
$$
The same expression is the **sum** of the two outward integrals from the cut, since $d\,|dt|$ is optical measure and $\chi p$ is the ratio of angular components. Fix the mean of the material angle minus $z$ at $l_0$. At the differential level this prescribes the mean of $\theta_z(l_0,z)\omega(l_0,z)$, with $\langle\theta_z\rangle=1$.

Indeed $U_\pm=\omega\pm d\xi$ obey
$$
       (\partial_t\mp d\partial_z)U_\pm=-\chi q\pm d\chi p.
$$
At $l_0$ their common value is a function $w(z)$. At $l_1$ equality of the two terminal values calls for
$$
 w(z+2\gamma)-w(z-2\gamma)
   =\int_{l_0}^{l_1}
       \big[(-\chi q-d\chi p)(t,z-J(t))
              -(-\chi q+d\chi p)(t,z+J(t))\big]dt,\qquad
 J(t)=\int_t^{l_1}d(\tau)d\tau .
$$
Its mean is precisely (4) with factor $-2$. On every signed nonzero even mode $j$ the divisor is $2i\sin(2j\gamma)$ with absolute value at least $c/|j|$ since $\gamma/\pi$ is quadratic irrational. In fact the minimal polynomial evaluated at the nearest rational of denominator $2|j|$ gives this bound. The remaining constant in $w$ is determined with coefficient one by the angular normalization. In the meridian-mirror invariant sector one may simply take the odd $w$.

After solving for the common endpoint value the characteristic integrals bound angular derivatives of $\omega$ through order $r$ by angular derivatives of $\chi p,\chi q$ through $r+3$, and the prescribed normalization with its fixed multiplier. At either endpoint $e$ the formula
$$
           \xi(t,z)=\frac1{d(t)}\int_e^t d(s)
                                      (\omega_z+\chi p)(s,z)\,ds
$$
is valid by (4) and the matching just proved. Substitute $s=e+\lambda(t-e)$ to write $\xi/(t-e)$ as an integral against $\sqrt\lambda$ times a smooth ratio of nonzero factors. This gives the zero trace at both ends. Differentiate the first equation of (3) to recover $t$ derivatives of $\omega$ and use this integral for $\xi$ on the two endpoint collars, with ordinary recovery on their interior complement. This proves the same four-derivative loss as (11) of the geometric differential. The angular normalization costs only a scalar times a low norm of $\theta_z$ since its mean is fixed.

All constructions on the open middle collar agree smoothly when the data are variations on the global chart. Specifically the geometric first-order equations, transformed to the $u$ variable, determine all transverse derivatives successively from the common traces and smooth sources. This holds also for residual-subtracted coefficients because they transform with the indicated tensor factors. The two scalar transports then use those common data in one coordinate. At either turn continue variations of $Y$ by the usual fixed smooth extension into the corresponding positive side. There is no extra condition on the value of $Y$ where the two interior coordinates meet.