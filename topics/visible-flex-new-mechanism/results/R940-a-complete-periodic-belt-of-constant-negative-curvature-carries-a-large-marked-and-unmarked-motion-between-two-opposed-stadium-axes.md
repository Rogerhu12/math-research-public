# A negatively curved belt with two complete moving boundaries

There is a smooth family of embedded compact annuli with exactly the same metric of constant Gaussian curvature \(-.0016\). Each annulus, including both boundary components, has reach at least \(.98\). Its initial diameter is below \(9.234164\), the four-point material rigid-quotient displacement is greater than \(2.91498864\), and the Hausdorff distance of the two **annulus images** modulo rigid motions exceeds \(.10429757\). Its transverse material width is \(.60\). These statements apply to the whole continuous family. A closure must still attach compatible surfaces to both full end circles and check their complete ambient geometry.

## One arclength clock on different strictly convex sections

For \(\tau\in[0,.95]\) take the positive planar curvature radius
\[
 R_\tau(\theta)=1+22[(1-\tau)\cos^{64}\theta+\tau\sin^{64}\theta].
\]
Parametrize the tangent by \(T=(\cos\theta,0,\sin\theta)\) and material arclength \(s=\int_0^\theta R_\tau\). Central symmetry closes the circle, the period \(L\) is independent of \(\tau\), and reflection symmetry places the four axis ends at the same quarter-arclength labels throughout. Each circle bounds a convex disk and has reach at least one. Indeed all its inner parallels of offset below one remain strictly convex regular circles with the same normal parameter, and the outer projection is unique by convexity. In normal-angle support coordinates the inward parallel of distance \(t<1\) has curvature radius \(R_\tau-t>0\). This also gives the usual planar unit rolling disks.

Set \(d=.04,\ W=.30,\ P(v)=\cosh(dv)\). On \(|v|\le W,\ s\in\mathbb R/L\mathbb Z\), prescribe
\[
 g=dv^2+P(v)^2ds^2.
\]
At \(v=0\) let \(X=\Gamma_\tau(s),\ X_v=e_y,\ N=T\times e_y\). In the orthonormal frame \((X_v,E=X_s/P)\) write the second form as \(\left(\begin{smallmatrix}n&m\\m&k\end{smallmatrix}\right)\). Initially \(k=1/R_\tau,\ m=0,\ n=-d^2R_\tau\). In particular the centered circle is a geodesic and the true second derivative along \(v\) points along \(nN\). An extruded flat cylinder would have different second data on this circle.

## Periodic characteristics with a uniform real interval of existence

