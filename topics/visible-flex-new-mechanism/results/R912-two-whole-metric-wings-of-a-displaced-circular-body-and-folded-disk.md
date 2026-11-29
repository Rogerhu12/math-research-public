# R912. Two whole metric wings of a shifted circular body and a folded disk of radius four fifths

## 1. The closed seed and its two exact physical wings

Fix the rationals
\[
 a=.72,\quad c=.55,\quad h=.10,\quad r=.105,\quad
 T_1=.16,\quad T=.80,\quad e=1/64,\quad d=.31,\quad w=.22.
\]
The world frame and its vertical unit vector \(k\) stay fixed. Write \(n=(\cos\phi,\sin\phi,0)\), \(j=\partial_\phi n\). Begin with a vertical cylinder \(|z|\le h\) of base radius \(a\) and center \(c e_x\). Reflect the whole proposed upper half in \(z=0\) for the lower one. Initially take the outward parallel of the entire filled base solid at distance \(r\), as specified below.

The first complete wing starts directly at this cylinder. At base height \(h+t,\ 0\le t\le T_1\), use radius \(A(t)=a+.004(1-(2t/T_1-1)^2)^3\) with the same center. Its physical parallel meridian is
\[
 R=A+r/\sqrt{1+A_t^2},\qquad Z=h+t-r A_t/\sqrt{1+A_t^2},
 \qquad d\ell=\sqrt{1+A_t^2}(1-rk_m)\,dt,\quad
 k_m=A_{tt}/(1+A_t^2)^{3/2}.
\]
The spatial immersion is \(c e_x+Rn+Zk\). It induces \(d\ell^2+R^2d\phi^2\) along its entire true length, at least \(T_1\) since the two heights differ by \(T_1\). The bound \(|A_{tt}|\le .004(24)/T_1^2=3.75\) follows from the factor \(24(1-v^2)(5v^2-1)\), \(|v|\le1\). Both signs occur. The Gaussian curvature of the original profile has sign \(-A_{tt}\); the positive normal-offset factors preserve both signs. At its two actual end circles the full six traces in increasing meridian arclength are
\[
 F=c e_x+(a+r)n+Zk,\quad F_\ell=k,\quad F_\phi=(a+r)j,
 \quad F_{\ell\ell}=0,\quad F_{\ell\phi}=0,\quad F_{\phi\phi}=-(a+r)n.
\]
Here \(Z=h,h+T_1\), respectively. The outward phase \(Q_\beta F(\ell,\phi-\beta)\) has the displaced center \(Q_\beta c e_x\). These are physical changes at fixed material points.

