# An exact two-jet correction in trial disk charts

**Proved.** The [single signed Gaussian measure](./R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md) gives the logarithmic metric scale in a canonical conformal disk. For an actual trial chart there is an additional term. We show how to compute it using only the physical and coordinate two-jets. The two radial moments, the log potential, and a two-sided whole-metric estimate then hold without first solving an exact uniformization problem.

## The registered disk

Take an oriented $C^2$ regular physical disk $Y$ parametrized by the closed unit disk in Cartesian coordinates $z=(z_1,z_2)$. Require its reflection across the unit circle and physical reflection in the horizontal plane to give a regular $C^2$ immersion near the seam. On the circle the tangent is horizontal and the radial derivative is vertical. This is the material chart used for the metric comparison, and it can have significant shear in the interior.

One way to make such a chart in the [physical collar](./R940-nine-physical-waist-directions-with-fixed-macroscopic-chords-and-a-protected-image-invariant.md) uses $r=1-y$, $z=e^{s+i\theta}$ and
$$
   s=\log r+v(x,y),\qquad\theta=\pi x/4+q(x,y)
$$
in the physical parameters. The two corrections are periodic of period four. Impose
$$
 v(x,0)=0,\quad v_{yy}(x,0)=1,\quad q_y(x,0)=0 .
