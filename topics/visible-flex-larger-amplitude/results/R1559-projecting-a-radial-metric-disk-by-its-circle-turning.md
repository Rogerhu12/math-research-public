# R1559. Recovering the radial metric from the turning of each projected circle

**已证明。** Under the stated positive-projection and positive-turning hypotheses, the height fixes the only possible radial metric. A scalar flatness equation then decides whether it develops isometrically, and its curvature residual controls the Gram error of an explicit development.

Let $Z(r,q)$ be a smooth height on the material disk $0\le r\le R$ in usual polar coordinates, with $dZ(0)=0$. Seek an immersion $X=(Y,Z)$ into Euclidean three-space with a radial metric
$$
g=e(r)\,dr^2+r^2\,dq^2.
$$
Only the initial static disk is being designed. Angular rotation of the material on that disk will use its one frozen metric. Two assumptions used here are
$$
C=r^2-Z_q^2>0,\qquad N=r+\frac{r^2Z_rZ_{qq}}{C}>0\qquad(0<r\le R).
$$
They cover planar projections that are regular and have positive signed turning along the material circles.

For every positive radius, the complete height determines a unique possible $e$ in this chart. Write $\Delta=eC-r^2 Z_r^2$. The equation determining $e>\max_q r^2Z_r^2/C$ is
$$
\int_0^{2\pi}\frac{N}{\sqrt\Delta}\,dq=2\pi. \tag{1}
$$
The angular integral decreases strictly from infinity to zero. Indeed $V=r^2Z_r^2/C$ is smooth in $q$. At a maximum $q_0$, $0\le\max V-V(q)\le L|q-q_0|^2$ locally. On that arc $N/\sqrt C$ has positive minimum. This also handles a constant $V$. The implicit function theorem gives smooth radial dependence. After dividing numerator and denominator by $r$, the integral extends smoothly through $r=0$, with integrand $1/\sqrt e$ at zero. Extending $r$ to negative values amounts to $q\mapsto q+\pi$ in the angular integral. Thus $e$ is smooth and even, with $e(0)=1$, making $g$ smooth and nondegenerate in Cartesian coordinates. A constant-height open collar has $e=1$ exactly.

To see necessity, put $\gamma=g-dZ^2$. This positive metric must equal the pullback of the Euclidean plane metric by $Y$. On a radius-$r$ boundary, put
$$
u=\sqrt C,\quad a=-Z_rZ_q/u,\quad c=\sqrt\Delta/u,\quad T=(\cos\theta,\sin\theta)
$$
and write $JT$ for the counterclockwise quarter turn. With positive planar orientation, $Y_q=uT$ and $Y_r=aT-cJT$. Equality of mixed derivatives gives the two connection coefficients
$$
\omega_q=(u_r-a_q)/c=N/\sqrt\Delta,\qquad
\omega_r=(a\omega_q-c_q)/u.
$$
They must equal $\theta_q,\theta_r$. The boundary of every coordinate disk has total signed turning $2\pi$: its tangent loop is the normalized image of the material circle tangent by the nonsingular, positively oriented $DY$, which extends to the entire disk. This also follows from Gauss–Bonnet for the flat projected disk. It proves (1).

