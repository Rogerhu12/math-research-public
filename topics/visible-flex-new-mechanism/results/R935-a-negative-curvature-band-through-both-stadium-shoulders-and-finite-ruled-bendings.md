# A negative-curvature band through both stadium shoulders and finite ruled bendings of its two faces

Define a new closed material sphere from the [original ellipse and rounded stadium core](R935-a-rounded-stadium-sphere-with-displaced-parallel-disks-and-a-fixed-nonrotational-first-form.md). Keep its core dimensions, the whole cap charts and the four distinguishable lower marks. Take outer parallel radius $\rho=4/5$ and face heights $\pm H$, $H=401/500$. On each face place the four [radial hills](R935-physical-height-shears-and-four-broad-negative-curvature-annuli-on-a-fixed-stadium.md) at $(\pm.46,\pm.52)$ with support radius $.44$, curvature parameter $1$ and transition $1/32$. Retain the radius-$.18$ extra lower relief centered at $(-.84,0)$ with the same curvature parameter. Denote this complete immersion by $Z$. With $\kappa=1/25$ define
$$
 T(x,y,z)=(x,y,z+\kappa xy),\qquad X_0=T\circ Z,\qquad g=dX_0^T dX_0 .
$$
The descriptor SHA-256 is **cd1b7b8823d7bd78b53cc93882d264544434fe10d3c98f0b1f0eb7930c04b9ad**. The same $g$ is used for the complete parameter interval and for both numerical families below. At every point of the old open horizontal collar its Gaussian curvature is now
$$ K_g=-\frac{\kappa^2}{(1+\kappa^2(x^2+y^2))^2}<0. $$
The parametrization is $C^2$ and regular across both old junctions. Compactness of each junction circle extends strict negativity into an open band of the actual side. This changes the geometry used in the convex filling of the original eight-cap slab.

## The all-time geometry of one seed

Use the horizontal stadium coordinates $C(R,p)$ of [the opposite material spins](R935-opposite-rotations-of-eight-material-points-on-the-fixed-eight-cap-sphere.md). Keep $R_0=1.32$. The new increasing upper-to-lower side clock is $R_b-R_0+\delta v+\rho\arg(a'(v)+i(-z'(v)))$, with continuous argument from $0$ to $\pi$. Its full span is $2(R_b-R_0)+\delta+\rho\pi$. Apply the original positive or negative inner rotation by $\pi t/2$ on the respective faces and its smooth angular shift through the side using this full span. The planar contour map, its positive Jacobian and its two spatial derivatives are unchanged; the increased parallel radius enters both the true side and its material clock. In the original Cartesian coordinates this map preserves the unmarked side and bare planar regions as sets and rigidly rotates all terrain on each face, including its own original material marks. Then apply the fixed spatial map $T$ on the whole body. The resulting images and the material motion are distinct geometric data.

Here is a full reach comparison for this seed. Before the small marks, both signs and both orders of the sphere inequalities hold with radius $\tau_b=.74$ on the body before $T$. Two points on the unchanged bare convex surface inherit the inequalities from its $.8$ parallel construction. On each entire face the graph Hessian norm is at most $1$, since the supports of the four broad hills and separate lower relief do not overlap. Taylor's theorem gives both ordered graph inequalities. Opposite faces are separated vertically by $2H>2\tau_b$.

For a changed graph point and a point of the side, let $\alpha$ run from $0$ to $\pi$ relative to the outward vertical of the graph's face and put $q=|\Delta X_{\rm horizontal}|$. The radius-$1.904$ disk lies in the footprint. Every broad support stays in the origin-centered disk of radius $1.135$, and the smaller lower relief stays within radius $1.02$ under its rotation about the origin. The support inequality for the original convex oval therefore gives $q\ge .76+.8\sin\alpha$ and a horizontal signed projection toward the graph of at most $-.76-.8\sin\alpha$ along the side's associated outward horizontal unit vector. The maximum slope of all the smooth terrain is below $.21$, and its height is at most $.44^2/4<.049$.

For $0\le\alpha\le\pi/2$ the original flat face was already above the chosen side point. Raising the changed graph outward increases both its squared distance and the projection on the side's outward normal, thus preserving the interior tangent ball at the side. For the exterior ball at the side the signed projection is bounded above by
$$
 -(.76+.8\sin\alpha)\sin\alpha+
 [\,.053+.8(1-\cos\alpha)\,]\cos\alpha\le .053 .
$$
Its double-radius multiple is below $.76^2$. At the graph source, both signs are bounded using
$$
 |\langle n_{\rm graph},\Delta X\rangle|
 \le .21q+.053+.8(1-\cos\alpha).
$$
Writing $s=\sin\alpha$ and using $1-\cos\alpha\le s$, the required difference is at least $(.76+.8s)^2-1.48[.21(.76+.8s)+.053+.8s]$. The constant coefficient exceeds $.26$, the linear coefficient exceeds $-.22$, and the quadratic coefficient is positive. Monotonicity in $q\ge.76$ justifies the substitution. For $\pi/2\le\alpha\le\pi$, the vertical separation is at least $.8(1-\cos\alpha)$, so the squared distance is at least $.76^2+1.28+1.216\sin\alpha-1.28\cos\alpha>1.48^2$. This covers both orders.

Now add the original four small marks by the same ambient vertical perturbation translated to the new lower height. All remain on the lower chart where its cutoff equals one, including the smaller relief. The published $10^{-5}$ gradient and $.0005$ Hessian bounds apply at every face rotation. The two-point Taylor transfer gives reach $>.739$ before $T$. These embeddings lie in the radius-$2.81$ ball. Indeed the bare core lies in radius $2.01$ and is offset by $.8$, and the changed face points have horizontal radius below $1.30$ and height below $.853$.

