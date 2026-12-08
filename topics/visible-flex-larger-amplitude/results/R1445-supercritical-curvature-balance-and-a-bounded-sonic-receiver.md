# R1445 — Supercritical curvature balance and a bounded negative-curvature receiver through sonic speed

Use the same unit time and center as R1438, so \(w_t=|F_t|^2/2=w_0+tz+t^2/2\) and \(\det_g\nabla^2 z=K(1-|dz|_g^2)\). The global balance statement below assumes a smooth closed oriented metric surface and smooth scalar z satisfying this Darboux identity. This regularity supplies Sard's theorem, regular-level Stokes and the compact submersion estimates. It is not asserted for every C² movie in the topic's completion class. The explicit local receiver itself is smooth on its stated domain. The local receiver is real Euclidean geometry. Its quadratic norm, curvature budget and layer weights are explicit. The individual patches are not claimed to form a closed sphere.

## What the complete northern donor demands

Put \(p=|dz|_g^2\). Wherever \(p>1\) use the positively oriented orthonormal frame \(e_1=\nabla z/\sqrt p,\ e_2=Je_1\), with \(\omega(V)=\langle\nabla_V e_1,e_2\rangle\). Directly \(d\omega=-K\,dA\) and \(dp\wedge\omega=2\det_g(\nabla^2 z)\,dA=2K(1-p)dA\). Hence \(d(\omega/\sqrt{p-1})=0\). For **each** component of the superlevel domain at any regular \(p_0>1\), Stokes yields \(\int_{\partial\Omega}\omega=0\), since \(1/\sqrt{p-1}\) is constant on its oriented boundary. A second Stokes gives \(\int_\Omega K\,dA=0\). This requires a whole closed domain with no unaccounted outer boundary. Summing components and using density of regular values and continuity of finite measures proves that the signed curvature measure has zero pushforward on the open line \(a=\sqrt{p-1}>0\), including possible atoms there. It expresses a balance of measures, not cancellation point by point. R1438 already derived a global weighted Gauss–Bonnet relation; the argument here also works before summing the individual regular components.

On the true positive disk of R1438 with \(M^2=4/3,\ C=8/9,\ P_c^2+Q_c^2=M^2\), write \(d=x^2+y^2,\ X=(1+d)/(1-d),\ Y=2(P_cx+Q_cy)/(M(1-d)),\ E=2(Q_c x-P_c y)/(M(1-d))\). Thus \(X^2-Y^2-E^2=1\), and \(K\,dA=4(1-d)^{-2}dxdy\) is precisely hyperbolic area. Put \(h=(X-\sqrt3 Y)/\sqrt2,\ Z=(\sqrt3 X-Y)/\sqrt2\); direct positive disk differentiation gives \(p=1+h^2\). With \(Z=\sqrt{1+h^2}\cosh\phi,\ E=\sqrt{1+h^2}\sinh\phi\), hyperbolic area is \(dh\,d\phi\). The complete material disk \(x^2+y^2\le r^2\) is \(X\le A=(1+r^2)/(1-r^2)\). Define
\[
 W(b)=2\,\operatorname{arcosh}\!\max\!\left(1,\frac{\sqrt2 A+b}{\sqrt{3(1+b^2)}}\right).
\]
The total positive curvature pushforward from that one disk alone is exactly \([W(a)+W(-a)]\,da\); any further positive curvature increases the demand. Its physical support relative to the chord center vanishes on the real \(h=0\) arc when that arc is present. The known physical donor still immerses regularly there. A global positive-support spherical projection cannot be used through that arc.

For R1440's previous negative fan one has \(a=\sqrt{x/(1-x)}\) and \(|K|\,dA=da\,dq\), directly from its rotational metric. At fixed \(x\), immersion into an embedded sheet restricts the available angular span to at most \(2\pi\sqrt{m_{\min}}\), since the actual planar circle repeats thereafter. For the r=.40209455 outer contact's fan this width is .77687745, against 2.02903970 near \(a=0\), 1.43896826 at .5, and 1.26946208 at 1. Moreover each fixed physical R1440 fan has unbounded angular principal curvature as \(x\downarrow0\). A finite union of bounded-curvature cutoffs of these fans and flat receiver patches cannot supply the northern disk's nonzero limiting density at zero.

