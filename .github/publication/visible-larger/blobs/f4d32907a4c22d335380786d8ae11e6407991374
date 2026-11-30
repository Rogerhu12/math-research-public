# R1064. Continuous ordered normal balls on the complete marked outer body of Run125 and explicit parts of its moving spatial product

This result evaluates spatial cases in [R1062](R1062-all-phase-ordered-normal-balls-of-two-registered-rigid-pieces-reduce-to-static-spatial-tests.md). It concerns the actual Run125 rigid geometry. It gives an additional bound on the terminal normal-budget annulus using the reported row coefficient norm of that particular word. Write \(A\) for the static annulus together with its tilted inner disk, \(B_o\) for the whole outer roof, rounded wall and marked bottom, and \(b=1.90\) for the outer material radius. In the rigid frame of R1062 the phase images are \(A\cup R_z(-\alpha) B_o\), \(0\le\alpha\le\pi\), as sets. In particular the \(z\) coordinate and projected distance to the vertical axis survive the time-elimination. For distinct physical points use the orientation-independent ordered quantity
\[
 K(p,q)=\frac{2|n_p\cdot(q-p)|}{|q-p|^2}.
\]
The inequality \(K(p,q)\le1/R\) is the two-sign tangent-ball condition with **source** \(p\). Both orders are considered below. Coincident copies of a sewn rim denote one point. A positive full reach of the closed shell requires additional spatial pairs and embeddedness.

## Actual source and numerical input

The public Run125 source is commit `df04d8ca30c062ea1990ee8da3f406cae061da2d`. Its annulus file `scripts/resume_20261129/r1028_registered_two_height_annulus.py` is 8859 bytes, Git `f2288169ab3713341c456e592f0cdae10d392438`, SHA256 `30b262d7b7cc48a7a17d14cc26fbfe7f253866a336382afa796fc2648d8efc02`. The outer body is `scripts/resume_20261129/r1028_elliptic_grip_and_registered_caps.py`, 7990 bytes, Git `75721af05f52018e4219f04d4d85d1f2b58b8997`, SHA256 `69e65e183bfec10fb88379df8217fc837f4bf0b45480f222dfab8d6049c39e17`. The geometry below refers to the real functions defined by these explicit formulas.

The terminal normal-budget primary at `notes/run125-two-height-finite-static-spheres-normal-budget-46314558856-1.json` is 58131 bytes, Git `87a1af4292e50844adc96d17d34b43c018bdc40e`, SHA256 `fa01ec26c70b8d8a7e5e2f787b4bed86a135c6d085afe5ffee368960d7e7e6e3`. Its `/scientific_documents/terminal/record/continuous_macro` gives row coefficient norm 0.09570277758712588 and initial diameter upper estimate 9.676848200835243. Its `/scientific_documents/family_end/record/terminal_field` identifies the actual finite coefficient array by SHA256 `e8db6e664abd156db344830ef71ed1288263ebc550f2c146a0007ba0bf0d9115` and the 29708-byte NPZ by SHA256 `efcdac6e45425d6e489c27a16a556db4b987ab698ffa508efdad7db31c200ada`. In the following inequalities use the outward allowances \(C\le .095703\), \(R_*=.29031\), \(2R_*=.58062\). The first is a generous rounding of the sum of absolute nonnegative doubles in a row of at most \(3(32+1)=99\) entries. The standard \(99u/(1-99u)\) relative summation bound with \(u=2^{-53}\), or that bound plus 99 minimum subnormal units, still yields the displayed outward value. Rotations and the nonnegative partition-of-unity spline basis preserve the real displacement estimate \(C\). The pure geometric statements hold for all \(R\le R_*\) under that coefficient bound. The reported scale \(0.03(9.676848200835243)\) is below \(R_*\). The original floating diameter estimate is identified separately from an outward proof of a whole diameter bound. The rigid-body statement below uses no fitted coefficients.

## Filling the unlifted body by a radius-.41 parallel body

