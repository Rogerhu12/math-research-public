# R896. An entire coaxial hard cap and a narrow separating waist on the displaced cylinder

## 1. The physical end and the geometric free boundary

Use the R888 entrance support
\[
 h_0(\theta)=\sqrt{.36^2\cos^2\theta+.34^2\sin^2\theta}
    +.42\cos\theta+.006(\cos3\theta-\cos\theta)
\]
and its true arclength angle, with the stationary R885 markings on the terminal disks. Decimal constants in this construction are exact rationals. The base middle cylinder has half height \(h=.365\). The outward parallel radius is \(r=.105\). Measure the upper base height \(t\) from \(h\). The complete entrance oval therefore still contains \(p=(.885,0,0)\) on the middle section and its opposite phase has maximum first coordinate .045. At \(t_b=.64\) the base section is the *centered* circle of radius .79, with vertical tangent and zero meridional curvature. The physical circle at this cut has radius \(R_b=.895\) and actual height 1.005.

Inside the bridge insert a base circle of radius \(r_w=.002\) centered at \(c=(.21,0)\). Its support is \(h_w=r_w+.21\cos\theta\). Enter it with \(H_t=H_{tt}=0\) and leave it with the same traces. The physical waist radius is \(.107\). A correct use of this separating curve requires its whole circumference and both ends of the bridge. The incoming oval satisfies
\[
 |P_{xy}-2c|\ge .433 .
\]
Indeed its support relative to \(2c\) is at least \(.34-.012+.105=.433\), and the entire convex oval encloses that disk. For the distance from the origin write \(x=\cos\theta\). The derivative of \(h_0(x)\) is at least \(.42-.024-(.36^2-.34^2)/.34>0\), so the least support of the physical oval at the origin is precisely \(h_0(\pi)+.105=.045\). Hence every entrance point has radius in [.045,.885]; the extrema occur on its two named axis points.

For a path between any entrance point \(P\) and the *complete centered cut* \(|Q_{xy}|=.895\), let \(a\) be its waist crossing. The waist is an embedded separating circle on the whole upper annulus. A route which first visits the lower part must still cross it. For any \(a\) on the waist,
\[
 |P_{xy}-a_{xy}|+|a_{xy}-Q_{xy}|
 \ge .433+.895-|a_{xy}-2c|-|a_{xy}|
 \ge 1.328-2\sqrt{.21^2+.107^2}>.856.
\]
The second inequality is Cauchy–Schwarz applied to the two distances and the identity for their sum of squares. Combining horizontal variations and the net vertical change gives length at least \(\sqrt{.856^2+.64^2}\). The maximum over entrance points of their Euclidean distances to the whole centered cut is \(\sqrt{.85^2+.64^2}\). For the route to the top disk rim use both separators. Between the waist and the centered cut the radial variation is already counted. Between the centered cut and the final rim the horizontal variation is at least .595. Thus the full horizontal variation exceeds 1.451 and the full end-to-end path exceeds \(\sqrt{1.451^2+.755^2}\). These estimates give necessary meridional lengths, not equality of all actual intrinsic distances. The waist has no prescribed material latitude or frozen second form in the remaining free spatial solve.

## 2. A real common vertical clock that fits all angles

