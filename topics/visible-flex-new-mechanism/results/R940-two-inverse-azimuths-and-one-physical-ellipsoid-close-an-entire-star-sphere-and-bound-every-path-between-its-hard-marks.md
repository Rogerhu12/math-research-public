# A whole radial sphere with two common-metric hard disks and a separating ellipse-distance level

## Physical input

Keep the complete saddle disk $(s,v)=(-3/8+(39/40)r\cos u,(3/10)r\sin u)$, $(x,y)=(s+v,s-v)$, $0\le r\le1$. The second disk has world sphere radius $109/50$ and angular radius $17/200$ around the fixed marked spherical point $Q$. The first marked point $P_t$ is the saddle point $x=y=-1.35$ at $\mu=10^{1-2t}$. The two native cap metrics are independent of $t$. The width $3/10$ gives a new hard material region. The bound on every marked path below applies to the whole new surface with this cross section.

Use the ray center $O=(.08,-1.965,.525)$. Write $\sigma=(X-O)/|X-O|$. Center the stereographic plane at the image of the true saddle center and use the direction of $Q-O$ as the omitted pole. In this plane put $z=e^{L+i\phi}$. The ray azimuth of each cap rim, oriented with the original material angle, winds once with negative sign. The sufficient requirements for the formula below are strict negative azimuth derivative on each collar $1\le r\le1.06$, radial separation $\sup_{\rm lower}|z|<\inf_{\rm upper}|z|$, positive support on both oriented disks, and disjoint angular interiors. These particular quantitative tests use $\phi_u<-1/100$, $\sup_{\rm lower}|z|<2$ and $\inf_{\rm upper}|z|>5$. The [outward verifier](../scripts/r940_bound_the_two_actual_azimuth_derivatives_and_every_hard_ball_pair_for_the_widened_elliptic_saddle_and_small_spherical_cap.py) includes every moving hard point against each sign of the spherical ball and prices the two opposite-center orders. Its seven cross tests use radius $.483$.

The original complete unbounded translation graph has positive support about $O$ and is a proper graph in its tangent-normal coordinates. A ray meets this graph at most once, since every crossing is transverse and has the same orientation. The other hard disk lies on a sphere containing $O$ in its interior. Its radial projection is also injective. These facts, together with Jordan separation and the nonzero azimuth winding, choose the bounded inside for the saddle rim and the unbounded outside for the small spherical rim containing the omitted pole. In particular the azimuths have one-valued inverses on the universal angular cover. This inference requires the orientation and the two actual disks.

## Filling the annulus

Let $0\le y\le1$ be the material coordinate between the two disks. The lower continuation evaluates the saddle at $r_l(y)=1+.06\tanh(.90 y/.06)$. The upper continuation takes $r_h(y)=1+.06\tanh(2(1-y)/.06)$. At each end these agree with the stipulated first radial derivative and have zero second radial derivative. Set $w_0=y^3(10-15y+6y^2)$ and choose $w=w_0/[w_0+e^b(1-w_0)]$ with a fixed real $b$. This function increases strictly and has zero first and second derivatives at both ends.

For the material angle $u$, lift the cap azimuths $\phi_l(r_l,u),\phi_h(r_h,u)$ continuously with the same winding and define $\phi=(1-w)\phi_l+w\phi_h$. At that physical angle invert each cap collar's own azimuth to evaluate its logarithmic radius $L_l(r_l,\phi),L_h(r_h,\phi)$. Define $L=(1-w)L_l+wL_h$; both terms on the right use the same *physical* angle. The logarithmic radius increases toward the upper disk at fixed $\phi$. Indeed its derivative consists of the two nonnegative outward collar derivatives and $w'(L_h-L_l)>0$ in the interior. The two collar derivatives have this sign because their radial normals have positive support, their angular derivatives are strictly negative, and increasing the lower native radius grows its enclosed angular disk while increasing the upper native radius grows the exterior disk. At either end the corresponding native collar has nonzero signed Jacobian. Consequently $(y,u)\mapsto(L,\phi)$ has strictly signed Jacobian and covers the full angular annulus once.

The base world radial length $R_b$ uses the same interpolation on the two native values $\log|X-O|$ at the recovered physical angle. Multiplying a positive world radius by $e^h$ preserves the full embedded star graph for every finite smooth $h$. Evaluating both inverse azimuths and differentiating them twice keeps every term in the world position and its five first and second material derivatives. The zero two-jet of the blend at each end restores the original full hard trace. The actual cap surfaces fill the two omitted disks.

