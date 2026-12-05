# A common foliation by convex horizontal circles determines the physical height difference

Let an annulus with $C^1$ Riemannian metric $g$ have a regular $C^2$ circle foliation $q=\mathrm{constant}$. Suppose that two $C^2$ isometric immersions $X_i$ send each of these **same material circles** to a regular, simply traversed convex planar curve in a horizontal plane. The vertical direction can be chosen separately for each immersion. Orient it so that the corresponding height $z_i(q)$ is strictly increasing, with $a_i=z_i'(q)>0$. Then $a_1=a_2$ on the annulus. In particular the physical height difference between any two of those material circles is the same in both realizations. The metric can depend on both material coordinates and have a nonzero mixed term.

## A single intrinsic scalar equation on each circle

Write $s=|\nabla_g q|$, let $T$ be a material unit tangent to the circle, and set $V=\nabla_gq/s$. Its signed geodesic curvature is $k_g=\langle\nabla_T T,V\rangle$. These functions and the arclength measure $d\ell$ are common. In realization $i$ the vertical component of $dX_i(V)$ is $a_i s$. Its horizontal part is perpendicular to the planar unit tangent $dX_i(T)$ and has length $\sqrt{1-a_i^2s^2}$. The actual planar acceleration is horizontal and perpendicular to that same tangent. Tangential projection gives the pointwise identity
$$
 |k_g|=|\kappa_i|\sqrt{1-a_i^2s^2},\qquad a_i s\le1,
$$
where $|\kappa_i|$ is the magnitude of the planar curvature of the realized leaf. The identity holds at vanishing curvature and at a vertical material conormal.

Suppose on one leaf that $0<a_1<a_2$. The first square root is strictly positive everywhere. At every point with $k_g\ne0$ the identity forces $|\kappa_2|>|\kappa_1|$. At the other points $|\kappa_1|=0$. There must be an open arc with $k_g\ne0$: otherwise the first position curve would have zero acceleration everywhere and could not close regularly. Consequently the second curve has strictly larger total absolute planar curvature. A simply traversed convex closed plane curve has total absolute curvature $2\pi$, including when its curvature vanishes on a set. This contradiction proves the claimed equality of height speeds. The same comparison shows more generally that different positive height speeds force a strict, identically ordered difference of total absolute turning for arbitrary regular closed planar leaves. Equal total absolute turning suffices in place of convexity.

Here is a reconstruction that also covers a leaf with a flat arc. Let $a_{\max}=1/\max s$ and set
$$
 F(b)=\int_{q=\mathrm{const}}\frac{|k_g|}{\sqrt{1-b^2s^2}}\,d\ell,
 \qquad 0\le b<a_{\max}.
$$
For an existing convex realization the physical speed is
$$
 a=\sup\bigl\{ b\in[0,a_{\max}):F(b)\le2\pi\bigr\}.
$$
If $a<a_{\max}$, the integrand is continuous through $b=a$ and $F(a)=2\pi$. The integral is strictly increasing for $b>0$ since $k_g$ is nonzero on an open arc. If $a=a_{\max}$, then for every $b<a$ the integrand is bounded pointwise by $|\kappa|$, so the supremum is again $a$. This argument also covers $k_g\equiv0$, in which case $a=a_{\max}$. When the actual planar curvature is positive everywhere, any single point where $k_g=0$ gives $a=1/s$ there. For a candidate annulus whose speed stays in a compact subinterval of $(0,a_{\max})$, the derivative
$$
 F'(b)=\int\frac{|k_g|\,b s^2}{(1-b^2s^2)^{3/2}}\,d\ell
$$
turns an independent bound on the scalar integral error into a bound on the speed error wherever a positive lower bound for $F'$ is available.

## Physical consequence for the moving bridges

If additionally $|\nabla_g z|<1$ on an entire connected open subannulus, both horizontal projections are local plane isometries of the same positive metric $g-dz^2$. In any projection chart their composition has orthogonal derivative. A plane local isometry is a single rigid motion on a connected chart: writing its derivative as an orthogonal frame, equality of the two mixed derivatives forces both derivatives of the frame angle to vanish. The rigid motions agree on overlapping charts and hence across that subannulus. The original positions there differ by a horizontal plane rigid motion and a constant vertical translation, with the selected signs of height.

For the true polar construction the source ends are registered at fixed shoulder arclength and fixed intrinsic polar radius. Their constant-height cuts are generally **different material sets** at different times. The actual formula $z=z(x,u)$ and the positive angular reparametrization preserve this freedom. Imposing one common collection of constant-height material leaves would force the equality of physical height budgets just proved. If an entire moving sphere, up to both pole limits, had such a common convex foliation, its total physical height would be invariant. The conclusion uses exact equality of the first fundamental forms. A single uniform relative tensor tolerance gives no direct control of the derivatives entering $k_g$. The result supplies a choice of coordinates and an intrinsic check for exact solutions; it gives no numerical exclusion at one part per million without separate derivative or compactness estimates. [Constant-height polar construction and the full signed-offset argument](R939-five-moving-analytic-waists-admit-a-closed-family-with-two-constant-height-convex-rims-and-certified-horizontal-support-through-the-whole-bridge.md)


## A registered entrance curve determines the complete parallel section realization

**已证明。** Suppose in addition that every horizontal leaf is a regular, simply covered strictly convex plane curve. Here strict convexity excludes a straight subarc and allows isolated zeros or a closed nowhere dense set of zeros of the planar curvature. Fix the increasing vertical orientation in both realizations and make their horizontal orientations agree by a single preliminary rigid motion. If the actual marked plane curves agree by one horizontal rigid motion on any one complete material leaf, the two realizations differ by a single spatial rigid motion on the entire connected annulus. This conclusion continues through open regions where the horizontal projection has rank one.