The planar ellipse \(E\) has centre \((2.42,0)\), semiaxes \(4.38,3\). A support point with outward horizontal unit normal \(e\) is \(P_E(e)\). Put \(\rho=.41,\ \tau=.012,\ m=\rho\pi/2+\tau/2\). For arclength \(l\in[0,m]\) the wall angle in the source is
\[
 a(l)=l^2/(2\rho\tau)\ \ (l\le\tau),\qquad
 a(l)=(l-\tau/2)/\rho\ \ (l\ge\tau).
\]
On the lower half \(a(l)=\pi-a(2m-l)\). The Fresnel integral in the source integrates exactly \(d'=\cos a,\ z'=-\sin a\), with \(d(0)=z(0)=0\), since the Fresnel kernel angle for \(l/\sqrt{\pi\rho\tau}\) is \(l^2/(2\rho\tau)\). Then \(d(2m-l)=d(l)\), \(z(2m-l)=z(2m)-z(l)\), and \(0\le a'\le1/\rho\). The wall position is \((P_E(e)+d(l)e,z(l))\). The flat top and bottom are translates of \(E\); removing the open central hole from the top afterwards leaves all the inequalities between surviving points valid.

Here is the full inward construction, including the constant-curvature interval. The generating surface of revolution before adding \(E\) has radial outward normal \(n=(\sin a\, e,\cos a)\). Its inward profile has
\[
 d_-=d-\rho\sin a,\qquad z_-=z-\rho\cos a,\qquad
 (d_-',z_-')=(1-\rho a')(\cos a,-\sin a).
\]
Thus \(d_-\ge0\) on the first half, since it starts zero and has nonnegative derivative there. Reflection gives the same on the second. \(z_-\) is nonincreasing all the way, and the endpoints are on the axis with \(z_-(0)=-\rho\) and \(z_-(2m)=z(2m)+\rho\le-\rho\). The inner profile may stop while \(a'=1/\rho\). At such a vertex its support cone contains all intermediate normals. More explicitly, for a support direction \((\sin t\,e_0,\cos t)\), \(0\le t\le\pi\), the horizontal scalar product is maximized at \(e=e_0\) since \(d_-\ge0\); the profile support derivative is \((1-\rho a')\sin(t-a(l))\). It changes from nonnegative to nonpositive. Thus an inner support point is attained at a label with \(a=t\), including the stationary segment and the two axial endpoints. Denote the closed convex hull of the rotated inward profiles by \(D_-\). By the same derivative argument the unoffset profile has a support point at the same label, and its support value is precisely that of \(D_-\) plus \(\rho\). The outward body with its two planar end faces after adding \(E\) is therefore \((E+D_-)+\rho\overline{\mathbb B}^3\). This argument handles both plates, either join, the entire wall and opposite sides in one spatial statement.

Every boundary point admits the tangent sphere of radius \(\rho\) centered in \(E+D_-\), and the convex supporting plane excludes all points on its outward side. For distinct boundary points \(p,q\), expansion of the inward ball gives \(2|n_p\cdot(q-p)|\le |q-p|^2/\rho\). This is valid for every ordered pair.

## Raising the far roof and side

The actual lift is the global shear \(T(x,y,z)=(x,y,z+h(x))\), with \(h=.32S((x-2.05)/4.55)\) and \(S(t)=10t^3-15t^4+6t^5\) on the unit interval, continued by its constant endpoints. Its first two derivatives match the constant extensions. From \(\max S'=15/8\), \(\max|S''|=10/\sqrt3\) one gets \(\|h'\|_\infty<.132,\ \|h''\|_\infty<.090\). The exact shear singular values give \(\operatorname{Lip}(T),\operatorname{Lip}(T^{-1})\le L=\sqrt{1+.132^2/4}+.132/2<1.069\). For \(\delta=q-p\), the new unit normal is \(n'=DT(p)^{-T}n/|DT(p)^{-T}n|\), so \(|n'\cdot DT(p)\delta|\le L|n\cdot\delta|\). The sole Taylor remainder in \(Tq-Tp\) is vertical and has magnitude at most \(.09|\delta|^2/2\). The chord downstairs satisfies \(|\delta|\le L|Tq-Tp|\). Thus all orders on the unmarked lifted body obey
\[
 K(Tp,Tq)\le L^2(L/\rho+.09)<3.10 .
\]

## Four actual lower marks

Each mark has horizontal support disk of radius \(s=.18\). The four centres are \((-1,-.6),(.60,-.65),(.10,.75),(.75,.39)\). The center separations exceed .36. All mark support points have projected radius less than 1.347 and have \(x<2.05\). They do not overlap the sloping lift. With \(u=|(x,y)-c|^2/s^2\), the actual height is \(g(u)=(1-u)_+^5(h_0+\eta u^k)\), \(\eta=.00055\), \(1.105\le k\le1.365\); \(h_0=0\) at three centers and \(-.0008\) at the fourth. The two physical Hessian eigenvalues are \(2g'/s^2\) and \((2g'+4ug'')/s^2\). They extend continuously at the centre since \(k>1\) and vanish at the support edge. For the constant-height term the radial numerator is \(10h_0(1-u)^3(9u-1)\), bounded by \(10|h_0|\) since the interior positive maximum of \((1-u)^3(9u-1)\) is attained at \(u=1/3\) and is less than one. The tangential numerator also has magnitude at most \(10|h_0|\). For \(f=u^k(1-u)^5\), use
\[
 |2f'|\le2(5+k),\qquad
 |2f'+4uf''|\le2(5+k)+4(20+10k+k(k-1))<150.
\]
The factors \(u^{k-1},u^k,u^{k+1}\) in the second inequality are bounded even at the center. Consequently each mark's Hessian norm is at most \((10(.0008)+150(.00055))/.18^2<2.80\). The global bottom graph has Hessian norm at most 2.80 by disjointness of the marks and the sloping lift. Taylor's formula on its entire Cartesian graph extension gives \(K<2.80\) for all bottom–bottom pairs, including different marks and either source. Use the two-dimensional chord downstairs, bounded by the spatial chord, in Taylor's remainder.

