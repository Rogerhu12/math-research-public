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