On the horizontal disk of radius $2.81$, put $c=2.81/25$ and $s_0=\sqrt{1+c^2/4}+c/2<1.059$. Both $T$ and its inverse have this Lipschitz bound on every chord in the associated vertical cylinder: the difference is exactly a vertical shear whose horizontal row is the gradient of $\kappa xy$ at the horizontal midpoint. For an original unit normal $n$ at $p$, use the transformed normal $DT_p^{-T}n/|DT_p^{-T}n|$. Taylor's remainder has norm at most $\kappa|\Delta X|^2/2$. Thus if both original ball inequalities hold at radius $\tau$, all transformed ball inequalities hold at radius
$$ \frac{\tau}{s_0^2(s_0+\kappa\tau)} . $$
With $\tau=.739$ this is greater than $.60$. Throughout the bare shapes $|z|<.853$ and $|\kappa xy|<.158$, so $|T(Z)|^2<2.81^2+2(.853)(.158)+.158^2<(5.75/2)^2$. In particular $D_0<5.75$ and the seed has reach greater than $.1D_0$ at every time.

At the four cardinal directions on each face use radius $r=1.30$. Their supports are clear at the original and terminal material positions. The product $xy$ vanishes at all eight initial and terminal positions. At the terminal time the two faces have opposite quarter-turns. The equal-weight eight-point minimum RMS after all translations and both chiralities is therefore $\sqrt2 r$ by the preceding eight-point covariance calculation. Consequently $\delta_{\rm mat}\ge\sqrt2 r>.3D_0$.

On the lower face take the two materials $(x_1,y)=(-1.18,-.13)$ and $(x_2,y)=(-.82,-.13)$. In the registered image their horizontal displacement difference rotates rigidly. The vertical difference at zero equals the negative extra relief at the right center plus $\kappa y(x_2-x_1)$, hence is strictly negative. Its initial time derivative is $-(\pi/2)\kappa(x_2^2-x_1^2)>0$. The distance between these two uniquely identifiable centers changes. Their different Hölder exponents of the spatial second form remain identifiable: in graph coordinates $T$ adds the smooth function $\kappa xy$, and the vertical coefficient projected on the normal is nonzero. Other junctions have locally Lipschitz second form away from the original four marked centers. For sufficiently small time the same identification persists under added spatially $C^{2,1}$ fields that are smooth near the marked centers in the unmarked material coordinates. Distinct compact images up to rigid motion then have positive registered Hausdorff discrepancy. This gives $\delta_E>0$ for the seed, concurrently with its preceding two-sided thickness and labelled displacement. Its metric during motion still requires correction.

## Integrated finite isometries of the actual exterior saddle faces

There are nonrigid, finite, integrable motions of an entire unmarked saddle face with its true fixed metric. Let $s=\arctan(\kappa x)$, $d=\sqrt{1+\kappa^2x^2}$, and take any unit-speed spherical curve $u(s)$. Define
$$
 D(x)=d\,u(s),\qquad C(0)=0,\qquad
 \frac{dC}{dx}=u(s)\times u_s(s),\qquad X(x,y)=C(x)+yD(x).
$$
Then $D\cdot D=1+\kappa^2x^2$, $D\cdot D_x=\kappa^2x$, and $|D_x|^2=d_x^2+d^2s_x^2=\kappa^2$. The unit $C_x$ is perpendicular to both $D$ and $D_x$. This gives exactly
$$
 (E,F,G)=(1+\kappa^2y^2,\ \kappa^2xy,\ 1+\kappa^2x^2)
$$
on the full face, with both mixed derivatives coming from the same $X$. The curve $u=(0,\cos s,\sin s)$ gives $X=(x,y,\kappa xy)$. Interchanging $x,y$ and the two output horizontal coordinates gives an independent choice of the other ruling direction.

The finite implementation rotates the spherical frame $(u,u_s,u\times u_s)$ about the constant vector $(1,b/\kappa,0)$ as $s$ increases, starting with $(e_y,e_z,e_x)$. The turn parameter on each face is $b(t)=t^2b_{\rm end}$. The two faces may choose different signs, magnitudes, and rulings. Their frame fields are joined through the physical side by a clipped quintic, and upper and lower face rotations are independent of the head of that ruling. The original signed terrain height is added to the vertical component, and an explicitly measured microscopic $x$ stretch provides a marked first-derivative signal in this second family. The printed surface uses a single finite Gauss–Legendre primitive written as $x e_x+x\sum w_i[(u\times u_s)(\arctan(\kappa x v_i))-e_x]$. Its two derivatives are obtained by differentiating this very expression. The finite primitive, joins, moving terrain and stretch are all present in the three actual Gram rows and physical tests. For the ideal continuous primitive a midpoint enclosure of each of its three components has error at most $|b|x^2/(4n)$ with $n$ equal subintervals, since $|(u\times u_s)_x|\le |b|$. The eight-point test treats the ideal and stored quadrature conventions separately.

Both the seed with all-time thickness and the joined ruled face construction get their own three-dimensional optimization and independent full-surface readout. Whole-sphere Cartesian terms enter at first order in time and permit each of the eight witness positions to move. The amplitude test uses the actual endpoint covariance and both Davenport pencils; a separate two-center derivative interval reads the actual early-time change in the marked distance. The earlier fourteen-step result supplies optional numerical coefficients on the newly computed basis. Its old fixed metric, diameter, reach, and step count do not transfer. The final target remains uniform convergence of the entire three-component first form to this one frozen $g$ at solver precision together with the stated whole-sphere geometry.