More generally let \(K\,dA\) be smooth on the compact candidate. If every point of the negative-curvature closure on \(p=1\) is a regular point of \(p\), finitely many submersion charts imply \(\int_{1<p<1+\epsilon}|K_-|dA=O(\epsilon)\). The disk with \(W(0)>0\) contributes a positive quantity asymptotic to \(2W(0)\sqrt\epsilon\). The two orders contradict the exact superlevel balance. Thus there must be a point in that closure with \(p=1,\ dp=0\). The curvature at that limiting point itself can be zero. The planar extrusion's change of speed carries zero intrinsic curvature.

## A helical Euclidean receiver

Bour's local isometry of helicoidal surfaces is classical; the choice below is adapted to the **same squared-radius chord**, with negative intrinsic curvature across a quadratic sonic fold. A modern primary source for the helicoidal isometry construction is R. Caddeo, I. I. Onnis and P. Piu, [“Bour's theorem and helicoidal surfaces with constant mean curvature in the Bianchi–Cartan–Vranceanu spaces”](https://doi.org/10.1007/s10231-021-01143-0), Annali di Matematica Pura ed Applicata 201 (2022), 913–932, §3 Theorem 2 and Remark 1 (Euclidean specialization). The formula and its adaptation to this chord are verified directly below.

Fix \(B>\max_{t\in[0,1]}|t-T|,\ s>0,\ q\in\mathbb R\). Write \(r=\sqrt{B^2+s^2},\ \lambda=(t-T)/B,\ L=\sqrt{1-\lambda^2}\), and set
\[
 \phi=\frac{q-\lambda\log(s/(r+B))}{L},\qquad
 F_t=(Ls\cos\phi,Ls\sin\phi,Bq+\lambda r).
\]
Here \(q\) is an actual material coordinate. The frequently used extra factor \(k\) in \(r^2=R^2+k^2s^2\) is removed by \(B=R/k,\ q_{\rm here}=kq_{\rm old}\), and gives no physical savings. All times embed the whole open half-plane: the horizontal radius determines \(s\), then the height determines \(q\). This does not provide a lower bound on the reach of an eventual closed completion. If \(E=(\cos\phi,\sin\phi,0)\), \(J E=(-\sin\phi,\cos\phi,0)\), take \(T_q=(sJE+Be_3)/r,\ V=(-BJE+se_3)/r\). Differentiation (using \(\partial_s\log(s/(r+B))=B/(sr)\)) gives
\[
 F_s=L E+\lambda V,\quad F_q=rT_q,\quad N=LV-\lambda E.
\]
Thus \(I=ds^2+r^2dq^2\) throughout; \(F\cdot N=LBsq/r\). The shape matrix for the convention \(II_{ij}=F_{ij}\cdot N\) in this orthonormal frame is
\[
 S_t=\frac1{L r^2}\begin{pmatrix}\lambda B^2/s&-B\\-B&\lambda s\end{pmatrix},
\quad K=-B^2/r^4,\quad \operatorname{tr}S_t=\lambda/(Ls).
\]
The \(ss\) entry follows either directly or by the Gauss determinant when \(\lambda\ne0\), and then by continuity at \(\lambda=0\). Its largest absolute eigenvalue is \(|\lambda|/(2Ls)+\sqrt{\lambda^2/(4L^2s^2)+B^2/r^4}\).

The actual squared norm is \(s^2+B^2q^2+2(t-T)rq+(t-T)^2\); in particular \(z=rq-T,\ 2W=s^2(1-q^2)\), and \(p=1+(sq/r)^2\). On the entire physical meridian \(q=0\) the metric is regular, \(p=1,\ dp=0,\ K<0\). The support changes sign on it for every time. On each side of that meridian \(|K|\,dA=da\,B^2\,ds/[s(B^2+s^2)]=da\,d\log(s/r)\). Thus a real signed interval in \(q\) about zero supplies **twice** the logarithmic length in \(s/r\) per unit \(a\), as long as both points \(q=\pm ar/s\) belong to the specified material domain.

For example take \(B=1,\ T=1/2,\ s\in[1/4,1],\ |q|\le.35\). Every \(0<a\le.05\) has both branches for the whole \(s\) range. This contributes constant density \(\log(17/2)\), while the complete northern disk at radii \(.398\le r\le.403\) requires less there. Indeed both arcosh arguments exceed one for this interval. Concavity of arcosh and the denominator \(\sqrt{1+a^2}\ge1\) give \(W(a)+W(-a)\le4\operatorname{arcosh}(\sqrt{2/3}A)\). The latter is below \(\log(17/2)\): set \(y^2=(2/3)[(1+.403^2)/(1-.403^2)]^2\) and compare the rationals \(8y^4-8y^2+1<(17/2+2/17)/2\). The exact largest curvature on the rectangle is \(2/\sqrt3+\sqrt{4/3+256/289}<2.645\), directly by monotonicity. This comparison gives a physical donor capacity; combining two disjoint pieces still requires a genuine common-g spatial attachment.

The heights prevent a free high-speed extension. At a chosen \(a\) the two signs of \(q\) at the same \(s\) differ in actual axial height by \(2B a r/s\). The one-sided chord height is \(z+T=\pm a(B^2+s^2)/s\), whose modulus is at least \(2B a\). In particular covering the upper northern range \(a\simeq2.15\) with both signs of a single \(B=1\) receiver requires an initial diameter greater than 4.3. Increasing the low-speed density by pushing \(s\) to zero increases curvature and the axial extent at every fixed positive \(a\).

## Contact coordinates and finite budgets

For the complete northern radius \(r=.4\) and chosen small positive \(a\), fix the projection of \((x,y)\) on \((P_c,Q_c)/M\) to be \((1+r^2-\sqrt2(1-r^2)a)/(3M)\), choose either perpendicular sign, then vary the angle \(\gamma\) of the center frame. The positive roots \(S_+,T_+\) give \(B=(T_+-S_+)/2,\ T=(T_++S_+)/2\) so the two chord support roots of the Bour solution coincide. The identity \(2W=s^2(1-q^2)\) implies \(s^2=(2W_++a^2 B^2)/(1-a^2)\). Finally \(q=ar/s\) here with \(r=\sqrt{B^2+s^2}\) on the negative side; solve the single remaining height equation \(z_++T=q\sqrt{B^2+s^2}\). At \(a>0\) these equalities match the regular Lorentz diagonal state up to the allowed orientation of the spacelike transverse axis. They do not match the two different Gauss curvatures and do not prove an open collar. For reference one flat null chart on this donor is
\[
 U=r,\quad V=r+B\log(s/(r+B))-r q^2,\qquad g-dz^2=dU\,dV.
\]
Its Jacobian vanishes at \(q=0\) where the actual physical formula remains regular. The signed roots \(S,T\) are constant throughout this helical donor.

The source solves the contact equation at \(a=0,.005,.02,.05,.1\) with 160 angular intervals and 50 bisections, both perpendicular signs. Each has four reported roots per sign. At .1 one finite state is \(\gamma=.8860038856506072,\ (x,y)=(.39974393363,-.01431039912),\ B=.79188613308,\ T=.34953670440,\ s=.82224944012,\ q=.13883477102\). Its single scalar residual is below \(6\times10^{-17}\). At zero the corresponding limiting gauge is .9407260214032438 with \(s=.77649752665\). These are actual contact diagnostics, distinct from the \(B=1\) capacity rectangle. At the symmetric northeast interior point \(x=y=(\sqrt3-\sqrt2)/\sqrt2\) with \(P_c=Q_c=\sqrt{2/3}\), \(a=0,\ z=-1/2\) and \(T=1/2\); here \(s=|F_{1/2}|\simeq.75232293\). A disk boundary indented between the four marked axes could retain those marks but must be priced as its own material domain.

The three full physical audits at 32x64x9, 64x128x9 and 96x192x9 (radial and angular subdivisions, time samples) all returned sampled \(C=2.644380531573179\). Maximum three Gram differences were \(4.44,4.44,5.56\) in units of \(10^{-16}\); squared chord differences \(4.44,4.44,6.67\) in those units. Signed support and determinant differences were all below \(4.5\times10^{-16}\). Independent centered differences of the actual position and normal at spacing \(2\times10^{-5}\) gave maximum \(4.123\times10^{-9}\) in the measured unit tangents and II entries. The script emits the complete five contact searches, eleven density samples, and all three budgets from literal inputs, without any input run arrays.

## Independent root review and exact capacity certificate

The root agent independently derived the two connection-form identities, regular-superlevel Stokes argument, signed-measure extension, compact regular-level mass estimate, all three physical frame derivatives, the squared-radius law, shape matrix and the two-sided density. The classical helicoidal isometry is attributed above; neither its classical existence nor the already registered R1438 relation is represented as newly discovered.

For the capacity rectangle, \(q^2=a^2(1+s^{-2})\le17/400<49/400=(.35)^2\) throughout \(0<a\le1/20,\ 1/4\le s\le1\), so both signs really belong to this one domain. Integrating the two signed branches gives exactly \(\log(17/2)\).

All strict comparisons used in the capacity proof have an integer certificate. Let \(A_-=(1+(.398)^2)/(1-(.398)^2)\). The rational bounds \(707/500<\sqrt2\) and \(\sqrt{3(1+(1/20)^2)}<347/200\) give
\[
 (707/500)A_- -1/20-347/200
 =13573439600/84159600000>0.
\]
Thus both arcosh arguments are greater than one on the entire comparison interval. With \(y^2=2(1162409)^2/[3(837591)^2]\),
\[
 \frac{293}{68}-(8y^4-8y^2+1)
 =\frac{117975550249577010755403593}
 {301216966685225926982076132}>0.
\]
Since \(293/68=\cosh(\log(17/2))\), this proves the strict capacity inequality by monotonicity of cosh, without a floating point comparison.

For curvature, \(3(1154701)^2-4(10^6)^2=3198203>0\) and \(867(1489681)^2-1924(10^6)^2=2600686787>0\). They give
\[
 2/\sqrt3+\sqrt{1924/867}
 <(1154701+1489681)/10^6=2.644382<2.645.
\]
The monotonicity proof in the stated \(s,\lambda\) rectangle identifies its exact maximum before this rational bound is used.

The root executed the unchanged full \(\mathtt{run()}\) from the original pure source pack \(\mathtt{44fab49abd66fa23d0f6d10e3f752ded3bd8f103}\), not a reduced substitute. All three spatial/time grids, all five two-sign 160-interval/50-bisection contact searches and all eleven original density samples returned. The source is [sonic_helical_chord_receiver.js](../computations/reverse_6b811939/sonic_helical_chord_receiver.js), 3516 UTF-8 bytes. The following compact receipt accounts for every original search/grid; all numerical columns are diagnostics, while the inequalities above are analytic.

| radial subdivisions | angular subdivisions | time samples | Gram max | norm-law max | shape determinant max | support max | fold max | curvature max | independent finite differences |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 64 | 9 | 4.440892098500626e-16 | 4.440892098500626e-16 | 3.3306690738754696e-16 | 2.220446049250313e-16 | 1.1102230246251565e-16 | 2.644380531573179 | 4.122921115623512e-9 |
| 64 | 128 | 9 | 4.440892098500626e-16 | 4.440892098500626e-16 | 4.440892098500626e-16 | 2.220446049250313e-16 | 1.1102230246251565e-16 | 2.644380531573179 | 4.122921115623512e-9 |
| 96 | 192 | 9 | 5.551115123125783e-16 | 6.661338147750939e-16 | 3.3306690738754696e-16 | 3.3306690738754696e-16 | 1.1102230246251565e-16 | 2.644380531573179 | 4.122921115623512e-9 |

| fixed a | perpendicular sign | returned roots | maximum absolute contact residual |
|---:|:---:|---:|---:|
| 0 | plus | 4 | 1.1657341758564144e-15 |
| 0 | minus | 4 | 6.661338147750939e-16 |
| 0.005 | plus | 4 | 1.0842021724855044e-15 |
| 0.005 | minus | 4 | 1.078998002057574e-15 |
| 0.02 | plus | 4 | 7.28583859910259e-16 |
| 0.02 | minus | 4 | 1.394717674685353e-15 |
| 0.05 | plus | 4 | 1.0685896612017132e-15 |
| 0.05 | minus | 4 | 1.1379786002407855e-15 |
| 0.1 | plus | 4 | 6.38378239159465e-16 |
| 0.1 | minus | 4 | 1.0824674490095276e-15 |

All eleven original density values matched the previously reported diagnostics. The largest contact residual over the full forty returned roots was \(1.394717674685353\times10^{-15}\). This was an ordinary V8 execution of the actual source, not a native-run assertion. A numerical contact root still supplies no open attachment. Global common-g closure, a continuous initial diameter upper bound, all-time reach, material displacement and image noncongruence for one closed family remain unpaid.

