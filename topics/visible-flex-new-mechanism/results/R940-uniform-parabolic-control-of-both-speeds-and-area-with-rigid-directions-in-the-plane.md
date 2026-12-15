# A uniformly parabolic flow for both speeds and area, with rigid directions in the plane

**Proved.** Let $(M,g)$ be a fixed smooth closed surface and $Y$ a smooth embedding in $\mathbb R^3$ with image $S$ of reach at least $R$. Let $\lambda\ge\mu$ be the two speeds over $g$, and write $J=\lambda\mu$. Suppose
$$
 0<u\le .0002,\qquad \Lambda=1+u,\qquad \theta=1+.8u,\qquad
 \lambda\le\Lambda,\quad \mu\ge1/\theta,\quad J\ge1.                 \tag{1}
$$
There is a reparametrization flow $U:M\to S$ starting at $Y$ for a time $s_0>0$ with
$$
 \lambda_s\le\Lambda+Cs,\qquad \mu_s\ge1/\theta-Cs,\qquad
 J_s\ge1-Cs,\qquad \|U_s-Y\|_\infty\le C\sqrt{s}.                    \tag{2}
$$
The constants may depend on $g,R$ and a positive lower bound for $u$. No higher derivatives of the images are required for uniformity. The flow is isometry equivariant and continuous in smooth families. It has the positive-time gradient compactness below.

In planar limits at any vanishing scales, hitting $\Lambda$ anywhere at positive time fixes one direction of stretch on the entire plane at that time. Hitting $1/\theta$ anywhere similarly fixes a direction. These two contacts at different points on one time slice force the whole solution up to that slice to be affine. A contact at $\Lambda$ is incompatible with $J=1$ anywhere on the same slice. These assertions allow $u$ to vary with positive limit.

## Tensor and barriers

