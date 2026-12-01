# A finite exact deformation on the full marked rolled annulus

For every real \(0\le t\le1/200\), the complete marked annulus \(1\le r\le51/50\) in the equal-length construction is an embedded \(C^2\) surface. Its induced metric is exactly its initial induced metric, including all four normal mark germs on the two copies. At the final parameter the distance between the two distinguished upper centers increases by more than \(1.07444\,10^{-7}\). The absolute principal curvatures on both marked annuli are below 2.598.

The bare data, two compactly supported variation functions \(p,q\), antipodal extension and true ruling inverse are defined in the [construction](2026-12-01-3f95-exact-moving-marked-rolled-collar.md). The present quantitative assertion concerns exactly that construction. The fixed metric on the marked disks is their initial normal-graph metric. The full closed waist requires additional inner-wall and shoulder continuations. Its global material displacement and complete normal tube remain open for this input.

## Exact compensation over an explicit interval

Put \(L(t,s)=\int_I [w(\ell_0+tp+sq)-w(\ell_0)]\) and write \(D=e_\theta(\pi/3)\). The derivative in \(s\) is computed after integration by parts. On the entire rectangle \(0\le t\le1/200,\ |s|\le1/10000\) it belongs to \([.00279757,.00347770]\). At \(s=0\) the exact first derivative in \(t\) vanishes by construction. Regard \(w=\|(\cos \ell,\ell')\|\). The second variation in the direction \(p\) consists of the squared orthogonal projection of \((-\sin\ell\,p,p')\) divided by \(w\) and a term of absolute size at most \(p^2\). Since \(w>.96\), its absolute value is at most \(4(p^2+p'^2)\). Thus \(|L(t,0)|\le 2t^2\int_I(p^2+p'^2)\). At \(t=1/200\) the right side is below \(1.580\,10^{-7}\), while the available compensator variation is more than \(2.797\,10^{-7}\). Strict monotonicity and the implicit function theorem now give the unique smooth root for the entire parameter interval, with \(|s(t)|<2.3t^2\) for \(t>0\) and \(s(0)=0\).

At \(t=1/200\) the length residual at \(s=-.0000087\) is below \(-1.06078\,10^{-9}\); at \(s=-.0000080\) it exceeds \(1.12729\,10^{-9}\). Throughout this narrower bracket the directed projection of the two-center chord change onto its original unit direction \(D\) exceeds \(1.07444929\,10^{-7}\). Indeed the protected end frames are unchanged and the integrated component is
\[
 \frac{r_0}{k}\int_I \cos(\xi-\pi/3)
       \{\cos(\ell_0+\delta)[w(\ell_0+\delta)-w(\ell_0)]
                 +w(\ell_0)[\cos(\ell_0+\delta)-\cos\ell_0]\}\,d\xi .
\]
The original chord points along \(D\), so the change of its norm is at least this projection. The two centers have different intrinsic image signatures given by the Hölder exponents of the second derivatives. Together with compactness this proves a strictly positive unlabelled rigid-motion quotient distance for the marked image pair.

## All material radii, angles and phases

The certificate encloses the original mean speed in \((1.0004880351,1.0004882850)\). For \(A=1/64\), write \(w^2=1+v\). The inequalities \(x^2-x^4/3\le\sin^2x\le x^2\) give \(4A^2\le\mathbb E v\le 4A^2+A^4/8\), and \(\mathbb E v^2\le33A^4\) follows from \(|v|\le A^2(1+8\cos^2(3\xi))\). Taylor's theorem bounds the quadratic remainder of \(\sqrt{1+v}\) in absolute value by \(1001v^2/8000\). Exact length compensation preserves the same mean speed.

The moving supports are covered by 256 closed angular panels and twelve closed time intervals on each side. Outside the supports all possible original values are covered by four choices of signs over a whole trigonometric quadrant. Both antipodal moving sectors are evaluated. With \(d=\ell'\), \(c=\cos\ell\), \(h=\sin\ell\), the enclosure uses \(U=(c^2+2d^2)h+c\ell''\), \(\beta=-kU/(\lambda w^3)\) and the true derivative in material angle \(u\). It gives \(|\beta|<4.434\), discriminant \(>.2058827\) and ruling Jacobian \(>.2745943\) over the full radial interval. The absolute nonzero principal curvature \(\lambda(1+\beta^2)/J\) is below 2.170823 there. On the actual mark supports the entire marked patch moves by translation; its two principal curvatures are therefore bounded by the original R427 bound 2.598. The other principal curvature vanishes on the bare ruled region.

For completeness, translate each time slice so \(\gamma(0)=r_0e_r(0)\). The speed bounds \( .999876 < w < 1.001099\) imply \(|u-\xi|<.007\). With \(|\ell|<.016\), \(|\ell'|<.047\) we get \(\|T-e_\theta(u)\|<.023\). From \(T_\xi=-c e_r(\xi)+d(-h e_\theta(\xi)+c e_z)\), \(N=T_\xi/w\), \(e=(-N+\lambda T\times N)/k\), it follows that \(\|e-e_r(u)\|<.090\). Integrating on the shorter arc from 0, using closure for the complementary arc, bounds \(\|\gamma(u)-r_0e_r(u)\|<\pi r_0(.023)\). Since \(|v|<.028\), the full bare map is within .081 of its planar polar position. Its differential sends \(e_r(u),e_\theta(u)\) to \(e,T\); in particular each polar unit derivative differs from the planar one by less than .113. Adding the marks increases the position bound by less than \(6\,10^{-9}\) and each first-derivative bound by less than .000117, using the R427 height and gradient bounds on those translated patches. The marked horizontal Jacobian remains positive: the two planar unit columns each change by less than .114. The horizontal polar angle strictly increases on every material circle, since the angular tangent differs from its planar value by less than .114 and the position differs by less than .082. The winding is one by the straight-line homotopy to the planar position. At a fixed world polar angle, the horizontal radius then strictly increases with material radius by the positive Jacobian. This proves global injectivity, including both boundary circles.

## Reproduction

Run the JavaScript consumer at source commit **336cde7875be33f58dfb11093147d1cf11f4adca**.

```sh
node 3f95_strong_waist_moving_collar_finite_certificate.cjs 256 12
```

The definite integrals on the moving sector use interval Taylor coefficients up to order four, bounding each integral by \(h[f(m)+h^2 c_2(m)/12+h^4c_4(I)/80]\). Rational endpoints, arithmetic, Taylor sine/cosine and bracketed square roots are outward enclosed. The independent physical implementation at **73603564df79bfd9b8ac814d0e3b276d4e19bdda** was actually run on four nonzero parameter values, including the final value, in run 46577235119/job 142402671651. Its endpoint chord change was \(1.0872939068350\,10^{-7}\); the largest sampled relative Gram defect was \(1.214\,10^{-15}\). The measured first and second jets of the protected marks had zero difference, and comparison of the physical position derivatives against centered differences was within \(1.431\,10^{-7}\). These observed numbers and the separate complete directed estimates above use the same defining functions.
