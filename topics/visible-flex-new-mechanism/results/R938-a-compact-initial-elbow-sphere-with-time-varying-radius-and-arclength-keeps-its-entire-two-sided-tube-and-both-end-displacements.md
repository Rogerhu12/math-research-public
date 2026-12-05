# A compact-initial elbow sphere with varying radius and arclength keeps its complete normal tube

There is a continuous family of closed embedded $C^2$ spheres with one fixed pair of material poles, constant physical area, $\operatorname{reach}\ge .7315$, initial diameter $D_0<7.052653$, and, at the same final time, $\delta_{\rm mat}>3.011674$ and $\delta_E>.960673$. Its arms have genuinely changing cross sections and genuinely changing arclength. The two previously tested angular coordinates have substantial common-metric errors. For these fixed initial and terminal spatial images, every material registration and every common reference metric require relative error greater than three parts per million. The family supplies a thick starting point for a physical change of at least one endpoint.

## The continuous family

Use the two rigid caps and symmetric planar centerline bends in [the capped-elbow construction](R938-two-rolling-rigid-elbows-preserve-the-complete-local-intrinsic-geometry-of-a-thick-sphere-during-a-large-motion.md). Write $a=1.005$, $R=2.04$, $\theta=2.14$, $\eta=.0002$, $L=R\theta/(1-\eta)$, and take the same middle length $d$ and straight terminal extension $.30$. Time $t\in[0,1]$ is oriented from aligned to opposed elbow planes, with relative azimuth $\pi t$. On the baseline centerline arclength $s=Lx$, $0\le x\le1$, keep the old tangent angle $\beta(x)$. Add the nonnegative arclength density $E b(x)$ to $L\,dx$. Here $b(x)=140 y^3(1-y)^3/.41$ for $0<y=(x-x_c)/.41+1/2<1$, otherwise zero. Its center $x_c=\eta/2+(1-\eta)\pi/(2\theta)$ is the point where the old tangent is horizontal. It has unit integral. The vertical contribution of its left half is exactly canceled on its right half. Throughout that interval its cumulative vertical contribution is nonnegative.

Let $f(x)$ decrease from $1$ to $0$ by the quintic $1-(10v^3-15v^4+6v^5)$ on $v=(x-.08)/.89\in[0,1]$, with constant extensions. Use the true radius $r=a-Df$ on the arm, $a-D$ on the middle and $a$ at the terminal section. Choose $E(t)$ by monotone quintic interpolation, with zero first and second derivatives at the nine equally spaced time nodes, of
$$
(.48129,.47482,.45526,.42214,.37458,.31121,.22998,.12780,0).
$$
Let $D$ be chosen by preservation of the complete physical area. In the area formula the caps and terminal sections have constant area. In baseline arclength units put $\lambda=1+Eb/L$, $k=\beta_s$ and $h=\lambda-rk\cos v$. The varying part is
$$
2\int_0^L\int_0^{2\pi} r\sqrt{h^2+D^2 f_s^2}\,dv\,ds+2\pi d(a-D).
$$
Here $h\ge m=1-a/R$. Write $F=L(.08+.97)/2$, $J=10/(7L\cdot.89)$, and $M=15/(8L\cdot.89)$, the exact integral of $f$, integral of $f_s^2$, and maximum of $|f_s|$. For $0\le D\le.185$ the derivative of area divided by $2\pi$ is bounded above by
$$
-2F-d+2a\left[\frac{F}{R}\frac{(.185M/m)^2}{2}+\frac{.185J}{m}\right]<-5.20108.
$$
Indeed the angular integral of $rkf\cos v$ vanishes before replacing the axial derivative by $h/\sqrt{h^2+D^2f_s^2}$; the cost of this replacement is at most $(DM/m)^2/2$. At $D=0$ the excess is $2aE$. At $D=.185$ it is at most $2a(.482)-.185(2F+d)+.185^2aJ/m<-.02476$. At the compact endpoint the excess at $D=.14$ is at least $2a(.48129)-.14(2F+d+2\cdot.48129)>.06186$. The root is unique and smooth, including at zero. Thus the full time interval lies in the boxes below and the initial drop lies between $.14$ and $.185$.

## The normal projection for every signed offset

