# A directed full-angle budget at the actual R433 opening for a normalized meridian frame

The field is the independently reproduced Cartesian Fourier archive 47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596. Take the boundary jet at its first native station \(v=1261007895663739/2251799813685248\) with the original bare R395 meridian target \(e\,dv^2+g\,du^2\). Let \(q_v=\alpha=\sqrt e,\ f=\sqrt g\), \(V=P_v,\ U=P_u\), \(a=|V|\). Choose \(e_1=V/a,\ n=(V\times U)/|V\times U|,\ e_2=n\times e_1\). Write \(U=t e_1+b e_2\), \(L_0=n\cdot P_{qq}\), \(M_0=n\cdot(e_1)_u/f,\ N_0=n\cdot(e_2)_u/f\). These definitions use the full angular functions. A later finite truncation of any prescribed frame coefficient must account for its own truncation error.

The directed bounds are:

| Quantity at the opening | Full-circle upper bound |
| --- | ---: |
| \(|U-fe_2|\) | \(5.372665\,10^{-7}\) |
| \(\|Q_u-Q\Omega_u\|_{\rm op}\) | \(3.868954\,10^{-7}\) |
| \(|d_1|=|P_q-e_1|\) | \(2.294069\,10^{-8}\) |
| \(|d_2|=|P_{qq}-L_0n|\) | \(2.054491\,10^{-6}\) |
| \(|\partial_u d_1|\) | \(9.600707\,10^{-9}\) |
| \(|\partial_u d_2|\) | \(1.284412\,10^{-4}\) |
| Normalized Jacobian norm of the exact quintic collar correction, for \(|\ell|=1/50\) | \(5.620349\,10^{-8}\) |

For \(E=V\cdot V,\ F=V\cdot U,\ G=U\cdot U\), the opening has \(t=F/a,\ b=\sqrt{G-t^2}>0\). The only free connection entry in the angular defect is
\[
 (e_1)_u\cdot e_2-f_q=\frac{G_v-(F/E)E_u}{2ab}-f_q.
\]
Its enclosure uses the signed difference \(G_v-g_v\) and \((ab)^2-eg=g(E-e)+e(G-g)+(E-e)(G-g)-F^2\). This preserves the cancellation against the original radius \(f\). The tangential components of \(d_2\) are
\[
 d_2\cdot e_1=\frac{E_v-(e_v/e)E}{2ae},\qquad
 d_2\cdot e_2=\frac{2F_v-E_u-(F/E)E_v}{2be}.
\]
Their angular derivatives are enclosed by differentiation. The angular derivative of the moving basis is included in the vector bound. The exact dot products and their signed differences are scalar trigonometric polynomials of degree at most 330. For each such quantity the consumer uses 2304 directed nodes and the factor \(1-(330\pi/2304)^2/2\); all divisions and square roots follow full-circle positive denominator checks.

In the correction \(a_c d_1+b_c d_2\) of the earlier transport proof, quintic Bernstein coefficients give \(|a_c|\le 2|\ell|/5,\ |b_c|\le\ell^2/20,\ |a_c'|\le2,\ |b_c'|\le|\ell|/4\). The outer chart has \(f\ge r\ge 28/25\) since \(0\le y\le1\), \(r=28/25+.75y+b_+ y^6\) and \(b_+>-.389\). The meridian arclength from \(v=.2\) to the actual opening exceeds .02 already by its vertical displacement. The collar lies wholly in the outer chart. These estimates give the last table entry. If a developed uncorrected position has normalized Gram error \(w\) there, exact matching to the literal R433 six-jet increases its upper bound by at most \(2\sqrt{1+w}\,s+s^2\) with \(s=5.620349\cdot10^{-8}\). The proof does not assert that such a development has already closed the full complement or met a prescribed curvature or Gram budget. [Meridian transport and the explicit endpoint match](2026-12-01-3f95-undivided-codazzi-moments-and-position-transport.md)

The executable is 3f95_short_waist_r433_frame_collar.py and takes the actual front archive and an output JSON path. Its SHA-256 is c5f7a31ad59f23adac1bc490a3362fc45798217f8330f6723e86f544034c9bba.
