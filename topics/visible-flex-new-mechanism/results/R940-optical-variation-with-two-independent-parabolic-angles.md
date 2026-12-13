# Optical variation with two independent parabolic angles

**Proved.** Use the [positive waist with two simple turns](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md), one negative annulus per half. For the smoothed references tending to the [large positive fourth harmonic example](./R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md), take the smoothing small enough and fixed, then $e\ne0$ small enough. In the meridian mirror sector the fixed-metric geometric inverse with free pole, one auxiliary scalar forcing and one prescribed cosine amplitude remains invertible if the optical row is prescribed in place of the cosine amplitude. In fact the signed, averaged angle differential on the unit cosine shot is
$$
                \mathcal D=2 e C_*+o(|e|),\qquad 3.05775<C_*<3.05776.    \tag{1}
$$
The sign of $\mathcal D$ is opposite the sign of the row in (4) of the [assignment proof](./R940-a-single-shift-and-a-single-optical-row-between-two-simple-turns.md).

## Physical data for the test

Keep the metric and computing assignment of each genuine solution fixed in the geometric step. Take the solution of the homogeneous equations with allowed forcing $\Omega S\sin(2\theta)$, regular differential at the pole, zero mixed boundary trace at the waist and unit prescribed variation of the second cosine coefficient of $u$ there. Use the physical material coordinates and the notation of (2) of the positive-waist proof, and write $P=\dot u,Q=\dot v$ for this shot. Put $Y=Y_2$, $R=Y'/2$, using the reference. Then
$$
  (u,v)=e(Y\cos2\theta,R\sin2\theta)+O(e^2),\quad
  (P,Q)=(Y\cos2\theta,R\sin2\theta)+o(1)
$$
on compact strips, with spare angular derivatives, by the continuity of the prescribed-amplitude inverse. Subscripts zero on profile quantities in limiting expressions will be implicit. With $D=f f'$ the exact physical equations are
$$
 u_x=v_\theta-D W,\quad v_x=-k u_\theta+G W_\theta,\quad
                W=(ku^2+v^2)/(1+Gu).
$$
These follow by Gauss elimination and Codazzi as in the [alternating case](./R940-a-nonzero-optical-derivative-on-the-actual-alternating-height-spheres.md). Their differential has only the second equation forced, outside the negative band. Write angular means with brackets. Then
$$
   \langle Q\rangle=0,\qquad \langle P\rangle=2e Z+o(|e|),\qquad
            Z'=-D(kY^2+R^2)/2,\quad Z(0)=0 .                             \tag{2}
$$
Indeed integrate the mean of the first equation and its differential from infinity. Both vanish there. On the constant tail $|u|+|v|=O(|e|f^{-2})$ and $|P|+|Q|=O(f^{-2})$ by the Cartesian second forms, as both coordinate fields have length $O(f^{-1})$ and $G$ is comparable to $f^2$. Multiplication of the quadratic expressions by $D=O(f^2)$ thus leaves integrable domination after division by $e^2$ and $2e$, respectively. The limits of $\langle u\rangle/e^2$ and $\langle P\rangle/(2e)$ coincide. The former vanishes at the waist since the closed unit-speed planar geodesic there has turning number one and turning density $1+u$. This uses closed periods of the actual solutions only.

## Endpoint densities

Let $a=x_-,h=x_+$, $b=\sqrt{-k}$ on this interval and $\tau(x)=\int_a^x b$ for the reference. Let $M$ be the positive characteristic from $a$ to $h$ in physical angles, and $\psi_a,\psi_h$ the two inverse angle assignments there. In computing angles the map is an exact translation. Thus
$$
   \theta'=\frac{b-Gv}{1+Gu},\qquad
   \psi_h(M(\theta))=\psi_a(\theta)+2\gamma .
$$
The ODE here uses the actual profile, by solving the null quadratic of the second form. Hold both $\psi$ fixed when differentiating the ODE in the unit shot. Then
$$
              \mathcal D=\langle\psi_a'(\theta)\psi_h'(M(\theta))
                                  \dot M(\theta)\rangle .
