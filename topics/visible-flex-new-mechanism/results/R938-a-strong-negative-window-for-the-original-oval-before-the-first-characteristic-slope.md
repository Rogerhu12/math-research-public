# A strong negative-curvature obstruction for the original oval before the first slope threshold

Use the true terminal R938 waist and the new [length .32 negative entrance](R938-a-finite-negative-entrance-and-a-thick-closed-reference-passing-every-mixed-waist-test.md). The positive-branch characteristic solution from the natural inlet already leaves the \(D/10\) curvature budget at physical meridian length \(t=.064\), while \(p'(t)<.00406\). This holds for any classical incoming solution with \(p\ell\to\kappa_w\) and \(m/\sqrt{p''/p}\to0\) uniformly at the waist. It includes a sufficiently regular isometric immersion with \(C^1\) second form up to the waist: \(m(0)=n(0)=0\), \(m_t(0)=n_u(0)/p(0)=0\), and \(\sqrt{p''/p}\) has a simple zero there. The argument below does not supply such a trace condition for every bare \(C^2\) immersion. It concerns the original thin rounded ellipse, whose minimum curvature is close to .029; the separate near-stadium has different boundary data.

## Local characteristic comparison on a short physical arc

Put \(q=\sqrt{p''/p}\), \(d\tau=q\,dt\), \(r=(1+m/q)/(p\ell)\), \(s=(1-m/q)/(p\ell)\), and \(h_r=p'^2+r^{-2},\ h_s=p'^2+s^{-2}\). Up to \(x=t/.32=1/5\), \(p'>0,p''>0,p'''>0\) in the open interval. Thus \(A=(\log(p^2q))_\tau>0\) and \(B=pp'q>0\). The [two transport equations](R938-the-actual-noncircular-negative-shoulder-crosses-its-original-minimum-curvature-slope.md) for \(h_r,h_s\) couple each value to the other with a positive coefficient, with speeds \(s,-r\) in \((\tau,u)\). Their common minimum is bounded below by \(k_0^2\), where \(k_0=\min\kappa_w\). While \(p'<k_0\), both fields \(r,s\) stay positive and bounded above by \((k_0^2-p'^2)^{-1/2}\). Indeed start on a small \(t=\eta>0\) with the positive incoming data, use comparison until a first exit, then let \(\eta\downarrow0\); the initial \(h\)'s converge uniformly to \(\kappa_w^2\). A common upper bound on \(h\) prevents \(r,s\) from approaching zero, and the common positive gap \(k_0^2-p'^2\) bounds them from above. If the classical solution already ceases to be regular earlier, it has not furnished the proposed classical development through this station.

Every backward characteristic from the least-curved label at time \(t\), including any switch between these two families, has its inlet foot within arclength
\[
 J(t)=\int_0^t \frac{q(y)}{\sqrt{k_0^2-p'(y)^2}}\,dy
\]
of that label. In the backwards cone with side speeds given by this common upper bound, the cooperative transport comparison gives \(h_r,h_s\le k_+^2\) at its tip if the inlet curvature is at most \(k_+\) on the base. To see this, first start at \(t=\eta\) and compare to a constant on the shrinking cross-sections of that cone. On a first positive departure of either component its source difference has the nonpositive sign at the common maximum; the speed bound prevents entry from outside. One may enlarge the base by an arbitrarily small amount, apply the same comparison with the true data on \(t=\eta\), and tend to zero, using uniform continuity of the incoming values. This is local in arclength and needs no mirror condition on the continued cap.

At the tip the true meridional principal-direction component satisfies by Gauss
\[
 n=-\frac{2p''rs}{r+s},\qquad
 |n|\ge\frac{p''}{\sqrt{k_+^2-p'^2}} .                                    \tag{1}
\]
It follows from the two separate lower bounds on \(r,s\), without setting \(m=0\).

## The original oval and a numerical margin with rational checks

Let \(b=.035\) in this paragraph only. The horizontal semiaxis factor is \(c_e=.76(\pi/2)/E\), where \(E=\int_0^{\pi/2}\sqrt{\cos^2 y+b^2\sin^2y}\,dy\). One has \(1\le E<1.00372\): on \(\cos y\ge b\) use integrand \(\le\cos y+b^2/(2\cos y)\), and on the remaining interval use \(\le\cos y+b\). Thus
\[
 E\le1+\tfrac12 b^2\log(2/b)+b\arcsin b
 <1+\tfrac12 b^2(4.05)+b(.03502)<1.00372 .
\]
For example \(e^{4.05}>2/b\) follows from the first 13 nonnegative exponential-series terms, and \(\sin(.03502)\ge .03502-(.03502)^3/6>b\). With \(3.14159<\pi<22/7\) one gets \(1.189<c_e<1.195\). The upper estimate can be tightened to \(c_e<1.194\) using \(\pi<3.14160\). Hence \(k_0=(.24+c_e/b)^{-1}>.0291\).

Here \(p'=.07 S(x)\), \(S=10x^3-15x^4+6x^5\), so at \(x=.2\) the values are *exactly* \(p'=.0040544\), \(p''=.168\). Since \(p\ge1\) and \(p'\) increases,
\[
 J(t)\le \frac{\sqrt{30(.07)(.32)}(x^2/2-x^3/3)}
                 {\sqrt{.0291^2-.0040544^2}}<.495 .
\]
For any material arclength within .495 from the low end, the [true support-coordinate estimate](R938-a-weak-positive-curvature-window-at-the-true-straight-oval.md) gives
\[
 \kappa_w\le\frac{b}{.24b+c_e[1-(.495/c_e)^2]^{3/2}}<.039 .
\]
For a rational verification, \(1-(.495/1.189)^2>.826\), \(\sqrt{.826}>.908\), and \(.039[.24(.035)+1.189(.826)(.908)]>.035\). In (1) this gives \(|n|>.168/\sqrt{.039^2-.0040544^2}>4.33\).

The diameter of the *same complete reference* is greater than 2.32. Use the point halfway along its positive-turn interval. Its radius is \(1.0112+.60[.07/2-.97(5/64)]>.986\). On the first entrance \(z(L)>.005+.32(.9975)>.3241\). During the first half-turn \(|p'|\le.415\), so \(\sqrt{1-p'^2}\ge1-.525p'^2\). On the subintervals of normalized lengths \(1/4,1/8,1/8\) ending at \(1/4,3/8,1/2\), monotonicity of \(p'\) gives respective absolute bounds .07, .20 and .415. Consequently \(z>.3241+.60[.5-.525(.25(.07)^2+.125(.20)^2+.125(.415)^2)]>.615\). The opposite reflected point yields \(D>2\sqrt{.986^2+.615^2}>2.32\), independently of the later sphere radius. Thus a target reach \(D/10\) requires \(|n|\le10/D<4.311\), contrary to the established station bound.

The reference's initial reach and [all positive mixed angular projections from the waist](R938-a-finite-negative-entrance-and-a-thick-closed-reference-passing-every-mixed-waist-test.md) continue to hold. The localized negative-curvature transport detects the missing strong condition on this terminal boundary.