The remaining equation uses only height derivatives of orders at most two. Set
$$
D=r+Z_rZ_{qq}-Z_q^2/r=(C/r^2)N,\qquad
P=Z_{rr}(Z_{qq}+rZ_r/e)-(Z_{rq}-Z_q/r)^2,\qquad
\alpha=\frac{\int P\Delta^{-3/2}\,dq}{\int D\Delta^{-3/2}\,dq}.
$$
Then $e'/(2e)=\alpha$. The necessary and sufficient equation for a local planar isometry throughout the disk is $P-\alpha D=0$ everywhere. In fact $\gamma$ is now defined whether or not it is flat. Regard $Z$ as a graph in the product of this abstract disk $(D_R,\gamma)$ with the real line. Its induced metric is $g$. The vertical normal component has square $\Delta/(er^2)$, and its second fundamental form is $\operatorname{Hess}_g Z$ divided by that normal component, choosing the upward normal. The Gauss equation gives
$$
K_\gamma\sqrt\Delta=-\frac{er^2}{\Delta^{3/2}}
                 \left(P-\frac{e'}{2e}D\right).                 \tag{2}
$$
For example, the entries of the covariant Hessian are $Z_{rr}-e'Z_r/(2e)$, $Z_{rq}-Z_q/r$, and $Z_{qq}+rZ_r/e$. Independently, $\omega_q\,dq$ is the signed geodesic-curvature measure of the circle for $\gamma$. Equation (1) and Gauss–Bonnet imply $\int K_\gamma\sqrt\Delta\,dq=0$ at each radius. Equation (2) now proves the formula for $\alpha$ since $D>0$. A flat positive metric on the simply connected disk develops globally. On a constant-height collar its planar development is a rigid motion of the ordinary planar annulus. One can register this entire open collar by a single rigid motion. Embedding and the normal tube of a completed body require additional estimates.

There is also a direct actual position and a metric error estimate for approximate candidates. Start at the pole with $\theta(0,q)=q+\pi/2$, $Y(0,q)=0$ and integrate
$$
\theta_r=\omega_r,\qquad Y_r=aT-cJT .
$$
This is radial parallel transport in the smooth projected metric followed by integration of the transported velocity; in Cartesian coordinates the radial family of ODEs depends smoothly on its endpoint, so the apparent polar singularity is removable. The data are periodic and the resulting position is single-valued. The oriented connection satisfies $\partial_q\omega_r-\partial_r\omega_q=K_\gamma\sqrt\Delta$. Consequently
$$
E_\theta=\theta_q-\omega_q=\int_0^r K_\gamma\sqrt\Delta\,ds,\qquad
(Y_q-uT)_r=E_\theta(cT+aJT).
$$
For $\xi=r^{-1}\int_0^r\sqrt{e-Z_s^2}\left|\int_0^sK_\gamma\sqrt\Delta\,dv\right|ds$, all evaluated at fixed $q$, the actual relative Gram operator error is at most $2\xi+\xi^2$. The ideal orthonormal columns in space are $(Y_r,Z_r)/\sqrt e$ and $(uT,Z_q)/r$, while only the second actual column has changed, by at most $\xi$. For a nonzero residual the exterior planar pose and its jets still need to be measured or corrected on the same actual surface. The estimate by itself does not pay for a collar correction, global injectivity, a finite material witness, or the closed-body tube.


## An oblique polar plane and the embedded disk

The same construction allows $p=\nabla Z(0)\ne0$ with $|p|<1$. Put $e_r=(\cos q,\sin q)$ and $e_q=(-\sin q,\cos q)$. At the pole, $C/r^2=1-(p\cdot e_q)^2$ and $N/r=(1-|p|^2)/(1-(p\cdot e_q)^2)$ in the limiting sense. At $e=1$ the integrand in (1) tends to $\sqrt{1-|p|^2}/(1-(p\cdot e_q)^2)$. Its integral is $2\pi$, by diagonalizing the positive matrix $M=(I-pp^{\mathsf T})^{1/2}$ and following the tangent direction of the resulting ellipse. Equivalently that integrand is $\partial_q\arg(M e_q)$, since $\det M=\sqrt{1-|p|^2}$. The derivative of (1) with respect to $e$ stays strictly negative at the pole. The same smooth extension and parity argument give $e(0)=1$. For the radial development take $\theta(0,q)=\arg(M e_q)$ with winding one. This fixes a single positively oriented planar registration whose differential at zero is $M$.

Suppose the exact equation (2) has zero right hand side, with the stated $C,N>0$ on the punctured disk. On each positive radius, $Y_q=uT$ is periodic, $\theta_q=N/\sqrt\Delta>0$ and the total turning is $2\pi$. This once-turning closed regular plane curve bounds a strictly convex disk. Indeed for a given planar unit direction $n$, the strictly increasing tangent angle has exactly two perpendiculars to $n$. At one of them $Y\cdot n$ has its unique strict maximum and at the other its minimum. Each point is thereby exposed by its outward normal and no point of the curve can repeat. For fixed $n$ the supporting point varies smoothly with $r$ by $\theta_q>0$. Its support value has radial derivative $Y_r\cdot n=c>0$, since the exterior unit normal at that point is $-JT$. The interiors are strictly nested as $r$ increases. The limiting circle at $r=0$ is the one point $Y(0)$; every positive-radius support strictly exceeds its value there. Hence projected radii do not intersect each other or the pole. The complete $X=(Y,Z)$ is a smooth embedded disk. With an open horizontal collar, a single planar rigid registration identifies the projected image with an ordinary round disk, and $X$ with the graph of a function $z$ on this disk, constant in that collar.

The horizontal open rim lets the graph extend by a constant height to the entire plane. The signed normal statement below is the disk application of [R25, entire graphs, curvature and reach](R25-entire-graph-curvature-and-reach.md); [R27](R27-explicit-star-shaped-graph-extension.md) treats extensions when the boundary has more general data. Write $N=(-Dz,1)/W$, $W=\sqrt{1+|Dz|^2}$, and adopt $dN=-dX\,S$. If $C_*=\sup\|S\|$ and $|t|C_*<1$, the horizontal projection of $X+tN$ is $\phi_t(x)=x-tDz/W$. Its determinant is $\det(I-tS)>0$ in graph coordinates, and $\phi_t$ equals the identity on the open collar. Extending it by the identity on the rest of the plane gives a proper local diffeomorphism of the plane, hence a diffeomorphism. For each fixed horizontal point in the disk, let $h_t$ denote the unique offset height. Differentiating the offset with fixed horizontal projection gives $h_t' N_z=1$: derivatives from the moving base point are tangent to the offset plane and perpendicular to $N$. Thus the signed height increases strictly and different offsets are disjoint. The map $(x,t)\mapsto X(x)+tN(x)$ is injective for all $|t|C_*<1$, including points of the boundary. Crossings with different pieces of a closed completion and the initial diameter of that completion must still be controlled on the actual body.


The embedded-graph and single-disk tube conclusions have a direct approximate-data test as well. Suppose an actual $C^2$ map has already been registered to the exact open horizontal rim, and $\lambda=\inf(1-|dZ|_g^2)>0$. If its two-sided relative quadratic-form error is at most $\varepsilon<\lambda$, then
$$
dY^{\mathsf T}dY=I_X-dZ^2\ \ge\ (\lambda-\varepsilon)g
$$
through the entire disk, including the pole in regular coordinates. Extend the horizontal projection by its rim rigid motion outside the material disk. The extension is a proper planar local diffeomorphism, hence a global diffeomorphism. The same single-disk signed tube argument therefore uses the actual curvature bound of this approximate disk. The operator estimate here must be compared in a $g$-orthonormal frame; an entrywise bound on a symmetric two-by-two matrix costs at most a factor of two in that frame.
