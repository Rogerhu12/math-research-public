# A periodic bending belt and a fixed closed polar metric that preserves all intrinsic distances on the belt

Start with the [long analytic hairpin material disk](R938-a-strongly-bending-whole-material-disk-crosses-a-unit-slope-circle-for-one-fixed-analytic-metric.md), including its full unit-slope circle and changing sign of Gaussian curvature. The following constructs a **complete periodic annulus of actual spatial solutions**, including the entire long route on the other side of the two labelled tips. One common smooth metric on a sphere extends the annular metric. Its two remaining material disks preserve *all* pairwise intrinsic distances of the solved belt. The two periodic physical exit functions and all spatial derivatives of order at most two are fixed for the whole motion. Reflection identifies the two unsolved cap problems. No spatial solution on those cap interiors is asserted.

## One closed Cauchy curve at every time

Let $d=2.56$, let $x$ have period $2d$, and work first on the half-period $[-d/2,d/2]$. In $|x|\le1.005$ keep exactly the preceding curvature $k_\lambda(x)=(1-\lambda)/2+\lambda k_1(x)$, $0\le\lambda\le1$, with $k_1$ and the numbers $.002,3.9,2000,1.568$ given there. Extend the two endpoints of this parameter interpolation separately. Choose a fixed even smooth cutoff $\chi$ equal to one on $|x|\le1.005$ and zero on $|x|\ge1.01$, and taking values in $[0,1]$. For each of the two functions $k$ write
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
This uses the true Cartesian material coordinates in the expression for $K$; they equal $(x,v)+O(\varepsilon)$ before substitution. Fix a second smooth even cutoff, one on $|x|\le1.015$ and zero on $|x|\ge1.03$, put $H$ equal to its convex interpolation between $H_0$ and $1+\varepsilon v^2$, and extend with period $d$. This defines the exact common metric on $|v|\le h=.13$ and a fixed open enlargement. On $|x|\ge .6$ measured modulo $d$ one has $H_{vv}/\varepsilon\ge c>0$ even through the cutoff. On the two exit circles the two **outward** derivatives of $H$ are uniformly strictly positive. In the central part the smallest first-order coefficient is at $x=0$ and equals $.13[(20/3)(.13)^2-.081]>0$. Both statements persist on a small open neighborhood of the specified compact sets.

## Exact continuation on the whole circumference

In these coordinates write $L=II_{xx}, M=II_{xv}, N=II_{vv}$. Set $\delta=\sqrt\varepsilon$ and $M=\delta b$. The Gauss equation gives $N=\delta^2(b^2+P)/L$, with $P=-H H_{vv}/\varepsilon$. The exact contracted Codazzi equations are
\[
 L_v=M_x+(H_v/H)L-(H_x/H)M+H H_vN,\qquad
 M_v=N_x-(H_v/H)M .
\]
At $v=0$ set $L=\widetilde k_\lambda,\ M=0$. The spatial normal is the one for which the bend of $\gamma_\lambda$ is positive. The original Cartesian solution gives precisely these two data on its retained part: its transverse unit tangent on the diameter is the constant world vector $e_y$, its mixed form vanishes, and the normal curvature of the diameter is $\widetilde k_\lambda$.

To solve the remaining portion, take an *auxiliary* positive metric coefficient $\widehat H$ equal to $H$ for $|x|\ge .7$ modulo $d$. Where $|x|\le .6$ put $\widehat H=1+\varepsilon v^2$ and interpolate the two by a fixed smooth $x$ cutoff. Thus $\widehat P=-\widehat H\widehat H_{vv}/\varepsilon$ is strictly negative and bounded away from zero on the entire periodic strip. The coefficients $\widehat P,\widehat H$ and $(\widehat H-1)/\varepsilon$ have uniform smooth bounds independent of small $\varepsilon$. For this auxiliary equation the $x$-principal matrix multiplying $\delta$ is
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

## Two actual smooth polar material disks and absence of shortcuts

Use $\sigma\ge0$ for outward meridional distance past either rim. Put $H_b(x)=H(x,h)$ and $R_b=(2\pi)^{-1}\int_0^{2d}H_b(x)\,dx$. Define the actual circle label $u_b(x)=R_b^{-1}\int_0^x H_b(a)\,da$ of period $2\pi$. The equal function on the bottom is obtained by the preceding reflection. Because the outward $H_v$ is strictly positive uniformly, there is a fixed $\eta>0$ with the smooth old extension satisfying
\[
 H(x,h+\sigma)\ \geq\ H_b(x)\cos(\sigma/R_b)
 \quad(0\leq\sigma\leq2\eta).
\]
Here $\varepsilon$ has already been fixed. In fact the positivity in the preceding $v$ neighborhood supplies a uniform choice for small $\varepsilon$. Leave the exact extension on $[0,\eta]$ unchanged, then smoothly interpolate the two sides of this inequality by a cutoff in $[\eta,2\eta]$. Beyond $2\eta$ the coefficient can equal $H_b(x)\cos(\sigma/R_b)$ all the way to $\sigma=\pi R_b/2$. More generally one may add a prescribed nonnegative smooth bump, supported strictly between $2\eta$ and the polar neighborhood, to this coefficient. Such an addition is a design choice frozen once for the whole family and can introduce a strictly negative Gaussian region of specified strength away from the small parameter. Take $2\eta<\pi R_b/2$. This gives a common smooth closed metric with both regular poles, since near either center it is precisely the round polar metric in $u_b$. There is already a physical solution of the common metric on a positive width beyond both original seams, by the preceding full-strip construction with $\eta$ chosen smaller than its spare width.

The map to a hemisphere of radius $R_b$, in its equator-to-pole distance $\sigma$ and longitude $u_b(x)$, is 1-Lipschitz on this entire material cap: radial speeds agree and the source angular coefficient is at least $H_b(x)\cos(\sigma/R_b)$. At the rim it preserves arclength and covers the equator once. A path in this cap between two rim points consequently has length at least the shorter rim arclength between those same points. That shorter rim arc is available in the belt. Any excursion of a path out of the belt can therefore be replaced on its own boundary without increasing length. For a rectifiable path with countably many excursions, make these replacements on each complementary open time interval, traversing each replacement at constant speed in original arclength time. Their lengths are at most the respective available times, so the resulting continuous path is rectifiable, stays in the belt, and has no larger length. It follows that the entire closed material sphere induces on every pair of belt points exactly their intrinsic belt distance. This applies simultaneously to the full observed belt and every motion parameter; no single pair or group of sample directions substitutes for the argument.

One can record the actual boundary functions without a second geometric construction. If $(e,f,\nu)=(X_x/H,X_v,\nu)$, the ordered Cartesian derivatives on the upper seam are $X,X_v,X_x$ together with
\[
 X_{vv}=N\nu,\qquad X_{vx}=H_v e+M\nu,\qquad
 X_{xx}=H_x e-HH_v f+L\nu .
\]
The genuine reflected six jets determine the lower seam. Thus one free physical cap, and its reflected copy, must solve this *fixed* common material problem over $0\le\lambda\le1$. Requiring its reflected closed outputs to satisfy $D\le2.31$ and reach at least $.231$ would suffice for the stated displacement and thickness ratios; evaluating the belt diameter alone cannot supply those global inequalities. A rigid-motion-independent method of identifying the marked core inside a full completed sphere is to keep its positive center curvature value as a unique local maximum of that value (or another explicitly preserved intrinsic signature) and use its differing principal curvatures. The regular cap interiors, their embedding and this global image distinction must still be established on a completion.