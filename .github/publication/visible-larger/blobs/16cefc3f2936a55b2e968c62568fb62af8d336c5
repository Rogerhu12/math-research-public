# R1057. An exactly isometric registered annulus between tilted circles must contain a nonplanar angular curve

Consider the static annulus \(Y(r,\psi)\) entering a registered family
\[
 F_\alpha(r,\psi)=Q_\alpha Y(r,\psi-\alpha)+v_\alpha,\qquad
 r_-\le r\le r_+,\quad \psi\in\mathbb R/2\pi\mathbb Z,\quad 0\le\alpha\le\pi .
\]
The rigid motion acts on the entire annulus at each phase. Suppose \(Y\) is a regular \(C^2\) embedding and the registered fields have exactly their phase-zero metric at the same material labels. Suppose one boundary is a genuine geometric circle. If **every** complete material angular loop \(Y(r,\cdot)\) lies in a plane, they are all circles in parallel planes, with their centers on one perpendicular line. Thus two circular boundary loops in nonparallel planes require at least one truly nonplanar interior angular loop. Allowing arbitrary in-plane oval shapes, a moving plane, an unknown arclength parametrization and an unknown initial metric does not evade the conclusion. Neither the proof nor the statement assumes spatial rotational symmetry.

For the three Run125 inputs the inner disk plane has the prescribed tilt \(.148,.155,.163\), respectively, while the initial outer rim lies in its horizontal roof plane. Every exactly isometric completion of any of these registered families must use a nonplanar angular loop. The same conclusion applies to the Run131 material and its own initial metric whenever its actual finite inner normal \(S e_z\) is nonparallel to the outer \(e_z\). In Run131 the tilt is computed from the single stored normalized finite Bishop quaternion field. The check for that particular field is \(\|(S e_z)\mathbin{\times}e_z\|>0\), independent of all the clamped Cartesian words. No equality between its finite and ideal frame angles is presumed here. This is an exact obstruction to planar angular curves; it gives no \(10^{-6}\) impossibility result for any of the full Cartesian solvers.

## Use the intrinsic circle symmetry supplied by the actual phases

Let \(G(r,\psi)=(DY)^TDY\) in the original marked coordinates. The rigid motion and the material shift have the exact metric consequence \(G(r,\psi-\alpha)=G(r,\psi)\). Since the available phases contain an interval from zero, every entry is independent of \(\psi\). For example an arbitrary shift on the circle is the composition of two shifts of size at most \(\pi\). This is a statement about the static metric of the candidate itself. The Run125 action integrates the registered two-height world using precisely this material shift, and the Run131 active world is its finite static Cartesian word at \((r,\psi-\alpha)\) followed by its two actual ambient rotations. Both have the displayed consequence even if their phase-zero metrics were initially unknown or had mixed terms.

Write \(g=E(r)dr^2+2B(r)dr\,d\psi+H(r)d\psi^2\). Positivity gives \(H>0,\ E-B^2/H>0\). Set
\[
 \theta=\psi+\int_{r_-}^r B/H\,dt,\qquad
 u=\int_{r_-}^r\sqrt{E-B^2/H}\,dt,\qquad a(u)=\sqrt{H(r(u))}.
\]
Then \(g=du^2+a(u)^2d\theta^2\). This preserves each material loop as a physical set and its central label up to an angular shift constant on that loop. In particular the actual endpoint planes and their relative inclination have not been changed. We will use only the first derivatives of \(a\).

## Evolution of a convex planar angular loop

