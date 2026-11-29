# R895. A registered right-hand cone strip and two complete unit-speed shoulders

Use the same active metric as the actual R877 fixed material, \(ds^2+D(s)^2d\phi^2\), with the R893 stationary closure. The core is the actual hard Enneper disk \(T=3/4\), with its prescribed world rotation at phase \(\beta\). Write \(s_c=43/100+B\). Insert the full R884 logarithmic-speed cone only on the material interval \([s_c-1/8,s_c]\), at amplitude \(\gamma=a\cos^2\beta,\ |a|\le3/20\). Its material origin, derivative frame, height and centered primitive are those of R884. The short interval has the same original metric, at the same labels and at the same radii. The two omitted portions of the original annulus are filled below. A phase rotation applied to all these active data preserves every estimate. The outer circle is read at the corresponding original angular label and height. For a relative core rotation use the original registered rule \(Q_\beta E(T,\phi-\beta)\), with the active cone and its data evaluated in the same moving frame.

## 1. Both entire marked circles have strict radial length slack

The R877 natural terminal at run 46258662556, blob \(\mathrm{21f3718de780b7a8a5be3ced57e7331223fa7326}\), gives the two endpoints of \(B,D_+,I_R\), respectively, by the following integers divided by \(2^{88}\):
$$
\begin{split}
B &: (341647512238310358812083631,\ 343340613252013416817626841),\\
D_+ &: (312872200163210789748079556,\ 312872200163210789748079557),\\
I_R &: (28984379694566097452400598,\ 30154067846856561552503679).
\end{split}
$$
Thus \(s_c>1.533,\ .913<D_0=D_+-I_R<.918\). The true hard outer circle is the binary radius \(1.02\) at the binary height \(-.61\). Its radius differs from \(D_0\) by less than .108. The deep collar contributes less than \(10^{-6}\) to the difference between that height and the right trigonometric bridge endpoint \(Z_e\), as in R878 §5.

