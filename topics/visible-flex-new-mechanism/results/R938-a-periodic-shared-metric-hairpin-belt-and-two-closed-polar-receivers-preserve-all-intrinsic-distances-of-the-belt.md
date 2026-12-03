# A periodic bending belt and a fixed closed polar metric that preserves all intrinsic distances on the belt

Start with the [long analytic hairpin material disk](R938-a-strongly-bending-whole-material-disk-crosses-a-unit-slope-circle-for-one-fixed-analytic-metric.md), including its full unit-slope circle and changing sign of Gaussian curvature. The following constructs a **complete periodic annulus of actual spatial solutions**, including the entire long route on the other side of the two labelled tips. One common smooth metric on a sphere extends the annular metric. Its two remaining material disks preserve *all* pairwise intrinsic distances of the solved belt. The two periodic physical exit functions and all spatial derivatives of order at most two are fixed for the whole motion. Reflection identifies the two unsolved cap problems. No spatial solution on those cap interiors is asserted.

## One closed Cauchy curve at every time

Let $d=2.56$, let $x$ have period $2d$, and work first on the half-period $[-d/2,d/2]$. In $|x|\le1.005$ keep exactly the preceding curvature $k_\lambda(x)=(1-\lambda)/2+\lambda k_1(x)$, $0\le\lambda\le1$, with $k_1$ and the numbers $.002,3.9,2000,1.568$ given there. Extend the two endpoints of this parameter interpolation separately. Choose a fixed even Gevrey-2 cutoff $\chi$ equal to one on $|x|\le1.005$ and zero on $|x|\ge1.01$, and taking values in $[0,1]$. For each of the two functions $k$ write
\[
 \widetilde k=\chi k+(1-\chi)a_k,\qquad
 a_k=\frac{\pi-\int_{-d/2}^{d/2}\chi k\,dx}
                  {d-\int_{-d/2}^{d/2}\chi\,dx}.
\]
Extend with period $d$ and interpolate the two extensions linearly in $\lambda$. The denominator is in $[.54,.55]$. On the initial field $a_k\le(\pi-1.005)/.54<3.96$. On the final field $\int\chi k_1<2(1.568+.01\cdot .002)<\pi$ by the exact half-line logistic mass; and $\int\chi k_1>3.13$ by the preceding endpoint estimate and $k_1>0$. Thus on the full compact family $0<k_{\min}\le\widetilde k_\lambda<3.96$. Each half-period curvature integral is exactly $\pi$.

Integrate $T_\lambda(x)=(\cos\theta_\lambda,0,\sin\theta_\lambda)$ with $\theta_\lambda'=\widetilde k_\lambda,\theta_\lambda(0)=0$. Give $\gamma_\lambda' =T_\lambda$ a fixed position at $x=0$. Then $T_\lambda(x+d)=-T_\lambda(x)$, so position and all jets close after $2d$. The planar curve is a simple strictly convex oval: parametrizing by its strictly increasing tangent angle, the projection in any unit direction has exactly one strict maximum and minimum. Every point is the unique support point for its outer normal, and self-identifications are thereby excluded. At the two retained labels its first and final half chords are exactly $2\sin(.5)$ and $A_1<.263$. The material displacement bound remains $>.695$.

## A fixed common metric in Fermi coordinates