Write the common leaf coordinate as $x$ and the periodic material coordinate as $u$. Set $X_i=(Y_i(x,u),z_i(x))$ and orient the plane curves counterclockwise. Write $e_i$ for the unit plane tangent and $n_i=-Je_i$ for the outward plane normal, where $J$ rotates by $+\pi/2$. Define
$$
 Y_{i,u}=v e_i,\qquad Y_{i,x}=a e_i+b_i n_i,\qquad
 v=\sqrt{g_{uu}},\qquad a=g_{xu}/v.
$$
The preceding height theorem gives $z_1'=z_2'$. Thus $b_1^2=b_2^2=g_{xx}-a^2-(z_1')^2$. Commuting the mixed derivatives and using $e_{i,u}=-v\kappa_i n_i$ gives
$$
 a_u-v_x=-v\kappa_i b_i.
$$
Where $\kappa_1>0$, this identity and the common absolute value of $b_i$ imply $b_1=b_2$. Every open arc contains such a point because the first strictly convex curve contains no straight arc. Continuity gives $b_1=b_2$ everywhere. Write the common signed speed as $b$.

Let $R$ be the pointwise horizontal rotation taking $e_1$ to $e_2$. It carries both columns of $dY_1$ to those of $dY_2$, including at $b=0$. Locally write $R=R_\delta$; its derivative identity is independent of which lift of $\delta$ is chosen. Differentiating the two columns and commuting mixed derivatives gives
$$
 \delta_x Y_{1,u}=\delta_u Y_{1,x},\qquad
 v\delta_x=a\delta_u,\qquad b\delta_u=0.
$$
Thus $R$ is constant along each characteristic of $du/dx=-a/v$. The coefficient is $C^1$ and periodic on compact subannuli. Every characteristic can be continued to the specified entrance leaf on the annular segment between it and its starting point. The pointwise marked congruence supplies one constant rotation there. The same rotation therefore holds throughout. Integrating $dY_2=R\,dY_1$ and $dz_1=dz_2$ supplies the constant horizontal and vertical translations. The entrance congruence is essential. Extruding two noncongruent unit-speed strictly convex plane loops of the same perimeter gives isometric straight cylinders.

The transport has a direct reconstruction version. Given the common data $v,a,b,z'$ and an initial marked plane curve, let $e=(\cos\theta,\sin\theta)$ be its tangent continued by
$$
 v\theta_x-a\theta_u=-b_u .
$$
For a candidate to extend, the additional equation $v_x=a_u+b\theta_u$ must hold. Together these two equations say exactly that the vector-valued form $(ae+bn)\,dx+ve\,du$ is closed. Its angular period vanishes on the initial closed curve and hence throughout the annulus. Its plane primitive, with the selected initial point, and the primitive of $z'$ give the desired realization whenever the specified regularity and strictly convex single-turn condition hold. The formula retains a genuine free angular profile for the marked entrance itself. It does not impose a common horizontal material foliation on spatial charts whose physical heights depend on both material labels.


## All remaining rotations are carried by straight vertical strips

**Proved.** Retain the strictly convex section and regularity hypotheses of the preceding transport argument. Allow the marked entrance curves to be unknown. Let $x_0$ be one reference latitude. For the first immersion let $U(x,\xi)$ be the solution of $U_x=-a(x,U)/v(x,U)$ with $U(x_0,\xi)=\xi$, and write $\widetilde Y(x,\xi)=Y_1(x,U(x,\xi))$. Its derivatives are
$$
 \widetilde Y_x=b(x,U)n_1,\qquad
 \widetilde Y_\xi=v(x,U)U_\xi e_1 .
$$
Here $U_\xi>0$. Define the closed subset $K$ of the reference circle by
$$
 K=\{\xi:\ b(x,U(x,\xi))=0\ \hbox{for every }x\}.
$$
Up to fixed translations and the initial choices of horizontal plane orientations, a second realization has $dY_2=R(\xi)\,dY_1$. Its $C^1$ rotation field satisfies $R'=0$ off $K$ and the two scalar closing equations
$$
 \int_0^{2\pi}R(\xi)\,Y_{1,u}(x_0,\xi)\,d\xi=0 .
$$
Indeed the transport equation gives $R=R(\xi)$ and commuting its two planar derivatives gives $R'(\xi)b(x,U)n_1=0$. The derivative of a rotation is either invertible as a plane linear map or zero. The period identity follows from closure of the reference circle.

Conversely, any such periodic $C^1$ rotation gives a closed $C^1$ vector-valued form $R(\xi(x,u))dY_1$ in the original chart. The angular period vanishes by the displayed condition. It has a global $C^2$ primitive $Y_2$, and $(Y_2,z_1)$ has exactly the first metric. To stay within the stated class retain those rotations whose resulting planar leaves are simple and strictly convex. These conditions hold in particular for sufficiently small $C^1$ changes of the identity when the original compact annulus has a uniform positive lower bound for its planar curvatures.

If $R$ is nonconstant, $R'$ is nonzero on an open subinterval of $K$. On that interval $\widetilde Y_x=0$ through the entire annulus. Thus a genuine bending with these *same horizontal material leaves* requires an open strip of straight vertical lines running all the way between its two boundaries. An isolated straight generator cannot carry a nonconstant $C^1$ rotation. A single latitude where $b$ is nonzero on a dense set already forces global rigid congruence without prescribing an entrance curve. For a straight vertical generalized cylinder $K$ is the whole circle, and the closing equations allow the different plane curves described above. Two freely varying material coordinates on a surface need not preserve this foliation.