The incoming log-port turn is \(\theta=\phi+\pi/2+e(\phi)\). R884 gives \(.537<v<.769\) and \(k=(3/4)/\sqrt{1-v^2}\). Hence \(-.112<e'=k-1<.176\). Its mean on each quadrant vanishes by the exact reflection and full-circle turn. Within a quadrant \(k\) is monotone (its direction can reverse when \(\gamma\) changes sign), so \(e\) has constant sign there. Starting and ending at zero, its magnitude is bounded by a tent whose two slopes are .112 and .176 in one order. Its height is at most
$$
 (\pi/2)(.112)(.176)/(.112+.176)<.108.
$$
Consequently \(|T-T_{\rm circ}|<.108\), and integration on a half-circle using the centered antiperiodic primitive gives \(|\Gamma-\Gamma_{\rm circ}|<.918(\pi/2).108<.156\), uniformly at the same original \(\phi\). A second useful estimate follows from the tent area. The incoming radial projection is
$$
 \Gamma(\phi)\cdot e_r(\phi)
  ={D_0\over2}\int_0^\pi\sin(t+e(\phi+t))\,dt
  \ge D_0[1-.108^2/2-\pi(.108)/4]>.830 .
$$
Here the horizontal center is the axis of the circular reference. The absolute error \(e\) has period \(\pi\), and its integral on any full period is at most \((\pi/2).108\).

The right bridge height is \(Z_c=Z_e+(2/5)\int_0^1\sin\vartheta\,dy\). To give upper bounds on the integral without relying on a numerical solve, use \(\vartheta=\vartheta_0(1-H)+\vartheta_+H+p(2/5)y^2(y-1)\), \(H=y^2(3-2y)\), as in R877. The initial \(\vartheta_0=\arccos(-3/4)\) lies between 2.41885 and 2.41887, \(\vartheta_+=\arctan((1/512)^4/2)\), and \(|p|<10^{-7}\) by the above native outer second radius derivative \(A\in[7237229,7237231]2^{-88}\), \(p=-A\sqrt{1+w^2}/w,\ w=(1/512)^4/2\). These checks use the cosine Taylor sum through degree 20 with remainder \(2.42^{22}/22!\). On the eight successive cells of length \(1/8\), upper bounds for \(\sin\vartheta\) are respectively
$$
 (.737,\ .893,\ .998,\ 1,\ .937,\ .694,\ .371,\ .105).
$$
For a rational reproduction, bound \(\vartheta\) on \([i/8,(i+1)/8]\) by \([2.41885(1-H((i+1)/8))-10^{-7},\,2.41887(1-H(i/8))+10^{-7}]\). Use the increasing or decreasing endpoint on each side of \(\pi/2\), 1 across it, and the sine series through degree 19 with error \(2.42^{21}/21!\). The height increment is less than .287. It is greater than .130 by the lower paired bound of R878 §5. The registered hard outer-to-cone chord has horizontal length less than \(.108+.156=.264\), vertical length less than .288, and total length less than .391. Its allotted meridional length \(L_+\) is at least .4. For the inner shoulder the full matched hard-to-circular-right chord is less than 1.11, as proved in R878 §5 by the actual Cartesian Enneper formula. The marked cone meridian is unit-speed on the last \(1/8\). Hence its left trace is within \(1.11+.156+.125=1.391\) of that hard inner point, with allotted length \(L_-=s_c-.125>1.408\). In particular both ratios are strictly below .989. These bounds hold at every material angle and over the entire stated amplitude range.

The inner chord also has a strictly positive directed radial projection. For \(s_c-1/8\le s\le s_c\), the R884 lift gives \(|\lambda|\le.125,\ r_0>.913/.75\), thus \(|\delta|=|\arg(r_0-\lambda+iw\lambda)|<.042\) and \(|\alpha-\phi|<.056\). In the increasing \(s\) convention \(F_s=\cos\delta P-\sin\delta T\), \(P=\sqrt{1-v^2}\,n-v e_z\). The angular difference of \(-n(\alpha)\) from \(e_r(\phi)\) is less than .164, and \(|T(\alpha)\cdot e_r(\phi)|<.164\). It follows that
$$
 -F_s\cdot e_r(\phi)>(1-.042^2/2)(.639)(1-.164^2/2)-.042(.164)>.62 .
$$
At the trimmed left cut its radial projection exceeds \(.830+.125(.62)\). Every hard core point has horizontal radius at most \(57/64\). The chord from the hard inner point to the trimmed left cut therefore has radial projection greater than .016. The outer chord has negative vertical projection of magnitude greater than .129. These nonvanishing estimates will be used to construct a smooth periodic frame.

## 2. A finite four-direction solution of the spatial endpoint equations

All quantities below are defined for each original \((\phi,\beta)\), in the increasing \(s\) direction, on each of the two shoulders separately. Let \(P_0,P_1\) be its genuine endpoint positions, \(L\) its true allotted length, \(d=(P_1-P_0)/|P_1-P_0|\) and \(r=|P_1-P_0|/L\). Then \(0<r<.989\). The preceding directional bounds make the normalized projection \(n\) of \(e_\phi\) onto \(d^\perp\) well defined on both complete circles. Set \(m=d\times n\), \(n_j=\cos(2\pi j/3)n+\sin(2\pi j/3)m,\ j=0,1,2\), and
$$
 z=(3r-1)/2,\quad h=\sqrt{1-z^2},\qquad D_0^*=d,\quad D_{j+1}^*=zd+h n_j .
$$
The directions are smooth, unit, periodic, and \((1/3)D_0^*+(2/9)\sum_jD_{j+1}^*=rd\). The plane triangle therefore follows the true local deficit \(1-r\). It uses three near-forward directions when the connector is nearly taut.

Prescribe the endpoint increasing-\(s\) velocities \(A,B\) and accelerations \(C_0,C_1\) from the actual endpoint surfaces. In arclength coordinates \(|A|=|B|=1,\ A\cdot C_0=B\cdot C_1=0\). At the outer hard boundary the original meridian is flat to second order; at the inner boundary use the genuine continued Enneper meridian. At a cut use the R884 frame and \(F_{ss}=b_{ss}N\). Let \(H=e_\phi\) and let \(h_5(t)=t^3(10-15t+6t^2)\). A transition between unit directions \(V,W\) is the normalization of \((1-h_5(t))V+h_5(t)W\). True endpoint velocities on the disk have \(|A\cdot H|\le T^2/(1+T^2)\) at the inner end and \(B\cdot H=0\) at the outer. The cone velocities satisfy \(|F_s\cdot H|\le .164+.042\). The projection used for \(n\) already excludes \(d=\pm H\). Consecutive ring directions have dot product at least \(-1/2\), and \(d\cdot D_{j+1}^*=z>-1/2\). Every transition below is defined on its whole closed parameter interval.

Allocate total fraction \(\varepsilon=(1-r)/16\) of \(L\) in ten arcs of equal length \(l=L\varepsilon/10\). In order, use the start curvature arc returning to \(A\), transitions \(A\to H\to d\), then \(d\to D_1^*\to D_2^*\to D_3^*\to d\), followed by \(d\to H\to B\) and the end curvature arc. The first arc has unit tangent
$$
 \widehat{A+l\,t(1-t)^4C_0},\quad 0\le t\le1
$$
where the hat normalizes its vector. The last is the reverse in \(t\) of \(\widehat{B-l\,t(1-t)^4 C_1}\). Thus the physical derivatives of velocity at the true endpoints are exactly \(C_0,C_1\), and at the internal ends of these arcs they vanish. Constant-velocity dwell pieces can be placed after reaching each \(D_i^*\). Put \(E=l\sum_{\rm arcs}\int_0^1 V(t)\,dt\), and \(p=(P_1-P_0-E)/[(1-\varepsilon)L]\). The four dwell fractions within the remaining length are
$$
 u_0={p\cdot d-z\over1-z},\qquad
 u_{j+1}={1-u_0\over3}+{2p\cdot n_j\over3h}.
$$
They sum to one and give \(\sum_i u_iD_i^*=p\) by the planar three-direction tight-frame identity. Since \(|p-rd|\le 2\varepsilon/(1-\varepsilon)\le (2/15)(1-r)\),
$$
 |u_0-1/3|\le 4/45,\qquad
 |u_{j+1}-2/9|\le4/135+{4(1-r)\over45h}
 \le4/135+{8\over45\sqrt3}<.133 .
$$
Here \(h^2=(3/2)(1-r)(1+z)\ge(3/4)(1-r)\). In particular every dwell has positive length, uniformly in both labels; no branch is discarded at one angle. Integrating this one prescribed unit tangent with these dwell lengths, starting at \(P_0\), ends at \(P_1\) exactly. The integral is the actual integral of the normalized transitions; the formula does not replace it by a polynomial quadrature identity. Other positive allocations or smoother seed paths with the same directions can be used if the four actual dwell fractions remain positive. The guaranteed small allocation is an existence seed, with no favorable curvature bound on the transition arcs.

## 3. The two remaining forms and complete attachment traces

The angular and phase dependence of every arc, its duration and its integral is smooth. At a moving interface neighboring tangent paths have the same value and the same zero internal derivative. Therefore their integrated position agrees to second order, including angular and mixed derivatives in the fixed material coordinate. This also follows by differentiating the position and tangent identities on the moving interface and using the equality of the two \(s\) derivatives of the tangent there. At a hard end or a cone cut the positions and \(s\)-velocities agree as functions of the entire original marked angle, so their first and second angular traces and their mixed trace agree. The curvature arcs give the remaining \(ss\) trace. The result is one global periodic \(C^2\) Cartesian position on the original active annulus and its original hard caps, with \(F_s\cdot F_s=1\) exactly. The full cone strip still satisfies all three original metric equations. The two shoulder fields owe \(F_s\cdot F_\phi=0,\ |F_\phi|^2=D(s)^2\) at each ordinary material point. Replacing \(s\) by the true positive material clock also replaces the two radial derivatives by \(mF_s\) and \(m^2F_{ss}+m_tF_s\).

This is a new spatial input on the fixed R877 active material and the R893 static metric. It neither establishes an immersion everywhere nor supplies reach, a held whole-image distance, Euclidean-aligned noncongruence, or success of a frozen entire family. Its shoulder curvature, registration and all self and mixed pairs must be measured on this same complete world. Every finite integral approximation needs its endpoint, radial-speed, six-trace and differentiated residual read against the integrated world. The separate R884 and R893 records continue to refer to their own full-width constructions.

## 4. Polynomial world curves and their physical arclength inverse

The following second realization of the ten transition arcs eliminates quadrature from both endpoint equations. It uses the same four directions and actual endpoint data. For a unit base vector \(V\), put
$$
 Q(t)=(q(t),u(t)),\qquad
 B=(q^2-|u|^2)V+2u(u\cdot V)+2q(u\times V),\qquad p=q^2+|u|^2 .
$$
Quaternion multiplication gives \(|B|=p\). If \(p>0\) on \([0,1]\), set \(P=\int_0^1p\). The physical position increment and physical arclength of this arc of prescribed length \(l\) are the exact primitives \(l\int_0^tB/P\) and \(l\int_0^tp/P\). Their ratio of derivatives is a unit vector. The second primitive is strictly increasing, and its inverse gives the actual Cartesian position at a fixed material arclength, including the derivatives of that inverse. Each rotated marked end, and every variable duration, is in the same material chart.

For a transition \(V\to W\) let \(D=\sqrt{2(1+V\cdot W)}\) and \(Q_1=((1+V\cdot W)/D,(V\times W)/D)\). The complete family includes
$$
 Q=(1-h_5)(1,0)+h_5 Q_1+(0,64t^3(1-t)^3b).
$$
The real scalar stays strictly positive for every \(t\). The actual Cartesian three-vector \(b\) is independent on each transition and may be a smooth periodic function of the original angle and phase. It changes the physical turn while preserving both tangents and their zero arclength derivatives at the joins. The initial curvature arc uses \(Q=(1,k\,t(1-t)^4(A\times C_0))\), with the unique \(k>0\) solving
$$
 2k(1+k^2|C_0|^2/495)=l .
$$
Indeed the integral of \(t^2(1-t)^8\) is \(1/495\). Initial derivative in arclength of \(B/p\) is \(2kPC_0/l=C_0\). Reverse the polynomial parameter and the sign of \(k\) for the final \(B,C_1\) data. At all internal joins the arclength derivative of the tangent vanishes. All these vector and scalar integrands are polynomials. Multiplication in the Bernstein basis and coefficient summation give their primitives, including their complete endpoint differences. The guaranteed allocation of §2 uses only unit speed and the true arc endpoints, so its positivity proof applies without change to these different paths, even at nonzero \(b\). Ten independent positive arc lengths may also be tried. Require their sum below \(L\), recompute the actual ten three-dimensional displacements, and admit a trial only if each of the four newly solved dwell lengths is positive. This also permits long transitions.

The finite implementation uses a polynomial of degree at most twelve for every integrand, its integral of degree at most thirteen, and the same arclength primitive in the inverse and in the differentiated operator. It records the actual vector endpoint residual, speed and endpoint-acceleration projection corrections, inverse residual and bracket, all positive dwell margins and raw material coefficients. With rectangular material jets the function supplies \(F,F_s,F_\phi,F_{ss},F_{s\phi},F_{\phi\phi}\) and one shape derivative of each in the same evaluation. A continuous exact assertion concerns the analytic inputs above; stored binary endpoint and orthonormal-frame errors retain their own debits. Nothing in the displacement equation controls the two unpaid shoulder Gram entries.

## 5. A thickness obstruction for the short-turn initialization

There is a quantitative reason to pay for changes of the ten transition lengths. In either shoulder of §2 write \(t=1-r>.011\). Both shoulder lengths \(L\) are below 2 since the whole active meridian has length less than 1.95 by R893 §3. The diameter at phase zero is at least 2.04 since the fixed outer circle is present at that phase. A successful reach bound would therefore supply rolling radius \(\tau\ge .0612\) at every phase. These bounds use only fixed geometric data. 

Consider the turn from \(D_1^*\) to \(D_2^*\) and its two adjacent straight dwells. In the default equal allocation this turn has length \(l=Lt/160\). Each of these dwells has length exceeding \(l\), by the lower bounds in §2. Take the point one \(l\) before the turn and the point one \(l\) after it. They have the same material angle, and their meridional labels differ by \(3l\). Their Euclidean separation \(c\) obeys
$$
 c\le l(1+|D_1^*+D_2^*|)
    =l(1+2\sqrt{1-3h^2/4})
    \le 3l(1-h^2/4)
    \le 3l(1-3t/16).
$$
Only the length of the actual intervening unit-speed arc enters this calculation. In particular the result covers all the quaternion bows of §4 as long as this allocation, the dwell directions and the two adjacent straight subintervals are retained.

Extend the meridional coordinate \(s\) constantly across each of the two components beyond the active annulus, using its own corresponding end value. This continuous function is 1-Lipschitz for the target intrinsic distance: its derivative has norm one on the active annulus and zero on the two closures. If \(\eta<1\) is the global relative Gram error in operator norm, every path on an embedded whole candidate pays at least \(\sqrt{1-\eta}\,3l\) in true image length between these endpoints. Paths leaving the shoulder or crossing a cap satisfy the same lower bound.

For completeness, a closed embedded \(C^2\) surface of reach at least \(\tau\) joins any two of its points at chord distance \(c<2\tau\) by a surface path of length at most \(c/\sqrt{1-c^2/(4\tau^2)}\). Project their entire straight chord onto the surface. At the chord point \(z=(1-u)p+uq\), its nearest point \(x\) has distance \(d\le c\min(u,1-u)<\tau\). For \(d>0\) put \(n=(z-x)/d\). Both ends lie outside the open tangent ball of center \(x+\tau n\). Taking the weighted mean of their squared distances to this center gives
$$
 (\tau-d)^2+u(1-u)c^2\ge\tau^2.
$$
Both normal signs have curvature bounded by \(1/\tau\), by the corresponding tangent balls. In a local normal parameterization, the tangential part of the projection derivative is the inverse of \(I-dS\), with \(S\) the shape operator with the matching orientation. Its norm is at most \(\tau/(\tau-d)\). The same bound holds on the surface at \(d=0\). The projected chord is the required path by integration. Tangent balls at the limiting radius can equivalently be obtained by increasing radii smaller than \(\tau\).

Here \(c/(2\tau)\le3Lt/(320\tau)<.307t\). Convexity on \([0,1]\) of \(y\mapsto(1-.307^2 y)^{-1/2}\) and its endpoint value below \(1.052\) give
$$
 \sqrt{1-\eta}\le (1-3t/16)(1+.052t^2)
 \le 1-.135t,\qquad
 \eta>1-(1-.135\cdot .011)^2>.00296 .
$$
Thus a numerical seed retaining this short turn on even one exact shoulder cannot meet both uniform near-isometry at \(10^{-6}\) and the required thickness. This is a whole-surface necessary condition for the indicated Cartesian world. For variable lengths a direct test substitutes the actual turn length and its two adjacent dwell lengths. If two equal straight sublengths \(d>0\) fit around a turn of length \(l'\), the meridional span is \(2d+l'\), and the chord is bounded by \(l'+d|D_1^*+D_2^*|\). The projected-chord inequality applies when this bound is below \(2\tau\). General long rounded connectors, changed dwell directions or a blend with a distinct parent field require their own actual data. A finite realization with endpoint or arclength residuals must debit those errors before applying the test.

## 6. A freely rounded connector with one positive length root on the whole circle

A second endpoint solver avoids all intervening straight dwells. At the same actual hard and cone data use a degree-five Bézier curve \(V\) with successive control points
$$
 P_0,\quad P_0+\delta A/5,\quad P_0+2\delta A/5+\delta^2 C_0/20,\quad
 P_1-2\delta B/5+\delta^2 C_1/20,\quad P_1-\delta B/5,\quad P_1 .
$$
Here \(A,B\) are the prescribed unit velocities and \(C_0,C_1\) their perpendicular arclength derivatives. In the auxiliary parameter \(x\in[0,1]\) the first end derivatives are \(\delta A,\delta B\), and the second derivatives are \(\delta^2 C_0,\delta^2 C_1\). For \(g=L-|P_1-P_0|>0\), one everywhere smooth positive choice is
$$
 \delta=\frac{g}{8(1+L[\,1+|C_0|^2+|C_1|^2\,])}.
$$
The control polygon inequality gives
$$
 \mathcal L(V)\le |P_1-P_0|+\tfrac85\delta+
                 \tfrac1{10}\delta^2(|C_0|+|C_1|)<|P_1-P_0|+.22g.
$$
Indeed \(|C_0|+|C_1|\le 1+|C_0|^2+|C_1|^2\) and \(\delta (|C_0|+|C_1|)\le1/8\). The same baseline inequality can be tested directly for larger, independently chosen \(\delta_0,\delta_1\), their own tangential accelerations and additional endpoint-flat Bernstein waves in the position. None of the four old dwell directions is prescribed on this branch.

Use the genuine periodic unit \(n\perp d\) of §2 and \(w(x)=64x^3(1-x)^3\). For \(\lambda\ge0\) set \(Y=V+\lambda w n\). It has the same end two-jets. Its length \(f(\lambda)=\int_0^1|V'+\lambda w'n|\,dx\) is continuous and convex by the triangle inequality. With \(v=V(1/2)\), the half-curve polygon gives
$$
 f(\lambda)\ge2\lambda-|v-P_0|-|v-P_1|.
$$
Consequently this fiber has precisely one positive length root \(f(\lambda)=L\). For strict uniqueness, the secant slope at any such root from \(\lambda=0\) is at least \((L-f(0))/\lambda>0\), and convexity propagates the positive slope to the right. This proof applies to every true material angle, phase and \(|\gamma|\le .15\); the original strict endpoint slack is uniform. An antipodal bow can be taken by replacing \(n\) by \(-n\). Interpolation through arbitrary directions is allowed as long as the chosen \(n\) stays unit and periodic. One can also use two different positive endpoint rates. These choices change the Cartesian image while leaving both complete hard traces available.

Where the speed is positive throughout the selected curve, \(f\) is differentiable and
$$
 f_\lambda=\int_0^1 \widehat {Y'}\cdot w'n\,dx>0,\qquad
 \partial_i\lambda=-{\int_0^1\widehat {Y'}\cdot (\partial_iY')|_\lambda\,dx-\partial_i L\over f_\lambda}.
$$
The implicit-function theorem then gives all differentiated roots on that open family. Invert the positive integral \(s=\int_0^x |Y'|\,d\xi\) on \([0,L]\), and differentiate the same relation at the fixed original angle. The resulting unit-speed Cartesian curve has the specified two end arclength jets; its full periodic angular and mixed joins follow as in §3. If a world has zero speed, the length root still exists, but using this inverse to provide a regular immersion is unjustified. Finite controls give a direct verification: on each subdivided derivative Bézier cell choose a unit direction and check that its dot product with every derivative control is positive. Every regular polynomial path passes after sufficient subdivision, by continuity and convergence of restricted control polygons. The test must cover the entire angular range to establish a continuous all-label claim. Single-angle or finite-grid tests have only their stated scope.

Length itself has computable upper and lower enclosures from the control polygon and endpoint chord on each subcell. For finite variations record the chosen root bracket, total length enclosure, lower speed, inverse residual and actual Cartesian six-jet; the mesh must still read both tangential Gram equations and all ordered shell pairs. The default short-turn obstruction of §5 uses two exact nontrivial straight sections adjoining one short turn. It does not transfer to this polynomial branch solely by the two endpoint data. Nor does a unique length root by itself establish suitable curvature, thickness or a common whole-shell metric.

## 7. Directed integrals of the same prescribed material

The earlier R877 interval sums enclose one material law. Their width matters when comparing its Gram matrix to an error of \(10^{-6}\). For example, the archived bounds for the cone length differ by
\[
 (343340613252013416817626841-341647512238310358812083631)2^{-88}.
\]
An interval norm using those bounds can remain large even for an accurate spatial input. The same true material admits the following more precise evaluation.

Set \(T=3/4,\ s(x)=x+x^3/3-T-T^3/3\), where \(x\in[T,1]\). Write \(E=1\) until \(s=1/25\), followed by \(E=1-2S_5((s-1/25)/(6/25))\) through \(s_*=7/25\). The two integrals \(J_j=\int_0^s u^j A(u)\,du\) have rational integrands in \(x\):
\[
 {4x\,s(x)^j E(s(x))\over(1+x^2)^2},\qquad j=0,1.
\]
The radius and speed derivative are \(R(s)=R_0+U_0s+sJ_0-J_1,\ U(s)=U_0+J_0\). Use the same two expressions from each side of the transition. For the remainder of polynomial division let the numerator be \(r_0+r_1x+r_2x^2+r_3x^3\). Its primitive after division is
\[
 (a+c/2)\arctan x+(b/2)\log(1+x^2)+{cx-d\over2(1+x^2)},
 \quad (a,b,c,d)=(r_2,r_3,r_0-r_2,r_1-r_3)
\]
in addition to the integrated polynomial quotient. The arguments for the arctangent and half-logarithm series reduce to \((x-1)/(x+1)\) and \(x^2/(2+x^2)\), respectively. The constant \(\pi/4\) cancels between two endpoints in the same piece. Both reduced arguments have magnitude at most \(1/3\). Bisect the monotone cubic 126 times. Midpoint antiderivative evaluation combines the signed 68-term sums, directed rational multiplication and the original numerator's coefficient norm times the endpoint halfwidth. This last bound follows from \(0\le x\le1\) and \((1+x^2)^2\ge1\). On every archived original cell the two new intervals for the slope and radius moment are intersected with that cell's previously paid values.

On the right set \(d=2/5,\ C=1/512,\ w=C^4/2\), and let \(\sigma\) be the exact ratio of the archived binary literals \(1.02\) and \(.22\). The inherited endpoint has \(R_+=1.02-\sigma C,\ U_+=(1+w^2)^{-1/2}\) with that same binary constant, and \(A_+=2wC^3/(\sigma(1+w^2)^2)\). These formulas also intersect the corresponding actual source intervals. The prescribed angle has Bernstein controls \((\theta_0,\theta_0,\theta_1-dp/3,\theta_1)\) with \(p=-A_+\sqrt{1+w^2}/w\). Use the centers of their directed intervals to obtain a rational cubic \(\Theta\) with uniform angular error no greater than their largest halfwidth \(e\). For \(m=\|\Theta\|_\infty<3\) (the maximum absolute control is a valid bound), substitute this cubic into the degree-38 Taylor polynomials of sine and cosine and integrate each resulting polynomial exactly. If the stored primitive coefficients are rounded to multiples of \(2^{-176}\), with coefficient error sum \(b\), then for \(0\le y\le1\) each signed integral from zero to \(y\), after multiplication by \(d\), has error at most
\[
 dy\left(e+{m^{39}\over39!}+b\right).
\]
The constant term of the true and stored primitives vanishes. Thus the coefficient rounding term carries the same factor \(y\). The cosine integrals intersect each original right-turn increment. The centered right radius is \(D_0=R_+-d\int_0^1\cos\theta\); the signed height uses the sine primitive with the original infinite collar remainder \(0\le Z_e+.61\le2\sigma C^4\), where the base height is the exact original binary literal. The left cubic integrates directly. These determine \(B,L,D_0\), the two cut coordinates, and the positive common clock on all five original cells. In the last infinite collar the true bound \(0\le W(\delta)\le8\delta^3\) controls the speed \(m_{\rm out}=(\sigma C/(1-t_c))\sqrt{1+W^2}\) while the radius is exactly affine.

The computation stores both material enclosures at each selected label, the refined intersection, and the two endpoint scores. The R893 map on each of its two charts still supplies the same actual positions and position variations. Even at zero new insertion, its relative Gram matrix and all its column rows are evaluated against the refined target. The R895 cone and shoulders use the same refined outgoing radius and height at both joins. The spatial degrees of freedom, four full material reads, two true signed perturbation tests, mixed contacts and whole closed-image comparisons remain part of the calculation. Resolving the target law at a label establishes the accuracy of that input; the spatial error and its variation over the full angular and radial domain still require their own bounds.