In the retained analytic disk use the normal geodesics to the unit-speed material diameter at coordinate $x$ to introduce signed Fermi distance $v$. For sufficiently small $\varepsilon$ these are one regular coordinate system on an open rectangle containing $|x|\le1.04,\ |v|\le .16$. Indeed at $\varepsilon=0$ the coordinate map is the identity, and the smooth geodesic equation on a larger compact patch gives uniform $C^j$ convergence to it for every fixed order. Take a smaller positive $\varepsilon$ if needed so the original ellipse lies in the interior of $|x|<1.003,\ |v|<.105$. Write its metric as $dv^2+H_0(x,v)^2dx^2$. The Jacobi equation and primitive data are
\[
 H_0(x,0)=1,\quad H_{0,v}(x,0)=0,\quad H_{0,vv}=-K H_0 .
\]
The fields are even in $v$. For $a_0=.0135$ in the analytic metric, uniformly with derivatives on this rectangle,
\[
 H_0=1+O(\varepsilon),\quad
 H_{0,vv}/\varepsilon=20(x^2+v^2)-6a_0+O(\varepsilon),\quad
 H_{0,v}/\varepsilon=(20x^2-6a_0)v+(20/3)v^3+O(\varepsilon).
\]
This uses the true Cartesian material coordinates in the expression for $K$; they equal $(x,v)+O(\varepsilon)$ before substitution. Fix a second Gevrey-2 even cutoff, one on $|x|\le1.015$ and zero on $|x|\ge1.03$, put $H$ equal to its convex interpolation between $H_0$ and $1+\varepsilon v^2$, and extend with period $d$. This defines the exact common metric on $|v|\le h=.13$ and a fixed open enlargement. On $|x|\ge .6$ measured modulo $d$ one has $H_{vv}/\varepsilon\ge c>0$ even through the cutoff. On the two exit circles the two **outward** derivatives of $H$ are uniformly strictly positive. In the central part the smallest first-order coefficient is at $x=0$ and equals $.13[(20/3)(.13)^2-.081]>0$. Both statements persist on a small open neighborhood of the specified compact sets.

## Exact continuation on the whole circumference

In these coordinates write $L=II_{xx}, M=II_{xv}, N=II_{vv}$. Set $\delta=\sqrt\varepsilon$ and $M=\delta b$. The Gauss equation gives $N=\delta^2(b^2+P)/L$, with $P=-H H_{vv}/\varepsilon$. The exact contracted Codazzi equations are
\[
 L_v=M_x+(H_v/H)L-(H_x/H)M+H H_vN,\qquad
 M_v=N_x-(H_v/H)M .
\]
At $v=0$ set $L=\widetilde k_\lambda,\ M=0$. The spatial normal is the one for which the bend of $\gamma_\lambda$ is positive. The original Cartesian solution gives precisely these two data on its retained part: its transverse unit tangent on the diameter is the constant world vector $e_y$, its mixed form vanishes, and the normal curvature of the diameter is $\widetilde k_\lambda$.

To solve the remaining portion, take an *auxiliary* positive metric coefficient $\widehat H$ equal to $H$ for $|x|\ge .7$ modulo $d$. Where $|x|\le .6$ put $\widehat H=1+\varepsilon v^2$ and interpolate the two by a fixed Gevrey-2 $x$ cutoff. Thus $\widehat P=-\widehat H\widehat H_{vv}/\varepsilon$ is strictly negative and bounded away from zero on the entire periodic strip. The coefficients $\widehat P,\widehat H$ and $(\widehat H-1)/\varepsilon$ have uniform smooth bounds independent of small $\varepsilon$. For this auxiliary equation the $x$-principal matrix multiplying $\delta$ is
\[
 A=\begin{pmatrix}0&1\\-(b^2+\widehat P)/L^2&2b/L\end{pmatrix},
 \qquad \operatorname{spec} A=\{(b\pm\sqrt{-\widehat P})/L\}.
\]
All remaining sources are $\delta$ times smooth uniformly bounded functions of $(x,v,L,b)$ near the compact reference $(\widetilde k_\lambda(x),0)$. In particular the $x$ derivative of $\widehat P/L$ at fixed $L$ is included. The matrix $A$ has a smooth uniformly positive symmetrizer in this neighborhood: use the inverse eigenvector matrix with columns $(1,(b\pm\sqrt{-\widehat P})/L)$ and its transpose. This symmetrizes $\delta A$ without spending a factor $1/\delta$.