## A lower bound for every path on the whole surface

At each time select $2A_t>\max\{4.12,|P_t-O|+|Q-O|\}$. The source uses a smooth positive maximum with explicit slack at the second term. Write $m=(P_t+Q)/2$, $d=(P_t-Q)/(2A_t)$, $H=I-dd^T$, $h=A_t^2-|P_t-Q|^2/4$, and $v=O-m$. The prolate spheroid with foci $P_t,Q$ and focal sum $2A_t$ has equation $(X-m)^TH(X-m)=h$. The strict sum bound puts $O$ inside it, so $c=h-v^THv>0$. Each unit direction $\sigma$ has the unique positive intersection radius

$$
R_*(\sigma)=\frac{-\beta+\sqrt{\beta^2+\alpha c}}{\alpha},
\qquad
\alpha=\sigma^TH\sigma>0,\qquad
\beta=\sigma^THv .
$$

Replace the log radius by $(1-m_y)\log R_b+m_y\log R_*(\sigma)$ with $m_y=64y^3(1-y)^3$. This has zero two-jet at both hard boundaries and equals $\log R_*$ on the entire material circle $y=1/2$. The joined material surface is two disks and a full annulus. Extending $y$ by zero over the lower disk and by one over the upper disk gives a continuous function. Every material path from $P_t$ to $Q$ therefore has a point on $y=1/2$. At that point $X$, the lengths of the two path portions sum to at least $|X-P_t|+|X-Q|=2A_t$. The same argument holds under any diffeomorphism fixing the two hard disks. The lower bound is independent of the direction in which a path reaches the circle.

In the full-time fit, additional log-radius controls vanish on the separating circle and have zero complete second trace on the two rims. A separate material coordinate change fixes both disks, so it may move the labels of the intermediate circle without changing its image. The coordinate changes are scaled using time Bezier bounds and spatial spline coefficient differences. The [world factory](../scripts/r940_construct_a_complete_positive_radial_sphere_using_both_inverse_material_azimuths_and_an_ellipsoidal_separator_for_every_marked_path.py) is blob `487bd4a8009ff4c14a64f3430601a444fb4cd596`. The [all-time physical and registration fit](../scripts/r940_optimize_the_whole_positive_saddle_star_and_its_two_material_coordinates_with_a_full_marked_path_separator.py) is blob `0cabd93eafcd8b8d3d1edb13a6f6be36ddcae378`. The proof gives embedding under the stated ray tests and gives the path bound on this constructed family. The free annulus still requires the target reach, its initial diameter, and one common metric across time.

## Directed coverage and complete physical outcomes

The physical gate now holds on the full stated continuum. Run `47971755521` at `7e1fba908990881583899444bd52d2106213c721` used 112-bit Arb arithmetic. The moving saddle collar finished 193441 leaves in 385858 boxes, the spherical collar finished all 1024 boxes, and the seven ordered cross tests finished 27115 leaves in 53206 boxes. All nine independent subjobs returned zero unresolved boxes. The cap-distance calculation minimizes exactly over the circular spherical cap, including its boundary. The bound on its physical azimuth derivative uses a cancellation-free formula at the omitted pole. These receipts establish the hypotheses above for this actual wider family.

| Physical middle-circle parameter | Held maximum relative metric error | Worst of 55 absolute log ratios | Maximum sampled absolute curvature | Initial sampled diameter | Smallest focal sum on the circle |
|---:|---:|---:|---:|---:|---:|
| $-1.4$ | 5.19790 | 6.94070 | 5252.63 | 4.52831 | 4.1202304 |
| $2.0$ | 5.96002 | 9.45162 | 39035.14 | 4.11401 | 4.1202304 |

Run `47971979172` at `eb959db514165c7fa24167797bdfa2288d1b9f7d` used 65 complete radial steps and then fit both material coordinates. Independent true world checks used eleven times and a $65\times96$ grid. The largest six-trace discrepancy was $3.22\cdot10^{-13}$. The first case retains artifact `16127967523`, SHA256 `f62e9053e3f843eb25dfee425e361ec221c2096decaf9c1954bdbe9c8a0db4b6`. The second retains artifact `16127638338`, SHA256 `7d025acdea550e0590b9fbc1c38a5994c4c02879f3f2c3a2499ad7068e7e3447`. The large curvature excludes the required normal tube for those concrete outputs. The reach and common-metric problem remains open for other fillings of the same two disks.

### A center and pair condition for the stronger linear inverse-radius window