The orthonormal Codazzi equations are
\[
 k_v=m_s/P+\alpha(n-k),\qquad
 m_v=n_s/P-2\alpha m,\qquad \alpha=P'/P,
 \qquad n=(m^2-d^2)/k .
\]
Put \(p=(m+d)/k=\tan A,\ q=(d-m)/k=\tan B\). Direct substitution gives
\[
 A_v+(q/P)A_s=\alpha q,\qquad B_v-(p/P)B_s=\alpha p.
\]
Both initial angles are \(\arctan(dR_\tau)\). These are diagonal strictly hyperbolic real equations. Local smooth existence and dependence on the smooth periodic data follow from the characteristic Cauchy theorem, or from [Kato's symmetric hyperbolic Cauchy theorem](https://doi.org/10.1007/BF00280740) on the real line with periodic continuation. The following estimates give the entire stated size.

For \(0\le v\le W\), \(0\le\alpha\le d^2W=.00048\). Along the two characteristics, positivity and a first-contact argument give
\[
 .04\le p,q\le \tan(\arctan(.92)+W(.00048)(.93))<.921<.93.
\]
To bound the initial derivatives let \(x=|\cos\theta|\) for \(1+22\cos^{64}\theta\), or \(x=|\sin\theta|\) for its quarter turn. For \(x\le15/16\), the absolute logarithmic derivative is at most \(1408(15/16)^{63}<26\); above that threshold it is at most \(64\sqrt{1-(15/16)^2}/(15/16)<26\). A convex mixture has the same logarithmic-derivative bound. Since \(ds=R_\tau d\theta\), \(|A_s|,|B_s|\le d\,26=1.04\) initially.

Writing \(M=\max(\|A_s\|_\infty,\|B_s\|_\infty)\), differentiation along the two true characteristic families gives the upper differential bound
\[
 D^+M\le(1+.93^2)(M+.00048)^2.
\]
Its denominator \(1-(1+.93^2)(1.04+.00048)W>.41788\). Boundaries in \(s\) are periodic. State and first spatial derivatives thus remain bounded on \([0,W]\) and the characteristic fields stay separated. Differentiating again gives linear characteristic equations for the highest derivatives with bounded lower-order terms; induction gives the smooth continuation criterion on this finite interval. Reflection in \(v\) interchanges \(A,B\), giving the other half and a smooth dependence on phase.

Recover \(m=d(p-q)/(p+q),\ k=2d/(p+q),\ n=-2dpq/(p+q)\). Integrate the actual orthonormal frame by
\[
 E_v=mN,\quad V_v=nN,\quad N_v=-mE-nV,\quad X_v=V .
\]
The Gauss equation and the two Codazzi equations are precisely flatness of the frame system. Initial tangential compatibility on the **whole** circle therefore gives \(X_s=PE\) throughout. The periodic initial frame and position return to their starting values, so the development is single valued after one material turn. Reflection across \(y=0\) gives the negative side, with the material \(v\) derivative reversed. The two principal curvatures are \(d\cot[(A+B)/2]\) and \(-d\tan[(A+B)/2]\); their magnitudes are at most one. Moreover \(|n|\le d(.93)\), whence direct integration of \(X_{vv}=nN\) gives
\[
 |X(s,v)-\Gamma_\tau(s)-v e_y|\le \eta=\tfrac12 d(.93)W^2=.001674 .
\]

## The normal radius, including the two edges

For two material labels write \(\Delta s\) for their shorter arclength difference on the reference circle. If \(\Delta s\ge\pi\), the unit-reach short-chord comparison on the plane curve yields \(|\Delta\Gamma|\ge2\). This is also the contrapositive of the [reach chord-arc inequality of Boissonnat, Lieutier and Wintraecken](https://doi.org/10.1007/s41468-019-00029-8). The true chord on the developed belt thus exceeds \(2-2\eta>1.96\).

For \(\Delta s\le\pi\), work first in the complete abstract metric \(dv^2+\cosh^2(dv)ds^2\) on the full cylinder. An intrinsic minimizing geodesic stays within \(-W\le v\le W\): an internal positive maximum or negative minimum beyond the endpoints is incompatible with \(v''=PP'(s')^2\). The radial exceptional case has affine \(v\). The straight path in the coordinate cover bounds the intrinsic distance by
\[
 L_0=\sqrt{(2W)^2+\pi^2\cosh^2(dW)}<3.198598
 <\pi+2\arccos(.98).
\]
The physical unit-speed geodesic has acceleration at most one. More explicitly, for an initial unit vector \(n_*\) with \(n_*\cdot T(0)\le0\), put \(f=(|\gamma-\gamma(0)-.98n_*|^2-.98^2)/2\). Then \(f(0)=0,\ f'(0)\ge0,\ f''+f\ge (1-.98^2)/2+(|\gamma-\gamma(0)-.98n_*|-1)^2/2>0\). The positive sine kernel gives the ball inequality through length \(\pi\). Beyond \(\pi\) and up to \(L_0\), projection on the mid-tangent gives chord at least \(2\sin(L/2)>1.96\), since tangent angle changes at speed at most one. The same mid-tangent comparison gives a strictly positive chord for all \(0<L\le L_0\), hence embedding.

At an edge any proximal normal may have an outward conormal component. If \(x\) is a nearest foot, its vector towards the test point has nonpositive inner product with every entering geodesic direction. The preceding proof covers that whole cone. The ball inequality at radius .98 then makes every nearest foot unique at smaller distance by shrinking its ball. This proves actual reach of the **compact set**, in addition to all surface-normal ball comparisons.

## Rigid-quotient prices and the boundary values

Let \(I=\int_0^{\pi/2}\cos^{65}\theta\,d\theta=64!!/65!!\). At \(\tau=0\) the positive horizontal/vertical half-widths are \(a=1+22I>4.40687063,\ b=1+22/65<1.33846154\). At phase \(\tau\) they mix linearly with their swapped values. The four actual centered axis labels have diagonal positive cross covariance. The root mean square error under any orthogonal matrix and translation is thus bounded below by \(\tau(a-b)\); identity attains this on all four labels. At \(.95\) this exceeds \(2.91498864\). Also \(D_0\le2\sqrt{a^2+b^2+W^2}+2\eta<9.234164\).

For a plane unit direction making angle \(\phi\), the support of the centered convex disk is \(\frac14\int R_\tau(\theta)|\cos(\theta-\phi)|\,d\theta\), by total variation of the projected circle. At the terminal phase this is bounded by \(1+U|\cos\phi|+V|\sin\phi|\), where \(U=.05(a-1)+.95(b-1),\ V=.95(a-1)+.05(b-1)\). Hence the complete terminal belt has diameter at most \(2\sqrt{(1+\sqrt{U^2+V^2})^2+W^2}+2\eta<8.605147\). The initial true pair already spans \(2a\). Diameter is two-Lipschitz for Hausdorff distance and is invariant under all Euclidean rigid motions, giving the unmarked lower bound above.

For the separate single-shape cap problem, a quarter-period **material shift of the initial belt alone** has four-point error exactly \(a-b>3.06840909\), by applying a quarter rotation to these same four axis labels before the covariance argument. Such a shift alone preserves the belt image. It is a different use of the input from the five genuinely different shapes in the present motion.

[Reproduction source](../scripts/r940_transport_two_opposed_stadium_axes_through_an_entire_isometric_constant_negative_curvature_belt_in_all_phases.py), source commit **99eb26b836a1e8e1acc2026953bf70de6a66d34d**, blob **bd8c05633dfba6d46899bd656c6bb3448e8f753a**. Run **47682881004**, job **146187741547**, artifact **16001113985**, 13,304,084 bytes, SHA-256 **306d54df947598e037a2ae819be3d1a894490bd321927aa0cdd75af4f5091a2c**. It records 2048 material points on each of nine radial sections of five true developed states, including positions, both tangent columns, three second derivatives, normals and principal curvatures. A separate 1024-point development and doubled time discretization differed by at most \(3.62\,10^{-12}\) in the terminal recorded states. The largest independent spatial-jet check was \(1.12\,10^{-11}\). Observed outer-circle height oscillations range from \(1.64\,10^{-6}\) to \(6.08\,10^{-6}\). The analytic existence, full-radius and diameter conclusions above use the differential and directed inequalities rather than extrapolating these sampled oscillations.