For completeness, in periodic $H^4$ apply that symmetrizer to the equations differentiated in $x$ from order zero to four, for the difference from $(\widetilde k_\lambda,0)$. Integration by parts removes the leading derivative; its coefficient derivative costs only a bounded term times the energy. The remaining product estimates on the one-dimensional circle put every coefficient derivative at top order linearly in the difference norm, with the fixed smooth reference derivatives bounded. The explicit $v$ derivative of the symmetrizer is bounded (including the explicit $\widehat P_v$); the $v$ derivative through the unknowns is bounded on an $H^4$ neighborhood by the equation itself. The reference residual is $O(\delta)$ in $H^4$. While the difference is within a fixed sufficiently small $H^4$ ball and $L>k_{\min}/2$, the energy norm satisfies $\mathcal E'\le C\mathcal E+C\delta$ in either time direction. These standard smooth symmetric-hyperbolic estimates give periodic local existence by regularization; their Gronwall bound up to $|v|=.15$ closes this neighborhood from zero difference by one choice of small $\delta$, uniform in $\lambda$. Differentiation at each higher order then gives smooth continuation on that same strip by the linear top-order estimate. The same estimates one order lower for pairs of initial data give continuous dependence in the parameter. In particular the auxiliary forms converge to $(\widetilde k_\lambda,0,0)$ uniformly in any needed fixed finite order after choosing the corresponding bound. The physical propagation speed in $x$ is at most $C\delta$.

On the overlaps $|x|\in(.78,.98)$ the common Fermi metric equals the original one and $\widetilde k_\lambda$ equals the original analytic Cauchy datum. Uniqueness with finite propagation for the strict symmetric-hyperbolic equations implies equality of the original Cartesian development's two-form, pulled into Fermi coordinates, and the auxiliary solution on smaller overlaps up to $|v|=.14$. The backward characteristic domain stays in $.7<|x|<1.005$ by shrinking $\delta$. The original field has $b$ bounded there by the analytic estimates and the $O(\varepsilon)$ coordinate change. Join the central solution to the outer one there. This gives smooth periodic true Gauss–Codazzi data for the target $H$, including both extensive negative components and the sign-changing retained central disk. Where the retained ellipse reaches farther out than the joining overlap, the same hyperbolic comparison shows equality up to $|x|\le1.003$, by using the spare width to $1.005$. No exterior approximation has replaced a true interior sheet.

At $v=0$ the period of the spatial frame and position closes exactly, since $H=1,H_v=H_x=0$, $M=0$ and the positive $\widetilde k_\lambda$ integrates to the closed curve above. The transverse unit vector there is $e_y$. On the universal cover integrate the flat Gauss–Weingarten connection and torsion-free position form. Monodromy is trivial by the closed initial frame and positions, giving an actual single immersion of the whole annulus. By uniqueness its two sides are spatial mirror images through the initial curve's plane: reflect $v\mapsto-v$ and space $y\mapsto-y$. The data, normal orientation in the bend plane, and positive initial two-form then agree; uniqueness in the central analytic and outer strictly hyperbolic charts gives equality everywhere. The resulting embedding on a fixed closed enlargement converges uniformly in $C^2$ to $(\gamma_\lambda(x),v)$, using the obvious axis ordering. It retains the original planar Cauchy arc, position and all second jets exactly on the overlap.

For the limiting oval the inner parallel by $r_0=1/4$ is strictly convex, with tangent-length factor $1-r_0\widetilde k_\lambda>0$ and a single turn. It is the boundary of a convex body whose outer $r_0$ parallel is the region enclosed by the original curve. Its perimeter is $2d-2\pi r_0$. A planar convex body's diameter is at most half its perimeter (use the two boundary arcs between a diametral pair), so
\[
 D(\gamma_\lambda)\le d-(\pi-2)r_0<2.275 .
\]
The full limiting cylindrical belt has diameter at most $\sqrt{2.275^2+.26^2}<2.291$ and both ordered surface-normal balls of radius $r_0$ against every belt point. Its entire signed normal map at $|d_{\rm off}|\le .24$ is injective. Uniform $C^2$ convergence, local compact charts and the strict margin on separated pairs now give, for the *true* closed annulus and all $\lambda$,
\[
 D_{\rm belt}<2.30,\qquad r_{\rm normal}\ge.24,\qquad \delta_{\rm mat}>.695 .
\]
Here $r_{\rm normal}$ includes the two surface-normal ordered inequalities for all belt pairs and injectivity of its normal fibers, with boundary. This implies no claim about cross-cap pairs.

