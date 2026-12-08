# R622. The highest real angular harmonic on a closed rotational meridian

Let a smooth rotational metric on a two-pole sphere be \(w(\tau)^2(d\tau^2+d\theta^2)\), with \(w>0\) on the open cylinder, and put \(u=w'/w\). Let \(v\) be a \(C^2\) solution on the whole sphere of \(\det_g(\nabla_g^2v-g)=K(2v-|\nabla_gv|^2)\). Suppose \(v\) is an even trigonometric polynomial in the same material angle at every latitude. If its highest nonzero physical angular frequency is \(m\ge2\), then \(\sup |u|\ge m\). This also applies when a fixed rotation of the material angle makes its highest coefficient real. No assumption on the lower harmonics is needed in the latter case.

The existing [R1241 first integral, §4 (10)–(12)](../../visible-flex-larger-amplitude/results/R1241-one-harmonic-radial-potential-forces-a-planar-flat-rim-and-cylindrical-continuation.md) was obtained from the quadratic top row for one cosine. The new point is to use that row at the largest harmonic of a finite sum and start at a global extremum of its coefficient, without a flat rim or a prescribed symmetry in meridional time.

Write \(B(\tau)\cos m\theta\) for this top term. Only its square contributes at order \(2m\). Multiplying the equation by \(w^4\) and taking twice that cosine coefficient gives
\[
 (uB'-m^2 B)(B''-uB')+m^2(B'-uB)^2+u'(m^2B^2-B'^2)=0 .
\]
Both poles have \(B=0\) by continuity. At a nonzero absolute maximum of \(B\)'s modulus set \(y=B'/B=0\). On the connected interval containing this point with \(B\ne0,\ |y|<m\), the signed version of the R1241 integral is
\[
 h=\frac{w(u-y)}{\sqrt{m^2-y^2}}=\text{constant}.
\]
Its signed derivative vanishes directly by (10), including where its numerator vanishes. Assume \(|u|\le U<m\). At a finite endpoint \(|y|\le m\) prevents \(B\) from tending to zero by integration of \((\log |B|)'=y\). The conserved quantity and \(w>0\) prevent \(|y|\) from tending to \(m\), since then \(|u-y|\) is bounded away from zero. The interval is the whole cylinder.

The poles correspond to \(\tau\to\mp\infty\), with \(w\to0\). If \(h>0\), the identity forces \(y\to-m\) at both ends. Then \(B\) cannot tend to zero at the southern pole. If \(h<0\), it forces \(y\to m\) at both ends, contradicting continuity at the northern pole. If \(h=0\), then \(B=cw\). In geodesic polar radius \(\rho\), \(w/\rho\to1\). The linear Taylor polynomial of a \(C^1\) scalar at a pole has only first angular frequency. Its order \(m\ge2\) coefficient is \(o(\rho)\), which gives \(c=0\).

At R607 the [negative-band metric bound](../notes/2026-12-08-e68bc6c3-R607-analytic-source-strong-traces.md) gives \(|u|<1.003\). On either positive wing \(u'=-w^2K<0\) between its turning circle and its smooth pole, where \(u\to +1\) or \(-1\). Thus any exact finite reflection-even threefold potential for this metric would be radial. The same conclusion holds for any changed metric retaining \(\sup|u|<3\). Continuous-meridional projected solutions with a residual above their angular cutoff remain admissible approximants. A varying phase in the highest harmonic is outside this argument.
