# R920. An embedded first connector between the two prescribed Enneper pieces

## 1. The two real collars and their horizontal polar charts

Use the R917 material. Write \(x=s-1/200\) on its first connector, \(0\le x\le L=47/40\), and \(\tau=3/25\). The two neighboring surfaces, the material marks on their rims and all R914/R917 spatial constants remain fixed. At the left use the Enneper field \(E(r,\phi)\) with unit arclength pointing toward larger \(r\). At the right use \(H e_z+\lambda Q E(r,\phi)\), also pointing toward larger \(r\). The left boundary is \(r=r_0\), the right one \(r=r_-=63/2048\). Continue the first surface forward and the second backward through arclength at most \(\delta=3/(2\cdot2048)<.000733\).

Each continued circle is a star-shaped horizontal polar graph. For the first, put \(P=X+iY=r e^{i\phi}-(r^3/3)e^{-3i\phi}\), \(k=r^2/3\). Then
\[
 |P|^2\partial_\phi\arg P=r^2(1-3k^2+2k\cos4\phi)>0.
\]
Here \(r<.755\); the lower bound is \(r^2(1+k)(1-3k)\). For the tilted horizontal projection \(P\), the estimates
\[
 |P-\lambda r e^{i\phi}|<.005\lambda r,\qquad
 |P_\phi-i\lambda r e^{i\phi}|<.008\lambda r
\]
follow respectively from \(r^2/3+(1-c)(1+r^2/3)+d r\) and \(r^2+(1-c)(1+r^2)+2d r\), where \(c=(1-R^2)/(1+R^2),\ d=2R/(1+R^2),\ R=1/32\) and \(0<r<.033\). Therefore \(\Im(\bar P P_\phi)>.986(\lambda r)^2\). Both angular maps have degree one since their error relative to the basic circle is smaller than its radius. Use the specific smooth lifts \(\theta_j=\phi+\arg(e^{-i\phi}P_j)\) with the argument in \((-\pi/2,\pi/2)\). The map on the full circle is invertible at either end and throughout the stated extensions.

At fixed physical angle \(\theta\), write \(p_j(u,\theta)=|P_j|\) and \(z_j(u,\theta)=Z_j\) using this inverse and signed increasing physical arclength \(u\). Both polar radii increase with \(u\). Indeed the exact projected area density in \((r,\phi)\) is positive. On the original field it is \(r(1-r^4)\). On the tilted field it is \(\lambda^2r(1+r^2)[c(1-r^2)+2d r\cos\phi]\). Dividing this determinant by \(|P|\partial_\phi\arg P\) and multiplying by \(dr/du>0\) gives \(\partial_u p_j|_\theta>0\). From the original R914 whole-angle extents and the arclength extension bound,
\[
 p_l<.898,\ \ p_r>1.173,\ \ p_r<1.224,\qquad
 z_l>-.570,\quad z_r>.0445 .
\]
For the extension comparison follow the constant material label, a path of length at most \(\delta\). The radial and height bounds hold on the entire circles, so changing the label to achieve a fixed physical angle causes no additional debit.

## 2. An explicit annular world and its two actual two-jets

