# R893. A real through-disk material path obstructs the entire prescribed R885 middle

No completion of the R885 prescribed terminal middle on its original closed material sphere can satisfy the relative metric tolerance \(10^{-6}\). The obstruction uses one continuous path on one signed side. It allows arbitrary cap fields, arbitrary nonparallel generators, arbitrary shoulder two-jets and all spatial gauges common to the whole surface. It does not constrain a different center or a different initial metric.

## The actual marked labels and a segment wholly inside the original disk

The original and terminal center cores are \(I_A(v)=\int_0^v(\cos(AP),\sin(AP))\,dw\) with the R885 clock \(P\) and \(0\le v\le4.9\). The two branches of the section are \(b_A+I_A(v)\pm Ze_z,\ Z=.95\). The upper branch is traversed with increasing \(v\) by the periodic material coordinate \(s\); the lower branch is traversed with decreasing \(v\). We label the latter by its true *increasing graph parameter* \(v\), not by a fictitious second positive angular orientation. On the genuine common plateau \([.95,3.95]\) one has
\[
 T_A=(\cos A,\sin A),\qquad j_A=(\sin A,-\cos A)
\]
on the upper branch. The inward lower normal is \(-j_A\). The initial amplitude is \(A_0=.12\) and the terminal amplitude is \(A_1=1\). Take \(v_-=1.10\) on the lower branch and \(v_+=3.80\) on the upper branch. Their difference \(\Delta=2.70\) is positive in the common graph abscissa. Use the same axial side \(\sigma\) for both, so that both central mouth heights equal \(\sigma B\), \(B=.75\).

Each source radial curve at these two fixed labels, from the middle to the cap-plus-lip boundary \(u=L\), has exact material length \(L=.40\pi/2+10^{-6}<.628320\). In original planar coordinates the actual two rim points, up to the same source translation, are
\[
 P_-=I_{.12}(v_-)-Ze_z-dj_{.12},\qquad
 P_+=I_{.12}(v_+)+Ze_z+dj_{.12},\qquad d=d(L).
\]
Here \(.399997<d<.400003\). The domain bounded by that rim is the full real flat \(\Omega_L\) including its lip. We now identify the straight segment as a path inside this domain, which is necessary for using its Euclidean length as a material path cost.

The two longitudinal rim branches are strictly increasing graphs in their common horizontal abscissa, since the original offset tangent factor is positive. On the plateau their horizontal coordinates are \(I_{.12,x}(v)\pm d\sin(.12)\), both increasing with derivative \(\cos(.12)\). The smallest horizontal abscissa on our segment is \(I_{.12,x}(1.10)-d\sin(.12)\). It is greater than the larger of the two left plateau-edge abscissae since \(.15\cos(.12)>2d\sin(.12)\). The largest abscissa \(I_{.12,x}(3.80)+d\sin(.12)\) is likewise below the smaller right plateau edge \(I_{.12,x}(3.95)-d\sin(.12)\). Thus for every abscissa of the entire segment both actual boundary graphs are their own plateau straight lines. They bound opposite closed halfplanes defining the strip between them. One endpoint is on each line and the separation is positive, \(2[Z\cos(.12)-d]>0\) in the normal direction to \(T_{.12}\). The segment, apart from its two true endpoints, lies strictly between the lines. The genuine geometric end chambers are outside these abscissae. The connected set between the true upper and lower boundary graphs at these abscissae is the inside of the original Jordan rim. This proves the whole inclusion without assuming convexity of the outer cap.

The segment vector is \(\Delta T_{.12}+2Ze_z+2d j_{.12}\). Resolving along \(T_{.12}\) and its upward plane normal gives its *actual material length*
\[
       \ell_0=\sqrt{(\Delta+2Z\sin(.12))^2+
                         4(Z\cos(.12)-d)^2}<3.125 .                    \tag{1}
\]
For example use \(\sin(.12)<.11972,\ \cos(.12)<.99282,\ d>.399997\). Travel out the lower radial shoulder, along this segment, and back along the upper radial shoulder. This piecewise smooth path lies on the one closed initial material surface and has length \(2L+\ell_0<4.381640\). The image path need not remain planar or piecewise straight.