The piecewise smooth open spine, including both endpoint normal cones, has reach at least $R_*=2.01$. On each single planar side, between two centerline tangents with turning difference $\omega\in(0,\pi)$ the center chord projected onto their middle direction is at least $2R\sin(\omega/2)$, by integrating $\cos(\beta-\beta_{\rm mid})$ and using $ds_{\rm actual}\ge R\,d\beta$. The two radius-$R_*$ normal disks have total projection at most $2R_*\sin(\omega/2)$. At an endpoint the forward tangential component of its cone has the separating sign. Equal tangent angles along a straight subinterval give disjoint normal sections by positive axial separation. The same arguments apply from points of the straight middle up the corresponding bend. For opposite sides the vertical clearance of a radius-$R_*$ disk is positive on each open half of the spine. Up to horizontal tangent the height exceeds $d/2+R\sin\beta$ prior to subtracting $R_*\sin\beta$. On the descending branch its height is bounded below by the terminal height, at least $a+1+.012-\eta L>2.01$, using the old bend error bound and the nonnegative cumulative contribution above. Terminal cone balls are therefore separated from the opposite side as well. This proves uniqueness of the nearest point in the stated tube, including the straight middle.

Use the meridian/circle orthonormal basis on the surface. Put $e=r_s/h$, $Z=\sqrt{1+e^2}$, let $n$ denote the radial normal-plane direction on the centerline, and let $T$ be its unit tangent. The outward normal is $N=(n-eT)/Z$. Direct differentiation gives the independent entries of the curvature tensor, with the convention $dN=dX\,S$,
$$
\frac{e(\lambda_s-2r_sk\cos v-rk_s\cos v)-hk\cos v-r_{ss}}{h^2Z^3},
\qquad \frac{ek\sin v}{hZ^2},\qquad \frac1{rZ}.
$$
The maximum absolute row sum bounds both principal curvatures.

For the signed offset $Y=X+uN$, its distance to the originating centerline station is at most
$$
d_0=\sqrt{(r+u/Z)^2+(ue/Z)^2}.
$$
Join the normal-plane point $C+(r+u/Z)n$ to $Y$ by the straight axial correction. The nearest-point projection onto a set of reach $R_*$ on this segment is Lipschitz with constant at most $1/(1-d_0/R_*)$. Its image travels along the spine by arclength at most
$$
\ell=\frac{|ue/Z|}{1-d_0/R_*}.
$$
The tangential part of this center displacement is at most $\ell$, and its normal part is at most $\ell^2/(2R_*)$, by the centerline curvature bound. Consequently
$$
N\cdot(Y-\pi_{\rm spine}Y)\ \ge\ r/Z+u-|e/Z|\ell-\ell^2/(2R_*).
$$
The true original caps have nearest center the terminal endpoint since their signed offsets remain in its endpoint cone. In fact their meridian axial coordinate is the integral of $\cos\gamma$, while the axial normal component is $\sin\gamma$; the nonnegative meridian turning rate $\gamma_s<1/.99$ makes even the inward offset axial coordinate nonnegative for $|u|\le.7315$. Their signed radial support at the endpoint of the spine exceeds $.99-.7315$ using the meridian estimate in the original cap construction.