## The same world origin supplies strict physical margins on the whole solved belt

Let $O_\lambda=(\gamma_\lambda(0)+\gamma_\lambda(d))/2$ in the plane of the waist. The limiting convex oval and its inner parallel at radius $r_0=1/4$ are centrally symmetric about $O_\lambda$. The inner parallel bounds a convex body containing this center. Since its outer $r_0$ parallel recovers the waist body, every plane support of that waist measured from $O_\lambda$ is at least $r_0$. Central symmetry also gives $\max_x|\gamma_\lambda(x)-O_\lambda|=D(\gamma_\lambda)/2$. Choose the outward normal in this paragraph. On the limiting belt $|v|\le .13$ these facts give
\[
 |X-O_\lambda|\le\sqrt{(2.275/2)^2+.13^2}<1.146,\qquad
 (X-O_\lambda)\cdot\nu_{\rm out}\ge.25,\qquad \|S\|<3.96.
\]
They give the same strict margins, slightly reduced, on one open enlargement of this belt. Uniform $C^2$ convergence with the same centers gives for each sufficiently small fixed positive $\varepsilon$ and *all* $\lambda$ there
\[
 |X-O_\lambda|<1.15,\qquad
 (X-O_\lambda)\cdot\nu_{\rm out}>.24,\qquad \|S\|<1/.24.
\]
Only the finite choice of one smaller $\varepsilon$ for these strict estimates is involved. A phase-dependent translation by $-O_\lambda$ is harmless to every chord and Gram tensor. It gives a single centered world coordinate system for the free cap at each phase.

## Two actual smooth polar material disks and absence of shortcuts

Use $\sigma\ge0$ for outward meridional distance past either rim. Put $H_b(x)=H(x,h)$ and $R_b=(2\pi)^{-1}\int_0^{2d}H_b(x)\,dx$. Define the actual circle label $u_b(x)=R_b^{-1}\int_0^x H_b(a)\,da$ of period $2\pi$. The equal function on the bottom is obtained by the preceding reflection. Because the outward $H_v$ is strictly positive uniformly, there is a fixed $\eta>0$ with the smooth old extension satisfying
\[
 H(x,h+\sigma)\ \geq\ H_b(x)\cos(\sigma/R_b)
 \quad(0\leq\sigma\leq2\eta).
\]
Here $\varepsilon$ has already been fixed. In fact the positivity in the preceding $v$ neighborhood supplies a uniform choice for small $\varepsilon$. Leave the exact extension on $[0,\eta]$ unchanged, then interpolate by a Gevrey-2 cutoff between the two sides of this inequality in $[\eta,2\eta]$. Beyond $2\eta$ take $z=\sigma/R_b$ and the actual coefficient $H_b(x)(\cos z+B(z-2/3))$, with the following one fixed choice of $B$. Set $a=1/12$, and define on $|s|\le a$
\[
 B_0(s)=\frac{a^2}{2\pi^2}\bigl(1-\cos(2\pi s/a)\bigr),
\]
continuing by zero outside. Convolve on the line with the nonnegative even unit-mass kernel proportional to $\exp[-1/(1-(20s/a)^2)]$ on $|s|<a/20$, zero elsewhere. The output $B$ is nonnegative, smooth and Gevrey-2. Since $B_0,B'_0$ vanish at both ends, its weak second derivative is $2\cos(2\pi s/a)$ on the interior and zero outside. Thus $|B''|\le2$ and $B''(0)\ge2\cos(\pi/10)>1.90$. Take $\eta$ small enough that the entire added bump is outside $[0,2\eta]$ and is disjoint from the final polar neighborhood. The common metric on its support has
\[
 K(z)=\frac{\cos z-B''(z-2/3)}
 {R_b^2[\cos z+B(z-2/3)]}.
\]
In particular it has a strictly negative open curvature region of strength bounded below independently of $\varepsilon$. For clarity, $R_b\to d/\pi\in(.81,.82)$, so take $.80<R_b<.83$. Throughout the bump $\cos z>.72$ and $|K|<7$. At its center $\cos(2/3)<.79$, $B\le a^2/\pi^2<.001$ and $K<-1$. Both material poles stay precisely round and regular in the coordinate $u_b$ in their open neighborhoods. There is already a physical solution of the common metric on a positive width beyond both original seams, by the preceding full-strip construction with $\eta$ chosen smaller than its spare width.