Shrink the oval to the waist and expand it to the cut, retaining convex sections at every ordinary base height. For each half write \(H=h_w+d(\theta) f(z)\), where \(z\) increases from the waist to its respective end and \(f\) increases from 0 to 1. For the reversed inner half \(d=h_0-h_w\in[.148,.568]\); the lower derivative as a function of \(\cos\theta\) is at least \(.21-.024-(.36^2-.34^2)/.34>0\). For the direct outer half \(d=.79-h_w\in[.578,.998]\). Use the actual endpoints of these two intervals in each clock. When the base curvature in the meridian support slice is positive, its relevant signed value is
\[
 k(t,\theta)={d f''\over(1+d^2(f')^2)^{3/2}} .
\]
Inverting the inner height coordinate preserves the sign of this second derivative.

For \(d\in[d_-,d_+]\) put \(G(v)=\max d/(1+d^2v^2)^{3/2}\), \(C=2/(3\sqrt3)\), \(\rho=.195\). In order of increasing \(v\), the maximizing diameter parameter is \(d_+\), \(1/(\sqrt2 v)\), then \(d_-\). The middle formula for \(G\) is \(C/v\). The breakpoints are \(1/(\sqrt2 d_+)\), \(1/(\sqrt2 d_-)\). Direct integration gives
\[
 \int_0^\infty G(v)\,dv=1+C\log(d_+/d_-),\qquad
 \int_0^\infty vG(v)\,dv=
 {\sqrt{2/3}+C/\sqrt2\over d_-}
 +{1-\sqrt{2/3}-C/\sqrt2\over d_+}.
\]
Start by accelerating the progress speed \(v=f'\) from zero toward \(V\le50\) on the monotone inverse of \(q(v)=\rho\int_0^v G\). To get true zero accelerations at both endpoints reparameterize this inverse by a smooth clock \(q(z)\) with \(0\le q'\le1\). Whenever \(q(V)\ge e=10^{-5}\), take \(q'\) on the first interval of length \(e\) to be \(S_5(z/e)=10(z/e)^3-15(z/e)^4+6(z/e)^5\), keep it at 1 for length \(q(V)-e\), then reverse that first ramp over the last interval of length \(e\). Its full integral is \(q(V)\). For smaller \(q(V)>0\) simply use ramp widths \(q(V)\) and no plateau. Put the speed down to 0 with \(V(1-S_5(z/e))\) over one last interval of width \(e\). Its acceleration is nonpositive. Optional dwell at speed \(V\) occurs immediately before that deceleration. The accumulated progress is continuous in \(V\), starts at zero and the time added to the unsmoothed acceleration/deceleration mass is at most \(2eV\). This bound follows by writing \(dz=dq+(1-q')dz\) on the forward arc. If the progress without dwell at 50 is at least 1, use its first positive root at progress 1. Otherwise use 50 with a dwell of the exact missing progress divided by 50. These prescriptions give \(f=1,f'=f''=0\) at the end, and \(f=f'=f''=0\) at the waist. On the accelerating part, \(v'G(v)=q'/\rho\le1/\rho\). Thus the actual \(k\le1/.195\) also at the joins. The section radius \(H+H_{\theta\theta}\) is a convex interpolation of the strictly positive endpoint radii, bounded below by .002.

The two time spans do fit. The reversed inner span is at most \(.195(1+C\log(.568/.148))+.02002<.317\); the outer span is at most \(.195(1+C\log(.998/.578))+.02002<.257\). Run the inner span from \(t=0\), and the outer span backward from its prescribed ending \(t=.64\). In the intervening interval keep the complete waist cylinder, of positive length. For the expanding half the integrated accelerating progress even at \(V=50\) is less than .37, by the second displayed integral and the correction \(2eV\). In particular it uses 50 and has a nonzero dwell. Once \(f>.4\), the remaining time is less than \(1/50+e\), since the entire accelerating part lies below .4. These explicit properties will control *all* phases, including the rapidly expanding low angular side.

## 3. Rolling disks in support slices give the full closed shell

On \([.64,.65]\) take the axially symmetric base return
\[
 H(t)=.79-.49 B(x),\qquad x=(t-.64)/.01,\qquad B=x^3[1-(1-x)^{1/3}].
\]
Its second derivative is nonpositive, it joins the vertical circle to second order, and at \(y=(1-x)^{1/3}=0\) its radius is \(.30+.49 y+O(y^3)\) while \(z=h+.65-.01y^3\). Fill the disk of base radius .30 and reflect below; install the four R885 stationary graph marks on the physical end disks after offsetting. In a horizontal radial chart the physical terminal radius is \(.30+.49y+(3\cdot.01r/.49)y^2+O(y^3)\); the physical height is \(h+.65+r-.01y^3+O(y^4)\). This is a regular graph with the two derivatives needed for its flat disk join.

A bound on the signed *meridian curvature*, with nonlinear denominator, suffices for global rolling. Here is the global step. At each fixed horizontal normal direction \(n\) use the plane hypograph \(L_n=\{(z,x):z_-\le z\le z_+,x\le H(z,n)\}\). It contains the image of the whole base solid under \((z,X)\mapsto(z,n\cdot X)\). For any \(0<b<\rho\), its side offset by \(b\) has coordinates \(z_b=z-bH_z/\sqrt{1+H_z^2}\), \(x_b=H+b/\sqrt{1+H_z^2}\). Its first coordinate has derivative \(1-bk>0\), and it reaches the translated top/bottom rays at the actual horizontal tangencies. At a fixed offset height, differentiation in \(b\) gives \(\partial_b x_b|_{z_b}=\sqrt{1+H_z^2}>0\), so closed parallel slices with increasing positive distance are strictly nested on their common side and meet the translated planar top/bottom portions consistently. Equivalently the distance-\(b\) hull of \(L_n\) at height \(Z\) maximizes \(H(z,n)+\sqrt{b^2-(Z-z)^2}\) over \(|Z-z|\le b\) and the height interval. Its interior stationarity equation is precisely \(Z=z_b\), with positive second denominator and a unique maximum because \(z_b\) is strictly increasing. At a regular side maximum the top and bottom endpoints cannot supply a second extremum: their infinite one-sided slopes point toward the interior, and at the ends of the allowed ball chord the square-root slope points toward its interior. At the translated horizontal end both descriptions agree. This proves the actual outward radius-\(b\) disk. Its cylinder lifted to three dimensions contains the corresponding exterior ball and misses the entire solid. The hard end faces separately have horizontal supporting planes.

Consequently the true offset of the whole base is embedded and has interior rolling radius \(r\) by Minkowski addition and exterior rolling radius at least \(\rho-r=.090\). The positive offset graph is locally regular: the just-proved global support balls bound both ordered nearest-point inequalities on the base outward side, so outward parallel projection is well-defined; in the side normal coordinates the physical fixed-height angle curve is the boundary of a section of the parallel solid and its curved radius is positive. Explicitly, its support at fixed \(Z\) is the maximum in the preceding formula, attained uniquely with \(Z=z_r\). Envelope differentiation gives \(\widehat H+\widehat H_{\theta\theta}=H+H_{\theta\theta}+r/\sqrt{1+H_z^2}+r H_{z\theta}^2/[(1+H_z^2)^{3/2}(1-rk)]>0\). Use the terminal regular horizontal chart at the end. The result is \(C^2\); on smooth pieces this follows by the inverse coordinate map, and at shared \(C^2\) graph seams the transported normal is \(C^1\) in a regular physical graph. No global lower bound on the signed base curvature was used.

The marks occupy horizontal radius less than .020 at physical height 1.120 up to .0001. Every point of the reversed inner half has height at most \(.365+.317+.105<.788\). The waist ends below \(.365+.64-.195/\sqrt3<.893\), because the outer growth includes acceleration to \(1/(\sqrt2d_+)\). On the direct outer arc where \(v=f'\ge4\), the positive slope subtracts at least \(.105(4\cdot.578)/\sqrt{1+(4\cdot.578)^2}>.096\) from base height, giving \(Z<.909\). During the deceleration from 50 to 0, \(f\ge1-.0005\), so \(H>.789\). On the initial accelerating part, the remaining height to the fixed end is at least \(\rho\int_v^{50}G(w)dw\), since \(q'\le1\). The actual height at speed \(v\le4\) is at most
\[
 h+.64-\rho\int_v^{50}G(w)dw-r{d_-v\over\sqrt{1+d_-^2v^2}}
 \le 1.005-\rho {50d_-\over\sqrt{1+(50d_-)^2}}
                  +(\rho-r){d_-v\over\sqrt{1+d_-^2v^2}}<.903 .
\]
The inequality uses \(G(w)\ge d_-/(1+d_-^2w^2)^{3/2}\) throughout. Hence there is no such high interference on any increasing piece. On the centered return all radii exceed .30. Every nonplanar point and marking (supported in \(|X_{xy}|<.020\)) either has vertical gap greater than .17 or horizontal gap greater than .17. The fixed graph Hessian bound of R885 gives both signs of all disk self pairs; opposite ends are farther. The complete all-phase marked shell has reach at least .085.

Every base point belongs to the origin ball of radius \(\sqrt{.79^2+1.015^2}\): all sections before the disk have support at most .79 and the base hard height is 1.015. The offset and the separate marks give \(D<2(\sqrt{.79^2+1.015^2}+.105)<2.784\); the marks project within .020 at height below 1.1201. The .60 open-disk grip suffices. For the phase-\(\pi\) distance from \(p\), the incoming cap has horizontal first coordinate at most \(h_0(\pi)+r=.045\), since \(h_w(\pi)<h_0(\pi)\). On the direct outer half with \(f\le .4\), the base first coordinate after rotation is at most \(-.208+.998(.4)<.192\). Its base height exceeds \(.365+.64-.257=.748\). Thus the true distance from \(p\) is bounded below by \(\sqrt{(.885-.192)^2+.748^2}-.105>.91\). Once \(f>.4\), the base height exceeds \(.365+.64-.02001>.984\), so the true distance exceeds .879. The hard return and disk are separated by height. The cylinder supplies the bound .84, valid for the entire opposite image; the two held disks stay pointwise fixed. Thus \(\delta_{\rm hold}\ge.84>.30D\) and \(.085>.03D\) for the spatial family. The four fixed physical marks again distinguish congruence classes, while a global rigid rotation matches the unmarked phase images. The lower bound here is for the unaligned motion.

## 4. The completed outer metric and the remaining two-ended solve

On the whole return let \(u\) be its actual outward length:
\[
 du=\sqrt{1+H_t^2}(1-rk)\,dt,\quad D_{\rm ret}=H+r/\sqrt{1+H_t^2},
 \qquad Z_{\rm ret}=h+t-rH_t/\sqrt{1+H_t^2}.
\]
It includes the horizontal hard disk with its true polar radius and marked graph metric. In the increasing meridional convention at the upper cut, \((D,D_u,Z_u,D_{uu},Z_{uu})=(.895,0,1,0,0)\); at the disk rim it is \((.30,-1,0,0,0)\). Here the marked graph is on the fixed disk only; the displayed radial metric \(du^2+D_{\rm ret}^2d\phi^2\) applies to the entire nonplanar return, where all three equations are exact, and the disk has its actual stationary first fundamental form. Every point of this full coaxial return is fixed under \(Q_\alpha F(u,\phi-\alpha)\). Its Cartesian values, unit normal and all six hard traces are therefore fixed for every phase, not only their images.

The full remaining bridge domain is \(0\le t\le.64\), with the original oval arclength mark and the centered polar marking at its two ends. Before freezing, choose its three angular-independent material coefficients from the *same* actual world. Retain the exact outer metric on and beyond the centered cut. The arrays still to be satisfied are the three complete angular Gram residuals throughout this entire bridge, the global material map with both hard two-jets, and the actual spatial and normal-ball inequalities on every changed surface. One may use the R894 physical capacity chart, with its fixed positive angular mean after the design phase. Include genuine angular material changes and spatial support columns that vanish through two jets only at the *two fixed* ends. In particular allow shape changes of the waist and on both sides of the separator. Merely altering the clock of this initial world need not satisfy the remaining equations. A single material must be frozen before the complete mesh and tolerance sequence. The given geometric bounds and the exact fixed outer portion do not solve the inner nonlinear boundary problem.
