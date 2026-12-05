# R1339. An exact wide rotational shoulder with a two-sided normal tube after a compact metric correction

**Proved.** There is a specified fixed radial metric on the R1324 material sphere whose deviation from the bare 8bb metric is below 90 ppm everywhere in relative operator norm. It preserves the waist, both complete caps and both extended flat collars. On the full material annulus \(151/1000\le v\le257/500\), it has an explicit exact \(C^2\) embedded realization with one turn about the axis, physical radius \(>.90\), both principal curvature magnitudes \(<3.805\), and a two-sided injective normal map for all signed offsets \(|t|\le .26\). The interval contains the entire original middle elliptic region near \(v=.224\) to \(.441\). The two physical boundary circles are free.

## The specified metric and actual curvature correction

Write the original R1324 material metric as \(A^2dv^2+R^2dq^2\). Retain \(A\) and put \(r=R+d\) on both reflected shoulders. In the original decimal material coordinate take the uniform cardinal cubic B-spline correction \(d\) with knots \(.274,.276,\ldots,.342\), fourfold endpoint knots, and the 37 signed integers in the source divided by \(10^{10}\). The first three and last three vanish. Extending by zero gives an exact \(C^2\) function supported on \([.274,.342]\). Nonnegativity and the partition of unity give \(|d|\le450612/10^{10}\). The public design key is the SHA-256 of the script's compact canonical UTF-8 JSON followed by a newline,

```
2559619f7fdd2bd189bdcbf9636d456e5dbb6360cb9a22f4dd96a31b15c37b9d
```

The coefficients came from a finite linear program. At sampled material stations the two quantities \(r_s\) and \(r_{ss}/3.80\) are affine in the coefficients, with \(ds=A\,dv\). A 56-sided polygon inside the unit disk and minimization of the largest coefficient supplied a trial, which was rounded to the displayed rational coefficients. The design and every bound below depend only on these frozen integers. At the exact latitude \(v=3/10\), the old rotational meridian curvature magnitude lies between \(5.176\) and \(5.177\), and the new one lies between \(3.795\) and \(3.796\).

## Exact spatial realization and tube

Use \(z(v)=\int_{151/1000}^{v}\sqrt{A^2-r_v^2}\,dv\) and
\[
 X(v,q)=(z(v),r(v)\cos q,r(v)\sin q).
\]
The certificate gives \(A>0,\ |r_s|<.6,\ r>.90\). Hence \(z_s=\sqrt{1-r_s^2}>.8\). The induced metric is exactly \(A^2dv^2+r^2dq^2\). Strict monotonicity of \(z\) and \(r>0\) give a \(C^2\) embedding with one angular turn. Write \(z_s=\cos\phi,\ r_s=\sin\phi\). The meridian and parallel curvature magnitudes are \(|\phi_s|=|r_{ss}|/\sqrt{1-r_s^2}\) and \(\cos\phi/r\), respectively.

The signed normal map preserves angle and sends the generating curve to
\[
 (z_t,r_t)=(z-t\sin\phi,\ r+t\cos\phi).
\]
For \(|t|\le .26\), \(r_t>.64\). At fixed \(t\), the axial derivative is \(\partial_s z_t=(1-t\phi_s)\cos\phi>0\) since \(.26\cdot3.805<1\). For prescribed axial coordinate \(z_*\), the admissible \(t\)'s form an interval, being cut out by the two affine inequalities \(z_t(s_{\min})\le z_*\le z_t(s_{\max})\). Throughout its interior, implicit differentiation at fixed \(z_*\) gives \(d r_t/dt=1/\cos\phi>0\). The endpoint values follow by continuity. Equal axial coordinate and radius therefore force equal \(t\) and equal \(s\). The positive final radius then determines \(q\) modulo \(2\pi\). This proves normal injectivity across the whole annulus, including its two boundary circles.

## Directed calculation and scope

The source reads the original R1324 reference by the same rational de Boor and gate pieces as R1331. It adds cardinal cubic pieces by truncated powers at exact decimal knots. On each of the 80 joint intervals it converts the six test polynomials to Bernstein coefficients over the unit interval. Strict positivity of all the coefficients certifies \(A>0\), \(r>.90\), \(r_v^2<.6^2A^2\),
\[
 3.805^2 A^4(A^2-r_v^2)-(A r_{vv}-A_vr_v)^2>0,
 \qquad
 (1-90\cdot10^{-6})R^2<r^2<(1+90\cdot10^{-6})R^2 .
\]
No recursive split was needed. The minimum rational Bernstein coefficients of the curvature row and the two comparison rows exceeded \(1.45118,\ 7.1300\cdot10^{-6},\ 5.6558\cdot10^{-6}\), respectively. Outside the middle support both metrics coincide. The pointwise comparison at \(v=3/10\) is a separate squared rational check.

From the topic's computations directory run the following against the restored R1324 input folder.

```sh
OPENBLAS_NUM_THREADS=1 python 199e704e_normal_curvature_retune.py INPUTS
```

This result supplies a fixed exact middle shoulder which passes the curvature and aperture conditions on a wide band. Each latitude is a true spatial circle. It does not supply a noncircular long waist, an attachment to the specified rolled caps, the full closed image's reach, or a moving family satisfying the requested amplitudes. Those require the physical states on both sides and an actual compatible joining construction.
