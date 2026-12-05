# R440. A transverse first mixed-curvature zero on the true fourfold negative band

**Proved on the actual finite band and with the R435 open grip.** On the entire last time slab of the R436 band the first allowed material sine coefficient of its mixed curvature is strictly increasing. For a sufficiently small fixed choice of both joining layers and the grip surgery, its derivative with respect to \(\tau\) exceeds \(3.98\) throughout \(.0275\le\tau\le.033\). The opposite true endpoint signs therefore select **one and only one** zero on that slab. This makes its time a stable scalar control at this actual negative interface.

## Identity and certified bounds

Use \(P=wM,\ Q=wC,\ S=(P^2-\kappa^2)/Q,\ u=w'\) and \(\kappa=.39\) in the [full negative evolution](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-finite-negative.md). Write \(p=[P]_{\sin4}\), \(m=[M]_{\sin4}\). The first coefficient is measured in the original material angle, and
\[
 p'=-4[S]_{\cos4}-up,\qquad m'=(p'-up)/w .
\]
This follows by integrating \(P_\tau=S_\theta-uP\) by parts. The [whole-slab proof](../notes/2026-12-06-e68bc6c3-fourfold-negative-moment-transverse.md) uses the unrestricted Riemann-invariant enclosures for the physical solution. On each space-time cell it evaluates \(S=2\kappa AB/(A-B)\) and \(P=\kappa(A+B)/(A-B)\) directly. It integrates the appropriate sine and cosine with an interval enclosure over the entire angular cell, so the new derivative estimate requires no derivative error bound for the trial field.

The nominal exact band satisfies, on its *entire* last time slab,
\[
 -1.75020<[S]_{\cos4}<-1.57861,\qquad
 -.01804<p<.02460,\qquad
 6.32100<p'<6.99061 .
\]
Since \(w<1.58,\ u<.549\), this gives \(m'>3.99\) everywhere on the nominal slab and \(m'>4\) at its zero. The scalar identity is continuous in the actual zeroth-order fields on the separated R436 hyperbolic chart. The strict derivative and sign margins therefore persist, with \(m'>3.98\), after choosing the true smooth connections and the sufficiently small fixed R435 gripped disk. This uses real continuous dependence of the exact hyperbolic solution. The induced shape on the outer collar of the gripped disk need only converge to the donor.

For any two nearby actual moment histories in this chart retaining these strict bounds, their zero times differ by at most \(\|m_1-m_2\|_\infty/3.98\). For a differentiable parameter family, the time derivative with respect to that parameter is given by the ordinary implicit formula with denominator \(\partial_\tau m\). This realizes elimination of one physical coefficient when the terminal time of this negative segment is free. Its true orbit radius still has positive derivative there; a subsequent terminal geodesic or full opposite cap must satisfy its own curvature and closure rows.

## Integer program and joint receipt

The [supplementary program](../notes/2026-12-06-e68bc6c3-fourfold-negative-moment-transverse.mjs), Git blob `0f9082dec9ab99b2a65748c86a23045354e904b6`, uses the [R436 kernel](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.mjs), Git blob `a21dc8bfb8a4b851b94283bba263e353d76d9644`. The proof-note blob is `acda61bec8e8d1374383ea7914ed4cd958657f7a`. From the topic directory run

~~~sh
node notes/2026-12-06-e68bc6c3-fourfold-negative-moment-transverse.mjs --with-primary
~~~

The joint mode verifies the original true aperture, complete polynomial residual and hyperbolic continuation first. It then reuses those very same polynomial arrays and true \(10^{-5}\) enclosures in 8,192 angular cells and 32 time-phase intervals on the last slab. The supplemental pass asserts the strict decimal inequalities above by integer comparisons. Its final native output was

~~~json
{"flux":[-1.750194897018696,-1.5786180502703182],"moment":[-0.018036334431707435,0.02459584037879918],"derivative":[6.321020216976378,6.990601478658251]}
~~~

The native joint command exited successfully. The displayed decimals merely render the enclosed integer endpoints.
