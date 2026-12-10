# A true open rotational patch on the tilted negative-curvature ring

This gives an exact location for the moving mark on the [signed two-lid input](../scripts/r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives.py). The ring, local swept metric and gluing statement below are analytic. Neither a solution for the rest of the metric nor an embedded completion with the required reach is assumed as a conclusion.

## A uniform arc estimate for both inclinations

Let $Q=\pi/2$, $w=.27$, $a_1=Q-w-.335$. On $0\le v\le Q$ use the [spatial ring profile](../scripts/r940_construct_a_spatial_tilted_single_waist_with_constant_geodesic_curvature_and_one_pole_passing_three_boundary_degrees.py). Precisely, write $t$ for $(v-a_1)/.335$ clipped to $[0,1]$, $x=\min(t,1-t)$, $\epsilon=.13$, $z=\min(x/\epsilon,1)$. Use
$$
 u_0=\frac{\epsilon z^4(2.5-3z+z^2)+(x-\epsilon)_+}{1-\epsilon},\qquad
 u=\begin{cases}u_0&t\le1/2,\\1-u_0&t>1/2,\end{cases}
 \qquad f=\frac{e^{2.2u}-1}{e^{2.2}-1}.
$$
Set $I=\int_0^Q f\sin v\,dv$, $J=\int_0^Q f\cos v\,dv$, $M=.8845/(I-J)$, $\rho=.345+Mf$, and let $p$ be the height slope. In this construction
$$
 X_v=\rho(-\sin v,\cos v,p),\qquad
 p=-\beta\sin v\,(1-S_9(\min(1,v/(Q-w-.015)))),
$$
where $S_9(0)=0$, $S_9'(t)=630t^4(1-t)^4$, $|\beta|\le .026$. The endpoints are $(a,0,z_0)$ and $(0,b,0)$ with $a=.345+MI$, $b=.345+MJ$. Reflect in the two vertical coordinate planes. Write $P=\int_0^Q\rho\sqrt{1+p^2}\,dv$, $C=P/Q$ and $\rho_* = .345+M$.

The bounds needed below are
$$
 .37676<I<.37710,\quad .07677<J<.07690,\quad \int_0^Q f<.38785 .
$$
For reproducibility, split $[a_1,Q-w]$ into 1024 equal intervals with left and right endpoints $d_i,d_{i+1}$. Multiply the vector
$$
 (\cos d_i-\cos d_{i+1},\ \sin d_{i+1}-\sin d_i,\ .335/1024)
$$
by $f(d_i)$ for the lower sum or $f(d_{i+1})$ for the upper sum. These are bounds by monotonicity. Add $(\sin w,1-\cos w,w)$. The first two lower sums exceed $.376768,.076773$ and all three upper sums are below $.377071,.076897,.3878496$. These last comparisons may use rational Taylor sums through degree 30 with each error bounded by $10(2.2)^{31}/31!$ and $1.57079632679489661<Q<1.57079632679489663$. In evaluating the sums one may use $\cos d_i=\sin(w+.335(1-i/1024))$ and the corresponding cosine for $\sin d_i$.

Thus $2.945<M<2.950$, $b<.572$, $a-b=.8845$, and
$$
 \rho_*w-P/2\ge(.345+2.945)w-\tfrac12\sqrt{1+.026^2}\big(.345 Q+2.950\cdot.38785\big)>.0449 .
$$
In particular the circle centered at $O=(0,b-\rho_*,0)$ has more than $.043$ spare **on each side** of a material quarter-turn centered at the short axis. The center is off the vertical symmetry axis.

## Exact common jet and a true material sector

Let $s$ be signed meridian distance, increasing toward the north, $\theta$ the material angle with $|X_\theta|=C$. Use the frame $T,V,N$ satisfying $T\times V=N$, $T_\theta=-C(\beta V+kN)$, $N_\theta=C(kT+mV)$. The prescribed geodesic curvature $\beta$ gives this frame by rotating the principal normal and binormal of the curve. It exists because the ambient curvature $\sqrt{1+p^2+p_v^2}/(\rho(1+p^2)^{3/2})$ exceeds $.30>|\beta|$. Choose $k>0$, put $K_0=-.24$ and $a_s=(m^2+K_0)/k$ on the ring. The common data
$$
 X,\quad V,\quad -a_sN
$$
for orders zero through two in $s$ have shape determinant $K_0$. Here the subscript in $a_s$ denotes the meridian coefficient. For a southern chart directed away from the ring the first derivative reverses and the second does not.

