# A registered space curve determines an exact flat material collar and a true negative continuation on its inner side

Let the fixed rotational metric be $dt^2+p(t)^2du^2$, $u\in\mathbb R/2\pi\mathbb Z$. At the true flat starting circle $t=B$, suppose $p(B)=p_0>0$ and $p'(B)=v>0$. On $t\ge B$ let $p=p_0+v(t-B)$. Start with a *physical* periodic space curve $C(x)$ whose material angular speed is exactly $p_0$. Write $e=C_x/p_0$ and assume $e$ is real analytic, $a=|e_x|>|v|$ everywhere. The formulas also give a $C^2$ right-hand immersion for sufficiently smooth nonanalytic data, for example $C\in C^5$. For the two-sided assertion below we use analyticity. No estimated force or numerical normal to the older position is used to enforce the Gauss equation.

## The true tangent plane and the genuine developable strip

Choose the orientation with positive angular second form and set
\[
 g=e_x/a,\quad b=e\times g,\quad L=\sqrt{a^2-v^2},\quad
 T=-\frac{v}{a}g+\frac{L}{a}b,\qquad N=T\times e .
\]
Then $T,N,e$ are orthonormal and $e_x=-vT+LN$. These two requirements determine $T$ on this branch. Let $\tau=T_x\cdot N$, $\theta=\arctan(-\tau/L)$ in $(-\pi/2,\pi/2)$, and define
\[
 d=\cos\theta\,T+\sin\theta\,e,\qquad d_\perp=-\sin\theta\,T+\cos\theta\,e .
\]
Indeed $T_x=ve+\tau N$ by differentiation of the inner products, so
\[
 d_x=(v+\theta_x)d_\perp,\qquad N_x=-\frac{L}{\cos\theta}\,d_\perp .
\]
A direct expression for the angle uses only the curve. Writing $\tau_F=\det(e,e_x,e_{xx})/a^2$, differentiation gives
$\tau=v a_x/(aL)-\tau_F$. In particular $\theta_x$ uses at most $e_{xxx}$, and requires no numerical division by the vanishing Gaussian curvature.

Set $Z(x,\lambda)=C(x)+\lambda d(x)$. In the developed Euclidean cone plane take the universal-cover curve $P_0(x)=(p_0/v)(\cos(vx),\sin(vx))$. Its outward radial and positive angular unit vectors are denoted by $r,s$. Put $d_0=\cos\theta\,r+\sin\theta\,s$ and $d_{0\perp}=-\sin\theta\,r+\cos\theta\,s$. The identities for $Z_\lambda,Z_x$ agree with those for $P_0+\lambda d_0$ under the pointwise orthogonal identification $(d,d_\perp)\mapsto(d_0,d_{0\perp})$:
\[
 Z_\lambda=d,\qquad
 Z_x=p_0\sin\theta\,d+j\,d_\perp,\qquad
 j=p_0\cos\theta+\lambda(v+\theta_x).
\]
Consequently the first forms coincide exactly. This compares full two-dimensional metrics simultaneously for every ruling, including their mutual shear. The normal is constant along each ruling. Where $j>0$ the two signed principal curvatures for $N$ are
\[
 0,\qquad \frac{L}{\cos\theta\,j}.
\]
This follows by differentiating $N$ along the span of $d_\perp$ and applying the Weingarten equation. When $v+\theta_x<0$ the first focal parameter for this ruling is
$\lambda_*=-p_0\cos\theta/(v+\theta_x)$. This is an intrinsic angular-coordinate and surface-immersion failure of this particular ruled continuation at that parameter. It does not forbid a different boundary.

For $s_t=t-B\ge0$, set $p=p_0+vs_t$, $h=p_0\sin\theta$,
$\rho_0=p_0\cos\theta$, $\rho=(p^2-h^2)^{1/2}$. The polar coordinates of the developed straight line give
\[
 \lambda=(\rho-\rho_0)/v,\qquad
 u=y(x,t)=x+\{\arcsin(h/p_0)-\arcsin(h/p)\}/v .
\]
At fixed $t$ one has $y_x=j/\rho$: differentiate the developed planar position, or use $h_x=p_0\cos\theta\,\theta_x$ in this formula. Thus $j>0$ implies that $y$ has a smooth degree-one inverse on every complete circle since $y(x+2\pi,t)=y(x,t)+2\pi$. In the material coordinates $(u,t)$ the actual position $Z(x(u,t),\lambda(x(u,t),t))$ has exactly $dt^2+p^2du^2$. The physical face is periodic even though its planar universal development can have rotational holonomy. At the initial circle $\lambda_t=1/\cos\theta$ and $y_t=\tan\theta/p_0$ at fixed $x$; the physical derivative at fixed $u$ is $T$. Its three orthonormal second forms are $\ell=L/p_0$, $m=\tau/p_0$, $n=\tau^2/(p_0L)$. These give the required second derivatives after adding the known Levi-Civita terms.

## Crossing the same zero-curvature ring from the negative side

