# R906. A stationary equatorial band that separates the entire moving surface from its marked bottom

## 1. One change to the stationary world

Use the complete R893 stationary shell with its original binary \(R_b,R_i,Z_t,c,H\), \(S=1/8\) and its three original fixed bottom marks. Keep the active metric, labels and positions of any specified R895 or R902 input. These are two separate choices of active metric. Each receives the same following stationary world, frozen for every phase. Set
$$
 h=1/16,\quad \Delta=61/64,\quad
 b(x)={35\Delta\over32h}\,[1-(x/h)^2]_+^3,\quad x=\cos\theta,\quad 0\le\theta\le\pi .
$$
For material angles \((\theta,\phi)\) on the shoulder retain the original normal \(n=\sin\theta\,e_r+\cos\theta\,e_z\), tangent \(T=\cos\theta\,e_r-\sin\theta\,e_z\), and replace the meridian arclength density by
$$
 L=S+c/\sqrt{\sin\theta}+b(\cos\theta).
$$
Starting at the old upper rim, integrate \(r_\theta=L\cos\theta,\ z_\theta=-L\sin\theta\). The new exact radius/height equal the old values plus \((A(\theta),-B(\theta))\), with \(A=\int_0^\theta b(\cos v)\cos v\,dv,\ B=\int_0^\theta b(\cos v)\sin v\,dv\). The upper part \(x\ge h\), including its planar seam, is unchanged. At \(x\le-h\) the added radius is zero by symmetry and the added drop equals \((35\Delta/32)\int_{-1}^1(1-v^2)^3dv=\Delta\). The entire lower side and engraved disk have exactly their old shapes translated vertically by \(-\Delta\). The lower disk remains at its original material \((x_1,x_2)\), including the nonaxisymmetric mark heights and gradients. Only the equatorial stationary material requires a different local first fundamental form.

For evaluation let \(w=\sin\theta,\ w_0=\sqrt{1-h^2}\). Set \(v=\max(0,\min(1,(h-\cos\theta)/(2h)))\). Then \(B=\Delta(35v^4-84v^5+70v^6-20v^7)\), equivalently the degree-seven Bernstein polynomial with controls \(0,0,0,0,1,1,1,1\). Within \(|x|\le h\) put \(d=(h^2-x^2)/(w+w_0)\). An antiderivative with positive summands gives
$$
 A={35\Delta\over32h^7}
 \left[{(2w_0)^3d^4\over4}+{3(2w_0)^2d^5\over5}
       +{3(2w_0)d^6\over6}+{d^7\over7}\right].
$$
It follows by integrating \((w^2-w_0^2)^3\,dw\) from \(w_0\). Outside that interval \(A=0\). Everywhere \(0\le A\le\Delta h/(2\sqrt{1-h^2})<.030\). This last inequality bounds the radial change on the ascending half by the maximum \(x/w\) times its total vertical drop \(\Delta/2\).

Write \(\sigma\) for the new physical arclength. The metric on the band is \(L^2d\theta^2+r^2d\phi^2\) in the original open-shoulder labels. Its six traces, in arclength and angular coordinates, are
$$
 (X,\ T,\ r e_\phi,\ -n/L,\ \cos\theta\,e_\phi,\ -r e_r).
$$
The piecewise polynomial \(b\) vanishes to order three at its two ends, giving a single \(C^2\) regular surface there. At the two old planar seams \(1/L\to0\), \(T=\pm e_r\) and all six jets coincide with the adjoining plane in continued arclength (decreasing radius on the lower plane). The open active hard end and the upper annular flange retain the same world and all two-jets. No translation is applied to the active field.

## 2. Ordered normal balls on the stationary surface and on the known R902 exterior

After subtracting \(Sn\) the meridian has derivative \((c/\sqrt{\sin\theta}+b)T\). Its radius is at least \(R_i\), its height decreases through the open interval and its radial slope \(dr/dz=-\cot\theta\) decreases as \(z\) increases. Horizontal disks bounded by this profile and the two planar end disks form a convex body. The unmarked shoulder and planar faces are at distance \(S\) along its supporting normals. The inner tangent ball of radius \(S\) and the outer supporting plane ensure \(2\tau|n_p\cdot(q-p)|\le |q-p|^2\) for either choice of source at \(\tau=3/25<S\). On the marked bottom the unchanged graph Hessian norm is below .314 by R893 §2, which gives the inequality in both orders for all pairs on the disk. Every changed graph label has radius below .223 and every point of the side or upper flange has radius at least \(R_b>1.01999\). This covers the remaining marked pairs and both signs. The stationary principal curvature magnitudes are bounded by \(1/S\) on the side and .314 on the bottom.

