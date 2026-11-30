# R938. The measured positive Darboux ray on the entire period and the two integral Codazzi equations

Use the same R924 metric $ds^2+D(s)^2\,d\phi^2$ on the first bridge and retain its two open Enneper collars, both remaining shoulders, marked stationary body, amplitude and insertion parameters. Write $U=D'$ and $K=-D''/D$. The starting point on $\phi=\pi/2$ is the actual 32-coordinate positive Darboux ray from public run 46335007763. The present construction evaluates its two original splines and collar weights directly.

## A uniformly admissible principal interval

Put $B=1/0.12-0.06$ and $\epsilon=1/2048$. The six Bernstein controls of the original R917 quintic for length $47/40$ are between $0.70$ and $2.2$. The lower bound is the control bound in R917. For the upper bound substitute the two hard radii into the two endpoint values, first and second derivatives of that quintic. The left radius is less than $0.754$, its circumference coefficient is less than $1.19$, its first derivative is less than $1.73$ and its second derivative is less than $0.82$. At the right end the circumference coefficient is less than $1.20$, the first derivative is positive and the second derivative is less than $0.01$. These bounds give the asserted upper bound in each of the six controls. Hence $|P''|\le 20(2)(1.5)/(47/40)^2<44$ and $|P'''|\le60(4)(1.5)/(47/40)^3<223$, by the second and third Bernstein differences.

On either matching collar let $H$ be the actual Enneper circumference coefficient as a function of arclength. It has $|H'''|=4|1-5r^2|/[\lambda^2(1+r^2)^5]\le20$ for the two scales $\lambda\ge1$. Its value and first two derivatives agree with the chosen polynomial at the corresponding endpoint. In the genuine transition at distance $d\le2\epsilon$, write $D=H+w(P-H)$ with the specified quintic switch. Taylor's formula bounds the two extra terms in $D''$ by
$$
 \frac{2(15/8)}{\epsilon}\frac{244\,d^2}{2}
 +\frac{6}{\epsilon^2}\frac{244\,d^3}{6}
 \le 15.5(244)\epsilon<2 .
$$
Thus $|D''|<46$ on the entire bridge, including its open hard collars, while the positive convex gluing keeps $D>0.70$. Consequently $|K|<66<B^2$.

For two real periodic fields $u$ and $\theta$ take
$$
 f=\sqrt{K^2+10^{-16}}/B,\quad p=f+(B-f)(1+e^{-u})^{-1},\quad b=K/p.
$$
At every material point $0<p<B$ and $|b|<B$. With $c=\cos\theta$, $h=\sin\theta$, put
$$
 k=pc^2+bh^2,\quad \omega=(p-b)ch,\quad a=ph^2+bc^2 .
$$
Orthogonal conjugation of $\operatorname{diag}(p,b)$ gives $ka-\omega^2=K$ throughout the bridge. Both signed principal values of this proposed second form obey the same uniform bound.

## Fixed collars and the complete-period equations

For the base $u_0$ take precisely the previously published axial logit offset and weighted cubic spline. For $\theta$ take $\pi-\phi$ plus the original weighted cubic angular spline. At $\phi=\pi/2$ this is exactly the measured axial angle, including its sign. Small planted additions use a factor $(1-\cos(\phi-\pi/2))\cos(\phi-\pi/2-b(s))$ times the original radial window. Their values vanish on the axis. Thirty-six variable coefficients use six radial controls and three periodic profiles in each of the logit and angle fields. The constant angular profiles let the new solve change its starting axial ray. All perturbations vanish identically on the two open collars. There the true positive principal value is the Enneper magnitude and $\theta=\pi-\phi$ gives the specified complete second form. The original Cartesian position and its first two derivatives are imposed on those collars.

At each actual material angle integrate the two residuals
$$
 R_1(s,\phi)=D(s)^2\omega(s,\phi)-D(0)^2\omega(0,\phi)-\int_0^s D k_\phi\,dt,
$$
$$
 R_2(s,\phi)=D(s)a(s,\phi)-D(0)a(0,\phi)-\int_0^s (Uk+\omega_\phi)\,dt .
$$
They are defined at every sign of $K$ and at $k=0$. Vanishing throughout the bridge is equivalent to both Codazzi equations, by integration or differentiation on each smooth piece and continuity at the interfaces. Together with the already imposed Gauss equation these give the usual flat orthonormal frame equations on the universal cover. Integrating from the actual left collar supplies a periodic immersion: translating $\phi$ by $2\pi$ gives identical radial frame and position initial values and identical evolution. The endpoint position and complete oriented frame still have to equal their prescribed right-hand values at every angle.

At a differentiable axial point where $k=0$ the two Codazzi equations and angular differentiation of Gauss require $a\omega_s-2\omega a_s=0$. In the spectral coordinates above the determinant of the Jacobian of $(k,\omega)$ with respect to $(p,\theta)$ is $(p-b)k/p$. The integral equations avoid inversion of this potentially singular matrix. The public run records sampled signed characteristic defects at detected sign changes of the actual starting $k$; these comparisons do not certify that every zero has been located.

## The physical surface in the search

Every requested material angle is evaluated directly. A fourth-order two-exponential radial frame step uses the two actual Gauss nodes within each cell. All original spline breakpoints, hard-collar interfaces, and the positive-ray curvature-zero neighborhoods are included in the radial mesh. The code differentiates the same transfers in $\phi$ through second order, restores the exact open collars, makes the right position and frame adjustment and uses the same quintic radial interpolation on both observation grids. The end adjustment affects the induced metric and the actual physical curvatures until the raw terminal conditions are solved.

The finite objective includes both integral residuals throughout the period, the open terminal positions and frames, and the three Gram entries of the corrected Cartesian surface. Each active shape direction is differentiated in the actual numerical world and compared with a signed finite perturbation on two independent meshes. The first accepted local proposal is immediately handed to the four registered full-shell observations. The coupled shell step also varies the remaining shoulders and insertion parameters. Every near-zero pair retains its material addresses, embedding flag and both ordered ball slacks. No bound for the corrected Cartesian world's curvature or reach follows solely from the principal bounds on its proposed second form.