The map to a hemisphere of radius $R_b$, in its equator-to-pole distance $\sigma$ and longitude $u_b(x)$, is 1-Lipschitz on this entire material cap: radial speeds agree and the source angular coefficient is at least $H_b(x)\cos(\sigma/R_b)$. At the rim it preserves arclength and covers the equator once. A path in this cap between two rim points consequently has length at least the shorter rim arclength between those same points. That shorter rim arc is available in the belt. Any excursion of a path out of the belt can therefore be replaced on its own boundary without increasing length. For a rectifiable path with countably many excursions, make these replacements on each complementary open time interval, traversing each replacement at constant speed in original arclength time. Their lengths are at most the respective available times, so the resulting continuous path is rectifiable, stays in the belt, and has no larger length. It follows that the entire closed material sphere induces on every pair of belt points exactly their intrinsic belt distance. This applies simultaneously to the full observed belt and every motion parameter; no single pair or group of sample directions substitutes for the argument.

One can record the actual boundary functions without a second geometric construction. If $(e,f,\nu)=(X_x/H,X_v,\nu)$, the ordered Cartesian derivatives on the upper seam are $X,X_v,X_x$ together with
\[
 X_{vv}=N\nu,\qquad X_{vx}=H_v e+M\nu,\qquad
 X_{xx}=H_x e-HH_v f+L\nu .
\]
The genuine reflected six jets determine the lower seam. The reflection relates the two physical Cauchy rims, so one free physical cap and its reflected copy remain.

The bump has a geometric purpose. In the formal $\varepsilon=0$ matching of the flat cylinder directly to a round hemisphere, a realized cap bounded by this planar geodesic has perpendicular tangent planes on the rim. Along the rim the transverse tangent is the constant normal to the waist plane; the mixed principal term is zero. Reflecting across that plane gives a $C^2$ isometric realization of a round sphere (the pure normal second derivatives agree because the transverse direction reverses and the surface normal at the seam is in the waist plane). Classical rigidity of the complete positive round sphere forces a round sphere and hence a circular planar rim. The terminal hairpin rim is not circular. More generally a construction in which *all* its negative curvature approaches zero confronts a nonnegative-curvature closed limit if it has the requested compactness. The fixed negative region above excludes that particular nonnegative intrinsic limit. Its presence and the absence of shortcuts do not imply existence of an extrinsic cap.

## Three smooth intrinsic marks distinguish the full images if a cap closes

This last fixed choice can be made in one round open part of each free material cap, leaving the solved open collar, the negative region and the pole unchanged. Use the same choice at reflected points in the other hemisphere. Choose three noncollinear points in a small convex normal ball there, separated from both the pole and the bump support. Choose disjoint, smaller geodesic balls around them. With $r_i$ the local distance to the respective center in the original round metric, let
\[
 b_i(r_i)= \zeta_i(r_i)\exp(-r_i^{-\beta_i}),\qquad
 \{\beta_1,\beta_2,\beta_3\}=\{1/4,1/2,3/4\}.
\]
Set $b_i(0)=0$. Take nonnegative compact Gevrey-2 radial cutoffs $\zeta_i$ equal to one near the centers. On the fixed cap multiply the metric by $\exp(2\mu\sum b_i)$, for a single small $\mu>0$. This positive conformal enlargement preserves the hemisphere's 1-Lipschitz projection and the preceding all-pairs equality. It is smooth and can be arbitrarily small in any specified finite $C^j$ norm. It is independent of the motion parameter. Take the upper cluster diameter less than one quarter its distance to the lower cluster, and take $\mu$ small to preserve this strict separation and the noncollinearity of the short geodesic initial directions between the three points. The cluster conditions hold already in the undisturbed round patch by taking the three points sufficiently close. This does not add external material labels to the congruence test.

