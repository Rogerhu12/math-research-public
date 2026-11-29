# R921. Circumferential arclength and a mixed-metric correction on the complete R912 connector

## 1. A spatial change and a material map on the full circle

Use the single frozen R912 target \(m(t)^2dt^2+D(t)^2d\phi^2\) in its original regular connector coordinate \(0\le t\le b\). The true circle mean specifying this target, the actual two wings, the held disks and the full rigid material labels are those of R912. Let \(Y(t,v)\) be a periodic candidate matching the two hard two-jets. Assume it is regular with \(|Y_v|>0\). For the differentiations below assume that the speed has continuous first two radial derivatives, or piecewise bounded such derivatives with continuous integrated first and second traces. Also assume the Cartesian boundary trace \(Y_{tt}\) is differentiable in the circle variable with the indicated one-sided limits. These conditions hold on the untwisted R912 seed by its explicit pieces. Regularity of another candidate and validity of its charts must be checked there.

Write \(p=|Y_v|\), \(\bar p=\int p\,dv/(2\pi)\), and \(B=\int pY\,dv/(2\pi\bar p)\). Make the real spatial homothety and the degree-one material map
\[
 \lambda=D/\bar p,\quad Z_0=B+\lambda(Y-B),\qquad
 \alpha(t,v)=\bar p^{-1}\int_0^v p(t,w)\,dw,\qquad
 Z(t,\alpha)=Z_0(t,v(t,\alpha)).
\]
This change acts on the entire circle at once, has positive angular derivative and respects the lifted seam. Its true circulating speed is \(D\), independent of angle. In particular \(G=D^2\) identically at each radius. The map and its derivative in any physical or material direction include the variation of the centroid, circumference, normalization and inverse. For example
\[
 \delta p=T\cdot\delta Y_v,\quad
 \delta B={\langle p\delta Y+(Y-B)\delta p\rangle\over\bar p},
 \quad\delta\lambda=-\lambda\,\delta\bar p/\bar p,\quad
 \delta v=-\delta\alpha/\alpha_v.
\]
Here \(T=Y_v/p\) in the old label. At a hard boundary \(p=D,p_t=D_t,p_{tt}=D_{tt}\) in the common material chart. The last equality follows from the angular derivative of the prescribed \(Y_{tt}\) and the matching \(Y_{t v}\), together with the target's truly induced circumferential metric on the neighboring wing. For R912 at the terminal flat edge, the two radial derivatives of the circumferential metric on the connector in the unbent seed also equal those of the folded whole disk continuation; both use the common arclength jet \(\rho_s=-1,\rho_{ss}=0\). At the other rim the corresponding arclength derivatives are zero. In a regular nonarclength clock apply the same chain rule on both sides. Consequently \(\lambda-1\), \(\alpha-v\) and all their derivatives through order two vanish on either full boundary. All six Cartesian hard traces survive the correction.

## 2. A finite spatial tilt and the full-angle mixed row

