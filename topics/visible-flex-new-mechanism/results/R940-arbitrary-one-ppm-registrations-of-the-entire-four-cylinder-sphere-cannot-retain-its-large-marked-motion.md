# Every one-ppm registration of the entire four-cylinder sphere loses its large marked displacement

In the [four-cylinder macroscopic movie](R940-one-large-thick-sphere-passes-both-entire-harmonic-clock-tests-but-a-hard-middle-circle-excludes-every-one-ppm-registration.md) allow completely arbitrary material parametrizations of the whole closed sphere. No prescribed material circle, polar disk, pole, orientation, or endpoint chart needs to be preserved. If two registered poses fit one common metric with relative tensor error \(e\le10^{-6}\), their marked discrepancy after a suitable Euclidean orthogonal placement is \(<1.25\). The bound applies to any two times and in particular to the initial and terminal times. The initial world diameter exceeds \(7.1\), hence none of these registrations can attain \(0.30D_0\). The same physical images admit an explicit common registration at less than \(0.01\) ppm, and admit a different given registration with marked discrepancy \(>3.11\).

The argument locates the true polar axes and azimuths from approximate intrinsic distances. It also gives a test for other proposed motions close to this long surface of revolution.

## The two poles are identified intrinsically to less than .034

Use true meridional arclength \(s\) from the lower pole and physical azimuth \(\phi\) at each pose. The metric is \(ds^2+r(s)^2d\phi^2\). The total meridian length \(S\) is constant, since the four straight heights have fixed sum and the other meridian pieces are rigid. The profile and its reflection about \(S/2\) agree. From the preceding construction, with the cap joins rounded in sufficiently small fixed neighborhoods, we have
\[
 12.73<S<12.85,\qquad r(s)\le a+10^{-8},\quad a=2.20.
\]
The flat polar plates include radii through \(c'=1.17\). Moreover
\[
  J=\int_{c'}^{S-c'}\frac{ds}{r(s)^2}>2.43.                           \tag{1}
\]
To verify the last bounds before rounding, the fixed straight height between the two cap rims is augmented by the two .18 bulges, and it is at least \(4(2.50)\cos(.82)+.36\) in axial length. The upper bound for the four straight heights is \(6.886\). Each bulge adds at most \(.18\sqrt{1+10^{-10}}\) in arclength. Each cap contributes \(c+\pi b/2\) before rounding, with \(c=1.18,\ b=1.02\). In (1) the side contributes at least \((4(2.50)\cos(.82)+.36)/(a+10^{-8})^2\). For the two cap quarters, Jensen's inequality applied to \(u\mapsto u^{-2}\) adds at least \(\pi b/(c+2b/\pi)^2\). The sum exceeds \(2.44\), with two short flat segments still available. Fix the smooth cap rounding preserving (1), the flat radius \(c'\), and monotonicity of the cap profile.

Let \(\lambda=\sqrt{(1+e)/(1-e)}\). The correspondence between any two physical poses induced by the putative registrations distorts lengths in either direction by at most \(\lambda\). The old poles have true intrinsic distance \(S\), so their images \(P,Q\) have distance at least \(S/\lambda>S-\eta\), where \(\eta=.000014\). Order their latitudes \(s_P\le s_Q\), exchanging the poles by a single world reflection when necessary. Via the two new poles the distance is at most \(\min(s_P+s_Q,2S-s_P-s_Q)\), hence
\[
          |s_P-(S-s_Q)|<\eta .
\]
Put \(t=(s_P+S-s_Q)/2\le S/2\). Move the two images along meridians to depth \(t\) from their respective poles. This costs in total less than \(\eta\). The adjusted pair must have distance \(>S-2\eta\).

For \(t\ge1.04\) use a straight interpolation of latitude and angle between these two points; the shorter angular difference is at most \(\pi\). The length is at most \(\sqrt{(S-2t)^2+\pi^2(a+10^{-8})^2}\), which is less than \(S-.033\) for \(S\ge12.73\). It remains to consider \(t<1.04\), where both points lie in the flat plates. The greatest distance for fixed depths is attained at angular difference \(\pi\): the lift of any path for the opposite pair may be shortened in its angular variable to reach any smaller angular difference. For the particular opposite-pair comparison below the lifted path has angular displacement exactly \(\pi\) throughout its successive pieces.