Here is an intrinsic check that the marks can be recovered from an arbitrary spatial image of the closed metric. At a point $Q$ set
\[
 a_Q(t)=\sup_{d_g(P,Q)\le t}|K(P)-K(Q)|.
\]
For a nonconstant germ with $a_Q(t)\to0$ use $\liminf_{t\downarrow0}\log[-\log a_Q(t)]/\log(1/t)$, with value $+\infty$ for a locally constant germ. Outside the six chosen centers the curvature and metric are locally Gevrey-2 in regular charts. Indeed the starting analytic charts, the reciprocal of positive $H$, integration, the fixed Gevrey-2 cutoffs and composition preserve this class. The radial exponential of the mark is analytic at positive radius before multiplication by its cutoff; around the pole take the original round Cartesian chart. At a nonflat curvature germ with first nonzero derivative of finite order, $a_Q(t)$ is comparable to a positive power of $t$, giving invariant zero. At any flat Gevrey-2 germ, Taylor's remainder bounds a deviation on a coordinate ball of radius $Ct$ by $A(Bt)^j j!$ for every $j$. Choosing $j$ proportional to $1/t$ gives $a_Q(t)\le A'e^{-c/t}$, hence invariant at least one. The smooth positive metric compares the coordinate and metric balls locally.

At a marked center the original $K$ is constant. In round geodesic polar coordinates
\[
 \Delta b=b''+R_b^{-1}\cot(r/R_b)b'
 =e^{-r^{-\beta}}\bigl[\beta^2r^{-2\beta-2}+O(r^{-\beta-2})\bigr]
\]
near zero. The conformal curvature formula $K_{\rm new}=e^{-2\mu b}(K_{\rm old}-\mu\Delta b)$ shows that the center has invariant exactly $\beta$. In its small radial neighborhood the actual radial distance is $\int_0^r e^{\mu b(s)}ds=r+o(r^m)$ for every $m$; a sufficiently small intrinsic ball stays in that neighborhood. The supremum has the same exponential rate, by monotonicity for small $r$ of each power times $e^{-r^{-\beta}}$, or upper and lower bounds at the endpoint radius. Consequently the set of points with invariant $\beta_i$ is exactly the pair of reflected mark centers of type $i$.

Any isometry of the completed material sphere maps the upper three centers to one cluster by distance separation. If necessary compose with reflection in $v=0$. The resulting isometry fixes each upper center. At the first center its derivative therefore fixes two independent tangent directions, those of the unique short geodesics to the two other centers. An isometry of a connected smooth Riemannian manifold with a fixed point and identity differential is the identity by the exponential map and connected continuation. Thus the full intrinsic isometry group has just the identity and the original reflection. Both fix the material waist pointwise. If the completed endpoint embeddings were congruent under any translation and any element of $O(3)$, they would induce one of these intrinsic isometries. The differing chord between $x=-1$ and $x=1$ on the waist is therefore an obstruction to such a congruence. For compact endpoint sets the infimum of Hausdorff distance over rigid motions is attained: use compactness of $O(3)$ and bound the translations in any minimizing sequence by a pair of enclosing balls. Hence successful embeddings would have strictly positive extrinsic image separation. This uses an actual smooth property of the fixed metric and does not require adding moving exterior marks to the solved shoulder.

## Physical data for one free cap

