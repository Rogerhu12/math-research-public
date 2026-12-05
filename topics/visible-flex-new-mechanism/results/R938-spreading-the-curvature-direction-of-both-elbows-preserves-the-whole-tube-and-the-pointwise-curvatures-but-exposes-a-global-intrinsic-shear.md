# Bending both arms in space preserves the whole tube and both material principal curvatures

Take the circular elbow sphere with radius $a=1.005$, bend radius $R=2.04$, turn $\Theta=2.14$, straight extension $.30$, central straight length $d$, and two smooth round caps of the registered construction. The initial pose has both arms in one plane bending toward the same side. Both arms may now change their bending **direction in three-space throughout their interiors**. The complete two-sided reach stays at least $1$ for every such choice. Every signed curvature distribution can be kept pointwise the same in one material chart. An integral of the intrinsic gradient of curvature still distinguishes a planar start from a spatially twisted endpoint.

Let $s$ increase across the whole spine from the lower cap toward the upper cap, with $s=0$ at the middle. Set $\gamma(0)=0$, $T(0)=e_z$, $B(0)=e_x$, $E(0)=e_y$. With the existing unsigned curvature profile $k(s)$ on the two arms and zero on all straight pieces, develop an orthonormal frame by

$$
\gamma'=T,\qquad T'=k(\cos\beta B+\sin\beta E),\qquad
B'=-k\cos\beta\,T,\qquad E'=-k\sin\beta\,T .
$$

The function $\beta(s,t)$ may vary continuously in time and smoothly in space. Keep it constant on both terminal straight extensions and caps. On the physical tube use the material position
$X=\gamma+a[\cos(\theta+\beta)B+\sin(\theta+\beta)E]$.
At each terminal glue the original whole cap by the endpoint rigid frame. Constant terminal $\beta$ just rotates its smooth polar coordinate. At the middle use the same developed frame on both sides, including both boundary jets. This constructs one $C^2$ closed immersion for every $t$.

### Separation of every parallel layer

On either half-spine consider two ordered points with total unsigned turn $\omega$ between them. The turn is bounded by $\Theta<\pi$ and $k\le 1/R$. If $\omega>0$, take as the projection direction the unit tangent at the **middle of the accumulated turn**. Every intermediate tangent has spherical distance from it bounded by the intervening accumulated turn. Thus the center chord projects at least

$$
R\int_{-\omega/2}^{\omega/2}\cos v\,dv=2R\sin(\omega/2).
$$

The cosine is positive. Any extra straight interval contributes positively. At each endpoint every vector in the normal disk of radius $a+1$ projects in absolute value at most $(a+1)\sin(\omega/2)$. Since $a+1<R$, those disks cannot meet. If $\omega=0$, projection on the constant tangent separates them by the positive arc length. A vector beyond the terminal center in the outward tangent direction strengthens the projection from an earlier spine point. The same estimates remain valid for the lower half, parametrized outwards from the middle.

For the upper arm write $v$ for the accumulated unsigned turn from the middle and $z_c$ for the height of its center. Its outward unit tangent has vertical component at least $\cos v$. Until $v=\pi/2$, every normal disk of radius $a+1$ is therefore at height at least
$d/2+(R-a-1)\sin v>0$. For $v\ge\pi/2$, integration of the same tangent bound gives $z_c$ at least the height of the original planar reference spine at the same arclength. On its descending branch the reference minimum occurs at the entrance to the cap and exceeds $2.016$ by the registered elementary endpoint bounds. Hence the full radius-$a+1$ disks there remain strictly above zero. The entire capped end, including offsets of magnitude at most $1$, lies within $a+.004a+1<2.010$ of its terminal center. Lower points obey the reflected scalar estimates. The middle vertical cylinder is separated from each curved arm by the same-half normal-disk argument extended along its straight axis, and from the opposite arm by the sign of height.

On the tube, a parallel layer simply replaces $a$ by $a+u$, $|u|\le1$, along exactly the same normal fibers. The original cap has all of its signed meridian offsets embedded and strictly ordered. On its rounded generating meridian, the axial derivative at offset $u$ is $\cos\gamma_{\rm cap}(1+u\,d\gamma_{\rm cap}/ds)$, nonnegative until the pole and positive in the open part. The full cap therefore stays outward of its terminal disk, and its own signed normal foliation is preserved by each endpoint rigid motion. The preceding separation handles every cross pair and both signs. The result is an embedding with reach at least $1$ over the complete time interval. The compact planar starting pose keeps its original diameter bound below $8.060$, so $1>.1D_0$. [Rounded cap and underlying spine budgets](R938-two-rolling-rigid-elbows-preserve-the-complete-local-intrinsic-geometry-of-a-thick-sphere-during-a-large-motion.md)

