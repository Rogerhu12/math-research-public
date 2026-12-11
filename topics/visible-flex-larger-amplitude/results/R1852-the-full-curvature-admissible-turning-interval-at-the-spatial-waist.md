# The full curvature-admissible horizontal clock at the true spatial waist

**Status: proved for the full angular-speed control, each corresponding positive-width common-metric waist, and a whole closed longitudinally isometric family.** Use the R1808 true balanced polynomial endpoints, $e=.332$, $b=.004$, and the constant aligned transverse derivative $F_x=u e_z$ at the waist. With $C=3.01$, the complete pointwise open interval of horizontal turning rates that satisfies $|S|<C$ on the positive-turn branch has explicit analytic endpoints. A single scalar normalization admits every analytic $\pi$-periodic control in that interval with the right total turning. This strictly extends the pointwise segment between the two R1820 endpoint rates. The whole projected central curve and a sufficiently narrow true common-metric collar retain both signed surface-normal balls of radius $.33134$. Even for controls far from the old interpolation, both polar caps may undergo independent vertical shifts up to $.03$ and still join to this waist on a single closed position family with exact longitudinal metric everywhere. The two unprescribed metric entries and the full closed tube remain open.

## The actual initial metric is negatively curved on the full waist

All quantities below refer to the same material angle $q$. For the unboosted plus end the horizontal position is $(\cos q,\sin q)+e(\cos^3q,-\sin^3q)$, and at the minus end replace $e$ by $-e$. Write $c_q=\cos q$, $s_q=\sin q$, and $P'_0$ for the spatial derivative of the actual meridian profile at zero. The R1736 word gives $P'_0=.010273062979929339>0$ in its binary64 convention. With $U=F_x$ and $V=F_q$, the unboosted transverse acceleration has horizontal component
$$
 (F_{xx})_\perp=\tfrac12 P'_0\big[(c_q,s_q)-3e(c_q^3,-s_q^3)\big].
$$
Its vertical component vanishes. The meridian ODE gives $r''(0)=P'_0/2$, $h'(0)=0$, $h''(0)=-2P'_0$ and $z''(0)=0$, including the vanishing second derivative of the odd vertical perturbation. Therefore
$$
 \det\big((F_{xx})_\perp,V_\perp\big)=\tfrac12P'_0
 [1-3e\cos(2q)+9e^2 c_q^2s_q^2].
$$
The bracket is at least $1-3e=.004$.

For both actual aligned endpoints the horizontal $y$ coordinate and its derivatives are those of the corresponding unboosted end. For the position, the angular derivatives and the second transverse derivative at the waist, the aligned horizontal $x$ coordinate is $(c x_{\rm own}+d x_{\rm other})/s$, with $s=\sqrt{1+b^2}$ and $c=\sqrt{1+b^2+d^2}$. This follows from the aligned R1820 formulas, since the two vertical position functions agree at the waist and their second transverse derivatives there vanish. Thus after extracting $P'_0/2$ the change in the determinant from $(c/s)$ times the unboosted value is at most $2 d(1+3e)^2/s<.000054$ throughout the certified root interval. In particular $\det((F_{xx})_\perp,V_\perp)>0$. Both endpoints have strictly positive projected turning by R1820. With the oriented normal $(V_y,-V_x,0)/\sigma$ and $\sigma=|V_\perp|$, the second fundamental form satisfies $B_{xx}>0$, $B_{xq}=0$ and $B_{qq}<0$, hence the actual intrinsic $K<0$ everywhere on the circle.

The endpoint rates are strictly inside the curvature bound used below. In the unboosted moving frame the velocity has components $(\mp 1.5e\sin2q,1)$, and its angular derivative has components $(-1\mp3e\cos2q,\mp1.5e\sin2q)$. Thus the unboosted horizontal speed lies in $[1,\sqrt{1+(1.5e)^2}]$ and the second derivative has norm less than $2.059$. The displayed boost formula with $d<.00000668$ gives $.99998<\sigma<1.119$ at both ends and projected curvature $k_p<2.061$. Also $|B_{xx}|<.011$, $u=sL>.24$. The common vertical waist derivative $w=F_q\cdot e_z$ has $|w|\le b\sigma$ because the aligned plus waist height is exactly $b$ times its horizontal $x$ coordinate. These bounds are deliberately coarse.

## The pointwise interval and its global normalization

Choose a $\pi$-periodic positive horizontal angular rate $\omega(q)$ with integral $\pi$ over one half-period. Integrate it to an angle $\theta(q)$ with the original starting phase, and integrate the horizontal velocity $\sigma(q)(\cos\theta,\sin\theta)$ to its centered primitive. The velocity is antipodal-odd, so the position closes and its horizontal part is centrally symmetric. Keep the original vertical waist height and take $U=u e_z$ at every time. This preserves exactly $E=u^2$, $f=uw$ and $G=\sigma^2+w^2$ on the circle. In the material $(x,q)$ coordinates the Gauss equation forces
$$
 B_{qq}=-\sigma\omega,\qquad B_{xq}=0,\qquad B_{xx}=-K u^2\sigma/\omega .