With the center fixed as above the squared radius $w_\lambda=|X-O_\lambda|^2/2$ is already determined throughout the whole embedded belt. On its upper rim its three normal traces are
\[
 w=\tfrac12|X-O_\lambda|^2,\qquad
 w_\sigma=(X-O_\lambda)\cdot f,\qquad
 w_{\sigma\sigma}=1+(X-O_\lambda)\cdot X_{vv}.
\]
Tangential derivatives of these functions are at the actual periodic labels $x$. In particular $s^2=2w-|\nabla_g w|_g^2=[(X-O_\lambda)\cdot\nu_{\rm out}]^2>.24^2$ on the solved region. With the outward convention $S=d\nu$, the identity $\nabla^2 w=g-s\,II_{\rm out}$ supplies the second fundamental form. The two reflected data sets are identical after translating by $O_\lambda$ in the waist plane. These are genuine exact Cauchy clamps for the [squared-radius equation](an-intrinsic-squared-radius-Darboux-equation-with-convex-thickness-bounds-and-a-registered-cap-correction.md) and the [uniformization reconstruction](effective-uniformization-of-the-squared-radius-metric-restores-a-closed-thick-material-sphere.md). They do not presume that a solution on the remaining cap exists. The orientation of the spherical directional map is fixed by the actual outward normal on the belt.

For the entire closed body the joint targets $|X-O_\lambda|\le1.155$ and reach at least $.231$ would give $D\le2.31$, reach at least $.1D$ and endpoint material displacement greater than $.3D$. Strict support and curvature bounds suitable for a global signed normal-map argument must hold on the new cap as well as the belt. The cap metric equation and these global inequalities are independent requirements. The following physical test excludes the narrow bump above.

## The full projected Steiner polynomial excludes the particular narrow receiving disks

Fix the world vertical $e_y$, perpendicular to the waist plane. Use the whole upper material half from the *waist*, including its solved belt and the free cap. For any closed embedded completion take the outward unit normal $\nu$ and write $Y=\nu\cdot e_y$. At the waist the enclosed plane oval has exterior normal $\nu$ and its transverse upper tangent is $e_y$. In fact the interior ray at a waist point is the planar ray pointing into the convex oval: the planar Jordan curve, with the reflected two halves, bounds the planar section in an open neighborhood of its boundary. More intrinsically, for any completion under consideration the normal has the exterior *or* the opposite sign all around the waist. Orient the half-cap so its boundary projects as the positively oriented plane oval, and use that oriented surface normal $n$ below. On a sufficiently small collar the projection orientation and the choice $X_v=e_y$ fix $n$ to be the exterior plane normal along the rim (the usual upper hemisphere convention). No global graph property is needed. Write $Y=n\cdot e_y$ and define $\kappa_i$ by $dn=S\,dX$. For sufficiently small real $t$ the immersed parallel $X+tn$ has oriented projected area
\[
 \int_{\rm half} [1+t(\kappa_1+\kappa_2)+t^2K]\,Y\,dA_g
     =A_\lambda+2d\,t+\pi t^2 .
\]
Indeed Stokes applied to the plane area primitive converts the projection integral into the signed area of the plane boundary $\gamma_\lambda+t n$. Its unit tangent turns positively through $2\pi$, $n$ is exterior, and its length derivative is $2\pi$; integration from $t=0$ gives the right side. For a $C^2$ immersion its normals are $C^1$, enough for Stokes and the area polynomial. In particular
\[
 \int_{\rm half}Y\,dA_g=A_\lambda,\qquad
 \int_{\rm half}(\kappa_1+\kappa_2)Y\,dA_g=2d,\qquad
 \int_{\rm half}KY\,dA_g=\pi.                         \tag{1}
\]
Equivalently the last relation follows directly by projecting the Gaussian map and applying Stokes to its equatorial normal curve. The first and last coefficients remain the same if one initially makes the opposite choice of boundary orientation and then normalizes the projected area to be positive.