### One common material tensor with an explicit full-time error

Write $H=1-a k(s)\cos\theta>0$. In these material coordinates the exact first form, its area density and its unordered pair of principal curvatures for the outward convention $dN=dX\,S$ are

$$
I_t=H^2\,ds^2+a^2(d\theta+\beta_s\,ds)^2,\qquad
dA=aH\,ds\,d\theta,\qquad
\{1/a,-k\cos\theta/H\}.
$$

The first derivatives follow by differentiating the position and the unit normal $N=\cos(\theta+\beta)B+\sin(\theta+\beta)E$. All the components away from the twist are exactly the original pieces, so these formulas also give a single pointwise Gaussian curvature field $K=-k\cos\theta/(aH)$ on the whole changing sphere, with its two congruent caps. The derivative $\beta_s$ may appear where $k=0$, including a straight middle without changing its flat metric up to intrinsic coordinates.

For $\beta=\beta_0+t(\beta_1-\beta_0)$ choose one fixed reference $g=(I_0+I_1)/2$ and the original cap metric. In the coframe $Hds,a(d\theta+(\beta_{0s}+\beta_{1s})ds/2)$ put $v=a(\beta_{1s}-\beta_{0s})/(2H)$ and $c=|v|/\sqrt{1+v^2}$. The radial diagonal of $g$ in this coframe is $1+v^2$. Relative to $g$, the error matrix at $\sigma=2t-1$ has diagonal $-(1-\sigma^2)c^2,0$ and off-diagonal $\sigma v/\sqrt{1+v^2}$. Both Loewner inequalities with error $c$ follow from the two principal minors. For example, the determinant after adding $cI$ equals $c^2(1-\sigma^2)(1-c)$. The bound is attained at the endpoints for this reference. It covers every material point and time, and permits a nonrotational reference. For a change in curvature phase proportional to a nonnegative weighted cutoff, $\beta_{1s}-\beta_{0s}=\alpha(1-ak)\chi/\int(1-ak)\chi\,ds$ with $0\le\chi\le1$, the global error is bounded using $|v|\le a|\alpha|/[2\int(1-ak)\chi\,ds]$.

The intrinsic gradient of $K$ supplies an independent distinction. On a curved tube section its squared integral is

$$
\int \left[\frac{a}{H}(K_s-\beta_s K_\theta)^2+
                 \frac{H}{a}K_\theta^2\right]ds\,d\theta.
$$

The mixed term vanishes after integration in $\theta$ because $H,K_s$ are even while $K_\theta$ is odd. Compared with a planar start $\beta_{0s}=0$, an endpoint adds precisely
$\int(a/H)\beta_{1s}^{\,2}K_\theta^2\,ds\,d\theta$.
It is strictly positive if the bending phase changes on an open curved interval. The registered scalar profiles have enough piecewise regularity for this finite integral, with the same cap contributions. An exact intrinsic isometry preserves it, including when the material coordinates are free. Thus this entire pure circular-tube subfamily with a planar start and such an endpoint needs a true physical change for an exact common metric. This derivative-based distinction gives no numerical positive lower bound for a single $C^0$ metric comparison. The registered computation consequently releases the actual noncircular sections and axial positions at both endpoints, along with the intervening surfaces and two material labels. The separate continuous tube argument applies before those additional shape changes.


### A common compact initial ball and the certified endpoint

At the compact planar starting pose take the common center $O=(R,0,0)$. At the same turn $v$ the ideal upper circular center arc is $(R(1-\cos v),0,d/2+R\sin v)$. Its distance from $O$ is at most $R+d/2$. Because the actual spine is parametrized by arclength and its turn rate is at most $1/R$, the difference between the actual center and the ideal center through turn $v$ is an integral of a unit tangent against the positive excess measure $ds-R\,dv$. Its total mass is $L-R\Theta=.0002L<.00088$. The lower arm obeys the same ball estimate. Every point of the two bent tubes is therefore within $R+d/2+.00088+a<3.51$ of $O$, since $d/2<.462$. The points on the initial middle cylinder are within $\sqrt{(R+a)^2+(d/2)^2}<3.09$. At the end of the straight continuation the center has horizontal distance from $O$ at most $-R\cos\Theta+.30\sin\Theta+.00088<1.36$, and absolute height less than $2.019$. The complete cap is within $a+.004a$ of this center and hence within $3.45$ of $O$. The straight tube between the end of the curved arm and that cap lies in the convex hull of its two end circles. Thus **$D_0<7.03$** on the complete initial sphere.