$$
Indeed in the fixed computing chart the slope variation is $-\chi(q+\sqrt{-k_{\rm comp}}\,p)$, in the variables of the assignment proof. Its mixed contribution has zero mean by angular mirror, and linear propagation of that slope to the end is by translation. Changing the input measure and output differential gives just the two densities displayed above.

On the reference put
$$
 \begin{aligned}
 L(x)&=-G(bY-iR)e^{2i\tau(x)},\qquad J(x)=\int_a^x L,\quad X+iI=J(h),\\
 H&=\int_a^h\{ bG(GY^2/2-Z)-\Im(L\bar J)\}\,dx .
 \end{aligned}
$$
In the unvaried propagation the first-order displacement is $e\Re(J(x)e^{2i\theta})$ up to $o(|e|)$, since the profile changes by $O(e^2)$ with fixed turns and a constant multiplier of $k$ throughout this band. The shot derivative is $\Re(J(x)e^{2i\theta})+o(1)$. Moreover
$$
                       \langle\dot M\rangle=2eH+o(|e|).
$$
For this last equality at fixed angle the velocity differential is
$-G(Q+bP)+G^2\{P(v+bu)+u(Q+bP)\}+O(e^2)$.
Its mean divided by $2e$ gives the first part of the integrand by (2). For the evaluation on the moving angle and the product of velocity derivative with the shot displacement the contributions to the mean are each $-e\Im(L\bar J)+o(|e|)$, by averaging the second harmonics. These expansions follow from the path integral equations, with bounded angular derivatives up to both ends.

The first-order assignments contain only the second harmonic by the linear equations at the reference, and are odd. Write $\psi_d=\mathrm{id}+e s_d\sin2\theta+o(|e|)$ for $d=a,h$. Substitution in the exact translation identity gives
$$
             s_h=-X/\sin(4\gamma),\qquad s_a=s_h\cos(4\gamma)-I .
$$
Thus the two densities contribute
$e\{s_a X+s_h(X\cos(4\gamma)+I\sin(4\gamma))\}+o(|e|)$, giving
$$
                        C_*= H-X I-X^2\cot(4\gamma).                     \tag{3}
$$

## Reproduction

In the two constant layers take $a=\log(173/100)/(21/10)$, $k=(21/10)^2$ up to $a$, $k=-(7/10)^2$ from $a$ to $h=a+2\gamma/(7/10)$, $\gamma=7\sqrt5\,\pi/100$. Run [the interval certificate](../scripts/r940_certify_the_positive_waist_two_turn_optical_change.js) with Node. It gives
$$
 \begin{aligned}
 -3.12079199514&<X<-3.12079199504,\\
 -1.08052098540&<I<-1.08052098530,\\
  2.35621228497&<H<2.35621228589,\\
  3.05775214884&<C_*<3.05775215050 .
 \end{aligned}
$$
There are 512 steps per layer, each mapped to length one. The ten entries are $f,f',Y,R,Z,\Re J,\Im J$, the integral defining $H$, and the cosine and sine of $2\tau$. Before $a$ the last five entries are frozen. On each step the script verifies strict enclosure of the first integral update on the full initial box enlarged by $1/2$, so the true solution stays inside by first exit. The Taylor coefficients up to degree nine come from the initial intervals and the degree ten remainder from that box by the same differential recurrences. Basic binary64 operations are padded by $2^{-49}$ times the larger endpoint magnitude plus $10^{-200}$, more than the rounding errors including the padding itself. Machin's formula uses alternating series through power 81, with the next terms below $10^{-56}$. The logarithm uses twice the hyperbolic arctangent at $73/273$ through power 125 with tail bounded by $2(73/273)^{127}/(127(1-(73/273)^2))<10^{-60}$. Root brackets are checked by interval powers.

Under the two-layer smoothing, (2) and the ODE for $f,Y$ converge uniformly on the normalized layers by bounded $L^1$ convergence of their coefficients, including the length factors. The same holds for the integrals involving the square root by its half-power modulus. Hence (1) follows for all sufficiently close smooth preparations with the stated gaps. The prescribed-amplitude problem is invertible with the forcing allowed, so its unit shot with nonzero optical derivative gives the claimed substitution by scalar elimination.
