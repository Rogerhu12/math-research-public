# Intrinsic curvature coordinates fix the continuous identity branch of the registered moving saddle

On the untruncated central part of the mounted saddle take $S=23/25$, $a=3/40$. The unit-speed generators before multiplication by $S$ have vertical components $p=\mu a\sin(2x)$ and $q=-a\sin(2y)/\mu$. Their dot product $f=-a^2\sin(2x)\sin(2y)$ is independent of phase. The metric and Gaussian curvature are
$$
 g=S^2\begin{pmatrix}1&f\\ f&1\end{pmatrix},\qquad
 K=-\frac{4a^2\cos(2x)\cos(2y)}{S^2(1-f^2)^2}.
$$
Indeed the mixed second derivative vanishes. The diagonal normal curvatures before dividing by the metric are $Sp'\sqrt{1-q^2}/[\sqrt{1-p^2}\sqrt{1-f^2}]$ and $Sq'\sqrt{1-p^2}/[\sqrt{1-q^2}\sqrt{1-f^2}]$, up to a common normal sign. Their product divided by $\det g$ gives the stated $K$.

Let $L=|\nabla_g K|^2=(K_x^2-2fK_xK_y+K_y^2)/[S^2(1-f^2)]$. Choose the first-quadrant angles
$$
 (\sin2x,\cos2x)=(3/5,4/5),\qquad(\sin2y,\cos2y)=(8/17,15/17).
$$
Both $x$ and $y$ lie between $0$ and $\pi/8$ because their tangents at the doubled angles are less than one. Also $0<2(x-y)=\arctan(13/84)<13/84$, so $|(x-y)/2|<13/336<.05$. Their average is less than $\pi/8<.755$. Hence the point is interior to the true wide material rectangle and to the smooth central graph.

At this point $K=-829068750000000000/44182386099783132289$ and
$$
  K_xL_y-K_yL_x=-\frac{797590069805609267598592698574251128303764914289855957031250000000000000000000000000000000}{28933267047493747398678343513504111104175246264220054261049246027945551684877514585482776246771}.
$$
The accompanying integer source evaluates the six slots $v,v_x,v_y,v_{xx},v_{xy},v_{yy}$ with the product and reciprocal rules. All inputs at this station are rational and the returned fraction is in lowest terms.

The inverse function theorem supplies a neighborhood on which $(K,L)$ is injective. Every local isometry preserves both scalar functions. A local isometry sufficiently close to the identity must therefore fix a smaller open neighborhood pointwise; on its connected domain it then equals the identity by uniqueness along geodesics. Any Killing field on the connected hard patch likewise vanishes, by applying the statement to its local flow.

In a continuously registered family, relative identifications of the open hard patch that start at the identity cannot change continuously to another discrete branch. One uses a smaller open coordinate neighborhood for nearby times and extends the equality along the connected hard patch as far as both identifications are defined. This conclusion requires the true material patch and a continuous isometric registration. Testing a finite set of area moments or working with an arbitrary conformal reparameterization does not establish that hypothesis.

[Exact rational calculation](../scripts/r940_compute_two_independent_intrinsic_scalar_coordinates_of_the_exact_mounted_translation_saddle.mjs)