On the **specific** complete circular outgoing reference of R902, the R902 §3 estimates between moving points stay valid. For mixed pairs its azimuthal correction \(2r_q(r_p\pm\tau n_{p,r})(1-\cos\delta)\) stays nonnegative for either rotational source outside the disk. The full bottom is lowered; it remains more than \(2\tau\) below that moving reference. The full cone height is already more than \(2\tau\) above the top. For a remaining turn/deep point the entire shoulder still has \(r\ge R_i,\ z\le Z_t\), and both displacements away from the old rim weakly increase. Thus the cases \(\theta\ge2.58\) or moving length \(l_a>.285\) retain the R902 far-chord bounds. When \(l_a+l_f\le\pi/8\), with the **new** stationary-meridian length \(l_f\), the joined path has curvature bounded by 8, giving the R902 two-order near-chord estimate. On all longer paths the additional \(b\)-part contributes at least \(\sqrt{1-h^2}-h>.93>.875\) times its own arclength to the projection numerator \(dr-dz\). All the old R902 projection estimates remain on their original arclengths, hence the total bound is again \(.875(l_a+l_f)/\sqrt2>2\tau\). This covers the entire true infinite R902 collar, the outgoing cone and turn, the static marks and their mutual contacts. The incoming wing and noncircular worlds require their own cross-pair observations.

## 3. A strict clearance for every active point when the full relative metric holds

On R895 the true radial length is less than 1.95 by R893 §3, using the paid R877 primitive and the actual infinite outer tail. On R902 its separate primitive gives \(\ell<1.98\) by R902 §5. At a phase with whole-material relative Gram operator error \(\eta\le10^{-6}\), radial physical path speeds are at most \(c_0=\sqrt{1+10^{-6}}<1.000001\). The inner hard rim heights are at least \(-9/16\) and the outer hard rim has fixed height \(Z_t\). For *every* angle and every \(0\le s\le\ell\),
$$
 z(F(s,\phi))\ge\max(-9/16-c_0s,\ Z_t-c_0(\ell-s))
 \ge(-9/16+Z_t-c_0\ell)/2> -1.576251.
$$
The old flat base is below \(-.866\), since \(I>2.03\): on \([\pi/6,\pi/4]\) the integrand exceeds \(\sin v\) by more than .13 and the interval length exceeds .25. This includes the small conversion errors in the original binary \(c,Z_t\). Every point of the new lower disk, marks included, has \(z\le z_b^{\rm old}-61/64\). The full disk-to-active distance is greater than \(.866+61/64-1.576251>.2428>2\tau\). Thus every one of those mixed pairs passes both ordered signs, for any permitted angular registration. This conclusion covers arbitrary interior shapes under the stated *uniform* bound. A finite-grid pass alone does not supply that bound. Among drops in multiples of \(1/64\), the preceding numerical whole-annulus estimate first exceeds .24 at \(61/64\). This describes the sufficient estimate, with no assertion of optimality among shapes.

It also protects the entire forced Enneper segment and the subsequent left bridge from the local R905 height test. For every \(s\le.43\), \(z(F)\ge-9/16-.43c_0>-.993\), so clearance from the planar base exceeds .826, greater than \(3\tau\) independently of the tangent or either normal component. If only the original forced \(s\le.04\) collar were of interest, the smaller drop .10 in the very same formula would give clearance greater than \(.866+.10-.5625-.04c_0>.363\). R906 fixes the larger value to protect the whole annulus. It retains marked point heights and all first/second derivatives relative to the translated lower-plane frame.

With the same uniform premise, the R893 radial-route estimate for two active points is \(c_0\ell+57/64+R_b<3.892\). The bound for core-to-active points is \(c_0\ell+2(57/64)<3.762\). The new static surface has \(r<1.183,\ |z|<1.824\) and total height range \(<1.214\); these follow from \(A<.030,\ S=1/8,\ I<22/7\) and the maximum mark height .000025. Its own diameter is below 2.67. For one annular and one stationary point, the two routes of R893 now give
$$
 |p-q|\le\tfrac12\big[c_0\ell+57/64+\sqrt{1.183^2+1.824^2}
                  +\sqrt{(R_b+1.183)^2+1.214^2}\big]<3.80.
$$
The core-to-static distance is at most \(57/64+\sqrt{1.183^2+1.824^2}\). Consequently \(D_{\rm ref}<3.90\) if the uniform premise holds at phase zero, \(.12>.03D_{\rm ref}\), and the held diameter 1.5 exceeds \(.2D_{\rm ref}\). At each other phase satisfying the premise the diameter bound also holds. Embeddedness of a completed family, general active–side contacts, full space curvature and the required entire-image motion remain to be tested. The two-sided ball inequalities just proved apply on the stated subsets. The new stationary cells, changed mixed rows, both complete triangle meshes and any whole-shell spectrum require new records. Only identity-matched active-only science can be inherited.