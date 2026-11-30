# R1174. Two entire cap-to-cap flat sides close on the R1172 sphere at all phases

Use the one fixed material surface, metric, cap displacements and clocks of R1172. A pair of periodic side sectors can be replaced by two actual two-dimensional isometries connecting the *same two complete cap maps*. All phases through the terminal angle $.83$ are included. The replacement gives a single embedded closed sphere with the fixed open grip, the two nonrigid cap disks, and the required held displacement and noncongruence. Its explicit short angular transition costs a principal curvature greater than $16$ at an identified point, so it fails the required reach. The rest of the side still has metric error. Neither the large-curvature field here nor the thick comparison field of R1172 provides a complete solution.

## 1. Material domain, jets on the ends and the true symmetry

For clarity the defining material level is $G(X)+J(Y)+M((|z|-2.90)_+)=.98$, with $G=L((|X|-1.04)_+)$, $J=L((|Y|-.08)_+)$, $L''(s)=Q(s/.01)$, $L(0)=L'(0)=0$, $M(s)=L(s)-L(s-1)$ and $L=0$ on the negative half line. Here $Q$ is the extended quintic step of R1172. The central side is displaced outwards by $\epsilon w(z)$ for $|z|\le2.70$, where $w=\sin^6(\pi(z+2.70)/1.80)$ in that interval and zero outside. $\epsilon>0$ and the cap amplitude $\eta>0$ are chosen once, sufficiently small. All smallness conditions in this proof concern two specific strips of the new field and the geometry proved here. They yield no whole-shell isometry as $\epsilon$ goes to zero.

Set $H=3.94$. On each of the two strips $|X|<1.04$, $-H\le z\le H$ the reference position has the form
$$
 (X,\nu f(z),z),\qquad \nu\in\{-1,1\},\qquad
 f(z)=.08+L^{-1}\big(.98-M((|z|-2.90)_+)\big)+\epsilon w(z).