$$
Then $s$ has zero value and second derivative at $y=0$, so it reflects oddly while $\theta$ reflects evenly. At the pole require $v,q$ each to be a constant plus $O_2(r^2)$, meaning the corresponding estimates after angular and radial derivatives through order two, each radial derivative costing one power of $r$. The complex coordinate is then a nonzero complex multiple of $r e^{i\pi x/4}$ plus $O_2(r^3)$ and hence $C^2$ in the physical parameter disk. These conditions can be imposed by the second-derivative cancellation and constant end rows of the [actual Green and conjugate splines](../notes/R940-the-normalized-green-pair-and-two-independent-log-scale-moment-systems-on-the-actual-signed-pole-sphere.md#one-frozen-scalar-field-with-two-jet-seam-and-pole-conditions). For this construction assume the physical maps in that parameter disk already have the stated pole and mirror regularity.

If the coordinate Jacobian is everywhere positive, including the seam and the regular pole, it gives a global registration. Indeed the circle maps once positively to the circle by its degree and the local Jacobian with the pole orientation, provided the boundary angular speed is positive as we require. A regular value off the circle has signed count one inside and zero outside by the boundary winding number. Interior points cannot map to the circle since an open image would then reach the exterior. The boundary map is one-to-one by its degree and positive speed. Ordinary inversion now gives the required regularity also for $Y$. In a time-continuous family in $C^2$ these facts persist with uniform positive determinants on the compact parameter domains.

## The correction

Write
$$
 g=(dY)^T dY,\quad u=\tfrac14\log\det g,\quad
 S=e^{-2u}g,\qquad (e_1,e_2)=dY\,g^{-1/2}.
$$
Here $g^{-1/2}$ is the positive symmetric square root of $g^{-1}$. The frame is chosen in the Cartesian disk and $S$ has determinant one. Use the quarter turn $J(a,b)=(-b,a)$, identifying covectors with their Euclidean components. Set
$$
 \omega=\langle de_1,e_2\rangle,\qquad E=\omega-Jdu,\qquad
 d\mu=K e^{2u}\,d^2z .
$$
All components of $E$ require at most two derivatives of $Y$. In particular no derivative of curvature is used. The form vanishes identically for conformal charts. In any of the trial charts
$$
       -\Delta u\,d^2z=d\mu+dE,\qquad E|_{T\partial\mathbb D}=0 .
       \tag{1}
$$
The first identity follows from $d\omega=-d\mu$ by the frame derivative argument of the Gaussian formula. For the second, in the coordinates $(\log|z|,\arg z)$ the log area density is $2(u+\log|z|)$. It reflects evenly, so $u_r=-1$ at the unit circle, where here $r=|z|$. The boundary unit tangent on the surface is
$$
               -\sin\theta\,e_1+\cos\theta\,e_2 .
$$
Indeed in the parameter plane the radial and circular directions are orthogonal also for $g$ and hence principal directions of its positive square root. The tangent is parallel along the boundary for the surface connection, since the boundary lies in the horizontal plane and the surface conormal is vertical. Differentiating this tangent gives $1+\omega(\partial_\theta)=0$. Since $(Jdu)(\partial_\theta)=u_r$ on the unit circle, the trace of $E$ on the boundary vanishes.

Consequently the two-moment formula holds for the true $u$ upon making the explicit replacement
$$
       C_{m,k}\ \longmapsto\
       C_{m,k}-\int_{\mathbb D}d(z^m |z|^{2k})\wedge E .       \tag{2}
$$
In particular the total mass stays $2\pi$. Use (1) weakly against the polynomial, integrating once by parts. The error of using the uncorrected moment is at most the $L^1$ norm of the polynomial gradient times $\|E\|_\infty$. For non-polynomial smooth tests the same rule applies.

## Uniform comparison and a frozen metric

For $G(z,w)=\log(|z-w||1-z\bar w|)$ put
$$
  P_E(z)=\frac1{2\pi}\int_{\mathbb D} d_wG(z,w)\wedge E(w).
$$
Then
$$
 u=\Phi_\mu+P_E+\text{constant},\qquad
                 \|P_E\|_\infty\le 4\|E\|_\infty .           \tag{3}
$$
To check this take an interior center $z$ and test (1) with $G$. In $w$ its Laplacian is $2\pi\delta_z$ and its outward derivative at the unit circle is one by differentiating the two factors. The term $\int_{\partial\mathbb D}G(z,w)\,ds_w$ is zero by the harmonic mean of $\log|1-z\bar w|$ on the circle. The other boundary term gives the constant, which is the mean of $u$ on the circle. These tests at $C^2$ regularity follow by first using smooth truncations of the interior logarithm, or replacing it inside radius $b$ by its boundary value. For the latter the Laplacian of the replaced singular term is $2\pi$ times normalized circle measure and its gradient converges in $L^1$. Integration against $E$ has no boundary term by (1). The weak formulas up to the outer circle follow by radial cutoffs and continuity of the first derivatives of $u$ and of $E$. Each kernel gradient is bounded by $1/|z-w|$ of disk integral at most $4\pi$, proving the estimate and continuity up to the circle by uniform integrability.

At a common physical waist length $L$, the additive constant for the sum $\Phi_\mu+P_E$ equals
$$
       \log L-\log\int_0^{2\pi}
              e^{\Phi_\mu+P_E}\,\sqrt{S_{\theta\theta}}\,d\theta .
$$
Here $S_{\theta\theta}$ uses the unit circular vector at the boundary. This factor is needed in a nonconformal chart. Alternatively use the directly computed boundary mean as above. Thus the difference of the scales for any two actual charts with means $b_i$ satisfies
$$
 \|u_1-u_0\|_\infty\le
 |b_1-b_0|+\|T_N(\mu_1-\mu_0)\|_\infty+
 2(M_0+M_1)/N+4(\|E_0\|_\infty+\|E_1\|_\infty) .
$$
The $M_i$ here must bound the physical curvature densities in these very charts. The moment tail proof only uses that density bound. One can instead retain the signed potential corrections in the comparison.

Finally for a prescribed field $m$ with fixed material metric $e^{2m}|dz|^2$ the full two eigenvalues are $\exp(2(u-m)\pm d)$, where $d=\log\lambda_{\max}(S)$. In the physical parametrization the same $d$ is the log singular-value ratio of the coordinate map, since its singular values are the reciprocal lengths of the principal axes of $dY$. If $j=s_x\theta_y-s_y\theta_x>0$, $h$ is the physical metric in $(x,y)$ and $C=\sqrt{\det h}\,h^{-1}$, then
$$
 d=2\,\operatorname{arsinh}\left(
       \tfrac12 \frac{|d\theta-JC\,ds|_C}{\sqrt j}\right).
$$
Indeed the squared numerator is $|ds|_C^2+|d\theta|_C^2-2j$, using $\det C=1$. Dividing by $j$ gives the singular-value ratio plus its reciprocal minus two. This last expression and (3) separate an area-scale test from the two signs of shear, including when the chosen physical registration has not converged to a conformal one. They do not imply small shear or a full tube for a particular family.
