# A closed torus with a third-diameter material displacement and an exact fixed area form

**Proved.** There is a smooth movie on a single material torus with exactly one area form, $D_0=3$, all-time reach above $.4424$, $\delta_{\rm mat}\ge1$, and $\delta_{\rm E}\ge .03$. Only four terminal material positions are needed to witness the last two bounds. The explicit seed has a large remaining metric error. The accompanying whole-surface calculation changes both spatial shape and material registration to address the two remaining components of its Gram matrix.

## Closed images, true thickness and four material points

Put $a=1/2$, $0\le t\le1$, $b=1+.02t$, and start from the ring torus
$$
 X(u,v)=((1+a\cos v)\cos u,(1+a\cos v)\sin u,a\sin v),\qquad
 N=(\cos v\cos u,\cos v\sin u,\sin v).
$$
Write $dA=a(1+a\cos v)\,du\,dv$. Its outward normals are $N$. Both normal parallels at signed distances $d\in(-.5,.5)$ are the ordinary circular tubes of radii $a+d\in(0,1)$ about the unit core circle. Angular and normal coordinates are unique there. The core circle is at distance $.5$ with multiple feet. Thus the reach is exactly $.5$. Opposite outer equatorial points give the initial diameter $3$, also an upper bound by the unit-core and minor radii.

At time $t$ take the entire closed image $A_tX$ with $A_t=\mathrm{diag}(1,b,c)$. Choose $c$ from the single equation
$$
 \int J_{b,c}(N)\,dA=\int dA,\qquad
 J_{b,c}(N)=\sqrt{b^2c^2N_x^2+c^2N_y^2+b^2 N_z^2}.
$$
The averages of the three squared normal components with area weight are $1/4,1/4,1/2$. The integral is strictly increasing in $c>0$ and at $c=1$ is at least the original area. At $c=.95$, Jensen bounds the squared ratio above by $(1.02^2\cdot .95^2+.95^2+2\cdot1.02^2)/4<1$. Therefore $.95<c\le1$ is unique and smooth, with $c(0)=1$.

For any smooth embedded surface of reach $r$, two-sided tangency gives $2|N_p\cdot(q-p)|\le |q-p|^2/r$. The normal of its linear image $A$ is $A^{-T}N_p/|A^{-T}N_p|$. The transformed inequality with $\rho=r\sigma_{\min}(A)^2/\sigma_{\max}(A)$ follows by the two singular-value bounds. Conversely that inequality gives unique nearest point at every distance less than $\rho$, since any other foot has strictly larger squared distance from a point on the open normal segment. Here $\rho\ge.5(.95)^2/1.02>.4424$. This estimate covers the full closed torus at every time, including its inner equator.

Give material labels in a fixed $2\pi$-periodic square $(U,V)$. For any one of these images use its positive raw area density $j(u,v)$. Write $m(u)=(2\pi)^{-1}\int_0^{2\pi} j(u,v)\,dv$. Define the coordinates of the physical point with raw angles $(u,v)$ by
$$
 U_t(u)=a^{-1}\int_0^u m(x)\,dx,\qquad
 V_t(u,v)=m(u)^{-1}\int_0^v j(u,y)\,dy,\qquad K_t=(U_t,V_t).
$$
Both diagonal derivatives are positive, each lifted circle coordinate has period increment $2\pi$, and $a\,dU_t\,dV_t=j\,du\,dv$. Thus $K_t$ is a smooth global diffeomorphism. Its first component fixes each multiple of $\pi/2$ by the quadrant reflections, and $V_t(u,0)=0$, $V_t(u,\pi)=\pi$ by reflection in $v$. The actual material movie is
$$
 F_t(U,V)= A_t X\big(K_t^{-1}(U,V+\pi t\cos^2 U)\big).
$$
The shear is an explicit smooth area-preserving diffeomorphism of the torus. Hence the complete family is strongly $C^2$-continuous and has the exact material area form $a\,dU\,dV$.

The two labels $(0,0),(\pi,0)$ are initially at $(\pm1.5,0,0)$ and finally at $(\pm.5,0,0)$. The change of their distance is 2, so the maximum individual material error after *any* orthogonal transformation and translation is at least 1. The two distinct labels $(\pi/2,0),(3\pi/2,0)$ start at $(0,\pm1.5,0)$ and end at $(0,\pm1.53,0)$. Thus the terminal diameter is at least $3.06$. The diameter is $2$-Lipschitz under Hausdorff distance, giving $\delta_{\rm E}\ge .03$ including all reflections and translations.

