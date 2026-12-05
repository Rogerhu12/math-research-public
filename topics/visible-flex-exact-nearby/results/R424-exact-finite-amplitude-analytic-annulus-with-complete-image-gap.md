# R424. An exact finite-amplitude annulus with a certified full-image support gap

**Proved, intermediate.** There is a real-analytic embedded annulus with rotational metric $E(r)\,dr^2+r^2d\theta^2$, $.45\le r\le .80$, whose image $S$ satisfies
$$
 d_H(S,R_{\pi/2}S)\ \ge\ h_S(e_y)-h_S(e_x)>.30157028 .
$$
Its inner circle has $K>.2130$, its outer has $K<-.0248$, $N_z>.3478$ everywhere and the absolute principal curvatures are below $2.746$. These are estimates on one annulus. The complementary caps, fixed grip, closed-surface noncongruence and all-pairs closed reach are open.

## Exact three-row reduction

Put $z=h(r)+f(r)\cos(2\theta)$, $a=h'$, $B=f'$, $R=r/E$, $\gamma=E'/(2E)$, $d=B-f/r$, $W=RB-4f$. The scalar Darboux equation for the height, $\det_g\nabla_g^2z=K(1-|\nabla z|_g^2)$, with $K=\gamma/(rE)$, is polynomial of degree two in $\cos(2\theta)$. Its three coefficients vanish precisely when
$$
 Ra a'-4d^2+\gamma(4f^2/r-r)=0,\quad
 W a'+Ra B'+4\gamma f a=0,\quad
 W B'+4d(d+\gamma f)=0 .
$$
This follows by inserting the covariant Hessian entries $z_{rr}-\gamma z_r$, $z_{r\theta}-z_\theta/r$, $z_{\theta\theta}+Rz_r$ and cancelling the $z_r^2$ terms. The angular reduction is exact at finite amplitude. No higher modes of the intrinsic metric are discarded. In particular set
$$
 G=W^2(r-4f^2/r)-4Ra^2 f^2(4-R/r),\qquad
 \gamma=4d^2((Ra)^2-W^2)/G .
$$
Then the state $(f,a,B,E)$ satisfies the rational first-order system
$$
 (f,a,B,E)'=
 \left(B,\frac{4d^2+\gamma(r-4f^2/r)}{Ra},
          -\frac{4d(d+\gamma f)}W,\,2E\gamma\right).
$$
The available boxes exclude every denominator zero. Recover $h$ by integration with $h(.7)=0$.

## An annulus with exactly trivial Euclidean period

Take the exact initial values $r=.7,\ f=.12,\ B=.25,\ E=2$. The remaining initial value $a$ is a zero of the following *one exact scalar*. Let $N_z=(1-z_r^2/E-z_\theta^2/r^2)^{1/2}$. The horizontal plane development of $g-dz^2$ exists locally where $N_z>0$. Indeed the curvature numerator of $g-dz^2$ is zero by the scalar Darboux equation (equivalently the Gauss equation of its spacelike graph in $(M,g)\times\mathbb R$ with negative vertical metric). For clarity the latter graph has induced connection and its ambient horizontal sectional-curvature numerator $K\det g$; the second-form determinant subtracts $\det\nabla_g^2z/(1-|\nabla z|_g^2)$, proving this assertion directly. Develop it on the universal cover and append the height to obtain an isometric immersion. The angle rate of the projected tangent of a parallel, with positively oriented horizontal area, is
$$
 Y=\frac{1+r z_r z_{\theta\theta}/(r^2-z_\theta^2)}{\sqrt E\,N_z}.
$$
It follows by projecting $(X_\theta\times X_{\theta\theta})\cdot e_z$: the Gauss equation gives $X_{\theta\theta}=-(r/E)X_r+(z_{\theta\theta}+Rz_r)N/N_z$. Choose $a$ at the initial circle so $\langle Y\rangle=1$. The enclosed center is $1.057829067375143038962104067092955397$ with radius $10^{-27}$ (including outward dyadic endpoints). The period residual on the lower endpoint belongs to $(-1.339,-1.338)10^{-27}$ and on the upper endpoint to $(1.338,1.339)10^{-27}$; continuity supplies the asserted root. All the ODE estimates use the whole bracket.