Assume each angular loop lies in a plane \(\Pi(u)\). Its embedded regular closed image has at least three noncollinear points, which determine the plane. Starting from any such triple of fixed material labels, its signed normal \(n(u)\) varies continuously differentiably on an interval. Such choices patch on the radial interval after fixing the sign. Let \(P(u)\in\Pi(u)\) be one material point. Choose \(O(u)\in\Pi(u)\) by solving
\[
 O'=\{n\cdot P'-n'\cdot(O-P)\}\,n
\]
with initial value in the first plane. Differentiating \(n\cdot(O-P)\) proves that \(O\) continues to lie in the plane and has no in-plane velocity. Choose an orthonormal in-plane frame \(E_1,E_2\) by angular velocity \(n\times n'\). Its two derivatives also have zero in-plane projection. Write
\[
 Y=O+c_1(u,\theta)E_1+c_2(u,\theta)E_2,\qquad c=(c_1,c_2).
\]
Consequently \(|c_\theta|=a(u)\) and \(c_u\cdot c_\theta=0\). These equalities use the actual derivatives in the moving plane; the normal parts of frame motion have no contribution to either equality.

The initial angular loop is a circle. Orient its plane to give positive signed curvature. Strict convexity persists for a radial neighborhood by \(C^2\) regularity on the compact angle circle. On any connected interval of such curves let \(T\) be the unit positive tangent, \(N\) the unit outward planar normal, and \(\kappa>0\) the planar curvature. Write \(c_u=fN\) using the mixed metric. At fixed material angle
\[
 a' = T\cdot\partial_\theta c_u
     = f\,T\cdot N_\theta = f\kappa a .
\]
Thus the complete normal speed on the planar slice is \(f=(a'/a)/\kappa\). This computation allows translation, normal motion and tilting of its physical plane.

Parametrize the planar loop by outward normal angle \(\beta\). Its support function \(h(u,\beta)=c\cdot N(\beta)\) satisfies \(h+h_{\beta\beta}=1/\kappa\). Indeed \(c=hN+h_\beta T\), and \(c_\beta=(h+h_{\beta\beta})T\). Differentiating \(h\) at fixed \(\beta\) cancels the change of material label since \(c_\theta\cdot N=0\). We obtain the genuine linear equation on the full circle
\[
 h_u=\frac{a'}a(h+h_{\beta\beta}).
\]
For each integer \(m\), periodic integration by parts yields
\[
 \widehat h_m'(u)=(1-m^2)\frac{a'}a\,\widehat h_m(u),\qquad
 \widehat h_m(u)=\widehat h_m(0)
       \left(\frac{a(u)}{a(0)}\right)^{1-m^2}.
\]
This scalar ODE remains unique if \(a'=0\) or changes sign. There is no forward parabolic hypothesis. The initial circle support has only a positive constant and two translation harmonics \(m=\pm1\). The radius equals \(a(0)\), since the embedded circle has length \(2\pi a(0)\). Therefore throughout the convex interval \(h=a(u)+d_1\cos\beta+d_2\sin\beta\), with \(d_1,d_2\) fixed. Translating the in-plane material origin by \((d_1,d_2)\) in that moving frame preserves the property that the spatial origin has no in-plane velocity. Every planar loop so far is a circle of radius \(a(u)\).

There is no first loss of strict convexity. At an interior endpoint of a maximal convex interval, the actual \(C^2\) loop is a limit of these circles, its speed is the strictly positive \(a\), and its curvature is \(1/a>0\). Equivalently its center and positive radius are already given by the continuous frame and \(a(u)\). Compactness in the angular variable extends strict convexity beyond this point. It follows that the whole radial interval consists of circles. This argument uses the entire angular period; prescribing only an open circular arc would not supply the Fourier conclusion.

## The radial metric fixes the plane normal

After using the moving circle center \(C\), the representation is
\[
 Y=C(u)+a(u)\big(E_1(u)\cos(\theta+\gamma(u))
                        +E_2(u)\sin(\theta+\gamma(u))\big).
\]
The single angular shift follows because \(|Y_\theta|=a\) on a circle of radius \(a\), and the angular covering number has magnitude one. Frame orientation absorbs a constant reversal. The center velocity has no in-plane component by the support computation. Because our frame has zero in-plane angular velocity, the mixed metric in this representation reads \(a^2\gamma'=0\). Absorb the remaining constant angular shift and denote the two frame components of \(n\times n'\) by \(\omega_1,\omega_2\). The actual squared radial speed is
\[
 1=|Y_u|^2
 = (a')^2+\left(C'\cdot n+
             a\{\omega_1\sin\theta-\omega_2\cos\theta\}\right)^2 .
\]
The Euclidean norm of the pair of second-harmonic coefficients on the right is \(a^2(\omega_1^2+\omega_2^2)/2\). The left is constant. Therefore \(\omega_1=\omega_2=0\), hence \(n'=0\). Center motion remains along this one fixed normal. If one chooses a different moving origin and allows in-plane spin, the exact second-harmonic invariant from R1052 gives the same result: the squared in-plane translation components sum to a constant and their cross terms have at most first harmonics. This proves the full theorem.

## A finite observation and a separate inhomogeneous identity

A geometric observation of nonplanarity requires at least four points. If \(p_0,\ldots,p_3\) on one actual angular loop have mutual distances at most \(D>0\), then every plane misses at least one point by
\[
 \frac{|\det(p_1-p_0,p_2-p_0,p_3-p_0)|}{6D^2}.
\]
Project the three differences onto that plane. If all point distances are at most \(e\), the three normal components have magnitude at most \(2e\). The determinant of the three planar parts vanishes, and expanding along the common normal leaves three minors bounded by \(D^2\). An actual nonplanar curve has a quadruple with nonzero determinant. A preselected quadruple need not be its witness. This test uses the physical positions and changes sign under reflection only before taking the absolute value.

There is also an exact identity describing which *differentiated* metric error would be needed to infer an approximate planar-support estimate. In the same gauge on a strictly convex planar interval let \(s=|c_\theta|>0\), \(t=c_u\cdot T=g_{u\theta}/s\). Without imposing either of the two metric equalities, differentiation gives
\[
 s_u=t_\theta+\kappa s f,\qquad
 f=\frac{1}{\kappa}\left(\partial_u\log s-\frac{\partial_\theta t}{s}\right).
\]
For any positive comparison radius \(a\), put \(e=\partial_u\log s-\partial_\theta t/s-a'/a\). In the physical normal-angle coordinate,
\[
 \widehat h_m(u)=
 \left(\frac{a(u)}{a(u_0)}\right)^{1-m^2}\widehat h_m(u_0)
 +\int_{u_0}^{u}
 \left(\frac{a(u)}{a(v)}\right)^{1-m^2}
       \widehat{\,e/\kappa\,}_m(v)\,dv .
\]
With the \(1/(2\pi)\) Fourier convention, the last coefficient is bounded in magnitude by \(\sup_\theta|e|\,L/(2\pi)\), where \(L=\int_0^{2\pi}s\,d\theta=\int_0^{2\pi}\kappa^{-1}d\beta\) is the actual perimeter. Both entries of \(e\) use derivatives of the actual first fundamental form and hence physical second jets. A sampled or even uniform \(C^0\) Gram bound alone does not supply them. No existing Run125 observation or prepared Run131 word is declared exactly isometric from these identities.

The registered Run125 executable input is recorded in the immutable source commit **df04d8ca30c062ea1990ee8da3f406cae061da2d**. Its three-family parameters have Git **06b29dedb31dee600d614a22fc59c5bbcd54a53f**. The Run131 finite physical input discussed here has parameter Git **3ce371a5dac376a9360f06e27a780ebeff4a59ac** and world Git **a095c4ba439a6ae29a9c9b426cf1487bc6ff7213**. R1052 and R1055 concern the different short material sector joining an S-center to its cap and allow a positive metric tolerance there.
