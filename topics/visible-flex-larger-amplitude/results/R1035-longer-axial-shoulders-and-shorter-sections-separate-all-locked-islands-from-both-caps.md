# R1035. A longer axial shoulder and a shorter planar section separate both caps from every prescribed island

R1031 found a strict contact between a bridge of the upper cap and the lower angular island on the same axial half of the old R1019 sphere. Here the shallow radial interval and the original angular section both change. Both caps, including their bridges, separate from all prescribed positive-curvature islands for every phase, angular mark, axial sign and sign of the two offsets. The material metric changes with the actual closed reference surface.

## A window of actual initial metrics

Write \(S(v)=10v^3-15v^4+6v^5\) on \([0,1]\), continued by 0 and 1. Retain the angle of each original R945 signed half-arm at the material label
\[
 \phi(s)=s+cS((s-11.552)/.008),\qquad .235\le c\le .240 .
\]
Its **new** position is the integral of the unit tangent at this angle in the **new material arclength** \(s\). The half-arm ends at \(S_e-c\), where \(S_e\) denotes its old endpoint. The tail starts at \(11.8-c\). Because \(11.560+c\le11.8\), the entire transition lies in the original slow interval. Take the window
\[
                    .235\le c\le .240,\qquad .52\le e\le .55 .      \tag{1}
\]
The registered choice is \(c=.240,\ e=.55\). At these values the end of the transition and start of the actual tail coincide. In particular the three S arcs, both principal pulses, and the first compensating clock are untouched. The second compensating clock \([12.43,12.65]\) translates by \(-c\), along with the tail. The complete original end arcs and the two vertical end segments close the section at its recalculated endpoint. The original upper and lower signed half-arms still have identical unsigned terminal coordinates: the only finite interval where their unsigned angles differ is the symmetric triple S, on which the integral of the signed sine deviation about the common background is zero.

Independently, let the R945 radial shallow interval now have length \(4.75+e\), with its angle \(.0001+.0001S(w)\), \(w\) its normalized material arclength. Translate the final radial bend and the flat end collar without changing their radii or speeds. Keep the other radial pieces unchanged and integrate \(d'=\sin\alpha,\ p'=\cos\alpha\). Consequently, relative to R945,
\[
 \delta p_*=e\int_0^1\cos(.0001+.0001S(w))\,dw,\qquad
 \delta d_L=e\int_0^1\sin(.0001+.0001S(w))\,dw .
\]
In (1), \(.51999998<\delta p_*\le .55,\ 0<\delta d_L<.000111\). At the registered value \(\delta p_*>.54999998\). The entire initial disk boundary is the new planar parallel at depth \(d_L\). Its planes are at \(\pm(B+p_*)\), with \(B=.03\). The shoulder metric is the independent analytic \(g_*=(1-\kappa_0(s)d(u))^2ds^2+du^2\) with these two new clocks. Under the true global periodic section coordinate the same particular arm mark may have a different numerical global longitude even on an unchanged subarc. All comparisons below use the sign, arm and its own arclength before converting to global longitude.

## Initial normal tube and diameter

The derivative of the new angular angle is \(\theta'_0(\phi)\phi'\). On the only changed transition the old angle remains between .020001 and .020002 and its rate is at most \(1.875\cdot10^{-6}/(11.8-B_0)<3.3\cdot10^{-7}\). Also \(\phi'\le1+.240(1.875)/.008=57.25\). The new absolute curvature there is less than .000019. Elsewhere each old planar curvature bound applies directly, since \(\phi'=1\). The physical angle has its own continuous first and second derivatives at both ends by the stopped quintic clock. The changed radial segment is strictly increasing and has smaller maximum rate than its predecessor. The planar normal-coordinate depth for signed offset \(|h|\le1.002\) lies between \(-1.003\) and \(1.1372\), by adding at most .000111 to the upper bound in R945. The worst positive planar curvature is \(1/1.14\), and the worst negative curvature magnitude is \(1/1.10\). Thus \(1-\kappa_0 v>0\) throughout. Derivatives of the longitudinal abscissas are \((1-\kappa_0v)\cos\theta_0\) and have one sign on each graph. At fixed abscissa each upper/lower graph height changes strictly with parallel depth with derivative of magnitude \(1/\cos\theta_0\). The separation of the two sides in the slow region persists: original unsigned heights there exceed \(3.05-.148\) and removing this angular interval costs less than .005 of height. On the unchanged S the R945 separation applies. Both rounding arcs and their vertical ends merely move to the new endpoints; at their beginnings the heights still exceed 3 in magnitude. The same upper/lower ordering holds through the turns and their vertical end lines. This proves the planar family is simple and nested on this whole interval by the graph and joining-end argument of R945.