## The prescribed terminal separation and metric bound

The target middle positions at these same two markers differ by \(\Delta T_1+2Ze_z\) at terminal time. Both \(b_1\) and the true signed height cancel. Their spatial separation is
\[
       \ell_1=\sqrt{\Delta^2+4Z^2+4Z\Delta\sin1}>4.418 .                \tag{2}
\]
The coarse lower bound \(\sin1>.8414\) suffices. For any differentiable candidate \(F\) satisfying \(F^*g_E\le(1+\varepsilon)g_0\) as quadratic forms, the image length of *every* piecewise smooth material path is at most \(\sqrt{1+\varepsilon}\) times its original length, by tangentwise integration. Its endpoints cannot be further apart than this image length. Equations (1)–(2) therefore require
\[
              \varepsilon\ \ge\
              [\ell_1/(2L+\ell_0)]^2-1
              >(4.418/4.381640)^2-1>.0166 .
\]
The marked path consequently excludes the \(10^{-6}\) tolerance and exact isometry without any hypothesis on derivatives of the metric error. The estimate is stable even if the prescribed central positions individually move by at most .017: their separation would still exceed 4.384, greater than \(\sqrt{1+10^{-6}}\,4.381640\). A common ambient rigid motion changes neither test.

For any other preselected two-branch central family, the general requirement on actual same-cap marks \(s,s'\) is
\[
 |G_t(s)-G_t(s')|
 \le \sqrt{1+\varepsilon}\,[L_s+d_{\Omega_0}(P_s,P_{s'})+L_{s'}] ,
\]
where \(d_{\Omega_0}\) is the intrinsic original length distance in the **whole true disk-plus-lip**. Using a noncontained planar chord in this inequality could produce a false obstruction; its containment was proved above. Other material paths, including diagonal crossings inside shoulders, can impose stronger tests. For this single R885 terminal middle, one contained path already disproves every completion. The earlier positive exact-domain, raw-guide and finite-word results have their original scopes. Computation 94 was already running on this input; its finite errors are numerical evidence about its prescribed search. The complete computation-101 input was prepared and not started once this all-cap obstruction was found.


## Transfer to the common finite Cartesian reference used by 94 and the prepared 101

The source of the fixed finite reference is `r885_consistent_finite_geometry_and_cartesian_jets.py` (Git \(d79f0992731fece422978610952e78765c0ad06c\)). Its primitive stores a single chord increment per fixed panel and joins the nodal positions and analytical velocity and acceleration by a quintic Hermite polynomial. Its mesh-independent panel length is at most .032. On the entire selected angular plateau the integrand is exactly the constant \(T_A\) and its derivative vanishes. Thus the finite interpolating primitive is a straight line there, at both amplitudes. The endpoint difference uses only the integral *between* 1.10 and 3.80; all preceding anchor offsets and the registering translation cancel. Upper and lower use the same finite increasing graph and exact offsets \(\pm Z e_z\). Consequently (2) holds for the actual finite-position model too. On the source disk the time-zero cap word is the identity in the original material plane. Both radial cuts and both cap endpoints use the finite radial primitive, as detailed next.

Let \(v_H\) be the velocity of that same finite radial position. The panels from \(e=10^{-6}\) to \(L-e\) have unit analytical velocity \(v=(\sin\alpha,\cos\alpha)\) with \(\alpha' =2.5\) constant. On a panel of length \(h\le.032\) the quadrature mean and the exact mean velocity are in the same midpoint direction by symmetry. Both scalar components along that direction lie in \([\cos(2.5h/2),1]\) by positivity and unit normalization of the quadrature weights. Their difference is less than .00081. The finite velocity perturbation due to using this quadrature mean instead of the exact endpoint displacement is \(S_5'\) times that mean error, hence less than \(1.875(.00081)\).

For completeness, using exact endpoint displacement the quintic Hermite velocity differs from \(v\) by less than .00004. In the coordinate \(z\in[0,1]\), subtract the degree-five Taylor polynomial of the normalized primitive \([p(l+hz)-p(l)]/h\) at zero. The value and the first two derivative residuals at the other endpoint have bounds \(D/720,D/120,D/24\), where \(D=2.5^5h^5\), since \(|v^{(5)}|=2.5^5\). The three right-end Hermite cardinal polynomials have first derivatives bounded in absolute value by 150 on the unit interval, directly by their six monomial coefficients. The normalized uncorrected Taylor-velocity error is at most \(D/120\); adding the three Hermite corrections proves the stated bound. On the two single softened end panels of length \(e\), the unit velocity is \(2.5\)-Lipschitz. The start/end velocities, the positive quadrature mean, and \(e\) times the endpoint accelerations then differ from constant-velocity data by at most \(2.5e\) per input. In the source's normalized coefficients \((a,b,c,d',e')\) the departures of the last four terms from zero are bounded by \((.5,24,39,16)(2.5e)\). The velocity departure from the unit initial tangent is bounded by \((1+72+156+80)(2.5e)<.0008\).

On every panel we can therefore use \(|v_H-v|<.0016\), including the tiny end panels by the Lipschitz bound once more. It follows that the true arclength of **each actual finite radial position curve** is at most \(1.0016L<.62933\) and its inward displacement differs from \(d(L)\) by at most \(.0016L<.00101\). The finite source still has the two true straight parallel cap edges with \(d_H\) in place of \(d\), and \(.15\cos(.12)>2d_H\sin(.12)\) still proves containment. The finite core graph has no spurious turning before or after this interval: the same quintic construction preserves strictly increasing horizontal abscissa on the original long branches. For a direct coarse bound there, the unit tangent is .245-Lipschitz and the finite velocity over a long uniform-curvature panel has the preceding sine/cosine estimate with 2.5 replaced by .245. On a softened clock transition the panel length is .010 and its start/end accelerations are at most .245, so the general endpoint-coefficient bound gives a velocity departure at most \(309(.245)(.010)<.758\). The true horizontal component is at least \(\cos(.12)\), the additional offset derivative on the original rim has magnitude at most \(.245d_H<.099\), and hence even this coarse estimate gives positive horizontal derivative. Guards and plateaus are exactly straight. Each genuine side end is exterior to the tested abscissae by its separate chamber and the positive margins inside the long interval. Its horizontal excursions are on the far side of the original cuts, except a possible sub-.01 numerical uncertainty irrelevant to an interval starting more than 1.0 inside the cuts. For instance the finite softened end turn obeys the radial estimates above with \(2.5\) replaced by \(1/.55\) and softness \(10^{-4}\); even the two soft panels' conservative velocity error \(309(10^{-4})/.55\) changes position by less than .000012 there.

The finite planar chord costs at most \(3.125+2(.00101)<3.1271\). The whole finite reference path thus costs less than \(2(.62933)+3.1271<4.386\), while the finite terminal endpoints remain separated by more than 4.418. In particular using the metric of the fixed **finite** Cartesian position still requires relative upper distortion greater than \((4.418/4.386)^2-1>.014\). These interpolation estimates concern the underlying finite polynomials and are deliberately much wider than ordinary floating-point evaluation error. They do not assert interval certification of every binary instruction in an Actions worker. The specified NumPy Gauss–Legendre routine symmetrizes both the nodes and weights and normalizes the weight sum to integrate constants. [NumPy 2.2.6 source, lines 1527–1534](https://github.com/numpy/numpy/blob/v2.2.6/numpy/polynomial/legendre.py#L1527-L1534)
