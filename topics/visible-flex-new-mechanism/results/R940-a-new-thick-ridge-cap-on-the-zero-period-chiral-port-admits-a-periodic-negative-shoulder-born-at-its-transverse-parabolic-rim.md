# A thick modified positive cap and a true periodic negative collar on its own rim

## A physical change of the complete disk

Start from the [flux-closed port and its positive cap](R940-the-actual-constant-curvature-chiral-rim-has-a-nonzero-global-codazzi-period-and-one-physical-height-control-closes-it-exactly.md). Its smooth support on the upper Gauss domain is \(h_0\), and its eightfold periodic data here refer only to the following **new interior head**. No new symmetry of the chiral edge is assumed. Put \(r_0=\mathrm{binary}(.30)\), \(t=2^{-20}\), \(e=2^{-16}\). For the eight saved binary centers \(d_i\) define
\[
 h_D(n)=r_0+t\log\left({1\over8}\sum_i\exp(d_i\cdot n/t)\right),\qquad
 h=h_0+P_e(h_D-h_0).
\]
The convex switch is \(P_e(x)=0\) for \(x\le0\) and \(P_e(x)=\int_0^x S(v/e)\,dv\) for \(x>0\), where \(S(s)=10s^3-15s^4+6s^5\) on \([0,1]\), extended by 1 above it. In particular \(P_e=x-e/2\) above \(e\). This defines a single position \(X=h n+\nabla h\), smooth enough for \(C^2\) spatial derivatives on the positive interior. All eight new donor centers lie in one horizontal plane and have opposite horizontal partners.

Of 600 proposed physical heads, 205 passed the port and point-ball filters. The selected horizontal ellipse radii used in generating the octagon were approximately .397942 and .451265, its heading 2.427374 and its height 1.003518. Each of the 8192 complete port intervals, tested against **each** of the final binary centers, satisfies \((Y-d_i)\cdot N>.0028048752\). The product enclosures use all endpoint signs and a \(10^{-12}\) margin exceeding arithmetic rounding for the bounded coordinates. Thus the new support agrees with the old one on an open neighborhood of the entire edge. Constant geodesic curvature, zero integrated mixed curvature, and the prescribed first two transverse intrinsic curvature jets hold for the exact root on this same rim.