Set \(\epsilon=1/2048\) and let \(S(t)=10t^3-15t^4+6t^5\) on \([0,1]\), extended by zero and one outside. Let \(\chi(u)=1-S((u-\epsilon)/\epsilon)\) for \(u\ge0\). Its integral \(a(u)=\int_0^u\chi(w)\,dw\) is exactly \(u\) up to \(\epsilon\) and exactly \(\delta=3\epsilon/2\) after \(2\epsilon\). Define
\[
 a_l=a(x),\quad a_r=-a(L-x),\qquad
 v=\frac{x-a(x)+a(L-x)-\delta}{L-2\delta}.
\]
Then \(v'= [1-\chi(x)-\chi(L-x)]/(L-2\delta)\ge0\), with \(v=0\) at the left and \(v=1\) at the right. Put
\[
 \sigma=\frac{v}{200}+\frac{199}{200}S(2v-1),\qquad
 \eta=S(2v).
\]
For each marked input \((x,\phi)\), evaluate the two lifted polar angles on the actual continued circles and set \(\psi=(1-\sigma)\theta_l(a_l,\phi)+\sigma\theta_r(a_r,\phi)\). At the *same physical angle* \(\theta=\psi\) define
\[
 p=(1-\sigma)p_l(a_l,\theta)+\sigma p_r(a_r,\theta),\qquad
 z=(1-\eta)z_l(a_l,\theta)+\eta z_r(a_r,\theta),\quad
 Y=(p\cos\theta,p\sin\theta,z).
\]
This field agrees identically with the left prescribed Enneper continuation for \(0\le x\le\epsilon\) and the right one for \(L-\epsilon\le x\le L\). Thus position, both first derivatives and all three second derivatives match at both full marked circles, including the orientation of the outward radial tangent at the right. Composing \(s=s(t)\) with the R917 five-span positive clock gives the same complete material traces, with \(Y_{tt}=s_t^2Y_{ss}+s_{tt}Y_s\). The construction uses smooth periodic vector fields at the angular seam.

For fixed \(x\), \(\psi_\phi>0\) and \(\psi(x,\phi+2\pi)=\psi(x,\phi)+2\pi\). For each fixed \(\theta\),
\[
 p_x|_\theta=(1-\sigma)\chi(x)p_{l,u}
       +\sigma\chi(L-x)p_{r,u}
       +\sigma'(x)(p_r-p_l)>0 .
\]
If \(\sigma'=0\), the point is in one of the two genuine unit-speed collars, where the respective first term or second term is positive. At every other point \(\sigma'(x)\ge v'/200>0\). The two coronas have positive polar gap at every common physical angle. Their ordered radii and the degree-one angular map give a global diffeomorphism of the entire marked shoulder onto its projected annulus. The hard disk is a single graph over its strictly nested horizontal circles (the disk center uses Cartesian coordinates). The tilted annulus is likewise a single graph. Their union with the new connector is one embedded regular \(C^2\) disk with the whole outer tilted rim. These conclusions hold at every phase after the actual rotation and inverse material registration. This first connector has no dependence on the positive cone amplitude before this rotation.

## 3. All relative angles against the prescribed cone, circular outgoing reference and stationary body

The following inequalities concern entire surfaces in Euclidean space. At \(v\le1/2\), \(0\le\sigma\le1/400\), so \(p-p_l<1.224/400\). For each particular comparison point of the short cone use its R910 horizontal support direction \(n=(.96e,-.28)\). Its projection exceeds the maximum over the complete hard core and its original \(1/200\) extension by more than .251. For the circular outgoing reference the same estimate exceeds .27 by its meridional lower radius \(D_*-.068\) and upper height \(Z_c\), including the whole deep collar. These margins follow from the actual R910 cone and turn, not an assumed shape for the missing two noncircular shoulders. In the early half at any point with \(z_r\ge z_l\), \(z\ge z_l\). Thus the increase of \(n\cdot Y\) over the support of the original hard core is at most \(\delta+.96(1.224/400)<.00368\). This comparison follows the left continuation back to its original boundary, which has displacement at most \(\delta\), and uses the fixed physical angle when changing \(p\). Its conclusion holds for every azimuth of the comparison point.

If \(z_r<z_l\), then \(z\ge z_r>.0445\). At \(v\ge1/2\) one has \(\eta=1\), hence again \(z>.0445\). The entire noncircular cone has \(z<-.2178\), and the circular outgoing reference has \(z\le Z_c<-.31399\). Consequently the distance of this entire first connector to the **whole positively or negatively deformed prescribed short cone** exceeds .247, using \(.251-.00368\) in the first case and \(.0445+.2178\) in the second. The stated circular outgoing reference has at least the same strict clearance. Every one of these estimates clears both tangent balls in both source orders at radius .12 because it exceeds \(2\tau=.24\).

In the early half \(p<.898+1.224/400<.902\). The stationary upper annulus and curved shoulder begin at radii at least \(\operatorname{fl}(1.02)+.30>1.319\), and the stationary bottom, including its three fixed marks, lies below \(-1.81\). The early lower height is \(>-.570\). Throughout the late half \(z>.0445\) while all stationary points have \(z\le\operatorname{fl}(-.61)\). This proves strict clearance from the entire marked stationary body at every relative angle and phase, for either ball sign and either material order. The inequalities are uniform and leave room for sufficiently small changes in the first connector's position. They do not give the first connector's own curvature, normal-ball condition with the adjacent disk and tilted ring, or the missing comparisons involving the second and third noncircular shoulders.

## 4. Its metric and the unresolved deformation

Write \(p_s,p_\phi,z_s,z_\phi\) here for derivatives after composition with \(\theta=\psi\). The induced components of the seed are
\[
 E=p_s^2+p^2\psi_s^2+z_s^2,\quad
 F=p_sp_\phi+p^2\psi_s\psi_\phi+z_sz_\phi,\quad
 G=p_\phi^2+p^2\psi_\phi^2+z_\phi^2 .
\]
Their determinant is at least \([p(p_s|_\theta)\psi_\phi]^2>0\). R917 prescribes \(E=1,\ F=0,\ G=D(s)^2\). The new spatial seed has its own genuine induced metric and positive first connector area; it still needs deformation to satisfy the R917 equations. There is a quantitative diagnostic even without discretization. Take \(v=1/4\), where the two end profiles are frozen. At physical angle zero \(z_l>z_r\), since the hard branch has height \(r^2>.56\) and the tilted one stays below .276. At physical angle \(\pi/2\), \(z_l<0<z_r\). Continuity gives a physical angle where \(z_l=z_r\). There \(z_s|_\theta=0\) and \(0<p_s|_\theta\le 1.224/[200(L-2\delta)]<.0053\). A material tangent with \(ds=1\) and \(d\psi=0\) has target length at least one. Its new squared length is less than \(.0053^2\). The unmodified seed therefore has relative Gram error greater than .99997 somewhere on this actual first annulus.

A genuine search can vary \(\sigma,\eta,\psi\) and add periodic height terms. For example choose \(\sigma_\mu=(1-\mu)\sigma+\mu v\), \(\eta_\nu=(1-\nu)\eta+\nu v\) with \(0\le\mu,\nu\le1\). The strict projected radial derivative survives this change. Height controls \(v^3(1-v)^3\cos(k\theta)\) and \(v^3(1-v)^3\sin(k\theta)\), and an additional factor \(2v-1\) for each, leave the whole projected graph unchanged and preserve both genuine two-jets. These fields and the old spatial parameters affect the three measured metric rows, with the target fixed to R917. The uniform .12 clearance just proved applies to the displayed seed and its sufficiently small position variations. Larger trials require their own bounds. No complete solution of the full fixed-metric annulus or the closed flex follows from this embedded starting world.

The implemented material coordinates include two independent changes of marks in addition to the shape controls. Let \(h=L-4\epsilon,\ u=[(x-2\epsilon)/h]_{[0,1]},\ B(u)=u^3(1-u)^3\). Write \(f,g\) as independent real Fourier polynomials on \(1,\cos\phi,\sin\phi,\cos2\phi,\sin2\phi\), each coefficient in \([-.5,.5]\). First send \(x\) to \(\hat x=x+hB(u)f(\phi)\); then send \(\phi\) to \(\hat\phi=\phi+B([(\hat x-2\epsilon)/h]_{[0,1]})g(\phi)\). The clipped bump and its first two derivatives vanish at both outer breakpoints. The first diagonal derivative exceeds \(1-(3/16)(5/2)>.53\), and at fixed \(\hat x\) the second is at least \(1-3/64>.95\). This global degree-one change leaves the spatial image and both open end collars fixed. Use the resulting actual \((\hat x,\hat\phi)\) in the formulas for the complete six material jets. The subsequent interpolation uses \(\psi\) and independently inverts the two endpoint angles to its *same* value.

There is an explicit envelope for which of the new controls preserve the displayed separation tests. At fixed physical angle and \(\hat x\), varying \(\mu\) changes \(p\) by at most \(1.224\mu\). Varying \(\nu\) changes \(z\) by at most \(.847\nu\), since \(-.570<z_l<.570,\ .0445<z_r<.276\). Adding the ten height coefficients \(a_{jk}\) changes \(z\) by at most \(\sum |a_{jk}|/64\). Changes of angle lift or either triangular material map do not move the physical graph set in this comparison. Whenever \(1.224\mu+.847\nu+\sum|a_{jk}|/64\le .007\), the entire first shoulder still clears the named cone, stationary body and circular reference by more than .24. The two orders do not require comparing normals because this is a true pairwise distance bound. The numerical consumer retains the separate bounds on position discrepancy, both real polar-inverse residuals and the value of each physical control. A partial blend with a different parent world does not automatically inherit this whole-image certificate.