The expanding pair passes a direct initial intrinsic-distance check. For an arclength-minimizing unit-speed initial geodesic between them, its length is at least the initial chord 3, and its space curvature is at most 2. Its tangents at both endpoints are perpendicular to the chord direction. Across the first and last $\pi/4$ of arclength the component of tangent in the chord direction is bounded above by $\sin(2s)$ with $s$ measured from the respective endpoint. Integrating bounds the initial distance below by $3+\pi/2-1>3.57079$, larger than the terminal chord $3.06$. The four mixed $x$–$y$ pairs start at bare distance $1.5\sqrt2$ and end at distance $\sqrt{.5^2+1.53^2}<1.61$. The contracting pair ends at distance 1. These checks concern those material pairs only.

## Two exact metric components and an explicit failure of the initial seed

At $t=0$, $K_0=(u,v+a\sin v)$. At the marked positive $x$ axis the $U$ tangent initially has length $1.5$. At the same terminal label the symmetry $j(-u,v)=j(u,v)$ gives $V_{t,u}(0,v)=0$, and the material shear has zero derivative in $U$ there. The terminal $U$ tangent has length $.5 b/U'_1(0)$. Everywhere $J_{b,c}\ge .95$, hence $U'_1(0)\ge .95$. The square-length ratio at this one material tangent is at most $(.5\cdot1.02/(1.5\cdot.95))^2<.129$. If both Gram tensors were within relative error $\epsilon$ of one positive tensor, the ratio would be at least $(1-\epsilon)/(1+\epsilon)$. Thus this literal seed has $\epsilon>.771$. A later spatial correction is essential.

More generally, start with any regular doubly periodic spatial shape close to these and sharing its three coordinate reflections. Adjust its world vertical scale to restore total area. This leaves the four prescribed *endpoint* positions in the horizontal plane fixed when the raw shape deformation fixes them. Its new $K_t$ still fixes the same four angular stations by symmetry. Compose with exact periodic area-preserving shears that fix the endpoints. The resulting whole family keeps the same material area, while the initial and later induced metrics can now change. The world shape can have noncircular meridian sections.

Let $G_*$ be the initial seed metric at a material point and $G$ a positive revised Gram tensor in $(U,V)$. Both have determinant $a^2$. Therefore $C=G_*^{-1/2}GG_*^{-1/2}$ is positive with determinant one. Put $p=(C_{11}-C_{22})/2$, $q=C_{12}$ and $d=\sqrt{p^2+q^2}$. The two independent entries of its traceless symmetric logarithm are
$$
 (\log C)_{11},(\log C)_{12}
 =\frac{\operatorname{arsinh}d}{d}(p,q).
$$
The factor at zero is one. Equality of these two scalars at fixed material coordinates for all times is equivalent to one common full metric. A time-independent normal frame or circle meridian is absent from this condition. The older equal-area circular-tube construction and its intrinsic no-go theorem concern different endpoints. [Neighboring tube rigidity theorem](../../visible-flex-larger-amplitude/results/R1363-intrinsic-radius-and-spine-energy-exclude-every-reregistration-of-the-equal-area-tube.md)

[Complete periodic shape, area maps, material shears and two-component solve](../scripts/r940_solve_two_intrinsic_metric_components_on_an_area_registered_complete_genus_one_movie_with_only_four_terminal_marks.py) · [Fixed numerical configuration](../computations/20261207-area-registered-whole-torus-four-end-marks-and-two-logarithmic-metric-components.json)

## Positive curvature beyond the minimum for an embedded torus

The numerical branch uses a different explicit initial torus that has excess positive Gaussian curvature. Replace the minor radius by
$$
 a(u)=\tfrac12+\tfrac1{200}(\cos4u-1),\quad
 E=e_r(u)\cos v+e_z\sin v,\quad T=e_\theta(u),\quad F=e_r(u)+a(u)E .