Within each flat plate connect the depth-\(t\) point to radius \(c'\) with angular change \(\pi/2-.75t\), turning both toward one another. Between these two cuts change angle by \(1.5t\) along a path with \(d\phi/ds=(1.5t)/(Jr(s)^2)\). The estimate \(\sqrt{1+u^2}\le1+u^2/2\) prices this middle path. The complete comparison length is at most
\[
  S+2\{\sqrt{c'^2+t^2-2c't\sin(.75t)}-c'\}+\frac{(1.5t)^2}{2J}
      \le S-.026t^2 .
\]
Indeed use the tangent upper bound for the square root at \(c'^2\) and \(\sin(.75t)\ge .75t-(.75t)^3/6\). The coefficient gained is at least
\(1.5-1/c'-2(.75)^3(1.04)^2/6-2.25/(2\cdot2.43)>.0302\).
Thus \(t<\sqrt{2\eta/.026}<.03282\). Both true pole images consequently lie within \(.034\) meridional arclength of the corresponding poles.

After the chosen world reflection, write \(s'\) for the new latitude of the image of an arbitrary old material point of latitude \(s\). Its intrinsic distance to the polar image is between \(s/\lambda\) and \(\lambda s\), while its distance to the actual new pole is exactly \(s'\). This proves
\[
                             |s'-s|<.035 .                              \tag{2}
\]

## One common azimuth for the entire marked surface

The old equator \(s=S/2\) has true radius \(a\). By (2) its entire image lies in the central cylinder, where the radius remains exactly \(a\). In fact the adjacent straight sheets each have height at least \(2.50(2\cos(.82)-1)>.90\). Since the image circle separates the two polar images, its world azimuth has degree \(+1\) or \(-1\). The derivative of its angular lift with respect to old azimuth has absolute value at most \(\lambda\), from the circle speed bound. Choose one world meridional reflection if needed to make its degree \(+1\). Then \(\psi(\phi)-\phi\) has derivative at most \(\lambda-1\); going once around in the positive direction bounds its full oscillation by \(2\pi(\lambda-1)\). Apply one common axial rotation to align it within that same error everywhere.

For any old point \(p\), take its same-azimuth meridian segment to the old equator. Its image has length \(\ell\le\lambda D\), \(D=|s-S/2|\le S/2\), while (2) puts the new endpoint latitudes at separation \(d\ge D-.070\). The excess \(\ell-d<.071\). Along the image curve its latitude can therefore go less than .036 beyond the interval of its two endpoint latitudes. Writing derivatives in any absolutely continuous parameter, the triangle inequality in the two-dimensional plane of nonnegative components gives
\[
       \int r\,|d\phi|\ \le\sqrt{\ell^2-\big(\int|ds|\big)^2}
            \le \sqrt{(\ell-d)\,2\ell}<.96 .                            \tag{3}
\]
If the new radius \(r_p\) of \(p\) is at least .4, the entire curve stays at radius \(\ge r_p-.037\). Indeed the cap radii increase toward the middle; throughout the straight side any decrease from a bulge is at most \(10^{-8}\); possible excursions beyond the endpoint interval cost less than .036 in arclength and \(|r_s|\le1\). The midpoint neighborhood is a true cylinder. Hence (3) bounds \(r_p\) times the angular error relative to the image of the equator foot by \(.96\cdot .4/(.4-.037)<1.059\). Adding the common equator azimuth error costs at most \((a+10^{-8})2\pi(\lambda-1)\) in world coordinates.

At identical meridional arclength in different poses the radii differ by at most \(10^{-8}\), and the heights differ by less than \(10^{-8}\): within the side all height derivatives with respect to true meridional length lie between \(1/\sqrt{1+10^{-10}}\) and one, with identical lower and upper rim positions; both caps are rigid and symmetric. By (2) the radius and height discrepancies at the marked point are each at most \(.035+10^{-8}\). Adding the horizontal and vertical contributions bounds the full displacement by \(1.14<1.25\). If \(r_p<.4\), the two endpoint radii total less than \(.8351\) and the same height estimate is enough. Pole points are included by continuity. The selected reflections and rotation are single global orthogonal placements about the common middle frame, so this is a marked estimate independent of any a priori material alignment.