For clarity, on the true radial normal map the fixed-depth axial derivative is
\[
 \left.\frac{d}{du}\left(p+h\sin\alpha\right)\right|_{v=d-h\cos\alpha}
                 =(1+h\alpha')/\cos\alpha>0 .
\]
The endpoint curves \(d\pm1.002\cos\alpha\) are nondecreasing; \(p-1.002\sin\alpha\ge0\) follows by differentiating from the mouth. Thus distinct axial halves, the central strip and the two filled ends on their limiting flat intervals do not introduce other coincidences, as in the entire initial parametrization of R945. This is a signed tube of radius 1.002 for the continuous new initial closed sphere, including both caps.

Let \((X_e,Z_e)\) be the upper unsigned endpoint on the new half-arm. The old replaced interval had length \(.008+c\); the new one has length .008. All its tangent angles are positive and within \([.020001,.020002]\). Its loss in abscissa exceeds \((.008+c)\cos(.020002)-.008>.23494\); its loss in ordinate is positive and below .005. Hence \(X_e<12.863-.23494,\ Z_e<4.200\). The true end arcs have the same softened circular template (total additional measure \(10^{-5}\)); the disk-enlarged rectangle estimate of R931/R940 gives
\[
  D_c \le 2\sqrt{(X_e+1.14\sin1.385+.00002)^2+
                    (Z_e-1.14\cos1.385+.00002)^2}
                   +2(1.14+.00002)<30.95 .
\]
The signed S arches still fit in that rectangle's enlarged body. To see the only effect on that assertion, all marks before the changed slow part have abscissa at most 11.552, whereas the straight core of the enclosing rectangle extends beyond \(12.80-.241+1.14\sin1.385>13.67\); their ordinates are below 3.33, within \(Z_e-1.14\cos1.385\). For the latter inequality the tail rise alone contributes at least \(1.10(\cos .020002-\cos1.385)>.89\) to an unsigned height \(>3.05-.148-.005\). The shifted arc has height above the core line only on the monotone final tail; its abscissas through the start of the geometric end are at most \(X_e\), and its height through that end is at most \(Z_e\). The circular and straight end pieces use the original radius bound.

Write \(a,b\) for horizontal and axial lengths of a unit support direction. Initial width is bounded by \(D_ca+2\sup[-a d+b(B+p)]\). This follows from simple inner parallels at every required depth and includes the filled disks. For \(b\le .04\) the crude bound \(30.95+.08(.03+6.459+.55)<31.52\) suffices. For \(b\ge .04\) the early support is at most \(b(B+.695)\). Beyond \(u_2\), the radial bounds of R945 hold with 4.75 replaced by \(4.75+e\):
\[
 d\ge .1188+1.012(1-\cos\alpha),\qquad
 p\le 4.75+e+.696+1.012\sin\alpha .
\]
The upper expression \(1.012-(1.012+.1188)a+b(B+4.75+e+.696)\) dominates the early bound since \(1.012(1-a)-.1188a+(4.751+e)b>0\). Maximizing the remaining linear expression on the unit circle yields
\[
 D_0<2.024+\sqrt{(30.95-2(1.012+.1188))^2+[2(.03+5.30+.696)]^2}<33.20 .
\]
Thus \(r=.997>.03D_0\). The right vertical edge of the central product strip is still a fixed open grip. Its height span exceeds \(2(3.05-.148-.005+.89-1.14\cos1.385-.0001)>7.1\), exceeding \(.2D_0\). An open subrectangle attains the same strict diameter bound with a small loss. This conclusion uses only the product strip and survives arbitrary free-shoulder coefficients.

## The genuine physical cap and moments at every phase

The R1019 short gap, four spherical transports and two inserted bridges do not depend on the source perimeter. At each phase they supply their own genuine longitudinal and transverse endpoint amounts \(d',b'\). The two original signed pulse supports end strictly before 11.552: for the later pulse the right boundary is at most \(B_0+2(1.05\cdot1.18+.001)+2.25+.47<11.19\). The first compensating clock ends at 11.55. The second is in the translated angular tail beyond the change. On the changed interval all four angle changes are zero. The integral of the actual vector difference of the moved and original tangents over the changed interval is therefore zero, including both components. On the last compensating clock the change of arclength variable is a translation with derivative one. This proves that both R1019 signed Cartesian endpoint equations and their genuine solutions have the same values throughout the phase interval. The new position of each end is nevertheless different, as is the whole material annulus. Its true middle translation and both full physical caps have the same end **motions**. The fixed right grip and the translated left middle point occur on the resulting real curve.

The cap disk is nonconvex. For its whole projected material \(|Z|<4.05\): the maximum outer-section ordinate is at most \(4.20+1.14(1-\cos1.385)+.0001<5.131\), and its inward support retreat is at least the actual depth \(d_L>1.131\). In the only small-gap material strip \(|X|<1.95\), the original boundary near that abscissa is unchanged. Marks affected by the new angular clock have longitudinal abscissas \(>10\) even after offset by \(d_L<1.1342\); they cannot create a new boundary near the gap. Through the central strip the extra inward depth only shrinks the enclosed material. Consequently the stricter near-gap height bounds used in R1024, R1026 and R1027 continue to hold. Their local graph extensions across the material rim and both material-half-plane expansions use exactly the same lens functions, short gap, bridge, full horizontal extensions and height slabs, and cover this new smaller near-gap material and the global \(|Z|<4.05\) slab. This argument does not claim that the entire new nonconvex disk is a subset of the old one. The ideal full disk thus keeps its true immersion, unique physical inverse and ordered normal-level graphs; exact cardinal data under the stated coefficient conditions of R1027 retain its within-cap conclusions at .997 on the extended domains. Axial translation of an entire cap does not change any of its within-cap derivatives.

## All caps and bridges against both sides of every locked island

Every point of either entire actual cap, at any phase, is at absolute axial height at least \(B+p_*-3.201\). Here the maximal R940/R1019 axial excursion of a complete physical lens is \(<3.20\); allowing .001 also covers the indicated exact-sample finite cap displacement error in R1027. Both inserted bridges are included. It follows that every center at either signed offset \(|h|\le r\) on either cap has absolute axial coordinate exceeding
\[
                 B+6.453+.51999998-3.201-.997 .
\]
Opposite cap centers have opposite signs and a separation strictly greater than 2r. The product middle has zero axial normal component, hence all its centers satisfy \(|Y|\le B\).

On every prescribed positive prefix the cap blending and axial clock start later. The positive angular pieces of the moving section are translates of the original S sections there; its true normal is \((-\cos\alpha\,N,\sigma\sin\alpha)\) with the original material inward planar normal \(N\). In particular on all such prefixes, on both mirrors, all centers satisfy
\[
 |Y|\le B+\sup_{0\le u\le u_1}\{p(u)+r\sin\alpha(u)\}
       \le B+p(u_2)+r\sin(.0001)< B+.697 .
\]
Indeed \(d[p+r\sin\alpha]/du=\cos\alpha(1+r\alpha')>0\) throughout the entire first rise and the return through \(u_2\). Here \(p(u_2)\le1.04[2\sin(.34)-\sin(.0001)]+.0002<.695\). An available margin also covers \(|\delta P_Y|+r|\delta n_Y|<.001\) in an implementation of the prefix, independently on either axial half, if those errors are established from its actual coefficients. Therefore every such center and either cap center obey
\[
 |C_{\rm cap}-C_{\rm prefix}|\ge\big||Y_{\rm cap}|-|Y_{\rm prefix}|\big|
  >6.453+.51999998-3.201-.997-.698>2.076>1.994=2r .
\]
This single axial inequality covers both flat bridges, both disks and both mirrors, every phase, both normals, and every pair of angular labels. It directly repairs the old overlap proved in R1031. It gives no such separation from the freely corrected shoulder points. They can have heights close to their corresponding cap and must pay the actual two-piece local and nonlocal bounds.

## The earlier diagonal labels and the remaining work

For the old marked R1018 diagonal use the same **arm-relative** labels, recomputing their new periodic coordinates. Neither angular label is in the shortened tail. Changing the inward cap depth by \(<.000111\) moves the planar cap endpoint by at most .000111. Its marked deformed position changes by at most .000111 before the new plane height is added: follow the intervening short inward-normal material segment through the true disk isometry, using its common local extension at the rim. The old reference horizontal separation bounds \(>5.083-2.937\) and \(>1.110\) remain \(>2.1458,>1.1098\). The new original squared chord therefore exceeds
\[
           (6.0993+\delta p_*)^2+2.1458^2+1.1098^2 .
\]
The moved squared chord is less than
\[
           (4.3842+\delta p_*)^2+1.6402^2+4.4912^2 .
\]
The former exceeds the latter already at \(\delta p_*=0\) (respectively \(>43.0\) and \(<42.1\)); their difference then increases with derivative \(2(6.0993-4.3842)>0\). Every reference path is at least the original chord. These estimates concern this particular documented pair. All other hard endpoint-to-endpoint path budgets are separate: the Run127 contract retains the true initial Cartesian chords, shortest **among the evaluated admissible paths**, signed relative addresses, two winding choices, both directions, all monitored cap and positive-prefix marks, and true two-sided normal observations. None of those finite lists constitutes an analytic continuum certificate.

The hyperbolic wave front can seed a proposed finite shoulder field while its entire interior remains available to independent Cartesian corrections. Neither that seed nor the axial estimate bounds the full moving shoulder Gram, curvature, global normal tube or whole-image held distance. The original real source gates and its four disk positions fix every chart for the initial sphere. A finite implementation must read one position and its own first/second derivatives at every resolution, compare the complete phase-zero field to the independent new \(g_*\), track its finite array and physical clock errors, and separately record any richer physical representations using the same \(g_*\). This paper proves its geometric bounds for the stated real clocks and the indicated exact-sample comparisons. It reports no run, fitted coordinates or numerical success.

Sources. R940 1cebe66cd9bec5f55dc782fa488d734d35bb8272; R945 9ac8a92d281f809d67d2c71c694a4fcf2c096716; R1019 aedd4d43695db80b5d57c6d0c889887af141be8c; R1027 ce18010fe5d96d7283d8984820af521dd1027e33; R1030 48f60a273e43b11398116a31f69c37b54c100b08; R1031 0dbbe204bef82525ef7cd210c5da36ce1563e937.