$$
The positive inverse is regular on the entire interval. Both the reference and terminal cap formulas are valid in $3.91\le|z|\le H$. In particular these are strips of a *single fixed metric*
$$
 dX^2+v(z)^2dz^2,\qquad v(z)=\sqrt{1+f'(z)^2}.                                \tag{1}
$$
In the central part $f=f_c+\epsilon w$, with $1.48<f_c<1.49$. Outside the wave on the lower half, $f'\ge0$. All through $[-H,H]$ one has $|f'|<1.07$ after decreasing $\epsilon$. In fact the maximum original slope before the top of the interval is bounded by $1/J'(f(H))$ since $M'\le1$, and $J'(f(H))^2\ge2(.445)-.0001$. On the wave $|f'|\le11\epsilon$ and $|f''|\le120\epsilon$. The last two crude bounds follow by differentiating the displayed sine power twice. The lower end curvature assertions below only take limits at these fixed smooth data.

Use $\tau=t^2$, $\Theta=.83\tau$, $c=\Theta/2$ and the R1172 angle $\phi$ with derivative $k=\Theta\chi/5.70$, constant $k=\Theta/5.70$ on $[-2.82,2.82]$ and zero outside $[-2.88,2.88]$. Write $U_\theta=(\sin\theta,\cos\theta)$ and $E_\theta=(\cos\theta,-\sin\theta)$ in the vertical plane. The end frames below and above are $(E_0,U_0)$ and $(E_\Theta,U_\Theta)$ respectively. The neutral center is the original $\Gamma$, with $\Gamma'=(1-1.51k)U_\phi$. Thus $\Gamma(z)-\Gamma(-z)$ is parallel to $U_c$. The upper and lower curves of each $\nu$ side in (7) of R1172 are reflections of each other about a common affine line parallel to $E_c$ in this vertical plane. Indeed reflection in the line through $\Gamma(0)$ sends $E_{\phi(z)}$ to $E_{\phi(-z)}$, $U_{\phi(z)}$ to $-U_{\phi(-z)}$, and $\Gamma(z)$ to $\Gamma(-z)$. This last identity follows by differentiating in $z$ and checking $z=0$. The radial heights of the new caps have opposite signs, the horizontal primitives agree and $m$ is odd. Both $\nu$ signs use *this same line*. The $\pm H$ endpoints on a given side therefore have equal $E_c$ component. The scalar return to be paid is their difference $D_\nu(\tau)$ in $U_c$ component. They have the true cap positions (8) of R1172, including the actual $y_\lambda(\nu f(H))$ and axial correction, $\lambda=1+\eta\tau$.

## 2. The target deficit is strictly inside a realizable interval, at every phase

Write $d(z)=\phi(z)-c$. An angle $\beta$ below denotes a unit tangent $\cos\beta\,U_c+\sin\beta\,E_c$. Before imposing the scalar return take
$$
 b_0(z)=d(z)+\arctan(\nu f'(z)).
$$
Choose an even $C^2$ cutoff $j$ equal to zero for $|z|\le3.62$ and one for $|z|\ge3.82$, for example a quintic step of width $.20$. Use on the whole interval
$$
 b(z)=b_0(z)+j(z)\{\arctan(\lambda y_\lambda'(f(z))\nu f'(z))
                            -\arctan(\nu f'(z))\}.                           \tag{2}
$$
This angle is odd. On either true graph $3.91\le|z|\le H$, the cap position derivative in its own end frame is $(\nu y_\lambda'(f) f',\lambda^{-1})$. This follows from $G=0$, $J(f)=4.385-|z|$ and $m=\operatorname{sgn}z$. Its length is $v$ since $J'(f)f'=-\operatorname{sgn}z$ there. Hence $v(\cos b\,U_c+\sin b\,E_c)$ is *exactly* the required endpoint tangent throughout the full graph overlaps. The values and derivatives of this true tangent determine the complete second jet there.

Let $\Delta_\nu=\int_{-H}^H v\cos b\,dz-D_\nu$. At $\eta=0$ (allowing the fixed $\epsilon$) this is exactly
$$
 \int_{-H}^H(1.51+\nu f(z))k(z)\cos d(z)\,dz .                              \tag{3}
$$
Indeed the speed-vector with angle $b_0$ is $U_\phi+\nu f'E_\phi$, whereas the orbital derivative of the reference endpoint interpolation (5) of R1172 is $(1-(1.51+\nu f)k)U_\phi+\nu f'E_\phi$. Equation (3) is their integrated difference along the true endpoint vector, including the neutral offset. Changing $\eta$ changes $\Delta_\nu$ by at most $C_2\eta\tau$, uniformly even at zero: differentiate the two actual cap endpoint vectors and (2) in $\lambda$ over the fixed compact interval. Shrink $\eta$ so this costs less than $.0005\tau$ and $\epsilon$ so $f_c+\epsilon<1.491$. Consequently
$$
 0<\Delta_-(\tau)<.026\tau,\qquad 0<\Delta_+(\tau)<2.50\tau
 \quad (0<\tau\le1),\qquad \Delta_+(1)>2.25.                               \tag{4}
$$
For the lower bounds use $\cos d\ge\cos(.415)>.915$, $1.51-f>.019$ and $1.51+f>2.99$ on the entire bend. The change at $\eta=0$ in (3) depends on $\epsilon$ only through the true $f$. In particular both derivatives of $\Delta_\nu$ at zero in $\tau$ are positive, also after sufficiently small fixed $\eta$. The bounds are uniform for each of the actual $\nu$ sides.

On the lower half let
$$
 q(z)=Q((z+2.70)/.05)\,Q((-.90-z)/.05).
$$
Its support has length $1.80$ and it equals one on length $1.70$. Set $B_1=1.52$. For $0\le h\le1$ on this half use
$$
 b_h(z)=b(z)+h q(z)(\nu B_1-d(z)).
$$
Extend it oddly to the upper half. Define
$$
 P_\nu(h,\tau)=\int_{-H}^H v(\cos b-\cos b_h)\,dz .                          \tag{5}
$$
The full angular direction in the support has $|b_h|<1.523$ for small $\epsilon$: it is the convex combination of $d$ and $\nu B_1$ plus $\arctan(\nu f')$. Away from the support the angle has magnitude less than $1.25$ using the slope bound and (2). Thus $\partial_h^2P_\nu>0$. On the plateau at $h=1$ the loss in cosine is greater than $.85$ pointwise ($|d|\le.415$, $|f'|<.001$ may be imposed). On both ramps combined on each half the loss is bounded below by $-.09v$, since $\cos b>.91$. These estimates on the two reflected halves give $P_\nu(1,\tau)>2.85$. Together with $P_\nu(0,\tau)=0$ and (4), strict convexity proves that there is a *unique* positive $h_\nu(\tau)<1$ solving $P_\nu=\Delta_\nu$. Its $h$ derivative is positive there, regardless of the sign of the derivative at $h=0$.

At $\tau=0$ the derivative $(P_\nu)_h(0,0)$ vanishes. On the lower support $v\sin b=\nu\epsilon w'$, $d=0$, and $\int q w'=0$ because $w$ and $q$ are both even about $-1.80$ on this support. At zero $P_\nu(0,\tau)=0$ identically and $(P_\nu)_{hh}(0,0)>0$. The coefficients are smooth in $\tau$ and $h$ (the finite smoothness of the fixed spatial cutoffs poses no parameter differentiation issue). Write
$$
 P_\nu(h,\tau)=\tau h\,p_\nu(\tau)+h^2 a_\nu(h,\tau),\qquad
 \Delta_\nu(\tau)=\tau e_\nu(\tau),
$$
where $a_\nu(0,0)>0$ and $e_\nu(0)>0$. Set $h=t\ell$ and divide by $t^2$. At $t=0$ the positive solution is $\ell=\sqrt{e_\nu(0)/a_\nu(0,0)}$ with nonzero derivative in $\ell$ of the scalar equation. The implicit function theorem now proves smooth dependence on $t$ at zero on the positive branch. The positive solution agrees with the unique one in (5) for all later phases. In particular a zero-phase discontinuity in the normal or in the true acceleration cannot be hidden by the square root in the shooting formula.

## 3. Complete two-dimensional propagation from the two given cap circles

Let $p_\nu^-(t)$ be the true lower cap point at $X=0,z=-H,Y=\nu f(H)$. Integrate
$$
 C_\nu(z,t)=p_\nu^-(t)+\int_{-H}^z v(s)
           [\cos b_{h_\nu}(s)\,U_c+\sin b_{h_\nu}(s)\,E_c]\,ds .
$$
The axes and endpoints here are physical vectors and positions in the vertical plane. The transverse endpoint integral is zero by oddness. The longitudinal one is $D_\nu$ by (5). Thus the *other original cap point* is hit with its prescribed position. The tangent agrees on both graph collars by (2), so the two positions agree there identically by integration. The entire surface strip
$$
 (X,z)\longmapsto X e_x+C_\nu(z,t)                                           \tag{6}
$$
has all three entries of (1), including its mixed entry. The $XX$ and mixed Cartesian second derivatives vanish, and the $zz$ derivative is the derivative of the displayed tangent. These are precisely the graph's original deformed two-jets on the two overlap strips, by the exact coincidence of positions there. The angle extends with its first two derivatives at the integration symmetry line. At zero (6) is the initial inclusion with its $\epsilon$ wave on the whole rectangle. The pair of bands occupies a fixed positive material width for the entire time. No terminal rigid frame is reset in deriving this return.

A closed field is obtained by choosing an even $C^2$ function of $X$ equal to one on $|X|\le.90$ and zero on $|X|\ge1.02$, with values in $[0,1]$. In each original strip take this weighted Cartesian combination of (6) and (7) of R1172. Keep the latter exactly elsewhere. The two fields coincide on the indicated cap overlaps, so both complete cap disks are preserved even outside the two bands. The fixed reference at $t=0$ and the lower open planar grip remain unchanged. The exact band statement is for $|X|\le.90$; the transition sectors have to be judged by the derivatives of this actual combined position.

## 4. Global embeddedness after the two replacements

At each fixed $X$ in the edited part both fields have the same world $x=X$. In its vertical plane use coordinates $Y_c$ along $E_c$ and $Z_c$ along $U_c$, translated to the common reflection line $Z_c=0$. Along each side, the new $Z_c$ derivative is $v\cos b_{h_\nu}>0$. The R1172 derivative for $\eta=0$ is $(1-(1.51+\nu f)k)\cos d-\nu f'\sin d>.56\cos(.415)-1.07\sin(.415)>.07$. Uniformly small $\eta$ preserves positivity. Thus every interpolated side is a graph over $Z_c$. The two graphs must still be separated, including where the same $Z_c$ corresponds to different material $z$.

On the lower half the two true starting $Y_c$ values differ by $2y_\lambda(f(H))\cos c>1.85$ since $f(H)\ge.08+\sqrt{.89}$ and $y_\lambda(f(H))\ge f(H)$. The heights at the lower seam are the same for the two signs. For the new positive side the outward angle correction increases $\sin b$ on its support. Before introducing that correction and the $O(\eta\tau)$ cap correction, the transverse derivative is $\sin d+f'\cos d$. Its integral to any lower-half point is at least $-3.94\sin(.415)-O(\epsilon)>-1.60$ for sufficiently small $\epsilon$. This uses $f'\ge0$ outside the wave. For the negative side the outward correction decreases $\sin b$ and the uncorrected derivative is $\sin d-f'\cos d$, so any transverse rise above its starting value is $O(\epsilon+\eta)<.02$. For the raw field replace the first sine by $(1-(1.51+\nu f)k)\sin d$ in these two estimates. The factor lies in $(.56,1]$. The uniform $O(\eta)$ error includes the derivative on the radial segment, since the heights and the horizontal primitive in (7) of R1172 are smooth functions of $\lambda$ in a compact set. Choose the parameters so the two respective losses including these errors are less than $1.61$ and $.02$. Both bounds persist in the Cartesian interpolation because the $X$ weight is constant in $z$. Reflection preserves $Y_c$, so these common bounds hold on the upper half too. The entire positive side stays separated in $Y_c$ from the entire negative side by more than $.22$.

For completeness consider the remainder of the two cap sections at this same $X$, that is, the part below $-H$ and that above $H$. In the physical lower frame every lower remainder point has world vertical coordinate at most that of the common starting seam. Indeed the lower graph there has axial coordinate $-4.385+\lambda^{-1}(4.385+z)$. On $-H\le z\le-2.90$ the lower-frame vertical derivative on either side is positive and $1+O(\eta)$; this follows from (2), since $d+c=0$, and before correcting $\lambda$ it is exactly one for the new and raw sides alike. On $[-2.90,-2.70]$ the axis angle is below $.03$, $f'=0$, and the raw speed in the vertical direction is at least $.56\cos(.03)$, while the new one is at least $\cos(.03)$. Thus both sides have gained more than $1.13$ in the lower axial direction upon entry into the angular correction. Through the next $1.80$ their derivative there is bounded below by $-\,.38v$, since the absolute lower-frame tangent angle is at most $1.523+.415$; the raw derivative is positive there. Here $v<1.001$. Between $-.90$ and $0$ both vertical derivatives are again positive, by the small wave slope and $0\le\phi\le.415$. Consequently the whole lower half lies in the correct open half space after the actual starting cap seam. The upper half cannot return to the lower cap: each lower-side endpoint is separated from the reflection plane in $Z_c$ by $D_\nu/2>1.95$. For example the raw $\eta=0$ displacement between endpoints is the integral of $A_Y\cos d-\nu f'\sin d$. Outside the bend, the signed $f'$ term may have either sign, but its total absolute integral is at most $2(f_c-f(H)+O(\epsilon))\sin(.415)<.40$. It follows that $D_\nu/2>(7.88\cdot.56\cos(.415)-.40)/2>1.81$, which already suffices. More directly, using the exact endpoint values rather than the variable $f$ in the ambient map gives $D_\nu=\int_{-H}^H[1-(1.51+\nu f(H))k]\cos d\,dz+O(\eta)>2(1.95)$ since $f(H)<1.04$. The lower cap remainder has $Z_c$ at most $2y_\lambda(f(H))\sin c<.86$ above the starting $Z_c$ of either sign. For this last inequality project its axial half-space bound and its horizontal bounds $|y|\le y_\lambda(f(H))$ onto $U_c$. Thus its whole image is strictly below the reflection plane. Reflecting proves the corresponding upper assertion, for the new and interpolated sides. The two cap remainders themselves are disjoint by the same argument. A cap's two graphs rejoin along its original flat-top interval, since the whole cap map (8) was kept.

These estimates give an embedded regular plane section for every edited $X$; the $x$ derivative of the surface has $x$ component one and hence cannot be collinear with the radial derivative. Near $|X|=1.04$ the field equals the raw surface. For material points with $|X|\ge1.04$ the initial wave can only increase $|X|$, since its outward horizontal normal component has the same weak sign as $X$. The monotone primitive $x_\lambda$ fixes $[-1.04,1.04]$. Unmodified portions therefore cannot enter the edited range of physical $x$. Inside $|X|<1.04$ the corresponding cylinder sections and both cap graphs exhaust the surface. Outside this range R1172 already proves embeddedness. This proves global, all-phase embeddedness of the single $C^2$ field.

## 5. Held distance and congruence on the actual newly sewn image

An estimate for the negative side is sharper than the one needed for injectivity. On the lower correction support $d=.83\tau z/5.70$. For $\nu=-1$ the derivative of (5) at $h=0$ satisfies
$$
 (P_-)_h(0,\tau)
 =-2\int q(B_1+d)[\sin d-f'\cos d]\,dz \ >\ .48\tau
 \quad (0<\tau\le1).
$$
Indeed $B_1+d>1.12$, $-\sin d\ge\sin(.83\tau\cdot.90/5.70)>.130\tau$ and $\int q\ge1.70$. In the term with $f'$ subtract the constant $B_1$ using $\int qf'=0$. The remaining factor $(B_1+d)\cos d-B_1$ has a uniform bound $C_3\tau$ and $|f'|\le11\epsilon$. Taking $\epsilon$ sufficiently small proves the displayed strict bound. Convexity and (4) now give $h_-\le.026/.48<.055$. When integrating from either adjacent endpoint to any point on its own half this perturbation changes position by no more than $1.80(1.001)(1.52)(.055)<.151$. The baseline difference between the raw derivative and the angle $b_0$ on that half has integral norm at most $.03\Theta/2<.013$ by the bound on $1.51-f$ in the bending region. The two cap perturbations give $O(\eta)$ uniformly there as well. Thus the negative side and its Cartesian interpolation are everywhere within $.17$ of the original R1172 physical image. This estimate uses integration from the closer boundary on each half; it is valid on the upper half because both positions have already been matched exactly in Section 3.

The maximum of the terminal support in the direction $v_*=-E_\Theta=-\cos c\,E_c+\sin c\,U_c$ over a positive side cannot exceed that over the corresponding negative side. The positive side's lower endpoint has higher $Z_c$ and its upper endpoint has lower $Z_c$ than their negative partners because the equal-height endpoints have horizontal difference $2y_\lambda(f(H))$. Both ranges are centered at the reflection line and the lower difference is $2y_\lambda(f(H))\sin c\ge0$. For every positive-side point there is thus a negative-side point with the same $Z_c$ and strictly smaller $Y_c$. This proves the support assertion, including through both interpolation bands. Everything outside the edited portion, and both full caps, are unchanged. In R1172 the terminal support gap of the unperturbed carrier to the marked initial flat point exceeded $2.08$; by taking $\epsilon,\eta$ sufficiently small the gap on the R1172 field exceeds $2.04$ on that same direction. The present field has a gap greater than $2.04-.17=1.87>.2(9.18)$. The fixed lower open rectangle retains diameter greater than two. The cross-cap material chord versus path estimates of R1172 persist verbatim: the fixed initial field, both actual endpoint maps and every reference path are identical.

For the Euclidean quotient a direct invariant is available. Initially the only normals of open planar pieces, up to sign, are $e_x,e_y,e_z$. To check this on a graph or a regular level patch, note that $L''>0$ in each strictly active horizontal coordinate and $M''>0$ for $0<s<1.01$. A tangent direction projectively active in any coordinate with strict second derivative contributes positively to the second form of the convex level. Consequently an open planar patch of the level must have its tangent directions entirely along flat coordinate directions there. Away from transition seams the only possible nonzero level gradients orthogonal to those directions have a single axial coordinate. In detail, on the faces where $M$ is affine the horizontal curvatures can both vanish on an open patch only inside the flat horizontal rectangle. On a shoulder $M''>0$, planarity would force $z$ constant along an open set, which also forces both horizontal derivatives zero there and cannot occur below saturation. On the cylindrical central part where $w=0$, an open planar piece is on one of the four straight sides. Where the wave is present and $\kappa>0$ the Gaussian curvature is nonzero away from isolated heights. In a straight side where $\kappa=0$ the nonzero principal curvature is proportional to $w''$, which does not vanish identically on any open interval within the wave. The transition sets have empty interior except for the flat sectors already treated. At the terminal phase the genuine lower and upper cap interiors contain open flat rectangles whose normals are $U_0$ and $U_{.83}$. Their acute interplane angle is $.83$, distinct from $0$ and $\pi/2$. No single orthogonal matrix can carry a pair of the initial plane normals to this pair. Compactness modulo bounded translations, as in R1172, gives a strictly positive terminal Hausdorff distance modulo all Euclidean motions.

## 6. Radial bending cost and the remaining components

At the terminal phase on the positive side, $|\cos b-\cos b_h|\le hq(B_1-d)$. From (4) and the support length,
$$
 h_+(1)\ge\frac{2.25}{2(1.80)(1.001)(1.52+.415)}>.32.
$$
At $z=-2.675$ the left ramp has $q'=Q'(.5)/.05=37.5$ and the other factor is identically one. There $d'=.83/5.70$, $v<1.001$ and $|\partial_z\arctan f'|\le120\epsilon$. The derivative of the angle along the positive strip obeys
$$
 \partial_z b_{h_+}
 =(1-h_+q)d'+\partial_z\arctan f'+h_+q'(B_1-d).
$$
Since $B_1-d>1.52$, its arclength derivative has absolute value greater than $16$ for all sufficiently small $\epsilon$. On (6) that derivative is the true nonzero principal curvature: the other material coordinate is Cartesian translation by $e_x$, and the unit-speed normal section is the plane meridian just integrated. Thus the reach of the new whole image is at most $1/16$. This cost is measured on a fixed open physical side, independent of any choice of the interpolation outside $|X|\le.90$.

The original thick comparison of R1172 and the present two full transfers share the same material metric and the same true caps. The current field pays all three metric entries on the two caps and the full rectangles (6), with a common marked grip and physical return. It still owes the two remaining lateral sectors, the intervening curved sectors, both interpolation zones, and the required thickness. Smallness of $\epsilon$ or completeness of one planar meridian does not assert that the full closed shell admits a macroscopic exact motion.