Use the [cutoffs](./R940-diffusion-in-the-smaller-singular-direction-separates-the-lower-and-upper-contacts.md#direction-of-change) $b,f,B$ there with fixed smooth step profiles and the displayed parameters (1). Write $w=\lambda+\mu$. In singular frames take
$$
 \begin{split}
 \alpha&=(1-Bf(\mu))\frac{2}{\lambda w}+Bf(\mu),\\
 \beta&=(1-B)\frac{2}{\mu w}+B,\qquad
 A=\operatorname{diag}(\alpha,\beta),\qquad c=1.00012,\\
 \partial_s U&=c A^{ij}\nabla_i\partial_j U.                       \tag{3}
 \end{split}
$$
As usual the derivatives are covariant in source and target. This tensor is smooth across coincident speeds. Indeed $B\ne0$, $f(\mu)\ne1$ implies $\lambda>\theta_1=\theta+(\Lambda-\theta)/3>1>\mu$. Otherwise near coincidence the only two tensors being blended are $I$ and $2(I+P/J)^{-1}/J$, $P=g^{-1}U^*g_S$, with the smooth symmetric weight $B$. Positivity is uniform on $.9<\mu\le\lambda<1.1$. The [same local existence and uniqueness theorem](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md#equation) applies to each smooth input.

Use the stationary point identities (5) in the cutoff proof with $\mathcal L=c^{-1}\partial_s-A^{ij}\nabla_{ij}$. For clarity put
$$
 \nabla dU^1=\begin{pmatrix}p&q\\q&r\end{pmatrix},\qquad
 \nabla dU^2=\begin{pmatrix}d&e\\e&h\end{pmatrix},\qquad
 \Delta=\lambda^2-\mu^2 .
$$
At the first upper speed contact in (2), $\beta=1$ in a neighborhood. For a simple speed $p=q=0$, giving
$$
 \mathcal L\lambda
   =\lambda(\mu^2K_S-K_g)
    -\frac{\alpha\lambda d^2+\lambda(r^2+e^2)+2\mu re}{\Delta}.
                                                                    \tag{4}
$$
The numerator is positive definite in $(d,r,e)$. For coincident speeds $A=I$ nearby and the entire Hessian vanishes at the contact by directional stationarity and metric compatibility. The directional tests in the linked proof give the same upper estimate without the quadratic.

At a first lower speed contact, $\mu<1$ and $\lambda\ge(1-Cs)/(1/\theta-Cs)>1$ for small time. Here $e=h=0$ and $\alpha=2/(\lambda w)$ locally. Thus
$$
 \mathcal L\mu
  =\alpha\mu(\lambda^2K_S-K_g)+
    \frac{\beta\mu r^2+\alpha\mu[q^2+d^2+(1+\mu/\lambda)qd]}{\Delta}. \tag{5}
$$
Indeed $2\lambda+\Delta\partial_\lambda\log\alpha=\mu(1+\mu/\lambda)$. The quadratic is positive definite in $(r,q,d)$.

At a first $J$ contact, $\lambda\le(1-Cs)/(1/\theta-Cs)<\theta_1$ by smallness of $s$, so $B=0$ locally. At that stationary point $\nabla(1/J)=0$. The [area identity](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md#the-two-cancellations) gives
$$
                         \mathcal L J=2(JK_S-K_g).
$$
The three estimates prove the bounds by the first contact principle with large strict $C$ since $|K_S|\le R^{-2}$. One may first add a vanishing strictly positive initial slack in all three barriers. The displayed contact neighborhoods remain valid for small slack and time depending only on the indicated data.

## Uniformity and passage to the plane

Take time so small that $\lambda\le1.000205$, $\mu\ge.999834$ and $J\ge.999995$. Both unscaled entries are convex combinations of one and numbers between
$$
                 1/(1.000205)^2\quad\text{and}\quad
                 2/(.999995+.999834^2),
$$
using $\mu w=J+\mu^2$. Each entry after multiplication by $c$ differs from one by less than $.00030$, so $\|cA-I\|_F<.000425$ in orthonormal coordinates. The choice of $c$ centers the coefficient for this estimate. In sufficiently small fixed charts,
$$
                 |(\partial_s-\Delta_{\mathbb R^2})U|
                    \le .0005 |D^2 U|+C_{g,R}.
$$
Here we used ambient components of $U$, the bound on the image second form and the uniform speed bound. Thus the [uniform regularization argument](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md#uniform-regularization) applies verbatim to this inequality. It gives displacement $O(\sqrt s)$ by comparison with the mollified initial positions, the scale invariant Hessian bound $\|D^2U\|_{L^2(Q_r)}\le Cr$ on interior cylinders with twice the radius available, and parabolic Hölder bounds of exponent $1/10$ on gradients at scales $\sqrt s$ away from zero. The coefficients in (3) are smooth on the retained compact jet ranges with a fixed positive lower bound on $u$. The same interior continuation for each smooth target gives the asserted uniform existence interval, uniqueness and dependence. Positive Jacobian and degree one give diffeomorphisms throughout.

As there, magnify distances by $h_j^{-1}$, $h_j\downarrow0$, and use time $s=h_j^2\tau$ about arbitrary feet and their original images. Passing to a subsequence on compact sets gives a plane-valued solution on $\mathbb R^2\times(0,T]$ for any fixed $T>0$. The maps converge locally uniformly through time zero, their gradients locally uniformly at positive times. The rescaled target normal term tends to zero since it is $O(h_j)$. The limiting solution obeys (3) with flat metrics and satisfies (1) with the limiting parameter. It is smooth at positive times with estimates through the top slice from below.

## Equality sets on the plane

Suppose at time $T$ the upper speed is $\Lambda$ at one point. Near a simple contact (4) holds up to a locally bounded drift times $\nabla\lambda$. Indeed on dropping stationarity, the non-curvature part is a quadratic in the Hessian, and subtracting its value at $p=q=0$ leaves terms containing $p$ or $q$, the two derivatives of $\lambda$. The strong maximum principle therefore applies. Near a repeated contact $A=I$, and $|dU|^2$ attains its upper bound $2\Lambda^2$. The heat equation gives $\mathcal L |dU|^2=-2|D^2U|^2$ there. Again equality holds locally backwards. On each positive time slice the upper contact set is closed and open if nonempty. Continuing backwards as in the [planar equality argument](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md#the-planar-equality-case) gives $\lambda=\Lambda$ everywhere through $T$.

At simple points (4) then forces $d=r=e=0$, and stationarity gives $p=q=0$. Only $h$ may remain. Hence the right and left upper singular lines are locally constant in space. Indeed differentiating $dU$ in the instantaneous singular frames leaves only the $(2,2)$ component of either spatial derivative, so the derivatives of both simple upper projections vanish. Repeated points on a fixed slice form an open as well as closed set by the preceding energy test. Thus the whole slice is either an affine similarity or has fixed simple upper lines. In either case $J\ge\Lambda/\theta>1$ everywhere.

If $\mu=1/\theta$ occurs instead, then $\lambda\ge\theta$ there and the speed is simple. The analogous drift subtraction at $e=h=0$ in (5) proves that $\mu=1/\theta$ throughout the plane up to $T$. Equation (5) leaves only $p$ possibly nonzero in the Hessian. Both lower singular lines are constant on each spatial slice by the same differentiation. If both kinds of speed contact occur on one slice, the Hessian is zero throughout the preceding positive times and (3) forces time independence. This proves the equality assertions. A single contact of only one kind allows the unused component of the Hessian and need not give an affine map.