$$
The trace and determinant of the shape operator are $-(\omega+KG/\omega)/\sigma$ and $K$. At the endpoints, in the orthonormal ambient tangent basis $e_z,(\cos\theta,\sin\theta,0)$ its matrix is the horizontal term $-k_p\,e_2\otimes e_2$ plus $(B_{xx}/u^2)(1,-w/\sigma)^{\otimes2}$. The preceding estimates give spectral norm below $2.26$. They imply $-C^2<K<0$.

For a two-by-two self-adjoint operator with prescribed negative determinant $K$, absolute spectral norm less than $C$ is equivalent to absolute trace less than $C+K/C$. Since $\omega+KG/\omega$ increases strictly for positive $\omega$, the complete feasible open interval is $(l,h)$, where
$$
 H=\sigma(C+K/C),\qquad
 l=\frac{\sqrt{H^2-4KG}-H}{2},\qquad
 h=\frac{\sqrt{H^2-4KG}+H}{2}.
$$
These are strictly positive analytic functions. For any bounded real analytic periodic control $P(q,t)$ vanishing at both temporal ends put $\ell_\pm=\log((\omega_\pm-l)/(h-\omega_\pm))$ and define
$$
 \omega=l+(h-l)\operatorname{logistic}((1-t)\ell_++t\ell_-+P+\lambda(t)).
$$
The unique scalar $\lambda(t)$ enforces $\int_0^\pi\omega\,dq=\pi$. The integral increases strictly and continuously from $\int l$ to $\int h$; the two genuine rates are strictly interior with the same required mass. The implicit function theorem gives analytic dependence on time and zero normalization at both endpoints. Any analytic family of rates in this interval with the same endpoints and integral has this representation by taking the logit of its pointwise interval coordinate. Uniform width for Cauchy continuation is asserted for each fixed compact parameter family, with the required analytic control, not for arbitrarily unbounded analytic norms.

There are actual additional waist motions. The periodic difference $\omega_+-\omega_-$ has integral zero, hence has a zero $q_*$. At that angle the old pointwise convex interpolation is fixed at every time. Perturb its midpoint rate by a small multiple of $\cos(2kq)$ for $k=1$ or $2$ chosen so that $\cos(2kq_*)\ne0$. Multiplying by $t(1-t)$ preserves the endpoints. The perturbation has zero angular mean and remains strictly inside $(l,h)$ for a sufficiently small nonzero amplitude. The resulting tangent angular derivative at $q_*$ lies outside the old pointwise segment. It changes the actual plane curvature there.

## Normal balls, actual polar freedom and whole meridians

The horizontal plane curvature is $k_p=\omega/\sigma$. The normal curvature on the unit horizontal tangent is $-k_p-Kw^2/(k_p\sigma^2)$. Since $|K|<C^2$ and $|w|/\sigma\le .004$, the shape bound implies
$$
 k_p<C(1+.004^2)<1/.33134 .
$$
Indeed this is immediate for $k_p\le C$; if $k_p>C$, use $k_p<C+|K|.004^2/k_p$. The projected closed plane curve has strictly increasing tangent angle with total turn $2\pi$, hence is the boundary of a strictly convex disk. For each inward offset of size $r\le.33134$, the radius of curvature in the angle parameter is shifted down by $r$ and stays positive. Equivalently the original planar support function minus $r$ is a convex support function. Its tangent interior disk of radius $r$ lies inside the original disk; the outer tangent disk is disjoint by ordinary support. The physical surface normal on the space waist is horizontal. The vertical coordinate difference only adds its square in the tangent-ball inequality, so both radius-$.33134$ balls also exclude the other space-curve points. The strict margins and the pointwise spectral bound persist on a fixed narrow annular common-metric immersion, by noncharacteristic analytic Gauss–Codazzi continuation as in R1836 and the local diagonal estimate of R1848.

The horizontal radius of the centered waist is at most one half the length of any half-period, so it is less than $1.119\pi/2<1.76$. Its height stays below $.006$. By R1828 the axial pole height is $s z_\infty$ with $z_\infty<1.507582$, and the length of each true material half-meridian exceeds $2.3950388270780$. After independent vertical changes of the polar heights by up to $.03$ at each time, with zero changes at the two temporal ends, the vertical separation from any waist point stays below $1.545$. Thus every true waist-to-pole chord is less than $\sqrt{1.76^2+1.545^2}<2.35$, uniformly for the entire allowed control range. All true half-meridians retain length reserve greater than $.045$. The separated pole and waist positions also keep mutual distances above $2(.33134)$, by their height separation. The R1820 own cap tubes and the preceding waist estimate now apply simultaneously on smaller fixed neighborhoods.

For the clamped longitudinal extension use the nonconstant analytic starting directors of R1828. Near the new waist replace its germ by the one just constructed using the relative rotation and cutoff argument of R1836, matching the true transverse frame and fixing the two endpoint times. Translate each protected polar germ by the specified axial amount. The uniform true chord slack supplies the nonescape estimate for the R1828 conformal moment adjustment on both hemispheres. Integration gives the exact longitudinal metric and all three hard germs on a strongly spatially $C^2$ closed family. For small perturbations of the R1836 waist clock and cap shifts as in R1848 one can retain both additional intermediate collars by the strict true chord and inter-piece contact estimates there. Arbitrary controls in the full interval only use the three-piece assertion.
