# A wider smooth waist keeps the macroscopic axis gap and controls its high angular modes

Consider the same signed-turn waist used by [the shared-axis experiment](../scripts/r938_one_new_radial_material_from_two_physical_mirror_axes_and_the_registered_spindle.py), with high circular radius \(R=31/100\), low curvature \(b=21/100\), high curvature \(K=1/R\), and seam halfheight \(1/100\). Keep arclength \(u\) of period \(2\pi\) and increase the mollifier halfwidth from \(1/25\) to \(\epsilon=3/20\). This changes the actual extrinsic waist. The cylindrical metric \(du^2+dt^2\) is unchanged. The full negative-curvature entrance issued from the earlier waist cannot be used as the new end data.

Put \(a=(1-b)\pi/[2(K-b)]\). Before smoothing set the curvature to \(K\) on \([-a,a]\) and \(b\) on \([a,\pi-a]\), extending evenly and with period \(\pi\). Its integral on a half-turn equals \(\pi\). Smooth with the positive even mass-one density \(\epsilon^{-1}\eta(u/\epsilon)\), where \(\eta(s)\) is proportional to \(\exp[-1/(1-s^2)]\) on \((-1,1)\) and is zero outside. The new curvature has the same period and total turn. With \(\theta(0)=0\), the tangent is \((-\sin\theta,\cos\theta)\); its half-turn antisymmetry closes a smooth strictly convex waist. Center it on its two axes and denote its quadrant endpoints by \((A,0)\) and \((0,B)\). Consequently \(A-B=\int_0^{\pi/2}(\sin\theta-\cos\theta)\,du\).

On the quadrant the unsmoothed angle is \(\theta_0=bu+(K-b)\min(u,a)\). Its full unwrapped convolution equals the actual smoothed angle there: differentiation gives the curvature convolution, and the values at zero agree by oddness. The neighboring switches are further than \(\epsilon\) from both ends of the quadrant. Thus
\[
 \delta=\theta_0-\theta_\epsilon\ge0,\qquad
 \int_0^{\pi/2}\delta(u)\,du=\frac{K-b}{2}\epsilon^2\int s^2\eta(s)\,ds .
\]
Indeed \(\theta_0\) is affine minus \((K-b)(u-a)_+\) on the extended quadrant under consideration. The average of the two shifted positive-part functions with shifts \(\pm d\), minus the original positive-part function, is a triangle of base \(2|d|\) and height \(|d|/2\). Integrate this identity against the even mollifier. Since the derivative of \(\sin z-\cos z\) is at most \(\sqrt2\), the loss in \(A-B\) is at most \((K-b)\epsilon^2 m_2/\sqrt2\), where \(m_j=\int s^j\eta(s)\,ds\).

For this density one can use the entirely rational bound \(m_2\le73/449\). Integration of \((s^{2j+1}(1-s^2)^2\eta(s))'\) for \(j=0,1,2\) gives
\[
 8m_2=1+5m_4,\qquad 12m_4=3m_2+7m_6,\qquad
 16m_6=5m_4+9m_8 .
\]
The even density decreases on \([0,1]\). Splitting it into nonnegative layers supported on intervals \([-r,r]\), \(0\le r\le1\), gives \(m_8\le(7/9)m_6\). Successive substitution gives \(m_6\le(5/9)m_4\), \(m_4\le (27/73)m_2\), and the stated bound on \(m_2\).

For the original two circular arcs the remaining low-angle turn is \(\alpha=b(\pi/2-a)=1449\pi/18698\). Integrating the two constant-curvature tangents gives
\[
 A_0-B_0=(1/b-R)(\sin\alpha+\cos\alpha-1),\qquad
 1/b-R=9349/2100.
\]
For example \(A_0=R+(1/b-R)\sin\alpha\) and \(B_0=1/b-(1/b-R)\cos\alpha\). Using \(3.1415<\pi<3.1416\) gives \(0.2434<\alpha<0.2436\). The elementary alternating bounds on sine and cosine yield
\[
 A_0-B_0>4.45(0.2434-0.2436^2/2-0.2436^3/6)>0.9402.
\]
The loss is less than \(3.02(0.15)^2(73/449)/1.41<0.0079\). In particular the actual smooth waist with halfwidth \(0.15\) has
\[
                         A-B>0.9323>3R=0.93 .
\]
Each low constant-curvature arc still has arclength \(\pi-2a-2\epsilon>2.01>\pi/2\). Each high arc has length \(2a-2\epsilon>0.52\). Thus one can place short marked patches with the required travel strictly inside the two low circular pieces. The two circle centers differ: the centers on the positive and negative low axes have signed ordinates \(B-1/b\) and \(1/b-B\). Indeed \(B\le\int_0^{\pi/2}1\,du=\pi/2<1/b\).

At a \(\pi/2\) material phase the opposite high-axis labels move to the opposite low-axis labels. Their separation changes from \(2A\) to \(2B\); hence the best fixed-label maximum displacement even after an arbitrary element of \(O(3)\) and translation is at least \(A-B\). Any complete embedded surface retaining a true high cylindrical waist arc has reach at most \(R\) by that arc's normal curvature. If that actual complete sphere has reach at least \(D/10\), its diameter satisfies \(D\le10R\). The above strict material displacement then exceeds \(0.3D\) provided the common-metric phase and its unchanged witness labels have actually been realized. A protected patch modification can be supported away from those labels and their endpoint images. This conditional calculation supplies no global closed surface, normal tube, or changing unlabelled image by itself.

There is also a quantitative angular distinction between this geometry and the narrower earlier input. For a fixed smooth scalar function \(\Psi\) on \([b,K]\), the profile \(\Psi(\kappa_\epsilon(u))\) is constant outside four disjoint transition intervals. On each transition it is a translate and scale \(u\mapsto\pm(u-u_j)/\epsilon\) of the same fixed smooth function, up to exchanging the signs of the argument. Therefore, for \(m\ge1\),
\[
 \|\partial_u^m\Psi(\kappa_\epsilon)\|_{L^1(S^1)}
       = C_{m,\Psi,K,b}\epsilon^{1-m},\qquad
 |\widehat{\Psi(\kappa_\epsilon)}(k)|
       \le C_{m,\Psi,K,b}\epsilon^{1-m}/(2\pi |k|^m)
       \quad(k\ne0).
\]
The Fourier coefficient normalization here is \(1/(2\pi)\). At a fixed \(m\), the resulting envelope relative to halfwidth \(0.04\) decreases by the factor \((4/15)^{m-1}\). This applies in particular to \(1/\kappa_\epsilon\), which enters the initial meridional Gauss shape on a nonflat negative entrance. The estimate is for the stated initial waist functions; determining the Fourier tails, metric and principal curvatures of a developed whole shoulder requires its own solution.