The initial circle has total projected tangent turn $2\pi$. Both its speed and its tangent angular rate have period $\pi$ in $\theta$, so integrating its tangent around the circle has zero displacement. Both the linear and translation parts of the flat horizontal monodromy are therefore the identity. They stay so on the whole annulus. The angular reflections develop to plane reflections whose axes pass through the same half-turn center. Choose that center as the origin and the tangent at $\theta=0$ to point in the positive $y$ direction. The initial tangent turns by $\pi/2$ on its first quarter. Periodicity and the symmetry (or homotopy of tangent turn in the plane throughout the annulus) give this at every radius.

## Global embedding and displacement of the full image

The enclosure gives $Y>.0611$. Thus every projected parallel has strictly increasing tangent angle of total turn $2\pi$, giving an embedded strictly convex curve. For example in each fixed direction its support projection has a unique maximizer, by the sign of its tangent projection; any coincident points would violate uniqueness for the supporting normal at either one. The planar deformation in $r$ has positive Jacobian $r\sqrt E N_z$; its outward normal velocity at the support point is positive. Thus its support in every direction strictly increases with $r$. The convex regions bounded by the projected parallels are strictly nested. This proves global embeddedness of the spatial annulus as a graph over its projected annular region.

Write $\psi(\theta)=\int_0^\theta Y\,d\theta$. Its $x,y$ support radii are obtained on each rim by integrating $\sqrt{r^2-z_\theta^2}(\sin\psi,\cos\psi)$ on the first quarter. The maximum across the whole annulus is attained on the outer rim. At $.80$ the enclosed $x$ support lies in $(.5784327,.5857078)$ and the $y$ support in $(.8872780,.8946495)$. The quarter-turned image has $y$ support equal to the original $x$ support by symmetry, proving the asserted Hausdorff bound. The proof uses the complete sets.

For a genuinely capped, still intrinsically rotational extension carrying this spatial orbit, a sufficient full-body support condition at $D\le4.7$ is $h_{\rm closed}(e_x)\le .65227$ (and the same for $-e_x$, for instance by half-turn symmetry). Its $y$ support is already $>.887278$. This allows more than $.06656$ increase of the shorter support over the certified annular upper bound. An annular principal-curvature bound alone proves no all-pairs reach for a later closed extension.

## Reproducing the integer enclosures

Run `node notes/2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs` from the topic directory; the complete [integer certificate source](../notes/2026-12-06-e68bc6c3-amplitude-exact-annulus.mjs) is fixed at commit `59075e36e1eb6c157afc8a22a346068b10178f9b`. It uses integer intervals of denominator $2^{224}$ and outward division, multiplication and square root. The numerical output is a presentation of endpoint enclosures; assertions are compared as integers.

The initial period average uses the 4096-point periodic trapezoid in $t=2\theta$. On $|\operatorname{Im}t|\le1/32$ both $\cos t$ and $\sin t$ differ from their real-axis values by less than $.032$. On the real axis $E-z_r^2-E(z_\theta/r)^2>2-1.308^2-2(.24/.7)^2>.054$. Its variation on the strip is at most $.25(.032)(2.624)+2(.24/.7)^2(.032)(2.032)<.037$. Also $|r^2-z_\theta^2|>.428$. Thus the square root has a single holomorphic branch there and $|Y|<20$. Cauchy's Fourier bounds give trapezoid mean error at most $40/(e^{128}-1)<10^{-49}$. The circle constant is enclosed by Machin's identity and alternating rational arctangent series. The real samples use rigorous small-angle power series and interval angle addition. For the other trigonometric evaluations the midpoint has magnitude $\le2$, and after retaining sine and cosine degrees 51 and 50 their Taylor remainders are below $2^{-154}$; the real radius is added by the unit Lipschitz bound.

Each radial direction has 160 equal steps. An explicit interval enclosure for the entire step contains the Picard integral image, hence contains the true solution for that step by ordinary local existence/continuation for a regular rational field (or Picard iteration). Its endpoint uses a degree-nine Taylor polynomial with degree-ten remainder computed on that whole tube by the same exact formal-series recurrence. The 48 angular subintervals in $c=\cos(2\theta)$ cover the entire circle at every radial tube. Absolute shape is bounded by the two orthonormal Hessian row sums divided by $N_z$; there is no sample-only claim. At the two ends, 1600 subintervals on the quarter integrate angle and both horizontal radii with inclusion at every point. No external numerical data or generated arrays are needed.