The second complete wing starts at each fixed terminal disk and reaches the free circle \(\rho=.80\). The upper planar height before bending is \(z_*=1.175\). Put \(S=10x^3-15x^4+6x^5\) on \([0,1]\), extended by its endpoint values. For \(|b|\le1/250\) use the even function
\[
 \alpha(x)=b\,S((|x|-d)/w)[1-S((|x|-1.1)/.30)] .
\]
Let \(C(x)=\int_0^x\cos\alpha(u)\,du,\quad B(x)=\int_0^x\sin\alpha(u)\,du\).
Throughout the entire disk the true world is
\[
 F_b(\rho,\phi)=(C(\rho\cos\phi),\rho\sin\phi,z_*+B(\rho\cos\phi)).
\]
The two Cartesian columns are orthonormal. The induced metric on the whole moving wing \(.305\le\rho\le.80\) is exactly \(d\rho^2+\rho^2d\phi^2\) for all \(b\); its material meridian width is .495. The disk of radius .305 has the original flat world at every point. Install the small fixed physical marks described in §3 within the terminal disks and use their actual fixed graph metrics on the marked patches. The rest of both terminal disks retains its literal metric. The motion on the annulus may take \(b(\beta)=\cos(\beta)/250\), \(0\le\beta\le\pi\), and apply the same world rotation and material counterrotation as on the first wing. It is the identity in a whole physical neighborhood of the join to each fixed disk. The upper outgoing rim has signed axial height difference at least \(2(.80-.53)|\sin b|\) between its two axial extremes. Its open arc around the transverse axis stays flat. At any \(\rho>0\) the immersion has independent columns and the true measure of each complete rim is \(2\pi\rho\). The horizontal projection is injective since \(C'>0\).

For its full two-jet put \(x=\rho\cos\phi,\ y=\rho\sin\phi,\ p=(\cos\alpha,0,\sin\alpha),\ e_y=(0,1,0),\ \nu=(-\sin\alpha,0,\cos\alpha)\). For either material index \(i,j\) the actual columns are
\[
 F_i=p x_i+e_y y_i,\qquad F_{ij}=p x_{ij}+e_y y_{ij}+\alpha'(x)\nu x_i x_j .
\]
At the stationary endpoint these reduce to the planar six-jet. At .80 both moving sides have the same supplied trace; for the direction toward the fixed grip use \(\rho_s=-1,\rho_{ss}=0\). This wing is an exact finite-amplitude construction with a noncircular spatial Cauchy curve, although the material boundary circle is round.

## 2. A full intervening world and its one remaining boundary value problem

The base side between the preceding wings consists of complete circles with moving centers. For \(0\le u\le1\), set \(z=h+T_1+Tu\). Define
\[
 v(t)=S(t/e)S((1/2-t)/e),\ 0\le t\le1/2,\qquad
 f''(t)=(128/31)v(t),\quad f''(1-t)=-f''(t).
\]
Use \(f(0)=f'(0)=0\). The integral of \(v\) is \(1/2-e=31/64\), and it is symmetric about \(1/4\). Thus \(f(1)=1,\ f'(1)=0,\ f'(1/2)=2,\ f(1-u)=1-f(u)\); both endpoint accelerations vanish. The support function at \(z\), in horizontal normal angle \(\phi\), is
\[
 H=.72+.10 f+.55(1-f)\cos\phi .
\]
Its curvature radius \(H+H_{\phi\phi}\) is \(.72+.10 f\). The true outward parallel point at parameter \(z,\phi\) is
\[
 Y=(Hn+H_\phi j)+zk + r(n-H_z k)/\sqrt{1+H_z^2}.
\]
At \(z=1.06\) the centered base radius is .82. Over the final base height .01 let \(u=(z-1.06)/.01\), \(H=.82-.02 u^3(1-(1-u)^{1/3})\). End with the entire planar filled base disk of radius .80 at \(z=1.07\). The end chart \(y=(1-u)^{1/3}\) gives physical radius \(.80+.02y+O(y^2)\) and height \(1.175+O(y^3)\), with the corresponding differentiated expansions, since the functions in \(y\) are analytic and the horizontal first derivative is nonzero. Hence physical radial coordinates give a \(C^2\) join with the whole disk and its horizontal two-jet.

To realize the above disk bending on a complete closed world, apply a single ambient displacement. For \(z\ge0\) it is \(U=S((z-.45)/.40)(C(x)-x,0,B(x))\); for negative \(z\) use the mirror in \(z=0\). The two formulas vanish near the equator. This map preserves the exact first wing, whose height is below .45 (even its crude upper bound \(h+T_1+r=.365\) suffices). It equals the actual disk map near the entire other rim, and acts on every intermediate point. Reflection, the indicated physical rotation, the material counterrotation, and the fixed terminal mark graphs define a continuous family of closed physical seeds. Only on the intervening side is their prescribed common metric still to be attained.

Here is one full target specified by the spatial seed rather than a polynomial fit. On the connector at \(b=0\), use the actual meridian arclength parameter \(s\) of \(Y(z,\pi/2)\), increasing from the eccentric wing toward the terminal disk, with its true regular horizontal endpoint chart. Use the same \(s(z)\) on the whole connector. Fixed-angle differentiation of the displayed parallel point shows \(Z_z=1-rH_{zz}/(1+H_z^2)^{3/2}>0\); thus the first clock is strict. The end regularity above gives the second chart at the cap. Define once for all
\[
 M(s)={1\over 2\pi}\int_0^{2\pi} (D_{s,\phi}Y)^T D_{s,\phi}Y\,d\phi .
\]
The derivatives in this integral are both columns of the exact zero-bend world at the indicated raw material label. The integrand is a continuous positive definite matrix and is \(C^1\) in \(s\). Its mean is positive definite. The off-diagonal mean vanishes by reflection \(y\mapsto-y\). Use this exact \(M\) throughout the connector, the two actual induced metrics of §1 on its neighbors, and the original world metrics on the cylinder and fixed disks. The common first jets of the actual maps at the two rims give common first jets of this tensor there. On the whole centered contracting turn \(Y=(\rho(s)n,Z(s))\), one can use its exact arclength at every angle and the fixed target is \(ds^2+\rho(s)^2d\phi^2\). In the subregion where the ambient cutoff equals one, the actual nonzero bend changes the mean by exactly zero: the only possible corrections are the averages of \(\sin\alpha(\rho\cos\phi)\cos\phi\) and \(\sin\alpha(\rho\cos\phi)\sin\phi\), both zero by the evenness of \(\alpha\). Their pointwise terms remain part of the equations. In particular the target near the outgoing flat arc is the genuine smooth rotational radial profile. Its Gaussian curvature is \(O((\rho-.80)^3)\), from the true horizontal profile height \(1.175+O((\rho-.80)^3)\), so it obeys the R911 necessary condition.

At either end the registered side has exactly the physical full spatial two-jet in §1. At the upper disk end this follows because \(Z_\rho=Z_{\rho\rho}=0,\ \rho_s=-1,\rho_{ss}=0\) at the join. The remaining problem is to find a periodic immersion of this one entire connector with \((DF)^TDF=M\) and both supplied position, first and second traces, retaining the global shell geometry. It suffices to obtain one admitted fixed \(b\ne0\) solution and apply the rotation and counterrotation at that same \(b\) for the full phase family. A varying \(b(\beta)\) requires a corresponding continuous family of connector roots for this single fixed \(M\). The unaltered seed has an immediate explicit metric residual. Before the final trim, already for \(r=0\) the normal speed of the horizontally moving circle center varies with the angular normal, and for \(r>0\) the displayed full physical parallel formula keeps both the varying speed and its angular derivatives. All three Gram components of the actual \(r>0\) connector must be tested and corrected; an averaged metric does not enforce pointwise equality.

## 3. Uniform physical bounds on the complete starting shell

For a fixed horizontal supporting normal the initial base side has signed meridian curvature \(k_{\rm side}\le4.20\): the first wing bound is 3.75, the translating section has \(H_{zz}\le .65(128/31)/(.80)^2<4.20\), and the terminal trim has \(H_{zz}\le0\). The lower half has the same bound. The horizontal section radii of curvature remain positive. As in R885–R896, for each \(0<b'<1/4.20\) the offset height \(Z_{b'}=z-b'H_z/\sqrt{1+H_z^2}\) is increasing. The radius of the offset supporting line as a function of \(z\) plus the horizontal cross-section of a putative exterior ball is maximal at the unique height with \(Z_{b'}\) equal to its center height, including the horizontal endpoint by the limiting position. Every other base point lies on the inner side of this same support line. This gives the exterior support balls around every normal on the entire base including the two filled disks. The offset sections at a fixed height have strictly positive support radii, by the term \(b'/\sqrt{1+H_z^2}\) plus the nonnegative correction from the mixed derivative. Consequently the physical \(r\)-offset is embedded, is the boundary of the parallel body, and has interior rolling radius \(r\) and exterior rolling radius at least \(1/4.20-r>r\). These two ordered normal inequalities hold for every pair of physical points.

The uncut disk displacement in §2 has norm at most \(1.09|b|\) because its derivative norm is \(2|\sin(\alpha/2)|\le |b|\) and its support of variation has width 1.09 on each half-line. Its first derivative norm is at most \(|b|\) and its second derivative norm at most \(1.875|b|/.22\). In the ambient displacement these bounds and the cutoffs give \(\|U\|<.00437,\ \|DU\|<.0245,\ \|D^2U\|<.236\). These are whole-space bounds for all \(|b|\le.004\). For any closed surface with reach at least \(\tau\), an ambient \(I+U\) with \(\|DU\|<1\) has reach at least
\[
 (1-\|DU\|)^2/((1+\|DU\|)/\tau+\|D^2U\|).
\]
This is the ordered normal projection of the Taylor remainder on each full chord from R904 §4; that proof applies to both signs and both orders, including widely separated points.

One explicit marking is to choose four disjoint radius-.002 physical disks, three centered at \((0,0),(.012,0),(0,.012)\) on the upper cap and one at \((.012,.012)\) on the lower cap. Displace vertically by \(10^{-15}(1-|\xi|^2/.002^2)_+^{2+i/8}\) for \(i=1,2,3,4\), respectively, multiplying by a smooth height cutoff equal to one in the .01-neighborhood of its own cap and zero outside the .05-neighborhood. The whole support has \(|x|<.02\), where the fold vanishes. With the above quintic cutoffs, the total mark displacement is below \(10^{-14}\), its first derivative below \(10^{-9}\) and its Hessian below \(10^{-6}\), by differentiating the displayed powers. The two-sided normal budget, including the marks, is therefore greater than .095 by the formula with \(\tau=.105,\ \|DU_{\rm total}\|<.0246,\ \|D^2U_{\rm total}\|<.237\). Each mark has a different leading Hölder exponent of the second fundamental form across its distinctive boundary circle; all other joins have locally Lipschitz second form in regular spatial charts. Hence any congruence between two phases fixes the center of every corresponding mark circle. The four centers are affinely independent, so only the identity can register their complete images. The bounds below are distances in the fixed world frame. They need not give the same size lower bound after optimizing over all approximate rigid registrations.

The following elementary bounds give a common diameter and displacement for every physical seed. For \(0\le u\le1/2\),
\[
 2u^2-4ue\ \le f(u)\le (64/31)u^2 .
\]
For the lower bound use \(\int_0^{1/2}(1-v(t))dt=e\) in the double integral; for the upper bound use \(v\le1\). Reflect these inequalities for the other half. A bound on the distance to the origin of each base point of the translating piece is \(\sqrt{(1.27-.45f)^2+(.26+.8u)^2}\). On \([0,.25],[.25,.375],[.375,.5],[.5,.75],[.75,1]\), substituting the lower bound for \(f\) at the left endpoint and the highest height gives, respectively, upper bounds \(1.352,1.345,1.332,1.355,1.379\). The eccentric wing has horizontal radius at most 1.274 and base height at most .26, and the final side and disk have base radius at most .82 and base height at most 1.07. Add .105 for the parallel offset and less than .00438 for all spatial changes. Thus \(D<2.98\) uniformly and the fixed open disks have diameter .610, larger than \(.2D\). Also \(.03D<.0894<.095\).

The fixed reference contains \(p=(1.375,0,0)\). At the antipodal phase the opposing base support on the translating section is \(.17+.65f\). Therefore the distance from \(p\) to any of its corresponding marked, bent parallel points is at least
\[
 \sqrt{(1.205-.65f)^2+(.26+.8u)^2}-.105-.00438.
\]
The square root is greater than 1.01 on the entire interval. Indeed, use respectively the upper bound for \(f\) at the right endpoint and the height at the left endpoint on the intervals with breakpoints \(0,.375,.5,.5625,.625,.6875,.75,.8125,1\). On the first interval the horizontal component alone exceeds 1.016; on the seven successive intervals the respective lower bounds for the square root are \(1.042,1.025,1.012,1.011,1.023,1.04,1.064\). On the cylinder and the eccentric wing the opposing base support is at most .174. On the terminal trim and disks their base height is at least 1.06. Reflection gives the same tests on the lower side. Consequently the whole opposite image has distance greater than .900 from \(p\), exceeding \(.30D\). All time phases, both normals, all hard points and the full spatial components of both wings are included in this geometric statement. The unresolved global scientific condition for this input is the all-angle isometry on the single connector with its two true boundary two-jets and the corresponding continuous control of the corrected world.
