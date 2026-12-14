# Exact common angular speed by a $C^2$ retraction on the entire sphere movie

**Proved.** In the three-reflection, axis-exchanging class of [the signed equator](./R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md), the finite Cartesian fields in that result admit a single explicit normalization imposing the **exact same angular line element at all times**. The normalized fields are dense in the common-angular-speed subclass for the uniform spatial $C^2$ norm, including both poles. This requires no nonvertical-tangent assumption. In the open subclass having no vertical angular tangent, finite time and spatial expansions of the two tangent angles, mean height and common speed also have this density. These are the variables of [the full movie experiment](../scripts/r940_common_angular_speed_and_a_whole_movie_of_spheres_with_the_middle_pose_metric.py).

This addresses approximation with a fixed time interval and shared angular metric component. It does not show that both remaining metric components can be made common for a large motion.

## A global retraction

Use $t$ from the north pole to the south pole, $q$ the angle, and $a\in[-1,1]$ the time parameter. Let $Y$ satisfy the three coordinate reflections in material and ambient coordinates, axis exchange at opposite times, the common pole differential and the prescribed equator and first derivative of the signed-equator result. The argument also works under a common fixed scaling of those data. Assume continuity in time into spatial $C^2$ and $|Y_{a,q}|\ge c\sin t$ for a fixed $c>0$, as holds for such a compact family of immersions. The subscript $0$ denotes the middle pose. Put
$$
  W=|Y_{0,q}|,\qquad e_a=Y_{a,q}/|Y_{a,q}|,\qquad
  X_a=\langle Y_a\rangle+\mathcal I(W e_a),                              \tag{1}
$$
where $\mathcal I$ is the periodic mean-zero primitive of its mean-subtracted argument and brackets denote the angular mean. Each integrand has zero mean. Its horizontal components change sign under the material half turn, and its vertical component changes sign under $q\mapsto-q$. Thus $X_{a,q}=W e_a$ exactly. The mean lies on the vertical axis. Axis exchange is preserved since the common speed of the central pose is invariant under that exchange. All other symmetries are preserved by uniqueness of the primitive with specified mean.

At the prescribed equator $W e_a=Y_{a,q}$, and $\partial_t Y_{a,q}=0$ there by the prescribed constant first derivative. Consequently the positions and first derivatives there are unchanged. Every family with common angular speed is fixed by (1), as is the entire middle pose for arbitrary inputs.

We show that (1) is continuous in the asserted norm. Differentiating a normalized tangent twice naively would ask for three derivatives. Instead use
$$
  A=(Y_{0,q},Y_{a,q}),\quad B=(Y_0,Y_a),\qquad
  K(U,V)=|U|V/|V|-V .
$$
The correction is $\mathcal I K(A)$. Its second meridian derivative is
$$
 \mathcal I\!\left(D^2K(A)[A_t,A_t]\right)
   +DK(A)B_{tt}-\langle DK(A)B_{tt}\rangle
   -\mathcal I\!\left((\partial_q DK(A))B_{tt}\right).                  \tag{2}
$$
This follows from $A=B_q$ and angular integration by parts. The right side uses only second derivatives of positions. For $C^2$ data the identity follows by smooth approximation on any closed subcylinder of the open cylinder, or by distributional differentiation. First, mixed and second angular derivatives use only ordinary first derivatives of $A$.

At either pole let $r$ denote the distance in $t$ from that end, and let $p>0$ be the fixed scale of the horizontal pole derivative. With $\xi=(-\sin q,\cos q,0)$ the Cartesian Taylor formula and reflections give
$$
 \begin{aligned}
    A&=r (p\xi,p\xi)+r^2 D(q)+o(r^2),\\
    A_r&=(p\xi,p\xi)+2rD(q)+o(r),\\
    A_q&=r (p\xi',p\xi')+r^2D'(q)+o(r^2).
 \end{aligned}
$$
Both components of the pair $D$ are vertical. Indeed the horizontal positions are odd under the half turn, while height is even. These expansions through the indicated derivatives follow using the Cartesian two-jet of $B$. In particular $B_{rr}$ has a vertical limit in each slot, possibly angle dependent. The remainders are uniform for the compact time family, and likewise for a uniformly converging sequence in the stated $C^2$ norm together with its limit.

Write $A_0=(p\xi,p\xi)$. Then $K(A_0)=0$ and $DK(A_0)(u,v)=\xi\,\xi\cdot(u-v)$ kills vertical pairs. By degree-one homogeneity and the expansions,
$$
           K(A)=o(r^2),\qquad (K(A))_q=o(r^2),\qquad
                     (K(A))_r=o(r).
$$
For instance write $K(A)=r K(A/r)$ and use $DK(A_0)D=0$ and its angular derivative. Also $\partial_r(A/r)=D+o(1)$. For the first term of (2) homogeneity gives $D^2 K(A)[A,\cdot]=0$, so we can replace both occurrences of $A_t$ by $A_t\mp A/r$ with the sign of $dr/dt$. This gives $O(r)$ since the new arguments are $O(r)$ and the Hessian is $O(1/r)$. The other terms tend to zero because both $DK(A_0)$ and its angular derivative annihilate the limiting vertical pair in $B_{tt}$. The correction therefore has bounds $o(r^{2-i})$ for all $\partial_r^i\partial_q^j$ with $i+j\le2$. Cartesian differentiation gives continuous extension with zero two-jet, uniformly for the same families. These estimates and the cylinder formula prove continuity, preservation of the two poles and time continuity.