$$
At all four cardinal longitudes $a=.5$ and $a'=0$. The same four marks, initial diameter, terminal diameter lower bound and all-orthogonal material lower bound remain exactly as above. Use the true initial mean area density $\bar j=(2\pi)^{-2}\int dA$ in place of the constant $a$ in the area equation and coordinates. Use the implicit vertical factor $c$ to preserve this specific total area for $1\le b\le1.02$. Fourfold symmetry gives $\langle N_x^2\rangle=\langle N_y^2\rangle$. Writing $H=1+a\cos v$ and $w^2=H^2+(a')^2$, the unit normal and area density are $N=(HE-a'T)/w$, $j=aw$. In particular
$$
 \int N_z^2\,dA=\int aH^2\sin^2(v)/w\,du\,dv
 \le \int aH\sin^2(v)\,du\,dv=\tfrac12\int aH\,du\,dv
 \le\tfrac12\int dA .
$$
The earlier upper bound on the squared area ratio at $b\le1.02,c=.95$ therefore still holds: its upper expression increases with $\langle N_z^2\rangle$ up to $1/2$. Again $.95<c\le1$. Initial reflection symmetry in both coordinates gives the same four exact material endpoint locations under the two CDFs.

Here is a whole normal-tube bound for this actual corrugated source. The two material tangents have orthogonal lengths $w,a$. Their unnormalized second form entries, with $D=-\sin v\, e_r+\cos v\,e_z$, are
$$
 L=\frac{-(H^2+2(a')^2)\cos v+Ha''}{w},\qquad
 M=\frac{aa'\sin v}{w},\qquad N_{vv}=-\frac{aH}{w}.
$$
Use $.49\le a\le .5$, $H\ge .5$, $|a'|\le .02$, $|a''|\le .08$. The absolute diagonal bounds in an orthonormal material frame are $2.3264$ and $1/.49$; the mixed bound is $.08$. The principal-curvature magnitudes are thus below $2.407$.

For every signed parallel $F_d=F+dN$, $|d|\le.365$, its horizontal distance from the world axis is at least $.5-.365>0$. Write $e_r^d$ for its horizontal radial unit vector. Its angular change satisfies $|e_r^d-e_r|\le .365(.04)/(.5-.365)$, by taking the arctangent of the transverse/longitudinal ratio; here $|N\cdot T|\le.04$. Thus
$$
 N\cdot(F_d-e_r^d)
 \ge \frac{.49}{\sqrt{1+.04^2}}-.365-\frac{.365(.04)}{.5-.365}>.016 .
$$
Every such parallel is regular. Its projection to the two toroidal angles $(\arg(x+iy),\arg((\sqrt{x^2+y^2}-1)+iz))$ is a local diffeomorphism because its radial ray has strictly positive pairing with $N$. The maps are homotopic to the degree-one parameter torus at $d=0$. Their compact local diffeomorphisms have one sheet. Along each fixed ray the distance from its unit core point increases at rate $1/(N\cdot E_{\rm ray})>0$ as $d$ increases. This proves injectivity of the whole open normal tube of radius $.365$. The affine bound gives an all-time reach of at least $.365(.95)^2/1.02>.3229>.1D_0$.

The integral of positive Gaussian curvature exceeds $4\pi$ by more than $.00015$. For each $u_0=j\pi/2$ use the open rectangle $|u-u_0|<.12, |v-\pi/2|<.02$. Throughout it $H\in(.99,1.01)$, $-a''>.070$, $|a'|<.01$, and $|\cos v|<.02$. The numerator sign of $LN_{vv}-M^2$ equals that of
$$
 (H^2+2(a')^2)\cos v-Ha''-a(a')^2\sin^2 v/H>0 .
$$
On the two $u$ faces $N\cdot T=-a'/w$ takes opposite signs with magnitude above $.009$; on the two $v$ faces $N\cdot e_r=H\cos(v)/w$ takes opposite signs with magnitude above $.019$. For any $n$ on the upward unit sphere with $|n_{\rm horiz}|<.004$, apply the intermediate value theorem on a rectangle (Poincaré–Miranda) to the transverse and radial components of $N-n$. Both vanish at an interior point; the positive vertical components then agree as well. There are four distinct positive-curvature preimages of every normal in this cap. For almost every direction in the entire unit sphere there is at least one positive-curvature preimage, by maximizing the corresponding height and excluding critical values of the Gauss map. The area formula gives the claimed excess since $3\,[2\pi(1-\sqrt{1-.004^2})]>.00015$. In contrast the uncorrugated ring torus has $\int K_+\,dA=4\pi$. This distinction matters for a closed isometry search because an exact common metric preserves the curvature measure.

For the variable spatial corrections the target in the logarithmic formula is $\det G=\bar j^2$. The four common endpoint displacements remain exact by the quadrant and height reflections. The unaltered corrugated seed has a large trace-free error as well. The normal-tube proof in this section applies to that seed; each spatially revised movie requires its own tube bound.