On the weak circle put $k_*=\sqrt{\rho_*^{-2}-\beta^2}$ and $A=K_0/k_*$. Here $m=0$, $k=k_*$, $V=\beta\rho_* e_r+k_*\rho_* e_z$, $N=k_*\rho_* e_r-\beta\rho_*e_z$ for the radial unit vector about $O$. Use the surface
$$
 B(s,\theta)=X+\frac{\sin(As)}A V+\frac{\cos(As)-1}A N .
$$
It has the stated data. Its induced metric is exactly
$$
 ds^2+C^2\left(1+\beta\,\frac{\sin(As)}A
                   + k_*\frac{\cos(As)-1}A\right)^2d\theta^2 .
$$
Indeed the unit $s$ derivative is in the meridian plane, and the angular derivative is the displayed multiple of $CT$. In particular the radius has derivative $C\beta$ and second derivative $-C K_0$ at zero. Material translations are rigid rotations about the vertical through $O$ by the material angle change times $C/\rho_*$ wherever both points remain in the patch.

Take any pair of $C^2$ Cartesian extensions with the prescribed data. In them interpolate to $B$ by a product cutoff equal to one for
$$
 |s|\le .00068,\qquad C|\theta-Q|\le P/2+.011
$$
and zero if $|s|\ge.00688$ or $C|\theta-Q|\ge P/2+.043$. Use the reflected copy at $3Q$ and a quintic smooth step on each intervening interval. The entire support remains on the weak arc in angle. The difference being multiplied vanishes through order two along the ring. Hence this preserves every seam derivative up to order two and gives literal open surface patches. For a radial chart of constant initial scale $L$ take $|s|=Ly$ on each side when defining the switch. For the **target** coefficients use the radial switch alone, interpolating the angular radius to the displayed expression and the radial rate to $L$ in the $y$ coordinate. This keeps a common rotational target without imposing that the rest of the physical chart actually realizes it. The formula continues to hold on the central sector if all free positional controls there are multiplied by one minus the product cutoff.

## A conditional conversion to a genuine change of image

Suppose now these extensions give a closed embedded sphere $F$ with the two vertical mirrors, diameter $D<.8845/.3$, and reach strictly greater than $.1D$. Suppose a rotation-invariant target metric equals the displayed metric on the protected patches, with relative spectral error at most $\delta$ elsewhere. These hypotheses concern the final **switched** position. The following modification preserves the error bound and achieves both displacements at the same time.

Translate the material angle by $tQ$, $0\le t\le1$. Initially choose a small open patch about $s=0$, $C(\theta-Q)=-P/2+.004$. Keep its half-width in arclength below $.001$ and $|s|<.0003$. The translated patch stays in the true circular sector and never contains any of the four long or short axis labels as material points. Give it a nonnegative smooth outward normal displacement of sufficiently small nonzero amplitude, even in angular displacement from its center and supported strictly inside it. At the initial time none of the four labels is displaced. Everywhere else use the translated undisturbed sphere. The displaced patch is transported by the same physical rotation, so replace the target on its original material domain by the actual initial induced metric there. The replacement agrees on an open collar with the unmodified target. This single metric works for every time. The error outside is unchanged up to translation.

Smallness in $C^2$ uniformly over the compact interval preserves embeddedness and the strict reach and diameter margins. For the reach assertion the two-point quotient
$$
 \frac{2|(F(q)-F(p))\cdot N(p)|}{|F(q)-F(p)|^2}
$$
converges uniformly under $C^2$ convergence of embeddings, using the integral second-order Taylor formula in local coordinates near the diagonal, and compactness elsewhere. Its upper bound is the reciprocal rolling radius by the tangent-ball inequalities. Equivalently these inequalities prevent any nearer competing point on the open normal segments. At time one the pair of labels originally distance $2a$ apart is distance $2b$ apart. The triangle inequality gives the material lower bound $a-b=.8845$ even for orientation-reversing alignments.

Finally take volume second moments about the respective centroids of the enclosed regions. The added volume is positive and rigidly transported. Its centroid has horizontal projection $O+\lambda e_r$ with $\lambda>0$ by angular symmetry and the small angular support. The original volume centroid projects to zero by the two mirrors. The squared distance between the two centroids differs at the two ends, since the angle from the short axis changes from $(-P/2+.004)/\rho_*$ to $(P/2+.004)/\rho_*$ and $b-\rho_*\ne0$. The parallel-axis formula adds this squared distance times the product of the two volumes divided by their sum to the sum of their individual central moments. Thus the resulting bodies, and hence the boundaries, cannot be congruent. Compactness of the possible orthogonal motions and boundedness of translations for near matches imply positive image distance. The maps are continuous in spatial $C^2$ because the original map is $C^2$ and the moved local patch is smooth.

This converts any one suitable completed carrier. A finite residual on the complement, an uncertified tube, or refitting the metric during refinement would still leave the corresponding original requirement open.