Choose a fixed unit vector \(k\), fixed pivot \(P\), and the actual rotation \(Q_k\). At each meridian value allow three real scalar functions \(\beta,a,\psi\) and set
\[
 X(t,\phi)=P+Q_k(\beta(t))[Z(t,\phi+\psi(t))-P]+a(t)k.
\]
These are separate changes of the world, of its axial translation and of its material labels. Write \(u=(\beta',a',\psi')\), \(T=Z_\alpha/D\), \(g=T\cdot Z_t/m\), and
\[
 V={1\over m}\big(T\cdot[k\times(Z-P)],T\cdot k,D\big).
\]
Then \(G_X=D^2\), and \(F_X/(mD)=g+V\cdot u\), evaluated at \(\alpha=\phi+\psi\). Further,
\[
 E_X/m^2=\left|Z_t/m+
 [\beta' k\times(Z-P)+a' k+\psi' DT]/m\right|^2 .
\]
These formulas are exact for finite rotations. Full-circle integration in the new material angle equals full-circle integration in \(\alpha\).

Choose \(W=64[(t/b)(1-t/b)]^3\), and \(\mu>0\). Let \(A=\langle VV^t\rangle,\ d=\langle Vg\rangle,\ B_1=A+\mu I\), with circle averages at each \(t\). Set
\[
 c=\left(\int_0^b WB_1^{-1}\,dt\right)^{-1}
       \int_0^b WB_1^{-1}d\,dt,\qquad
 u=-WB_1^{-1}(d-c).
\]
Both matrices being inverted are positive definite: the second uses positive \(W\) on an open interval of positive length and bounded \(A\). The integral of \(u\) is exactly zero in each component. Integrating from zero gives two identity poses and the original angular labels at the boundaries. Also \(u=u'=0\) at both ends, so there is no new first or second radial trace. Periodicity, orientation and the material chart are preserved at every latitude. The full surface immersion across all latitudes still requires its meridian and angular columns to be independent.

For \(H=(W^{-1}-1)A+\mu W^{-1}I\) in the interior, \(u\) uniquely minimizes
\[
 \int_0^b\big\{\langle(g+V\cdot u)^2\rangle+u^t H u\big\}\,dt
 \quad\text{subject to}\quad\int_0^b u\,dt=0 .
\]
The apparent endpoint poles are harmless since \(u=O(W)\). This follows from \(d+(A+H)u=c\) and positive definiteness. For a uniform attenuation \(0<q\le1\), the decrease of the *actual* integrated squared normalized mixed component is
\[
 q\int_0^b u^t[(2-q)A+2H]u\,dt .
\]
It is strictly positive whenever \(d\) is not a constant three-vector. In particular a small positive amplitude preserves immersion of a regular starting immersion by compactness. The two other normalized components, all pairwise clearances and the size of admissible finite amplitudes remain properties of the actual trial. One may successively use several fixed axes or pivots, rebuilding all moments on the resulting full field after each operation. Each individual operation returns both poses exactly.

## 3. Strict activity in the actual R912 seed

At the entering end use \(t\) equal to the R912 raw drift height, \(z_0=.26,\ R_0=.72+.105\), initial center \(C_0=.55\) and true drift fraction \(f\). Use \(k=e_y,P=0\) and zero fold. The following expansion uses the actual outward parallel of radius \(r=.105\). Write \(\dot f=df/dt\). The smoothstep acceleration gives \(\dot f=c_1t^4+O(t^5)\) with \(c_1>0\). At fixed horizontal normal angle the horizontal center moves with speed \(-C_0\dot f\), the radius correction is \(O(\dot f^2)\), and the angular height derivative is \(-r C_0\dot f\sin v+O(\dot f^3)\). The true angular unit tangent has leading horizontal direction \(j=(-\sin v,\cos v,0)\) and vertical component \(-r C_0\dot f\sin v/R_0+o(\dot f)\). The angularly nonconstant speed is \(O(\dot f^2)\), with \(t\)-derivative \(O(\dot f\ddot f)=o(\dot f)\). The homothety and arclength change in §1 therefore do not alter the following leading normalized component:
\[
 g=C_0(1-r/R_0)\dot f\sin v+o(\dot f),\qquad
 V_1=-z_0\sin v+o(1).
\]
Here \(m(0)=1\). Thus \(d_1(0)=0\), while
\(d_1(t)=-z_0 C_0(1-r/R_0)\dot f/2+o(\dot f)\) is strictly negative for sufficiently small positive \(t\). The finite correction in §2 improves the actual mixed row in an integral over the full bridge. This also applies to the original bent R912 seed because the fold cutoff vanishes on an open neighborhood of the entire entering circle. It makes no assumption that a raw interval grid samples the first nonzero Taylor coefficient.

On any corrected world the actual six traces must be used. In the true angular inverse,
\(v_i=-(\alpha_i-\partial_i\phi)/\alpha_v\) with the numerator taken at fixed old angle, and \(v_{ij}\) follows by differentiating the same equation including \(\alpha_{vv}v_iv_j\). In the tilt put \(U=Z(t,\phi+\psi)-P\) and \(S_k x=k\times x\). Its Cartesian traces before the final fixed phase rotation include
\[
 X_t=Q_k(U_t+\beta'S_k U)+a'k,\qquad
 X_{tt}=Q_k(U_{tt}+2\beta'S_kU_t+\beta''S_kU+(\beta')^2 S_k^2U)+a''k,\qquad
 X_{t\phi}=Q_k(U_{t\phi}+\beta' S_kU_\phi),
\]
with \(X_\phi=Q_k U_\phi,\ X_{\phi\phi}=Q_k U_{\phi\phi}\). All angle-translation derivatives belong in \(U_t,U_{tt},U_{t\phi}\). A constant angle shift of the material followed by the same spatial phase rotation transports the actual entire connector, both exact R912 wings, the cylindrical waist and the held disks at fixed \(b\). The marks in the fixed region keep their own material labels. One solution at a specified fixed nonzero \(b\) would therefore suffice for a whole family. Every refinement retains exactly the original \(M\). The circumference construction provides one exact metric component, and the tilt improves the full-angle mixed component. The full first component and the remaining mixed component still require a common solution; continuous reach, strict displacement and noncongruence must also hold on that same solution.