[Run 47463760163, job 145495352947](https://github.com/Rogerhu12/math-research-public/actions/runs/47463760163) encloses the formulas in 1615 arclength intervals, 2,067,200 shape boxes and 16 signed offset intervals per box with complete controls $E\in[0,.482]$, $D\in[0,.185]$, $\cos v\in[-1,1]$. For every $|u|\le.72$ it gives
$$
h>.50735,\qquad \|S\|<1.258941,\qquad d_0<1.725074,\qquad
N\cdot(Y-\pi_{\rm spine}Y)>.09999999 .
$$
Arb encloses the one-variable polynomials, their derivatives, centerline integral and the area inequalities. Vector box products and sums have outward-rounded endpoints. The compact initial surface lies in the ball about $(2.37,0,0)$ with doubled radius $<7.311404$. On an entire spatial circle the squared distance to this center is affine in $\cos v$; at the cap a full end-center ball suffices. The original machine test required the stronger bound $7.2$ at fixed $r=.72$, and reported its diameter flag false. Its directed enclosures prove the following extension. For $.72\le |u|\le .7315$ the extra displacement is at most $.0115$, giving distance to spine $<1.736574$, and a projection Lipschitz bound $<7.36$. The signed support changes by at most $.0115(1+7.36)<.09615$. It remains strictly positive for all offsets. The curvature bound also keeps all these offsets immersed.

For any positive distance $b<R_*$ the level at distance $b$ from the open spine is a topological sphere, parameterized by the circle of normals at each interior point and the two endpoint hemispheres. Nearest-center rays give a local product of this sphere with a positive radial interval throughout the punctured tube. Radial projection from each signed offset to this sphere is a local homeomorphism: the radial direction $Y-\pi Y$ is continuous and transverse, with strictly positive scalar product against the oriented offset normal. More explicitly its locally Lipschitz flow follows the straight nearest-center ray, and a local defining function of the immersed sheet is strictly increasing on neighboring flow segments. Its single crossing varies continuously. Compactness and simple connectedness now make the local homeomorphism a one-sheeted covering. At fixed ray the signed offset radius has derivative $1/(N\cdot\widehat{Y-\pi Y})>0$, by differentiating the crossing equation. Distinct signed offsets therefore cannot meet. The complete closed normal bundle embeds up to this radius, giving $\operatorname{reach}\ge .7315>.1D_0$.

## A single pair of end times

The exact old polar caps have the same axial tip displacements. In the compact aligned stance, adding $E$ changes only the common horizontal tip coordinate, so the polar separation is still $<2.953$. In the opposed stance $E=D=0$ and the original polar separation is $>8.974$. The half-difference of the two marked chord lengths gives $\delta_{\rm mat}>3.0105>.3D_0$ after every rigid motion and translation. The terminal diameter is at least its polar separation; Hausdorff distance bounds the change of diameter by twice the distance. The unmarked rigid-motion quotient consequently has $\delta_E>(8.974-7.311404)/2>.831$ at the same end time.

The [numerical three-family comparison](../notes/2026-12-05-47462784473-three-compact-initial-elbow-spheres-keep-the-sampled-normal-balls-and-expose-the-full-metric-error.md) uses nine numerical root-selected frame controls. The continuous proof uses the explicitly rounded $E(t)$ above and its exact implicit area root. The reported curvature and displacement bounds cover both sets of controls in the indicated ranges, with the initial diameter enclosure here using the displayed exact compact $E=.48129$. [Directed output, 618 bytes, SHA256 a7567f84eb9a33335d9259696b0ffe03ed5c08c54467f1955c600495e7b49fed](https://github.com/Rogerhu12/math-research-public/actions/runs/47463760163/artifacts/15907943536).

## Independent enclosure of the actual compact diameter

For the exact compact $E=.48129$ above, [run 47464584518, job 145498108488](https://github.com/Rogerhu12/math-research-public/actions/runs/47464584518) gives positive normalized area excess $>.00015664$ at $D=.17339$ and negative excess $<-.00014735$ at $D=.17349$. The previous monotonicity identifies the unique root within this interval. The area evaluation first integrates the angular mean of $h$ exactly and encloses the remaining term with numerator $D^2f_x^2$ and positive denominator $\sqrt{(Lh)^2+D^2f_x^2}+Lh$. It uses 8192 radial subdivisions and 96 angular bins before adding the exact constant and varying linear pieces.

Use center $(2.37308,0,0)$ and the two meridians $\cos v=\pm1$ on both identical compact arms. Outward enclosures of the centerline integral in 98304 subdivisions include the complete open subintervals. On the axial terminal extension each generator is straight, so the supremum is attained at an endpoint. On each fixed polar cap the initial meridian angle is $q^2/(2e)$ up to $e=.001$; afterwards the unscaled radius is exactly $\cos(q-e/2)$ and the axial displacement equals the integrated onset plus $\sin(q-e/2)-\sin(e/2)$. The proof uses 128 onset bins followed by 16384 correlated trigonometric intervals. The upper bounds for twice the distance to the common center are $7.052652419$ on the arms and middle, $7.029169895$ on the terminal straight patches and $7.032734290$ on the complete caps. The compact polar chord is $<2.950651$. Hence the same true motions and the same endpoints satisfy
$$
D_0<7.052653,\quad \operatorname{reach}\ge.7315,\quad
\delta_{\rm mat}>(8.974-2.950651)/2>3.011674,\quad
\delta_E>(8.974-7.052653)/2>.960673 .
$$
[Directed summary and reconstruction receipt](https://github.com/Rogerhu12/math-research-public/actions/runs/47464584518/artifacts/15908373144), ZIP 787 bytes, SHA256 `5265d99152f92c319a699a98870668ad14824dd20605e55af7ed4af83a31b25a`.

## The actual compact and expanded images exclude every one-ppm common reference

No marked poles or latitudes are needed for this exclusion. On the first complete constant-radius part of an arm, take
$$
.0002\le x\le .08,\qquad s=Lx,\qquad r_c=1.005-D\in(.83151,.83161).
$$
Here the spine is a true circular arc of radius $R=2.04$, with unit baseline lapse, and the section radius is constant. The area root bracket in the preceding section supplies the interval for $r_c$. In inner-sided angle $v$ the exact metric and curvature there are
$$
I_c=(1-r_c\cos v/R)^2ds^2+r_c^2dv^2,\qquad
K_c=-\frac{\cos v}{r_c(R-r_c\cos v)} .
$$
Choose the point $p$ at the midpoint of this interval, $v=0$, and the intrinsic radius $q=.09$. Before either radial edge can be reached a path must spend at least
$(1-.83161/2.04)L(.08-.0002)/2>.103$.
The angular distance condition before reaching $|v|=.11$ is at least $.83151(.11)>.0914$. It follows by the first-exit argument that the entire ball and every minimizing segment of length at most $q$ stay in this coordinate rectangle. On the ball $|v|\le .09/.83151$, hence $\cos v>.9941$ and $K_c<-.983$. The rectangle itself has strictly negative curvature. There are no conjugate points before $q$ and no two distinct minimizing segments before $q$: a geodesic bigon contained in the rectangle would enclose a disk there, while Gauss–Bonnet gives the sum of its two nonnegative interior angles as its curvature integral. The exponential disk has full polar coordinates to this radius. Radial Jacobi comparison yields
$$
|B_c(p,q)|\ge 2\pi\frac{\cosh(\sqrt{.983}\,q)-1}{.983}.
$$

In the expanded end the radius is everywhere $a=1.005$ until the two fixed caps; the centerline bend is at most $1/R$. Its lowest possible $K$ is $-1/[a(R-a)]>-.962$. On the rigid caps the meridian turning rate is nonnegative and both principal curvatures have the same sign. For every point $y$ in the entire expanded sphere the comparison in the other direction gives
$$
|B_e(y,s)|\le 2\pi\frac{\cosh(\sqrt{.962}\,s)-1}{.962}.
$$
One can integrate the scalar radial Jacobi comparison up to the cut radii; cutting directions only decreases this upper bound.

If both surfaces were within relative Gram error $\varepsilon$ of one fixed metric in any registrations, their composed registration would be $k$-bilipschitz on lengths and have area distortion at most $k^2$, with $k^2=(1+\varepsilon)/(1-\varepsilon)$. It would give
$|B_c(p,q)|\le k^2 |B_e(y,kq)|$ at the image of $p$. Already at $\varepsilon=3\cdot10^{-6}$ this is impossible. Relative to $\pi q^2$ the compact lower bound exceeds $1+.983q^2/12=1.000663525$. For the expanded upper use $k^2<1.00000601$, $k^4<1.00001202$ and $z=.962(kq)^2<.007793$. The normalized even exponential series is at most $1+z/12+z^2/[360(1-z/56)]$, so the expanded side including distortion remains below $1.000662$. This proves the stated strict exclusion. The argument concerns the exact two spatial images; it allows arbitrary material correspondence and arbitrary common $g$ and does not carry over to new endpoint shapes without new curvature or distance bounds.

For an actual redesign of a constant-radius compact arm, the inner-rim curvature is $-1/[r_c(R_c-r_c)]$. Equalizing it to the old expanded inner value would require $R_c=r_c+a(R-a)/r_c$, about $2.082$, rather than $2.04$. This gives a physical change of the bend to test, without asserting sufficiency for the full metric.