For the selected $\pi$ spread with half-width $4.67$, directed rotations per half-spine give a final pole chord greater than $8.22482873$, with the true rounded cap included. The initial pole chord is less than $2.951$. The endpoint of this single continuously thick motion therefore has $\delta_{\rm mat}>2.63691436$ and $\delta_E>(8.22482873-7.03)/2>.5974$, both after arbitrary orthogonal registration and translation. [Validated endpoint calculation](../notes/2026-12-05-47469337657-the-continued-bishop-sphere-has-a-certified-endpoint-chord-and-rejects-all-four-noncircular-section-directions.md)

The half-mass for the phase normalization in the same directed calculation is $2.33571033434946\ldots$ before accounting for midpoint error. The variation bound on $(1-ak)\chi$ gives true half-mass greater than $2.33570-2(5.2/12288)>2.33485$. Hence the preceding exact tensor formula has $|v|\le 1.005\pi/(4\cdot2.33485)$ and **$c<.321$ everywhere and at every time**. This is a continuum upper bound for one explicitly fixed reference on the actual continuously moving sphere. The curvature-gradient obstruction rules out zero error for this pure family.

These bounds give strict room to move the actual images by a family of global maps $\Phi_t$. If all singular values of $D\Phi_t$ are at most $M$, every pair has lower Lipschitz bound $m>0$, and $\|D^2\Phi_t\|\le h$, then reach of each image is at least $m^2/(M+h)$. Indeed the pulled-back unit output normal annihilates both original tangent vectors and has norm at most $M$. The original two-sided unit normal-ball inequalities and the Taylor remainder give $2|\widehat N\cdot(\Phi_t(Y)-\Phi_t(X))|\le (M+h)|Y-X|^2$. For the maps used here, $\Phi=A_tX+\sum v_{tj}\sin(\xi_j\cdot X+b_j)$ with $A_t$ symmetric positive definite, one can take $m=\inf_t(\lambda_{\min}(A_t)-\sum |v_{tj}||\xi_j|)$, $M=\sup_t(\lambda_{\max}(A_t)+\sum |v_{tj}||\xi_j|)$ and $h=\sup_t\sum |v_{tj}||\xi_j|^2$. A positive Bernstein combination in time of three complete coefficient sets permits direct bounds from those three sets. With endpoint constants $m_1,M_0$ computed in this way, the new initial diameter is below $7.03M_0$, the same-end material displacement exceeds $(8.22482m_1-2.951M_0)/2$, and the unmarked shape displacement exceeds $(8.22482m_1-7.03M_0)/2$. These estimates apply to the declared maps and the same initial and terminal surfaces.


For the sharper budget used in the continuation, set $D_c=A+\sum c_j v_j\xi_j^{\mathsf T}$ for the finitely many sign vectors $c$. The derivative of $\Phi$ belongs to the convex hull of these matrices. The same assertion holds for each chord: by the fundamental theorem of calculus, $\Phi(Y)-\Phi(X)=D(Y-X)$ for a matrix in this hull. Lower bounds on $\lambda_{\min}((D_c+D_c^{\mathsf T})/2)$ and upper bounds on $\|D_c\|$ at the sign vertices thus give the global two-point $m,M$. An upper bound on $h$ is
$\lambda_{\max}(\sum |v_j|\xi_j\xi_j^{\mathsf T})$ because every real unit direction $e$ satisfies $|D^2\Phi[e,e]|\le\sum |v_j|(\xi_j\cdot e)^2$. Bilinear polarization gives the same bound on the symmetric tensor norm, and only the repeated direction is needed for the chord proof. These tests apply simultaneously to positive Bernstein combinations of the coefficient sets.

For the selected taper $\beta(s,1)+\beta(-s,1)=\pi$. Let $Q=\mathrm{diag}(-1,1,-1)$. The ODE and its initial data give $\gamma(-s)=Q\gamma(s)$ and $T(-s)=-QT(s)$ at the final time, by uniqueness; the two end caps transform together. The final polar chord therefore belongs to the $xz$ plane. The planar initial polar chord is vertical. Accordingly one may use
$m_{1,xz}=\min_c\lambda_{\min}(\mathrm{sym}\,D_c|_{xz})$ for the final lower bound and $M_{0,z}=\max_c|D_c e_z|$ for the initial polar upper bound. The full initial diameter still uses $M_0$. This yields the improved material lower bound
$(8.22482m_{1,xz}-2.951M_{0,z})/2$ and shape lower bound $(8.22482m_{1,xz}-7.03M_0)/2$. Positive definiteness of the three-dimensional symmetric matrices, the two-dimensional restriction and $M^2I-D_c^{\mathsf T}D_c$ can be checked by directed leading principal minors. No label is required for the diameter comparison.