At the terminal hairpin the actual waist area satisfies $A_1<1.175$. In one quadrant $0\le x\le d/2=1.28$ let $X_h(x)=\int_0^x\cos\theta$ be its outward horizontal coordinate. The half-period and the even curvature give four equal quadrant areas, so
\[
 A_1=4\int_0^{1.28}X_h(x)\sin\theta(x)\,dx .
\]
Before $x=1$ we have $0\le X_h\le X_h(1)<.263$. After it $\theta(1)>1.567$ gives $0\le\cos\theta<.004$, hence $X_h<.265$ through $1.28$. On $[0,1/4]$ use $X_h\le x$ and $\sin\theta\le3.96x$. The integral is less than $4[3.96/(3\cdot4^3)+1.03\cdot .265]<1.175$. For comparison the initial quadrant contributes $1-\sin1$ before $x=1$. Beyond $x=1.01$, $X_h> .958$, $\theta(1.01)<.523$ and $\theta'\le3.96$, so $\int_{1.01}^{1.28}\sin\theta\,dx\ge\cos\theta(1.01)/3.96$. This gives $A_0>1.46$. These areas concern actual plane curves in space for every allowed positive $\varepsilon$.

Any success has $D=\operatorname{diam}F_0(M)\ge4\sin(.5)>1.917$ from the initial labelled waist chord. Its all-time reach would force $|\kappa_i|\le10/D<5.22$. Let $c=R_b^{-2}$. Equation (1) at the final time requires
\[
 \int_{\rm half}(K-c)Y\,dA_g=\pi-cA_1>1.30
 \quad\text{because }R_b>.80 .                         \tag{2}
\]
On the solved upper belt $Y\to0$ uniformly and $(K-c)dA_g$ stays uniformly bounded. On either entirely round portion $(K-c)dA_g=0$. On the bump portion, in $(z,u_b)$ coordinates,
\[
 \int (K-c)Y\,dA_g=\int[-B''(z-2/3)-B(z-2/3)]Y\,dz\,du_b .
\]
Since $|Y_z|\le5.22R_b$ pointwise for an actual physical immersion, integration by parts bounds the absolute value by
\[
 2\pi\left(5.22R_b\ {\rm TV}(B)+\int B\right)
 \le 2\pi\left(5.22\cdot.83\,\frac{4a^2}{\pi^2}
                +\frac{a^3}{\pi^2}\right)<.078.
\]
The total variation estimate follows from the two complete oscillations of $B_0$ and contraction under unit-mass convolution.

For precision the thin matching zone can be fixed to make its contribution small as well. Use a nonincreasing Gevrey-2 cutoff $\chi(\sigma)$ equal to one on $[0,\eta]$, zero on $[2\eta,\infty)$. Set $G=\chi(\sigma)[H(x,h+\sigma)-H_b(x)\cos(\sigma/R_b)]$ there. For small $\eta,\varepsilon$ the term in brackets is nonnegative increasing, with maximum $O(\varepsilon\eta+\eta^2)$ uniformly. Thus $\int|G_\sigma|d\sigma\le2\max(H-H_b\cos)$, and $\int|G|d\sigma\le2\eta\max(H-H_b\cos)$. Here $(K-c)\,dA_g=(-G_{\sigma\sigma}-cG)\,d\sigma\,dx$. After one integration by parts the seam term is $G_\sigma(0)Y(0)=O(\varepsilon)$ and the interior derivative is bounded by $5.22\int|G_\sigma|$. First choose fixed $\eta$ small enough, then $\varepsilon$ small enough, so the combined match and solved-belt contribution has absolute value $<.05$. All preceding geometry remains valid. Finally the three conformal marks may be fixed sufficiently small in $C^2$ to contribute $<.02$: their curvature measures differ by $-\mu\Delta_g(\sum b_i)dA_g$ and their area elements by $(e^{2\mu\sum b_i}-1)dA_g$. Both bounds hold against any $|Y|\le1$.

The total absolute upper bound is $<.148$, contrary to (2). Consequently the *specified* narrow negative curvature bump, though uniformly nonvanishing and valid for all material distance and marking claims, **cannot** give a completed terminal immersion at the requested curvature budget. In future choices of a receiving metric equations (1) hold at every phase. For a separated rotational modification $H_b(\cos z+B(z))$ they demand enough *integrated* $B'$ or $B$ against normal fields with physical speed bounded by $10/D$. A pointwise negative curvature gate alone misses that obstruction. The periodic common-metric belt, its full physical clamps and the whole all-pairs no-shortcut assertion are unaffected.
