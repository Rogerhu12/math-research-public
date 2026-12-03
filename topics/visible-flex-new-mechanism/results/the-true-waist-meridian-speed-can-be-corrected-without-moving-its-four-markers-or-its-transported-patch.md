# A meridian clock at the waist can be corrected while the transported open patch stays fixed

Use the material labels $(t,u)$ of [the seventeenth physical map](../notes/a-new-material-foliation-lowers-the-phase-obstruction-and-exposes-the-unprotected-waist-clock.md). The equator is $t=0$; the lower half is its spatial reflection. Both seventeenth fields are unchanged throughout $|t|\le .009$ in the original labels. On the smaller original swept circular sector the map is the actual unit-arclength cylinder for $|t|\le .007$. Nothing in the four-axis material witness requires an unchanged **transverse** coordinate outside this sector.

Let $\gamma(u)$ be the true planar equator in physical arclength, $r=|\gamma|>0$, and $\mu(u)$ the fixed fifteenth angular mask, equal to one throughout the marked swept sector. Write $E(t,u)$ for the original Green latitude, with $E(0,u)=0$. Near the equator the chosen latitude is $\eta=(1-\mu)E+\mu\,\operatorname{arsinh}(t/r)$. The longitude equals the true polar longitude of $\gamma$ there, and the physical radius is even in $t$, equal to $r$ at zero. In $X=(R\operatorname{sech}\eta\cos\theta,R\operatorname{sech}\eta\sin\theta,R\tanh\eta)$ this gives
$$
X(0,u)=(\gamma(u),0),\quad X_u=(\gamma',0),\quad X_t=k(u)e_z,\qquad k=1+(1-\mu)(rE_t(0,u)-1).
$$
In particular $k=1$ on the entire hard patch. For a positive exact field use $k$ itself. The numerical implementation may first apply a $C^2$ positive saturation $k_*$ that equals $k$ on a reported interval, includes $1$ in its identity range, and globally obeys $0<m\le k_*\le M$. Where it saturates the resulting meridian Gram coefficient is $(k/k_*)^2$, which must be recorded. The three jets of $rE_t$ in $u$ come from the true equator and derivatives of the same archived Fourier and radial-spline definition of $E$.

Suppose the previous positive radial chart is $s_0(t,u)$, equal to $t$ on the waist collar. Pick $0<a<b$ and an even $C^2$ cutoff $\chi(|s_0|)$, equal to one through $a$ and zero from $b$. Take one minus quintic smoothstep at $x=\log(|s_0|/a)/\log(b/a)$ between these two endpoints. Replace the radial label and define longitude by
$$
s=s_0[1+\chi(|s_0|)(k_*(u)-1)],\qquad \phi=u+q(s,u).
$$
The previous or fitted $q$ has $1+q_u|_s>0$ and is identically zero in an open collar of $s=0$ and of the pole. For the first triangular coordinate change,
$$
\frac{\partial s}{\partial s_0}=1+(k_*-1)(\chi+s_0\chi').
$$
Here $\chi+s_0\chi'\le1$ and $\chi+s_0\chi'\ge-15/[8\log(b/a)]$. Thus the derivative is bounded below by the minimum of $m$ and $1-15\max(M-1,0)/[8\log(b/a)]$. A positive lower bound and the unchanged endpoints give a global circle-by-interval diffeomorphism, with no assumption about $\partial_u k_*$. The log cutoff is constant around zero, so the signed radial map is odd and linear there, with the angular coefficients $C^2$. It glues in $C^2$ across the equator. On the original swept sector $s_0=t$, $k_*=1$; throughout its protected width $q=0$. The chart is exactly the identity there and at all waist points ($t=0,\phi=u$). The four-point displacement bound and any four marks rigidly carried inside that patch are therefore preserved as material statements.

The transformed physical meridian speed at $s=0$ is $k/k_*$, and its tangent is normal to the equatorial tangent. Hence outside saturation all three equator coefficients are exactly $1,0,1$ in these coordinates on the ideal field. The operation by itself does not move the physical surface and preserves its true reach. A separately fitted radius deformation requires its own new geometric check. For a numerical candidate one must freeze the entire $\theta$-independent comparison metric, verify the actual finite waist jets and protected sector, resolve the remaining maximum at positive or polar latitudes, and reevaluate the whole material phase on independent positions.