Use the actual [fixed shutdown polynomial](R938-two-signed-curvature-primitives-bound-the-actual-position-through-a-true-open-cone.md) on the left of $B$. Its left-hand profile $p$ is real analytic near $B$ and $p''(B)=0$. Extend that left-hand polynomial across $B$ *only* to apply the local analytic Cauchy theorem. In the coordinates $(t,u)$ the two Gauss–Codazzi equations solved for the time derivatives are
\[
 \partial_t L=\partial_u m+p' p\,\frac{m^2-p''/p}{L},\qquad
 \partial_t m=\partial_u\!\left(\frac{m^2-p''/p}{L}\right)-2\frac{p'}p\,m .
\]
Initialize $L(B,u)$ and $m(B,u)=\tau(u)/p_0$ from the actual curve above. The equations are analytic in $(t,u,L,m,\partial_uL,\partial_um)$ on $L>0$. The surface $t=B$ is noncharacteristic for this solved analytic system, independently of the value of $p''$. Thus the Cauchy–Kovalevskaya theorem gives unique analytic solutions in local coordinate rectangles. On overlapping rectangles uniqueness of the analytic germ gives agreement near the initial circle. A finite subcover of the compact circle yields a common positive width to the left on which the solution is periodic and $L>0$. This existence argument does not give a lower bound for that width.

Set $n=p(m^2-p''/p)/L$. The Gauss–Weingarten equations are flat by these exact Gauss–Codazzi equations. The actual initial $C,e,T,N$ satisfy both angular frame equations and $C_x=p_0e$. Integrating the radial frame and position equations from each labelled initial point therefore satisfies the angular equations as well. The data and coefficients are periodic, so this construction has identity Euclidean monodromy. It gives an exact immersion of the same metric on both sides of $B$. At $B$ its left and right position, frame and all three second forms agree. Since $p,p'$ agree, the position and its six Cartesian jets agree in the fixed material coordinates. The glued immersion is $C^2$. No unstable elliptic Cauchy evolution, arbitrary continuation from a projected finite field, or deletion of a seam is being assumed.

## Freezing the actual returned entrance circle

The finite input can be constructed from one complete archived physical tangent array. Take its real trigonometric interpolant $E$ after applying both marked parities: $E_x$ uses odd spatial frequencies with sine, $E_y$ odd frequencies with cosine and $E_z$ even frequencies with sine (component subscripts here denote Cartesian components). Freeze all retained real coefficients as dyadic numbers. If $|E|>0$ everywhere, let $e=E/|E|$. The parities are preserved under normalization. Horizontal components are antiperiodic under a half-turn and the vertical component is odd under reflection. Hence all three components have mean zero exactly. The curve $C=\bar C+p_0\partial_u^{-1}e$, with its periodic primitive of mean zero, is exactly closed, has the physical arclength $p_0\,du$, and is real analytic. Its horizontal center is fixed at the axis and its vertical mean can be taken from the registered entrance. This is a new, precisely defined curve derived from the physical array. Its differences from either older position, including the old meridian velocity and second derivatives, must be measured.

The positivity of $|E|$, $a-|v|$, $j$, and the physical upper curvature bound can be checked on the entire circle; $j$ is affine in $\lambda$ and $\lambda$ increases with $t$. Formula $j=p_0\cos\theta+\lambda(v+\theta_x)$ reduces its all-time lower bound to endpoint checks per angle. The quantity $\cos\theta\,j/L$ is the nonzero principal radius. A uniform positive lower bound on it controls local focal distance of the immersion, not global normal injectivity. The construction reaches neither the original marked waist nor a completed polar disk until those actual physical boundaries have also been matched.


For the physical embeddedness test write $Y=Z$, $e_s=Y_u/p$, $T_s=Y_t$ and $Y_h=(Y_x,Y_y,0)$ for the horizontal position. At the spatial circle corresponding to a fixed $t$, require on all labels
\[
 (Y_h\times e_s)_z>0,\qquad -Y_h\cdot N_h>0,\qquad
 Y_h\cdot(\cos x,\sin x,0)>0 .
\]
Here $x$ is the generator label, whose degree equals the material angular degree since $y_x>0$. The last inequality gives degree one for the physical azimuth and excludes the vertical axis, since the angle differs from $x$ by strictly less than $\pi/2$ modulo $2\pi$. The first gives a diffeomorphism of each physical circle onto the azimuthal circle. When azimuth is held fixed the derivative of physical height with respect to $t$ is
\[
 T_{s,z} - e_{s,z}\frac{(Y_h\times T_s)_z}{(Y_h\times e_s)_z}
 =\frac{-Y_h\cdot N_h}{(Y_h\times e_s)_z}>0.
\]
Hence two different times cannot give the same position at the same azimuth. On a compact strip these conditions give an embedding. They are sufficient pointwise tests on the surface itself and do not establish injectivity of its entire normal neighborhood.

For the stated parity class $C_x(\pi/2)=0$ for the *Cartesian* horizontal $x$ coordinate and $C_y(0)=0$. Thus $C_x(0)=-p_0\int_0^{\pi/2}e_x\,du$ and the single physical entrance contains opposite points separated by $2|C_x(0)|$. If at any regular point on this exact collar the principal radius is strictly smaller than one tenth of this chord, every closed embedded extension containing the collar has insufficient reach. A strictly negative $j$ at a positive time along one generator certifies a prior focus of this particular ruled extension by continuity.