Only mark–top and mark–side pairs remain. Write \(z_b=z(2m)\). The source formula gives
\[
 z_b=-2\big(\sqrt{\pi\rho\tau}\,S_F(\tau/\sqrt{\pi\rho\tau})+\rho\cos(\tau/(2\rho))\big)<-.8199 ,
\]
using the nonnegative Fresnel sine integral \(S_F\) on the small interval and \(\cos t\ge1-t^2/2\). The positive mark height is at most .00055. All top points have height at least zero. The mark–top distance is therefore greater than .8193. The ellipse contains the centered disk of radius 1.96: its boundary norm squared as a function of \(c=\cos t\) is \((2.42+4.38c)^2+9(1-c^2)\), an increasing quadratic on \([-1,1]\). Its outward parallel at distance \(d\) encloses the centered disk of radius \(1.96+d\). The horizontal mark–wall gap is therefore greater than \(.613+d\).

At \(d\ge .05\) this gives \(K\le2/.663<3.10\) in both orders. For \(d<.05\), the support construction gives \(\sin a\le d/\rho<.122\) on both ends. A separation at least .65 directly gives \(K\le2/.65<3.10\). Below that separation both physical \(x\)'s are less than 2.05, so their actual shear lift and slopes vanish. The upper-end wall satisfies \(|z(l)|\le d\tan(\arcsin(.122))<.0062\), by integrating the generating slope from the upper plate. Its vertical distance from the mark is greater than .813. The lower-end wall satisfies the identical bound on \(|z(l)-z_b|\); hence \(|\Delta z|<.0062+.00135<.0076\). For a wall source the horizontal part of its unit normal has magnitude \(\sin a<.122\). For a mark source it is bounded by the gradient, with
\[
 |\nabla g|\le {2\over .18}\{5(.0008)+.00055(5+1.365)\}<.084.
\]
Either source thus satisfies \(K\le 2(.122/.613+.0076/.613^2)<.45\). This accounts explicitly for the most weakly separated, near-bottom wall sector and both source normals.