For a trial ray origin and a target radius $r$, write $k=1/r$, $p=(X-O)/|X-O|$, $u(p)=1/|X-O|$, and $a(p)=u(p)p+\nabla_{S^2}u(p)=N/((X-O)\cdot N)$. The sufficient curvature condition $-kI\preceq\nabla^2u+uI\preceq kI$ on a whole sphere implies

$$
|k(p+q)+a(q)-a(p)|\le2k
$$

for every ordered pair of prescribed directions. Conversely, if all prescribed pairs meet this inequality, set $K=\bigcap_p\overline B(a(p)-kp,2k)$. Every $a(p)+kp$ belongs to $K$ and attains its support in direction $p$. Assume the intersection has interior. At a boundary point $x$ each active ball supplies a containing tangent $2k$-ball. Each unit supporting normal is a nonnegative combination of the active normals, by convexity and strict feasibility in the interior. The sum of the coefficients is at least one. Adding the squared-ball inequalities thus gives $K\subset\overline B(x-2kn,2k)$ for the full unit supporting normal $n$. This implies $h_K$ has a unique support point in each direction and $0\preceq\nabla^2h_K+h_KI\preceq2kI$ in the distributional sense. Indeed the support planes and these containing balls give the lower and upper spherical tangent supports in every direction. Equivalently the homogeneous extensions of $h_K$ and $2k-h_K$ are both convex. The function $u=h_K-k$ then has the desired linear Hessian bounds and the prescribed values and gradients. On a prescribed open disk it agrees with its full original function. The same tangent-ball argument applied to the convex support $h=u+k$ proves necessity above. This is an interpolation criterion for the strong linear window. The actual physical curvature condition on the radial surface can allow larger angular Hessians.

Positive $a\le u\le b<k$ gives a useful independent support estimate on this interpolant. Along the great circle in the gradient direction write $v=|\nabla u|$. The differential inequality $|u''+u|\le k$ and the exact sine propagator give $(u+k)^2+v^2\le(b+k)^2$ in the forward direction and $(k-u)^2+v^2\le(k-a)^2$ in the reverse direction. Hence $u^2+v^2\le(a^2+b^2)/2+k(b-a)$. A bound strictly below $k^2$ gives physical radial support greater than $r$. A positive lower bound for $u$ and an upper bound on the entire initial diameter remain additional geometric requirements.

## A moving ray origin and an explicit physical feasibility problem

A separate fill used an origin moving toward the midpoint of the hard marks at early times, a target radius $.44$, initial bounding diameter $4.392$, and a focal-sum threshold at least $4.065$. Piecewise quintic radial and real angular coefficients controlled the inverse world radius. At all 2880 work stations the program imposed positivity, the initial diameter inequality and the middle-circle lower path constraint. It exchanged actual support directions and eigenvectors of an affine sufficient bound for the two physical focal matrices. The remaining focal/support slack was minimized separately at each of three stages. All hard jets came from the original surfaces.

| Time | Final work slack | Held minimum support | Held maximum absolute curvature | Held initial or later diameter |
|---:|---:|---:|---:|---:|
| $0$ | 20.5050 | .12559 | 68.0089 | 4.50303 |
| $.2$ | 3.59268 | .27216 | 20.2960 | 20.4464 |
| $.4$ | 3.51821 | .28937 | 21.6765 | 21.5707 |
| $.6$ | 2.84144 | .24059 | 12.5633 | 18.9383 |
| $.8$ | 10.8889 | .18102 | 42.3846 | 28.3962 |
| $1$ | 6.49591 | .21506 | 35.3231 | 22.6196 |

The second grid has $89\times144$ stations. The saved hard six-jet discrepancy was at most $2.89\cdot10^{-14}$. All final slacks are positive, and all reconstructed fields violate the physical focal bound. The initial field also exceeds its prescribed diameter on the held grid. The diameter bound applied to time zero, so the later diameters are diagnostics. This experiment rules out using those outputs as a geometry-feasible starting field. It gives no nonexistence statement for unconstrained completions.

The [source](../scripts/r940_solve_physical_focal_and_support_cones_before_metric_matching_on_the_moving_origin_complete_elliptic_saddle_sphere.py) is blob `2e75dea326443c86910cd461c906751aacaaede9`. Trigger `bd428b9037846343e613fd04f291af0cabf748a9` started run `47973701454`. In time order the six artifacts are `16129674921`, `16129799762`, `16129663571`, `16129904817`, `16128964625`, and `16128364324`. Each contains every coefficient stage, the final physical world mesh, and its independent checks.
