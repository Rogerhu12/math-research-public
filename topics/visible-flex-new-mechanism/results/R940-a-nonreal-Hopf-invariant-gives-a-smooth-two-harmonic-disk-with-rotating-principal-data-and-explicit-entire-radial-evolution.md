# A complex second harmonic produces smooth radial metrics with twisting principal directions

Use arclength \(s\) from a regular pole and angle \(u\), so \(g=ds^2+P^2du^2\). The conformal variable is \(dv=ds/P\). Write \(H=(n+k)/2\), \(q=(n-k-2im)/2\) for the entries of the second form in the unit radial and angular frame. In these conventions Gauss gives \(K=H^2-|q|^2\), while Codazzi is
\[
 q_v+i q_u+2P_s q=H_v-iH_u .
\]
All complex amplitudes here describe pairs of real components of an ordinary surface in Euclidean three-space.

### The one-harmonic equations

Suppose that the only nonconstant Fourier frequencies of \(H,q\) are \(\pm j\). Let \(a=H_j,\ U=q_j,\ V=\overline{q_{-j}}\). The \(2j\) coefficient of Gauss gives \(a^2=UV\). On a region where the three amplitudes are nonzero put \(E=U/a\), so \(V=a/E\). The two nonconstant Codazzi equations are
\[
 U_v+(2P_s-j)U=a_v+j a,\qquad
 V_v+(2P_s+j)V=a_v-j a.
\]
Eliminating \(a_v\) gives
\[
 (E-1)E_v=-2P_s E(E+1).
\]
Consequently \(P^2(E+1)^2/E\) is constant along the meridian. With \(\kappa\) equal to four divided by this constant, set
\[
 w=(1-\kappa P^2)^{-1/2},\qquad E=(w+1)/(w-1).
\]
Use the root with \(w(0)=1\). Writing \(a=-b(w-1/w)/4\) gives \(b_v/b=jw-2P_s\).

### A real smooth disk from a nonreal parameter

Take \(j=2\), \(\operatorname{Im}\kappa\ne0\), \(P(0)=0,P_s(0)=1,b(0)=1\). Set the angular means of \(H,q\) to zero. Use
\[
 H_2=-b(w-1/w)/4,\qquad
 q_2=-b(w+1)^2/(4w),\qquad
 \overline{q_{-2}}=-b(w-1)^2/(4w),
\]
with \(H_{-2}=\overline{H_2}\). The constant coefficient of Gauss is then
\[
 K=-|b|^2\frac{(\operatorname{Re}w)^2}{|w|^2},\qquad P_{ss}=-KP.
\]
The prescribed coefficients satisfy all remaining Gauss and Codazzi equations. To see regular existence at the pole, put \(t=P^2,\ X=P_s^2=1+t z(t)\). Then \(X_t=-K,\ z(t)=t^{-1}\int_0^t -K(x)\,dx\), and
\[
 b_t=b\,\frac{\kappa-z+\kappa t z}
 {\sqrt{(1-\kappa t)(1+t z)}\,[1+\sqrt{(1-\kappa t)(1+t z)}]} .
\]
The averaged expression for \(z\) has a finite Lipschitz bound in \(b\) at zero. Integrating the bounded, locally Lipschitz right side of the equation for \(b\) is a contraction for short \(t\). Smoothness follows by differentiating the integral equation, equivalently by its real analytic expansion. One may complexify \(b,\bar b\) as independent variables in this contraction to get the analytic conclusion. The physical radial coordinate is odd in \(P\), with \(s=P+O(P^3)\). At the pole \(H_2=O(P^2)\), \(q_2=-1+O(P^2)\), and \(q_{-2}=O(P^4)\). Upon converting the polar orthonormal tensors to smooth Cartesian frames the frequency \(-4\) in the second form is multiplied by \(O(P^4)\). The polar metric differs from its flat pole limit by a smooth rotation-equivariant tensor. These data yield a smooth immersion of the simply connected disk by integrating the compatible frame and position equations.

For every finite \(P\) the square root avoids zero, \(P_s\ge1\), and \(b\) stays finite and nonzero by its first-order scalar equation. Thus the actual immersion is defined to every finite radius. Its curvature is negative on the whole disk. At each radius a pointwise upper bound on the magnitude of both principal curvatures, attained at some angle, is
\[
 2|H_2|+\sqrt{4|H_2|^2-K}.
\]
In the nonreal branch \(\partial_v\arg b=2\operatorname{Im} w\). This changes the phase of the Fourier amplitude in the material radial frame.

### Why this branch has zero angular mean

If angular means are present and \(|E|\ne1\), the first harmonic of Gauss gives \(q_0=F H_0\), where \(F=2E/(1+|E|^2)\). Mean Codazzi gives
\[
 (F-1)(H_0)_v+(F_v+2P_s F)H_0=0 .
\]
Near the regular pole \(F=\bar\kappa P^2/2+O(P^4)\). For nonreal \(\kappa\), \((F_v+2P_s F)/(1-F)\) has nonzero imaginary part near the pole. Since \(H_0\) is real, \(H_0=q_0=0\) there. As \(\operatorname{Re}w>0\) gives \(|E|>1\) at every finite positive radius, the ODE propagates the vanishing throughout the disk. This distinguishes the branch from positive-curvature-exit disks with nonzero mean.

The finite physical driver evaluates both tangent directions, the chosen normal, and all three second derivatives of the same immersion. It prices relative angular orbits before attaching a second physical patch. Source and actual measurements are registered separately.