It follows that **for the entire marked outer body**, every distinct ordered pair has \(K<3.10\), including all limits on its internal seams. The filled unmarked comparison is only used on the unchanged subset or through the shear estimate. The local limits give \(\max|\kappa| \le 3.10\) there. Since \(3.10 R_*<1\), both signs of radius \(R_*\) are paid for this whole ordered component.

## Cross-piece regions for the actual normal-budget word

In the co-moving frame the annulus has seed position \(r(\cos(\theta f)\cos q,\sin q,\sin(\theta f)\cos q)+H(r)(-\sin(\theta/2),0,\cos(\theta/2))\); add the actual finite spline word. Here \(\theta=.163,\ 0\le H\le .13\), \(H\ge0\), and \(f\) is the decreasing source clock at ramp .33. Therefore every point of the annulus has projected radius at most \(1.90+.13\sin(.0815)+.095703<2.007\). The tilted unit disk also lies inside this bound. Every exterior point at projected radius at least 2.589 has distance greater than .582 from every point of \(A\), uniformly under the half-turn. Its two orders and both signs satisfy the target.

The entire grip has projected radius at most one and \(z\ge-\sin(.163)>-.163\). Its separation from roof and wall is at least .90. For bottom points of radius greater than 1.581 the projected distance exceeds .581; those of smaller radius are below \(-.8199+.00055<-.8193\) because their lift vanishes. All grip–outer-body pairs are therefore paid. Every annulus point with material radius at most 1.20 has projected radius less than \(1.20+.13\sin(.0815)+.095703<1.307\), giving more than .593 of separation from the entire roof and wall.

Write \(x=\log r/\log 1.90\). If \(x\ge .41\), \(r f(x)\le 1.90^{.41}(.425/.67)<1.31(.425/.67)\). On \([.41,.5]\) the clock is \(f=(.835-x)/.67\), so differentiation proves this bound. On \([.5,1]\) put \(y=1-x\); the source gives \(f=I(y)/.67\), with \(I'\ge0\) nondecreasing, \(I(0)=0\), hence \(I(y)\le y I'(y)\). Then \((rf)'=r((\log1.9)I-I')/.67\le0\). Since \(\sin(\theta f)\le\theta f\) and the arch contributes nonnegative height, every such point has \(z>-.2313\). For a bottom point of projected radius less than 2.589 the lift is at most \(.32\,10((2.589-2.05)/4.55)^3<.0054\), even after rotating the exterior. Its height is less than \(-.8199+.0054+.00055=-.81395\). The vertical difference exceeds .5826. The complementary exterior radii were already paid. This proves the two signs and orders from the outer logarithmic half-strip \(x\ge.41\) to the **whole** lower plate, through all phases.

## An off-diagonal region inside the moving piece

Give a point of \(A\) its ordinary material planar projection \(X=(r\cos q,r\sin q)\), using the untilted disk for grip labels. Its actual horizontal projection differs from \(X\) by at most
\[
 b(1-\cos .163)+.13\sin(.0815)+.095703<.132 .
\]
For grip labels the smaller bound \(1-\cos .163\) suffices. At every phase a rigid isometry removes the common motion of \(A\). Thus every \(A\)-pair with \(|X_1-X_2|\ge .846\) has actual spatial separation greater than .582, in particular for arbitrary material radii and angular directions. This covers both signs and both source orders. All pairs within the flat inner disk itself have \(K=0\).

The unclassified pairs include nearby points within the annulus or across its inner rim, an intermediate inner annulus versus the lower plate, and annulus points versus the nearby roof and wall, including arbitrarily close outer-rim pairs. The full-time formula in R1062 remains available on each of those remaining spatial products. The finished exterior estimate supplies no unit normal or Gram bound on a free annulus point. The reported finite principal/normal-pair pass of normal-budget and these continuous component bounds consequently remain distinct from a proof that the complete moving shell satisfies the requested tube bound.