Apply (1) to the convergent finite fields of the signed-equator density result. Their speed bound holds uniformly for sufficiently advanced approximants, since in smooth pole charts the angular vector has norm comparable to $\sin t$. The images of those approximants converge to the original family if it already has a common angular speed. Compactness preserves any strict immersion, embeddedness and normal-layer margins for sufficiently close approximants.

## Finite angles with a fixed mid-pose metric

Assume additionally a nonzero horizontal component of the unit angular tangent everywhere on the cylinder. By the pole limits and compactness this persists under the preceding approximation. We work with the normalized finite fields. In $t,q,a$ they are smooth through the boundary, since $Y_{a,q}/\sin t$ is smooth there and its norm is bounded away from zero. Write
$$
  e_a=(-\cos\beta\sin(q+\eta),\,\cos\beta\cos(q+\eta),\,\sin\beta),
   \qquad |\beta|<\pi/2 .
$$
The relative longitude has a smooth periodic real lift $\eta$ equal to zero at the north pole. Indeed the horizontal direction relative to the standard angular tangent has winding zero by that pole limit. Along $q=0$ it stays fixed by reflection, hence the lift stays zero there, including at the other pole. Both angles are odd in $q$ and $\pi$-periodic. Under exchanging axes and reversing time, harmonic $\sin(2jq)$ has coefficient of time parity $(-1)^j$ for both angles. Under equatorial reflection $\eta$ is even and $\beta$ is odd.

Let $\sigma=\sin t$, $\chi=\cos t$, and write $A_a(q)$ for the prescribed equatorial tangent longitude minus $q$. Its coefficients are those of the signed-equator formula, including their time dependence. Let $C$ be the prescribed equatorial speed, with the common scale included. The following finite formulas suffice:
$$
 \begin{aligned}
 W&=\sigma\big(C+\chi^2 P(\cos2t)\big)
       \exp\!\left(\sigma^2\chi^2\sum_{j\ge1} L_j(\cos2t)\cos(4jq)\right),\\
 \eta&=\sigma^2 A_a(q)+\sigma^2\chi^2\sum_{j\ge1} E_j(a,\cos2t)\sin(2jq),\\
 \beta&=\sigma\chi^3 B_1(a,\cos2t)\sin(2q)
      +\sigma^3\chi^3\sum_{j\ge2} B_j(a,\cos2t)\sin(2jq),\\
 X_a&=\chi H(a,\cos2t)e_z+\mathcal I(W e_a).
 \end{aligned}                                                         \tag{3}
$$
Take polynomials with the indicated time parities, $H$ even, impose $C+P(1)=p$ and take $H(a,-1)$ equal to the given magnitude of the equatorial transverse derivative. The extra factor $\chi^2$ in $\beta$ is allowed by the larger polynomial space used in the experiment. It enforces the first derivative condition for this density assertion.

To see sufficiency, first decompose $\log(W/\sigma)$ into its angular mean and remaining harmonics. The horizontal axis symmetries and central exchange leave only cosines of multiples of four. The exponential of the mean equals $C$ at the waist and $p$ at the pole. All remaining harmonics vanish to second order at both ends of the half meridian by reflection and the pole expansion. The finite Cartesian input formulas have horizontal angular derivative divided by $\sigma$ equal to $p\xi+O(\sigma^2)$ in the horizontal plane. Their vertical derivative divided by $\sigma$ is $\sigma$ times a pure second harmonic plus $O(\sigma^3)$ at the pole, with the smooth even or odd continuations in $t$ given by the powers of sine and cosine. Therefore $\eta=O(\sigma^2)$ and the only first-order term in $\beta$ has frequency two. At the waist $\eta-A_a=O(\chi^2)$ and $\beta=O(\chi^3)$ by the first derivative condition and oddness. The vertical mean is odd under reflection and its derivative at the waist is fixed. All indicated smooth quotients extend through the boundary by Taylor division.

After removing the factors as in (3), the coefficients are even at both endpoints of the half meridian. They are smooth functions of $\cos 2t$ through the ends: locally the even Taylor expansions give derivatives through any prescribed finite order in the squared distance variable. Angular Fourier truncation followed by polynomial approximation through any fixed finite derivative order now gives (3). For example approximate the highest mixed derivatives by polynomials and integrate, including the lower boundary derivatives successively. Enforce time parity by averaging and the endpoint values by subtracting the small endpoint errors. The reconstructed maps converge through two Cartesian derivatives at the poles as well. Indeed their order-one horizontal term is fixed, their quadratic height terms are constant and second angular harmonics with convergent coefficients, and the $O(r^3)$ remainders converge after division by $r^3$ with two derivatives in polar variables by approximation through sufficiently many derivatives. This proves the second density statement.

For either construction let $G_a=|X_{a,t}|^2$, $h_a=X_{a,t}\cdot e_a$, $D=G_0-h_0^2$. The relative Gram error against the actual mid-pose tensor has eigenvalue norm
$$
 \frac{|b|+\sqrt{b^2+4c^2}}2,\qquad
 b=\frac{G_a-G_0-2h_0(h_a-h_0)}{D},\qquad
 c=\frac{h_a-h_0}{\sqrt D}.
$$
This follows in the orthonormal basis $(\partial_t-(h_0/W)\partial_q)/\sqrt D$, $W^{-1}\partial_q$ of the central tensor. In a sequence approaching an exact movie with prescribed fixed metric $g$, one may keep $g$ itself for the refinement test. The central tensors converge to it and all induced metrics converge to it uniformly by $C^2$ convergence. Optimizing a different central tensor at each order without exhibiting such convergence would not by itself suffice.
