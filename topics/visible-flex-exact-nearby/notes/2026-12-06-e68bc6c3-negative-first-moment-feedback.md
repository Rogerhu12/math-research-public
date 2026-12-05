# Exact tracking of the first physical shear moment on a growing negative collar

Use the R436 full fourfold equations in \(d\tau=ds/w\), leaving the rotational Gaussian control \(k(\tau)=w^2K\) free. Write \(u=w_s,\ Q=wC,\ P=wM\). For all smooth states with \(Q>0\) they become
\[
 Q_\tau=P_\theta+uS,\quad P_\tau=S_\theta-uP,\quad
 S=(P^2+k)/Q,\quad u_\tau=-k,\quad w_\tau=uw.
\]
Put \(p=[P]_{\sin4},\ B=[P^2/Q]_{\cos4},\ T=[1/Q]_{\cos4}\), taking Fourier coefficients on the true material circle. Integration by parts gives exactly
\[
 p_\tau=-4(B+kT)-up.
\]
Whenever \(T\ne0\), the radial control
\[
 k_y=-\{B+(y'+uy)/4\}/T                                      \tag{1}
\]
therefore gives \((p-y)'=-u(p-y)\). All angular modes enter \(B,T\). The radial metric is determined by this one scalar and the displayed \(u,w\) equations.

## A strictly negative receiving state on the R435--R436 disk

The R440 zero on the last R436 slab is transverse and unique. The [whole angular and time calculation](2026-12-06-e68bc6c3-negative-first-moment-feedback.mjs) keeps every closed time phase cell of R436 on which the interval for \(p\) includes zero. There are three. From the already proved true error \(10^{-5}\) and the original invariants \(A,B_-\) (here \(B_-\) denotes the second Riemann invariant), it integrates
\[
 P^2/Q=\kappa(A+B_-)^2/[2(A-B_-)],\qquad 1/Q=(A-B_-)/(2\kappa)
\]
against the first cosine in \(\phi=4\theta\). These direct formulas avoid cancellation of two much larger moments. On all the retained cells,
\[
 .035389<B<.053607,\qquad 11.0631<T<11.3336,\qquad
 -.00479<-B/T<-.00315 .
\]
On the same complete angular circle the shape at \(k=0\), holding \(C,M\) fixed, is positive semidefinite and rank one. Its norm is
\[
 C(1+(M/C)^2)=\frac{\kappa[4+(A+B_-)^2]}{2w(A-B_-)}<3.5254 .
\]
A lower bound for \(w\) in this last test is \(1.55(1+u_0\cdot .0275)\), from \(w_\tau=uw\). The bounds at \(k=-\kappa^2\) give norm \(<3.57\) by R436. At a fixed circle \(L=(M^2+k/w^2)/C\) is affine in \(k\), so the operator norm remains \(<3.57\) on the entire segment \([-\kappa^2,0]\) at these states. The genuine fixed smooth connections and sufficiently small fixed R435 surgery preserve all the strict signs, and can preserve a \(3.58\) upper norm bound by the R436 continuations. Continuity also gives an open time neighborhood of the chosen actual zero with \(T>0\) and \(-B/T\) in a fixed compact subset of \((-\kappa^2,0)\). Global numerical optimality of this neighborhood is unnecessary.

## A smooth connection to observation control

In that neighborhood choose two original terminal times on opposite sides of the R440 zero. Their actual \(p\)'s have opposite strict signs. Take a smooth nondecreasing cutoff \(\chi\) on \([0,1]\) equal to zero near the left end and one near the right end. From any start time between the two selected times evolve on a short fixed width \(\delta>0\), with \(\xi=(\tau-\tau_{\rm start})/\delta\) and
\[
 k=(1-\chi(\xi))(-\kappa^2)+\chi(\xi) k_y.
\]
First use \(y=0\). For more general tracking, fix any sufficiently small smooth \(y\) of the elapsed time from the *exit* of this connection, with \(y(0)=0\); smoothly extend it a short distance to earlier elapsed times and use it already in the displayed blend. Small \(C^2\) norm suffices for the stated receiving neighborhood, and in particular keeps both choices of \(k\) strictly negative. This treatment permits \(y'(0)\ne0\) while matching the Gaussian curvature continuously.

With \(k<0\) and \(Q>0\) the principal matrix for \((Q,P)\) has distinct real eigenvalues \((P\pm\sqrt{-k})/Q\) and a smooth positive symmetrizer. The feedback depends smoothly on finitely many bounded integral functionals of \(P,Q\), and on scalars \(u,y,y'\). Its spatial derivative is zero. The standard one-dimensional symmetric-hyperbolic energy and Picard argument applies in \(H^m,\ m\ge4\): freezing the state freezes those moments as time-dependent scalars; the difference of feedback values is bounded by the difference of the states in \(H^{m-1}\), uniformly where \(T\) stays separated. Differences of equation coefficients multiply a bounded spatial derivative of the preceding iterate. The time derivative of the symmetrizer includes the time derivative of these moments, bounded from \(H^m\), the equations, and \(y''\). Energy commutation at fixed higher orders propagates smooth data. In the connection use \(\xi\) as the clock: all spatial transport and source terms then carry \(\delta\); the explicit cutoff derivative in the symmetrizer is bounded independently of \(\delta\). On the fixed \(\xi\)-interval the energy satisfies the ordinary bounded-coefficient Gronwall estimate, and the state changes by \(O(\delta)\) in \(H^{m-1}\) by integrating the equations. More explicitly the explicit symmetrizer variation costs at most a fixed constant times the energy while the state-dependent coefficient, commutator and source terms cost \(\delta\) times a locally bounded polynomial in the energy. Bootstrap first on a fixed larger upper norm on this unit interval, then on the low-state neighborhood by the \(O(\delta)\) estimate. Existence, the outflow estimate and continuous dependence on the chosen start time are uniform on the indicated compact set of starts.

It follows that, for all small enough fixed \(\delta\), the true exit \(p\)'s for the two endpoint starts still have opposite signs. Varying the start time selects an actual exit with \(p=0\). Continue on \(k=k_y\) for a sufficiently small fixed positive time by the same strictly hyperbolic theorem. Then \(p=y\) on that entire interval by (1). In particular \(y=0\) gives \(M_4=p/w=0\) on an open band of positive meridian length. For \(w>0\), \(u_\tau=-k\) gives \(w_{ss}=-k/w\), hence \(-w_{ss}/w=k/w^2\) is the intended radial Gaussian curvature of the reconstructed metric. The cutoff makes \(k\) agree at the joins. Both fundamental forms and the frame/position jets match by Gauss and Codazzi. Angular period and all spatial monodromies propagate from the actual initial frame by flatness and periodicity. The fourfold reflections persist by uniqueness. The R435 central open grip is retained.

## Geometric margins

Take the two starts arbitrarily near the actual R440 zero, strictly inside its last time slab, and then take the connection and tracking interval short enough. On these new pieces the full shape norm is below \(3.58\), by the convex interpolation bound at the limiting circle and continuity on the whole small construction. The vertical normal, vertical meridian speed, positive orbit curvature, outward orbit slope and the convex projected boundary have the R436 strict margins by the same continuity (the evolved states, frame and positions vary only a small amount on the new pieces). The strict time gap before the old upper face allows the *total* meridian length from the original strict entrance, including the blend and new interval, to remain below \(.0523\). For a chord shorter than \(.32\) meeting the new pieces, the R436 lifted segment bounds the intrinsic distance by \(.32/.371\); both endpoint heights again exclude any minimizing geodesic entering the old inner cut. The curvature bound below \(3.61\) along its true outer shoulder and the new pieces gives \(3.61\ell<\pi\). The same R436 geodesic-chord argument proves the full ordered normal balls of radius \(.16\), using R435 on the old disk. The complete tilted support gap remains \(>.2684\) by the length budget from the original R433/R435 disk; stronger inherited strict bounds at the zero can likewise be retained with an arbitrarily small decrease by continuity of the sets. For sufficiently short extension the projected parallels are still strictly convex and outward nested, giving an embedded disk. Here \(u>0\) and \(k<0\); a terminal geodesic and the remaining material curvature conditions are not supplied by this interval.

The supplemental native run used the same R436 kernel, SHA-256 `29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add`, whose full verifier was rerun on these deterministic inputs for R440. The new program also accepts `--with-primary` to run that full verification and the new readout on the same in-memory arrays. Its supplemental receipt was

~~~json
{"possibleTimeCells":3,"squaredShear":[0.03538972731121163,0.05360665235010349],"inverseQ":[11.063116931494283,11.333496125972406],"gaussianControl":[-0.0047886686806512925,-0.003159245092202562],"zeroControlShape":3.52538791349084}
~~~