For \(Q(f)=\nabla^2f+fI\), the soft head has \(Q(h_D)\ge(r_0-t\log8)I\), by nonnegative covariance and the entropy bound. Writing \(x=h_D-h_0\), the full radius tensor is
\[
 (1-P_e')Q(h_0)+P_e'Q(h_D)+P_e''\,dx\otimes dx+(P_e-xP_e')I .
\]
Since \(0\le xP_e'-P_e\le eP_e'\), the new cap has uniform rolling radius \(>.29998059\). It is bounded by the convex hull of the old complete bounding body and the center balls. Alternatively, the position mixing identity bounds the point norm by the larger of the two old point bounds plus \(e\), which is \(<1.409491\).

For \(P=\mathrm{diag}(1,1,.01)\), the horizontal mean center satisfies \(\bar d_h\cdot n_h\ge0\) by the opposite pairing. On the upper domain \(n_z\ge-.56\), and so the radius-.286 support of the head is bounded below by
\[
 (r_0-.286-t\log8)(1-.99n_z^2)+.01d_z n_z .
\]
This concave quadratic was checked at both endpoints and is \(>e\). Mixing with the original actual margin and charging the scalar switch loss to \(P_e'\) gives a margin \(>4.5199984\,10^{-6}\) on the new cap.

The same two spatial ray meshes price both disks. At 1473 vertices the twelve-mode boundary energy extremes change from [.71172,1.40681] to [.83425,1.20354]. At 5249 vertices they change from [.71314,1.40278] to [.83401,1.20047]. The ring-mean full Gram extremes on the latter mesh change from [.21514,3.83688] to [.21514,3.48643]. These are finite-element diagnostics. The new full-cover geometry and interval ray witnesses are separate from the energies. The ray intervals have maximum width below .000650 on the two modified meshes. No continuous ppm accuracy follows from these prices.

* Whole root-interval polygon and normals: **48478770169/J148920802072**, source trigger **0fccb4d20ac1d612f95be0652a04de56363be8cb**, artifact **16368653560**, ZIP SHA `9ca8ee2cd911a7ff6691cb52d0cfe6f1ca6d27ba791d371c1235d4e2805c052e`, member `a0b303b383c51cdaa986aea0718fd0069cb4b656787515a4ce71ca943304a945`. The period lies in [6.3956587155524,6.395658715558615].
* Actual geometric change and mesh families: **48479075911/J148921822264**, trigger **7351fa60fbcf922404d3e8dfe45280644c4b650a**, artifact **16369489016**, ZIP SHA `aeeb85fa86b5fa9a4fca3df04e62f50a1fd270aa29f6e311e0d4d9448b2650ca`, physical member `911c503cd093417b841eda0f58024b9893207470c428f030294f20083989cf58`.

## A two-sided spatial cap at this parabolic port

The previous [incoming strip](R940-the-open-chiral-shoulder-reaches-a-transverse-parabolic-port-with-a-single-scalar-matching-condition-for-the-positive-disk.md) ended at a different prescribed port. For the present one start at the port and travel **outward** into the unknown negative side. Write \(z\ge0\), \(K(z)=-\gamma z\), \(\gamma=\mathrm{binary}(.49)>0\). Set \(J(0)=P_{\rm rim}/(2\pi)\), \(J'(0)=cJ(0)\), \(J''=\gamma zJ\), where \(c=\mathrm{binary}(-.13)\). Then \(J>0\) on some initial interval. We use outward mixed curvature and \(u=2\pi s/P_{\rm rim}\). The angular curvature \(k_0\) is strictly positive, and \(m_0\) is obtained with the outward conormal, opposite to the inward one. The transverse entry at the rim is \(n_0=m_0^2/k_0\). These concrete periodic data have more than three continuous angular derivatives by the degree-nine curve, its nonzero curvature and the strict Frenet denominator.

Let \(p=1/k,h=m/k,d=\sqrt{\gamma z}\), and \(R=h+dp,\ S=h-dp,\ \beta=J'/J\). In these fixed material coordinates Codazzi and \(kn-m^2=K\) give
\[
 R_z-(S/J)R_u=(R-S)/(4z)-\beta S(1+R^2),\qquad
 S_z-(R/J)S_u=(S-R)/(4z)-\beta R(1+S^2).
\]
The incoming singular exchange has a positive sign, so a bound that assumes contraction at this edge would be insufficient. Set \(\widetilde R=h_0+d p_0,\widetilde S=h_0-dp_0\). Their singular derivatives agree exactly with the respective exchange terms. Their equation residuals and their first two angular derivatives are uniformly bounded as \(z\downarrow0\).

For \(\delta>0\) start the ordinary periodic strictly hyperbolic diagonal problem at \(\delta\) with these two approximate values. Subtract the approximate equations, differentiate in \(u\) up to order two, and integrate along the actual characteristics. In the maximum of both fields and both derivatives and their second derivatives, the exchange has upper coefficient \(1/(2z)\). The remaining commutators are products of bounded approximate derivatives (through order three) and field derivatives through order two. While the error norm \(E\le1\) they give \(D^+ E\le(1/(2z)+C)E+C\), with a finite \(C\) independent of \(\delta\). Hence \(E(z)\le 2Cze^{Cz}\). A sufficiently small positive \(T\) closes the bootstrap and prevents angular-gradient blowup on \([\delta,T]\). Local characteristic existence and continuation away from zero use bounded first derivatives and periodicity; second derivative bounds also propagate. For starts \(0<\delta_1<\delta_2\) the \(C^1_u\) discrepancy at \(\delta_2\) is \(O(\delta_2)\). Its homogeneous bound to \(T\) has multiplier at most \(e^{CT}\sqrt{T/\delta_2}\); bounded second angular derivatives control the characteristic-speed difference after one differentiation. Thus the fields converge in \(C^1_u\) on compact positive subintervals. The limit obeys \(h=h_0+O(z)\), \(p=p_0+O(\sqrt z)\) also in \(C^1_u\), so \(p\) stays positive. The original regular equations
\[
 p_z=(h p_u-p h_u)/J+\beta p(1-h^2+d^2p^2),\qquad
 h_z=(h h_u-d^2p p_u)/J-\beta h(1+h^2-d^2p^2)
\]
extend their \(z\)-derivatives continuously to zero. This gives regular Gauss and Codazzi data on the closed half-strip, including the actual prescribed edge.

Integrating the Gauss–Weingarten and position equations with the actual initial frame recovers an immersion of the entire periodic collar. Flatness preserves the initial Euclidean holonomy, including translation, so both positions and frames match after one period. The first and second forms match the positive cap at the edge. In a regular existing material collar on the cap, choose its transverse first derivative to give the unit inward conormal. The two tangential components of its second derivative are set to zero by a quadratic material change in the two independent tangent directions. The normal acceleration is then exactly \(-nN\), and the mixed derivative is the derivative of the common conormal field along the edge. This glues one \(C^2\) spatial position. The necessary boundary coefficients for this material change are regular in the angular variable on this explicit rim.

For some possibly smaller \(T>0\), the enlarged disk still has an injective two-sided normal map for \(|t|\le.286\). Indeed the original compact convex cap has this property with strict curvature and rolling reserve. A sequence of failures on strips shrinking to the original cap would have a limiting pair on that cap. Injectivity gives equal feet and equal normal coordinates. At such a point the extended normal map is locally invertible by the strict focal reserve, also in the two-sided neighborhood of the joined rim. This excludes the sequence. The new full disk therefore contains an actual rotational negative-curvature band through the rim. The width here is an existence width. Reaching a flat protected cylinder at a finite specified depth, and obtaining a rotational metric on the entire positive cap, are still open conditions.


## Five spatial moves and a globally positive material correction

Four opposite pairs of horizontal centers now have separately movable horizontal positions and heights, with an exactly common height inside each pair. The same \(P_e\) and the eight-center entropy support apply. Native **48480017262/J148925021174**, trigger **c404bfd99981c43871fe598228081b158fb12c14**, took five accepted physical steps, rechecking the whole rim after each trial. The selected centers leave gap \(>.00003224694>2e\), have center-plus-ball radius \(<1.400636\), and heights in [1.00251545,1.00311476]. The horizontal pairing still makes the weighted horizontal support nonnegative, since coupling the two exponential weights in each pair gives a nonnegative \(v\sinh(v/t)\). In the vertical estimate use the larger height when \(n_z<0\) and the smaller height when \(n_z\ge0\). Both bounds above still pass. This shape has the same exact edge and negative collar branch, a complete positive radius \(>.29998059\), and the same strictly positive support at radius .286. Its 6017-vertex twelve-mode discrete energy ranges from .83473223 to 1.19920151. Its member SHA is `e4f983416c658d8162c1d665c5c63d899a047d055e87cb09ffb0f88b9998145b`, artifact **16369751234**, ZIP `6648ad6a3e5b77e672b9d9b24d1d1c951a49f088cd9a3d856b3bf6c67d0076ff`.

The first fifteen boundary-fixing positive material layers from that run reduce the fine-mesh full range from [.14345,3.11571] to [.15082,2.69181] relative to the fitted radial tensor. A further map is
\[
                    \Theta(q)=q+(1-|q|^2)B(q),
\]
where \(B\) is a tensor cardinal cubic field with 32 cells per side. It was fitted to the actual marked disk's harmonic chart. Unlike a harmonic map reconstructed independently on each grid, the selected \(B\) is a single saved coefficient field. Its Jacobian is \(I-2Bq^\top+(1-|q|^2)DB\).

For the new map, convert each cardinal cubic cell in each direction to Bernstein form with coefficient rows \((1,4,1,0),(0,4,2,0),(0,2,4,0),(0,1,4,1)\), divided by six. Dyadic de Casteljau restrictions preserve the control hulls. The kernel inflates every control by \(10^{-11}(1+\max|B_{ij}|)\). The initial transformation is a convex average with at most sixteen summands per coordinate, and each of at most eleven dyadic levels adds six convex average operations on each control path. The inflation exceeds binary64 rounding even under the sum of the individual absolute errors. Per-cell derivative inflation \(8\,\mathrm{err}/h+10^{-11}\) includes the radius loss from taking differences of two controls. The complete determinant intervals are evaluated by Arb. The 1606 accepted subcells, maximal depth two, cover the disk with \(\det D\Theta>.0001006092\). The map is identity on the circle. Positivity, degree one, and compactness therefore give a global \(C^2\) diffeomorphism of the disk, including its boundary. The earlier fifteen layers satisfy the explicit global derivative bound for their displacement polynomials (each is scaled below .78). The composition preserves the marking.

On the unchanged physical cap the 6017-vertex full three-entry generalized Gram spectrum becomes [.60997,1.83578]. The separate 1729-vertex check gives [.64403,1.81307]. The target in these figures is a positive radial tensor fitted separately to each discrete price; these are diagnostics of available radial gauges, not a directed full-disk estimate with one frozen tensor. Whole-map positivity and the geometric bounds concern the actual maps and body. Native **48480526716/J148926700132**, trigger **fc0e4718cae9e91a2d77f1cfecb861659bb03a54**, artifact **16370492440** ZIP `0da6b6e6439e7e99c34e71a5adba224304700686bb08db77ddae9ededc065c1f`, map `e0f86599950edecef0e03f8f5eb8fcf89eff7cc29b6776d5f534cd59bd6cc1c7`. The negative collar remains a geometrical attachment; the explicit disk re-mark can be undone or smoothly extended across the rim when specifying a material atlas.
