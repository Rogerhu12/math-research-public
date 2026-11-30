# R1147. Ten travelling bends spend meridional arclength already present in one thick closed sphere

This is a different fixed material sphere from R1145. Each moving front connects two very shallow *already inclined* parts of the same material meridian. The two slopes have opposite axial velocities but almost the same radial velocity. Radial displacements are consequently confined to the small integral of a single transition, whereas the axial displacements of ten distinct channels add. A horizontal affine deformation is applied once to the whole family, giving a genuinely angle-dependent physical metric in the stated material coordinates. The family has a fixed open grip, positive quotient shape change and a whole-image held displacement exceeding .25. Its full relative Gram norm against its actual initial field is below \(8.1\,10^{-5}\) throughout the entire phase interval. The normal tube, including its different, closely spaced channels, is controlled on both sides.

The error is a real continuum error; it does not go to zero by just sampling this comparison more finely. A direct lower bound is given below. Its small size, the absence of a built-in reversal on an originally positive Gaussian component and the exact meridional arclength give a new input for physical, nonaxisymmetric correction. Neither a correction to \(10^{-6}\) nor convergence to an exact flex has been established.

## 1. Fixed sections, true clocks and all ten whole material intervals

Take \(N=10,\ A=.125,\ S=.258,\ a=.055,\ \delta=10^{-7},\ R_c=.038,\ \eta=10^{-8},\ R_h=.052,\ d_s=.0004\). Here \(S\) is the *arclength* of each swept channel; \(A\) is its inner radial endpoint. Set \(P(v)=10v^3-15v^4+6v^5\) on \([0,1]\), continued by 0 and 1. Its derivative on that interval is \(30v^2(1-v)^2\), at most 1.875. The weak nonconstant background \(b(l)=2P(l/S)-1\) is odd about \(S/2\) and \(b'>0\) on \(0<l<S\); it has vanishing first and second jets at the ends apart from its value.

Let \(\Theta_0(x)=\max(-a,\min(a,x/R_c))\). Convolve with the nonnegative, even, unit-integral kernel \((15/16)(1-y^2)^2\) for \(|y|\le1\), zero otherwise, scaled to \([-\eta,\eta]\). Denote the result by \(\Theta\). It is odd, nondecreasing, of slope at most \(1/R_c\), and equals the inclined constant on each side of \(|x|\le w=aR_c+\eta<.002091\). For \(0\le t\le\pi/2\) take the one true clock
\[
 c(t)=(S-.003)-.252(2t/\pi),\qquad
 \alpha_t(l)=\Theta(l-c(t))+\delta b(l),\quad 0\le l\le S .           \tag{1}
\]
Its two terminal values are \(-a-\delta,+a+\delta\), with zero derivatives through order two at both endpoints. Throughout the open channel \(\partial_l\alpha_t>0\). At each fixed \(l\), \(\alpha_t(l)\) is nondecreasing in phase. For odd channels, including the first, use the planar meridional unit tangent \((\cos\alpha_t(l),\sin\alpha_t(l))\) in horizontal radius and vertical height. For even channels use \((-\cos\alpha_t(S-l),\sin\alpha_t(S-l))\). Define
\[
       B_t=A+\int_0^S\cos\alpha_t(v)\,dv,\qquad
       D_t=\int_0^S\sin\alpha_t(v)\,dv .                              \tag{2}
\]
Both angular clocks and their reversed counterparts use (2). Odd channels go from \(A\) to \(B_t\), even channels go from \(B_t\) straight back to \(A\). Each rises by the same signed \(D_t\). In particular there is no accumulation of radial endpoint error over the ten channels.

There are nine genuine U-turns between them. At an outer turn put \(\sigma=+1,\ \psi_0=a+\delta\); on an inner turn put \(\sigma=-1,\ \psi_0=-a-\delta\). On \(0\le v\le1\) use
\[
  \psi(v)=\psi_0+(\pi-2\psi_0)P(v),\qquad
  (dr,dz)=(\sigma\cos\psi,\sin\psi)\,[d_s\,dv+R_h\,d\psi].           \tag{3}
\]
The angular turning rate in physical arclength is at most \(1/R_h\), with zero first rate and zero derivative of rate at the ends. The latter uses \(P'(0)=P''(0)=P'(1)=P''(1)=0\). Symmetry gives exactly zero net radial displacement and axial increment
\[
 J_i=2R_h\cos(a+\delta)+d_s\int_0^1\sin\psi(v)\,dv,\qquad
                         .1038<J_i<.1044 .                            \tag{4}
\]
Indeed the integrand on the more-than-semicircular inner turn is bounded below by \(-\sin(a+\delta)\); the upper bound 1 applies on either. Each start, tangent, curvature and end in (3) belongs to the same physical material gluing. Outer turns may translate radially by \(B_t-B_0\); they are not replaced by a different profile.

Close the two remaining \(r=A\) ends by disks of revolution. Write \(q=.0041,\ \omega=a+\delta\). On the lower cap take \(z_r=-\tan\omega\,P((r-A+q)/q)\), choosing the additive constant to put its edge at \(z=0\), the start height of channel one. On the upper cap take the positive sign and put its edge at the actual end height of channel ten. Thus in the oriented meridian the two edge tangents are respectively \((\cos\omega,-\sin\omega)\), \((-\cos\omega,-\sin\omega)\). The physical meridional curvature vanishes at each join. The two polar disks are flat on \(r<A-q\) except for a small downward lower mark and upward upper mark of height \(10^{-8}(1-r^2/R_m^2)_+^3\) in magnitude, with \(R_m=.012\) below and .018 above. Their centers and edge circles move rigidly with their respective caps. A cap's vertical excursion from its edge is less than .00024. These formulas include regular polar Cartesian graph charts.

Revolve the oriented meridian about the vertical axis, using the same material \(\phi\bmod 2\pi\) throughout. Before the later affine map the position is \((r\cos\phi,r\sin\phi,z)\). Each face uses its true meridional arclength if comparing longitudinal jets across its edge; (3) has speed \(d_s+R_h\psi'>0\), the caps can equivalently be put in graph-radius charts. The interval lengths in true arclength are independent of phase even on the turns and translated caps. The piecewise common arclength material coordinate and both regular polar charts therefore specify one fixed closed sphere. The joins have the same position, tangent and curvature, and the mixed and angular derivatives follow by revolution. They in fact have continuous third meridional derivative at the channel/turn joins: the curvature derivative on (3) is zero at the ends and (1) has \(\alpha_t''=0\) there. The planar cap-edge slope has its first two derivatives zero there as well. The two small circular mark edges are \(C^2\), with the normal third derivative jumping. Convolution in (1) and the fixed collars at both ends make the entire phase path continuous in \(C^2\).

## 2. All relative metric entries on one fixed nonaxisymmetric input

To bound the radial coordinate notice the variation identity \(\sin a-a\cos a=\int_0^a x\sin x\,dx\le a^3/3\). For the unclipped linear transition between its constant ends,
\[
  \int_{\mathbb R}(\cos\Theta_0(x)-\cos a)\,dx
         =2R_c(\sin a-a\cos a).
\]
The smoothed transition has a nonnegative integrand as well. Since the original angle has total variation \(2a\), the convolution changes it in \(L^1(\mathbb R)\) by at most \(2a\eta\); the Lipschitz constant of cosine on this angle interval is \(\sin a\). Consequently the integral of the smoothed nonnegative radial surplus is at most
\[
              (2/3)R_c a^3+2a\eta\sin a .
\]
For \(\delta=0\) the radial difference of any two corresponding partial integrals at two phases is no larger than this one total surplus. This applies to terminal *tail* integrals as well as initial partial integrals; the inward radius at its mark is \(A+\int_0^{S-l}\cos\alpha_t(v)dv\). Restoring the single fixed \(\delta b\) changes each such integral by at most \(\delta S\sin(a+\delta)\) at each phase. Thus throughout the channels and at \(B_t\)
\[
 |r_t-r_0|\le d_r=(2/3)(.038)(.055)^3+
                 2(.055)10^{-8}\sin(.055)+2(10^{-7})(.258)\sin(.0550001)
                       <4.23\,10^{-6}.                               \tag{5}
\]
Inner turns and both caps have no radial drift; outer turns just have the radial translation in (5). Wherever there is drift \(r_0\ge A\). For an unaltered revolution the full metric is \(dl^2+r_t^2d\phi^2\) in common meridional arclength. In the actual model apply the *fixed* world matrix \(L=\operatorname{diag}(1+\tau,1-\tau,1)\), \(\tau=.003\), to every Cartesian position including its initial phase. This changes the input once. For \(r>0\), writing subscript \(l\) for true pre-affine arclength, the actual three components become
\[
 \begin{split}
 g_{ll}&=1+(\tau^2+2\tau\cos2\phi)r_l^2,\\
 g_{l\phi}&=-2\tau\sin2\phi\; r r_l,\\
 g_{\phi\phi}&=(1+\tau^2-2\tau\cos2\phi)\,r^2 .                     \tag{6}
 \end{split}
\]
These are also the true induced components of the initial target \(g_*=(F_0)^*e\) on using its own \(r_0,r_{0,l}\). For example the actual Gaussian curvature in this chart is \(K_L=K/[(\det L)^2|L^{-T}n|^4]\), where \(n\) is the original unit normal. This follows from the true area factor \((\det L)|L^{-T}n|\) and the factor \(1/|L^{-T}n|\) on the original second form. It gives genuine angular curvature variation on nonflat turns with nonvertical normal. The scalar entries of an unchanged rotational reference are not being substituted for (6).

Set \(h_1=d_r/.125<.00003384,\ C_1=1-\cos\omega<.001514\). On the channels \(r_l\) has the same radial sign in all phases and absolute value in \([\cos\omega,1]\), so \(|r_{t,l}-r_{0,l}|\le C_1\) and \(|r_{t,l}^2-r_{0,l}^2|\le\sin^2\omega<.00303\). On the turns and caps the derivatives are the same. Scale the true matrix difference by the reference diagonal frame \(\operatorname{diag}(1,1/r_0)\) on its two sides. Its \(ll,l\phi,\phi\phi\) entries in absolute value are bounded, respectively, by
\[
 (.006009)(.00303),\qquad .006(h_1+C_1),\qquad (1.003)^2(2h_1+h_1^2).
\]
The actual reference matrix in this same frame is at least \((.997)^2 I\). The maximum row-sum bound on the symmetric scaled difference, divided by \((.997)^2\), is less than **.000081**. This is an induced relative operator bound for the entire three-row metric at the same material points, all ten channels, all nine turnarounds and all phases. The caps are rigid translations and the regular poles have zero error. No limiting sequence of design parameters enters it.

There is a definite positive floor for this explicit comparison. At \(t=\pi/2\), on the first channel choose \(l=.129\), strictly between the two endpoint front locations and outside their entire footprints. For \(\delta=0\) the initial radial integral has none of the surplus, whereas the final integral has all of it. A lower bound for the smoothed total surplus is \(2R_c(\sin a-a\cos a)-2a\eta\sin a\). Subtract at most \(2\delta S\sin(a+\delta)\) for the two weak backgrounds. Since \(\sin x\ge x(1-a^2/6)\) for \(0\le x\le a\), the resulting excess is greater than \(4.19\,10^{-6}\). Here \(r_0\le A+.129=.254\). Testing the *actual* relative Rayleigh quotient on the angular coordinate vector in (6) gives \(r_t^2/r_0^2-1>3.2\,10^{-5}\), independently of the affine factor. Thus the original function branch, when evaluated more accurately, cannot reach one part per million. This identifies a physical correction requirement at an explicit original material point and phase.

## 3. A whole initial diameter, a fixed open grip, and separation in both image distances

Put \(U=S\sin\omega<.0142\). A portion of one travelling channel has absolute axial excursion at most \(U\). The convolution and the two untruncated end plateaux are odd translates of the same full transition, so direct integration gives \(\int_0^S\sin\Theta(l-c)dl=(S-2c)\sin a\). The background perturbs this by at most \(\delta S\). In particular
\[
 D_0<-.01384,\qquad D_{\pi/2}>.01384,\qquad D_{\pi/2}-D_0>.02768 .
\]
Write \(Z_j\) for the height at the start of channel \(j\), so \(Z_1=0\) and \(Z_{j+1}=Z_j+D_t+J_j\). This is strictly increasing at every phase, with consecutive increments greater than .0896. On a turn the height stays between the two endpoint heights except for an excursion of at most \(e_h=d_s\sin\omega+R_h(1-\cos\omega)<.00011\) on either side. This follows by integrating its circular part in (3), and estimating its seed part on the portion on which the sine has a wrong sign.

At the initial phase the positive-slope portion of the outward profile is contained in the last .0051 units of arclength; before that the angle is \(-a+\delta b<0\). Hence the height on an initial channel stays below its start plus \(.0051\sin\omega<.00029\), also for its time reversal in the inward channel, and above the start minus \(U\). Together with the nine turns and two disks this puts the entire initial height between \(-.0144\) and \(9(.1044-.01384)+.0006\), giving total height less than .831. The maximum initial radius is less than \(A+S+R_h(1-\sin\omega)+d_s<.433\): evaluate at the outer radial extremum of (3); inner turns have smaller radius. The true pre-affine diameter is therefore less than \(\sqrt{.866^2+.831^2}<1.205\), including slanted point pairs on different channels. The final physical diameter bound needed for normalization is the *initial* \(D_{\rm init}<1.003(1.205)<1.209\).

Compare the support of the final image in the positive axial direction to that of the initial image. A point of the final upper disk is at least \(Z_{10}(\pi/2)+D_{\pi/2}-.00024\), whereas the whole initial image is below \(Z_{10}(0)+.0006\). The difference exceeds
\[
 9(D_{\pi/2}-D_0)+D_{\pi/2}-.00084>.262 .
\]
It still does so after \(L\). Support is 1-Lipschitz for the actual, unregistered image Hausdorff distance. This proves held \(>.2D_{\rm init}\). All points on the lower disk are pointwise fixed throughout; the open subset \(r<.1245\) has actual diameter \(2(.1245)(1.003)>.2D_{\rm init}\).

To check the quotient under *all* Euclidean rigid motions, including reflections, use the geometric set where the surface is not \(C^3\). Its only components are the two small ellipses from the circular mark edges. The graph across each edge has continuous derivatives of orders zero, one and two, and its radial third derivative jumps by a nonzero number in the surface normal. Every other join is \(C^3\) as verified above; all graph axes are regular. The unequal major semiaxis distinguishes the two connected components. The two ellipse centers are preserved under any congruence of the surfaces. Their actual Euclidean distance is their positive axial separation, which increases by \(10(D_{\pi/2}-D_0)>0\). They therefore cannot be congruent. Images are compact; for any sequence of rigid motions approaching zero image distance the translations are bounded and \(O(3)\) is compact. Thus even the *infimum* of the registered image distances is strictly positive.

## 4. The entire signed normal product, including each adjacent pair of channels

Work first in the unaltered world of revolution. Use the oriented unit tangent \((r_l,z_l)\), and push along the normal \((-z_l,r_l)\) in the meridian by signed distance \(h\), \(|h|\le r_*=.037\). The new meridian coordinates are
\[
        r_h=r-hz_l,\quad z_h=z+hr_l,\quad
        (r_h,z_h)_l=(1-hk)(r_l,z_l).
\]
Here \(k\) is signed planar curvature. Its magnitude on the moving channels is at most \(1/.038+3.75\delta/S<1/.037\), on the turns at most \(1/.052\), and on the unmarked portion of each cap at most \(1.875\tan\omega/.0041<25.3\). The disjoint marked graph pieces have both Hessian eigenvalues at most \(30(10^{-8})/.012^2<.003\) in absolute value. The angular curvature is bounded away from focality as well. Every turn has radius at least \(A-R_h(1+\sin\omega)-d_s>.0696\); the channels have radius at least \(A\). For the caps on \(r\ge A-q\) use \(|z_l|/r\le\tan\omega/(A-q)\); near the two poles use the actual graph Hessian bound. Thus \(1-hk>0\) and the offset radius is positive except at the poles, including over the full signed interval.

For each fixed \(h\) the ten radial graphs all cover the same radial interval \([A_h,B_h]\), where \(A_h=A+h\sin\omega,\ B_h=B_t-h\sin\omega\). This follows from the actual endpoint tangents and monotonicity of each offset radius. The outer turns are in \(r_h\ge B_h\), the inner ones in \(r_h\le A_h\), and each polar disk covers \(0\le r_h\le A_h\) once. A turn itself is simple: its radius first changes strictly in one direction and then strictly in the opposite direction. Exactly the two parameters \(v,1-v\) give the same interior radius, by the reflection symmetry of (3) and of \(\sin\psi\). For \(v<1/2\) their vertical separation is
\[
 d_s\int_v^{1-v}\sin\psi(w)\,dw+
             2(R_h-\sigma h)\cos\psi(v)>0 .
\]
If \(\psi(v)\ge0\) both terms are nonnegative and the second positive. In the remaining case the first is at least \(-d_s\sin\omega\) and the second at least \(2(R_h-r_*)\cos\omega\). At the radial extremum there is only one parameter value.

At a common radius on consecutive channel graphs take the outward parameter \(x\) and the inward one \(S-x\). They still have the same offset radius because their original radius and \(z_l=\sin\alpha_t(x)\) agree. With \(Y(x)=\int_0^x\sin\alpha_t\), the two possible signed height gaps, in order from low to high in the list of channels, are
\[
 J_o+2(D_t-Y(x))-2h\cos\alpha_t(x),\qquad
 J_i+2Y(x)+2h\cos\alpha_t(x).
\]
Both exceed \(.1038-2(.0142)-2(.037)>.0013\). This orders all ten offset channels strictly at every such radius. At radii beyond their endpoints, distinct turns of the same type are ordered as well. For a turn after channel \(j\) compare with the turn after \(j+2\). The lower height of the latter minus the upper height of the former is at least \(J_{j+1}+2D_t-2e_h-2r_*>.0011\), using their real anchor heights. Iteration covers every farther same-side pair. For the lower cap and the first inner turn after channel 2 the gap is at least \(J_1-2U-e_h-.00024-2r_*>.0010\), and the same computation with the upper cap and the inner turn after channel 8 uses \(J_9\). Two caps are separated by many strictly positive pitches. At \(r_h=A_h,B_h\) a coinciding endpoint is the intended material join; the height ordering above excludes other coincidences. This accounts for the interior of the cap versus an inner turn, not just adjacent-channel curvature.

Each signed meridian including both poles is now a simple immersed arc, horizontal in its tangent at each pole. Reflection in the axis gives a simple closed normal-offset curve in the whole meridian plane. The family of such curves for \(h\in[-r_*,r_*]\) consists of disjoint levels: locally in the parameter \(h\), compactness and the ordinary local tube of an individual embedded level make its neighbors normal graphs, with the common strict sign prescribed by \(\partial_h(r_h,z_h)=(-z_l,r_l)\). The same sign holds around the entire closed level and throughout the compact interval (with the reflected orientation on its other half). Nearby bounded plane regions are therefore strictly nested. Subdivide any interval between two signed values into finitely many such local parameter neighborhoods. Transitivity gives disjoint boundaries also for nonadjacent signed values. Revolution of the positive-radius halves gives a globally one-to-one signed normal product up to and including \(r_*\), with the regular axis points interpreted in their cap charts. Every point closer than \(r_*\) has a nearest foot by compactness; for a closed smooth surface the minimizing chord is normal, so injectivity of the signed product gives uniqueness.

For the true affine images pass to *all* chords instead of pushing old normal vectors forward. The proved normal tube gives, for every two surface points \(p,q\),
\[
 {\rm dist}(q-p,T_pM)\le |q-p|^2/(2r_*) .
\]
Indeed the two balls of radius \(s<r_*\) centered at \(p\pm s n(p)\) have no surface point in their interiors, as otherwise a nearer foot would give a second signed normal preimage; then let \(s\uparrow r_*\). Under \(L\), the distance to the transformed tangent plane is at most \(1.003\) times the old distance, and the new chord length is at least \(.997\) times the old length. The new chord inequality holds on the entire compact surface with
\[
                 r_{\rm affine}=.037\,{.997^2\over1.003}>.03666 .
\]
If a point at distance \(0<s<r_{\rm affine}\) had two different nearest feet, equality of squared distances would give \(|q-p|^2=2s\,\big|(q-p)\cdot n(p)\big|\), contradicting that inequality. Thus both signed normal comparisons on every actual channel, turn, cap, and every cross-piece pair are included. In particular \({\rm reach}(F_t(M))>.03D_{\rm init}\) uniformly for the one design above; taking any strictly smaller intermediate radius also gives the open normal tube statement.

## 5. What a further physical correction has to change

On the original meridian the genuine Gaussian curvature of a swept channel is \(-r_{ll}/r=\sin\alpha_t\,\partial_l\alpha_t/r\), with the outward argument, or its reversal on the inward one. At fixed material address the sign of \(\sin\alpha_t\) can increase through zero. It cannot go from positive to negative. With the oriented normal used above the angular second form is \(r z_l\). Thus the original positive-curvature portions do not undergo a reversal of their definite second form. The affine second form has the same signs by the formula in §2. This is a distinction from prescribing reflected positive-curvature caps. The Gaussian curvature does change at other addresses, and exact equality of both metrics at every address has not been established.

The field here has an open grip, a full interval of strongly \(C^2\) closed embeddings with strict normalized reach and image amplitudes, and a small but strictly positive uniform metric error at fixed input. The next correction must change actual Cartesian geometry in addition to evaluating the same comparison at higher spatial or phase resolution. In the rotational class, fixing \(r\) from the hoop metric and fixing meridional speed forces \(z_l^2=1-r_l^2\), so the missing freedom cannot be supplied just by another choice of front clock at the same true target. Full spatial words can leave that class. The comparison inequalities themselves are continuous estimates for the explicit field only. Optimized words must pay their new metric, regularity, held displacement, signed tube and convergence costs on their own actual fields.
