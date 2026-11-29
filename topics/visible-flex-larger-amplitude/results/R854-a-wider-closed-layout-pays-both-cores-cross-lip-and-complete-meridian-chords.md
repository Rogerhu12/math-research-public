# R854. A wider closed double-core layout pays both large cores, all cross-lip pairs and the complete meridian chords

Scale \(S=1\). Use the actual R834 director, skew primitive and both complete ruled sheets, with lower sheet now translated by \(-H e_z\), \(H=.47\). The new R851 positive-density lips have common physical length \(L=.82\) and nominal transverse radius \(r=.143\). The previous computations retain their original inputs. This layout is a closed embedded family for the sufficiently small positive yaw subclass below. The two closed annular cores together already exceed the required reach as a set. This note also verifies several classes of normal chords of the assembled closed surface. Mixed and angular curvatures and other pairs with distinct source longitudes remain unresolved.

## 1. Better joint bounds for the actual wide packet

Let \(v=\tau-c,\ k=\pi/.78,\ N=(J*b_0)(0)>.9983\) as in R834. On \(|v|\le .76\) the entire convolution lies in the cosine branch, giving the exact form
\[
 \beta=a_0+B\cos(kv),\quad a_0=.10+.25/N<.351,\quad
 B=.25\int J(t)\cos(kt)\,dt/N<.251 .
\]
On either end wing \(.76<|v|\le .80\) all contributions to the positive bump come from \(|v-t|\ge .74\), so \(\beta<.11\). The other two tiny markers are below .101. Everywhere \(|\beta'|<1.01,\ |\beta''|<4.07,\ p=\cos\beta>.825\). At any point where \(\beta''>0\) one has \(\beta<.351\), either from the cosine sign or the wing/marker bound. In the spherical geodesic curvature formula of R834 the non-\(\beta''\) term lies between zero and \(1.09\tan\beta\). The negative part has magnitude at most \(4.07/.825^2<5.99\); where \(\beta''>0\) the positive part is bounded by \(4.07/\cos^2(.351)+1.09\tan(.351)<5.1\). Thus \(|k_g|<5.99\).

The full spherical normal offsets now work for \(|a|\le.16\): \(5.99\tan(.16)<1\) and \(\cos(.16)p^2/\ell-\sin(.16)\sin\beta>0\) with \(\ell<1.43\). The positive angular derivative, winding one, and ordered signed offsets in R834 apply. In its equation (4), keep the original bounds \(\zeta<.00000337,\ (\omega H_X+H_P)/C^2<.00047\); all their earlier curvature estimates remain valid. The new inverse-reach constant is at most
\[
 [1/\sin(.16)+.00047]/(1-.00000337)^2<1/.159 .
\]
Therefore each real compact skew annular core, including both boundary conormal cones, has Euclidean reach at least .159 throughout the family.

The entire unskewed cone is the globally defined graph \(h(\rho,\tau)=\rho\tan\beta(\tau)\) over the horizontal plane, continued with \(h(0)=0\). Its squared Lipschitz bound away from the origin is \(\tan^2\beta+\beta'^2\sec^4\beta\). For \(\beta\le.40\) it is less than \(1.61\) using \(|\beta'|\le1.01\). All larger latitudes lie in the exact cosine branch. For \(\beta\in[a,b]\) above .40 use
\[
 \tan^2 b+16.24\,[.251^2-(a-.351)^2]\sec^4 b .
\]
For the intervals \([.40,.43],[.43,.46],[.46,.48],[.48,.50],[.50,.55],[.55,.60]\) this expression is respectively below \(1.67,1.69,1.64,1.59,1.65,1.31\). Each bound follows by substitution; for example on the second interval \(\tan(.46)<.497,\ \cos(.46)>.895,\ .251^2-.079^2=.056760\). Integration along straight horizontal segments, splitting at the origin if necessary, now gives a *global* Lipschitz constant less than \(1.30\).

For any pair on the two vertically separated unskewed cones, the sum of absolute vertical difference and \(1.30\) times horizontal separation is at least \(H\). Cauchy--Schwarz bounds the Euclidean separation below by \(H/\sqrt{1+1.30^2}\). The two true skew primitives change this by at most \(2\pi m_P\). Consequently every pair from different real cores is separated by more than .2865. The reach of their entire disjoint union is at least the minimum of .159 and half this separation: a point closer than that minimum cannot have nearest points on both components, and has a unique nearest point on either one separately. In particular the union has reach greater than .1432, including the true moving rims.

## 2. Complete new density budget and diameter

Use the R851 physical frame \((e u,-w,e_\phi)\), with \(e=1,a=2\) outside and \(e=-1,a=1\) inside, \(u=p e_r+z e_z,\ w=-z e_r+p e_z,\ z=\sin\beta\). The true displacement is \((-eHz,Hp,0)\). The four tangent directions of R851 still put the normalized target strictly inside their tetrahedron. For example \(1-H(z+p/\cos(.24))/L> .08\) using separate bounds \(z<.565,p\le1\), and \(Hp\sin(.24)/L>.11\). For the curvature-reserved baseline take \(0<\theta\le .02\) and use the same three spherical arcs and positive residual density as R851. The normal component of the remaining chord satisfies \(Hp-2r(\cos\theta+\sin\theta)>.095\). The unnormalized margin in the two other tetrahedral faces is
\[
 L-(\pi-2)r-H(z+p)+2r(\tan\theta-\theta)-Hp(\sec\theta-1)>.0025 ,
\]
since \(z+p<1.391\). Thus the actual positive exponential-density root is unique, the three real endpoints components and \(g_{ll}=1\) hold, and \(|F_{ll}|\le1/.143\). The finite nonsmall-word envelope can also use the R851 unrestricted density; the last curvature conclusion uses the paid reservation. All two-jets on the real rims match the original cores.

For the focal ellipsoid the vertical semiaxis is now .41 and its horizontal semiaxis is \(\sqrt{.82^2-.47^2}/2<.3360\). Write \(E\) for this ellipsoid recentered at zero. Its support along \(u\) is at most
\[
 h_E(u)=\sqrt{(.82^2-.47^2)/4+(.47^2/4)z^2}<.3614 .
\]
Around \(O=(b-H/2)e_z\), where \(b\) is the upper height, any lip point \(P+a u+Y+O\), \(Y\in E\), has norm relative to \(O\) at most \(\pi m_P+\sqrt{4+4(.3614)+.41^2}<2.37\). The two cores satisfy this bound directly. Hence \(D_0<4.74\). In the notation \(X,Y,V\) for the three integrated tangent components of R851 one still has \(0\le Y\le Hp\), \(|V|\le\min(Y,Hp-Y)\tan(.35)\) and source radial component \(x\ge ap-.3360\). In particular
\[
 |V|/x\le {.235p\tan(.35)\over ap-.3360}
 \le {.235(.825)(.366)\over .825-.3360}<.1452<\tan(.15).
\]
Thus this wider layout really does satisfy the R849 longitude interval. As before \(Y\ge0\) puts the actual latitude below or on the source upper ray. R849 gives whole-image held Hausdorff distance above .9587, thus \(\delta_{\rm hold}/D_0>.2022\). The fixed upper-core open grip gives \(\operatorname{diam}H/D_0>.2109\). The positive yaw true seam markers distinguish the images modulo all of \(E(3)\) for the embedded fields. The actual requested reach radius is less than \(.03(4.74)=.1422\), strictly below both the whole-core-union bound and the transverse radius.

## 3. All actual outer--inner lip pairs and several other whole ranges

The curvature-reserved baseline of R851 has one sign change of the first unit-tangent component \(\cos\varphi\). For general full-period words this property can be kept independently of their amplitude by using
\[
 \varphi=\varphi_0+\tfrac12\sin(2\varphi_0)\tanh U ,
\]
with the same four transverse reserves. The first half of the base turn stays in \([0,\pi/2]\), the last in \([\pi/2,\pi]\); the intermediate plateau remains at \(\pi/2\). The bounded perturbation follows from \(|\sin(2t)|/2\le\min(t,\pi/2-t)\) on the first half and its reflected version on the second. This leaves the moment and macro proof intact and yields \(X\ge\min(0,-eHz)\) throughout each true meridian. The argument below uses this additional sign property.

For any outer point \(F\), projection on its own \(u\) gives \(|F-O|\ge2+X+(H/2)z-\pi m_P\ge2-.235\sin(.60)-\pi m_P>1.867\). For an inner point the along-\(u\) coefficient \(A=1-X\) lies in \([1-L,1]\). Before the small primitive the squared centered norm is
\[
 A^2+Y^2+V^2+(H/2)^2+H(Az-Yp).
\]
The tangent cone gives \(V^2\le\tan^2(.35)\,Y(Hp-Y)\), so \(Y^2+V^2-HpY\le0\). Hence \(|F-O|\le\sqrt{1+.235^2+.47\sin(.60)}+\pi m_P<1.150\). In consequence the two *entire* lips are separated by more than .717, for all angles, transverse coordinates and phases. For a core point of radius \(s\),
\[
 s-.235\sin(.60)-\pi m_P\le |F-O|
 \le\sqrt{s^2+.47s\sin(.60)+.235^2}+\pi m_P .
\]
An outer lip point and a point of either core with \(s\le1.43\) therefore cost more than .29 in separation; an inner lip point and a point of either core with \(s\ge1.60\) cost more than .316. Each exceeds \(2(.1422)\), enough for the full two-sided surface normal-chord inequality for either normal, without computing that normal.

For additional pairs denote the shorter *source* longitude difference by \(\Delta\). The actual longitude of a lip relative to its own skew primitive differs from that source by at most .15, and on a core the difference is zero. After removing the respective primitives the horizontal radii are at least .489 on the inner lip, \( (2-.47\sin(.60))\cos(.60)>1.43\) on the outer lip, and .825 on either core. For two planar projections with radii \(r_1,r_2\) and real angle difference \(d\), their distance is at least \(2\sqrt{r_1r_2}\sin(d/2)\). Reinstate the two primitives with cost at most \(2\pi m_P\). It follows that each pair listed here has actual distance exceeding .2844:

| Pair | Sufficient lower bound on \(\Delta\) |
| --- | ---: |
| Two outer lip points | .51 |
| Two inner lip points | .90 |
| Outer lip and either core | .42 |
| Inner lip and either core | .61 |

For instance the closer margins in the two inner cases are \(2(.489)\sin(.30)-2\pi m_P>.288\) and \(2\sqrt{.489(.825)}\sin(.23)-2\pi m_P>.289\). These are full all-angle exclusions above the stated thresholds. They do not rely on nearest sampled vertices or on the candidate being embedded.

## 4. All chords on each real closed transverse curve

For the new curvature-reserved baseline at its planar limiting yaw, each complete transverse circuit consists of two straight rulings and two convex turning arcs, with opposite transverse orientations on the two lips. In the upper-to-lower frame the outer lip turns through \(\pi\) and the inner lip, traversed lower-to-upper in the complete loop, has the same signed rotation. The two straight intervals are tangent to the arcs at the four true endpoints. The construction gives a simple closed convex plane curve: \(Y\) increases strictly on either nonstraight upper-to-lower traversal, the along-\(u\) coordinates of the outer arc are at least \(2-Hz>1.73\), those of the inner arc at most 1, and upper and lower rulings have \(Y=0,Hp\). Its unsigned curvature is at most \(1/r\), \(r=.143\).

For completeness its two-sided normal chords have inverse radius at most \(1/r\) at *all* separations. With counterclockwise traversal write \(\vartheta\) for tangent angle and \(n_p,n_q\) for unit outward plane normals. Along the side between \(p\) and \(q\) of smaller tangent-angle change (at most \(\pi\)), with the corresponding orientation, integrate the projection onto \(n_q\). Since \(ds\ge r\,|d\vartheta|\),
\[
 n_q\cdot(q-p)\ge r(1-n_q\cdot n_p).
\]
The straight portions contribute nonnegative amount. Consequently every support half-plane containing the convex body contains the disk of radius \(r\) centered at \(p-r n_p\). The disk is internal and tangent at \(p\). The external disk is disjoint by convexity. Therefore \(2|n_p\cdot(q-p)|\le |q-p|^2/r\); projection handles an arbitrary spatial normal to this planar curve as well.

Now use the scaled third moment \(T_3/\sin\theta\) of R851. At \(\theta=0\) its four limiting moment vertices are still affinely independent, and the strict new face margins verified above persist. The actual curves at positive yaw converge uniformly in \(C^2\) to these planar transverse circuits, uniformly in phase and source angle. For a regular periodic curve \(C\), the inverse normal-chord quantity \(2|\Pi_{T(x)^\perp}(C(y)-C(x))|/|C(y)-C(x)|^2\) extends continuously to its diagonal with value the curvature magnitude. This follows by the uniform second-order Taylor formula and the uniform positive first speed, including the four \(C^2\) seams. Off the diagonal, compactness and embeddedness of the limiting family give a positive separation on every closed set of distinct material pairs. Hence the maximum for the actual nonplanar circuits is at most \(1/r+o(1)\), uniformly over the true core material and phases. For every sufficiently small *fixed* positive yaw, each complete real transverse circuit has reach exceeding .1422. On the same branch the whole-surface embedding follows by R851's positive-radius meridian separation for the planar limit and \(C^1\) stability; the altered \(H,L\) preserve its strict inequalities.

Since every surface normal at a point of a transverse circuit is also a normal to that circuit, this pays every same-source-meridian normal chord of the complete closed surface, of any transverse separation, including its actual lip--core seams. Compactness also gives a positive angular neighborhood of this conclusion for pairs whose two transverse material coordinates stay a fixed positive distance apart, using the strict yaw margin. The allowed yaw and this neighborhood are existence bounds, not explicit numerical widths. Arbitrarily nearby points in different transverse meridians still test the full second form; pairs at other intermediate angular separations can test nonlocal contact. This proof has not paid those missing normal balls, nor the two pointwise angular/mixed Gram entries of the complete family. The exact R834 metric already covers the two large cores, and no re-fitting of a target across phases has been used.
