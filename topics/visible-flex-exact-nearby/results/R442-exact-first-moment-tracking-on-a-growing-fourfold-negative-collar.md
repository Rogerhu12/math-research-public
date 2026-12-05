# R442. Exact first-moment tracking on a growing fourfold negative collar

On the actual gripped fourfold disk of R435 extended through the finite strict negative band of R436, the terminal part of the band can be replaced by a smooth strictly negative continuation on which the material sine-four coefficient of the physical mixed curvature vanishes identically on an interval of positive length. More generally a sufficiently small smooth time function can be prescribed for that coefficient multiplied by the orbit radius. The disk remains embedded, its complete ordered normal balls have radius \(0.16\), and the tilted support gap of its complete image exceeds \(0.2684\).

Use meridian arclength \(s\), orbit radius \(w\), \(d\tau=ds/w\), \(u=w_s\), \(k=w^2K\), \(Q=wC>0\), and \(P=wM\). Gauss and Codazzi yield
\[
 Q_\tau=P_\theta+uS,\qquad P_\tau=S_\theta-uP,\qquad
 S=(P^2+k)/Q,\qquad u_\tau=-k,\qquad w_\tau=uw .
\]
Let \(p=[P]_{\sin4}\), \(B=[P^2/Q]_{\cos4}\), \(T=[1/Q]_{\cos4}\), using the material angle. Thus \(p'=-4(B+kT)-up\). At the genuine transverse zero of R440 the nominal complete angular enclosures give
\[
 .035389<B<.053607,\qquad 11.0631<T<11.3336,\qquad
 -.00479<-B/T<-.00315.
\]
Every original closed time cell that could contain the zero is included in these bounds. The fixed smooth metric connections and the sufficiently small fixed R435 surgery preserve the strict inequalities by continuity. At \(k=0\) the limiting circle has rank-one shape norm below \(3.5254\), and at \(k=-.39^2\) the norm is below \(3.57\). Affine dependence of the meridian shape entry on \(k\) and convexity of the norm give a strict common \(3.58\) bound over the whole transition after these perturbations.

For a sufficiently small smooth \(y\) with \(y(0)=0\), put
\[
 k_y=-[B+(y'+uy)/4]/T.
\]
Take start times on either side of the transverse actual zero and smoothly blend \(k=-.39^2\) to \(k_y\) on a fixed short interval. Use the terminal end of this interval as elapsed time zero for \(y\), extending it smoothly backwards across the blend. All controls are strictly negative. The two principal speeds \((P\pm\sqrt{-k})/Q\) are separated with a smooth symmetrizer; the integral functionals defining the scalar control depend locally Lipschitz-continuously on the states without loss of a spatial derivative. Upon rescaling the transition width to one, explicit symmetrizer variation stays bounded while the spatial and source terms carry the width. The smooth solution exists uniformly for this family of starts and changes by \(O(\mathrm{width})\) in one lower Sobolev norm. The two true exit values of \(p\) retain their opposite signs. An intermediate start therefore gives \(p(0)=0\) exactly. From there the strictly hyperbolic equations with \(k=k_y\) continue for a fixed positive time and obey \((p-y)'=-u(p-y)\). Thus \(p=y\) on the whole interval, in particular \(M_4\equiv0\) for \(y=0\). Flat frame transport propagates the attaching frame and all angular periods. The bound on the total added length from the R436 strict entrance remains \(0.0523\); its height barrier, short-geodesic estimate \(3.61(0.32/0.371)<\pi\), and support estimate apply to the entire disk.

A subsequent ordinary reflection waist needs \(u=0\) and the full material \(M=0\). If \(p=0\) at both ends of a continuation starting with \(u_{\rm in}>0\) and ending at a waist, its equations require
\[
 \int k\,d\tau=u_{\rm in},\qquad \int wTk\,d\tau=-\int wB\,d\tau .
\]
In particular, when \(B\ge0\) and \(0<l\le wT\le L\) with \(L>l\), the negative variation satisfies \(\int\max(-k,0)\,d\tau\ge(lu_{\rm in}+\int wB\,d\tau)/(L-l)\). The constructed interval has \(k<0\) and growing \(u>0\). The remaining shear modes and the terminal radius derivative still need to be matched.

The full [proof with the geometry and transition estimates](../notes/2026-12-06-e68bc6c3-negative-first-moment-feedback.md) and [integer certificate](../notes/2026-12-06-e68bc6c3-negative-first-moment-feedback.mjs) give the three retained time boxes, the complete true angular enclosure, and the shape calculation. They use the R436 nonlinear certificate and R440's isolated actual zero.

## The second shear moment initially decreases during exact first-moment tracking

Use \(B_j=[P^2/Q]_{\cos j}\), \(T_j=[1/Q]_{\cos j}\), \(Y=w[P]_{\sin4}\), \(Z=w[P]_{\sin8}\) and \(R=T_8/T_4\). Integration of the full Codazzi equation gives
\[
 Z'-2R\,Y'=-8w H,\qquad H=B_8-RB_4 .
\]
This identity holds for arbitrary radial control while \(T_4\ne0\). The [additional integer observer](../notes/2026-12-06-e68bc6c3-second-moment-feedback-balance.mjs) uses the complete true R436 error and exactly the three time boxes containing the R440 zero candidates. The new interval test on the fixed trial polynomials gives
\[
 .01077<B_8<.02015,\quad 1.4961<T_8<1.6876,\quad
 .1335<R<.1508,\quad .00269<H<.01542,\quad [P]_{\sin8}>.22128.
\]
For the last inequality the unshortened lower endpoint is \(0.22128252454580752\). The sides are strict, so the actual R435 perturbation and the sufficiently short R442 matching transition can be selected to retain \(H>0\), \(Z>0\) and \(w'>0\) on a short true tracking interval. On \(Y\equiv0\) there \(Z'<0\) and the positive physical coefficient \(M_8=Z/w^2\) strictly decreases. The interval does not exhaust its remaining positive value.

If a subsequent continuation ends with \(Z=0\) and starts and ends with \(Y=0\), and \(T_4\) stays separated from zero, it must satisfy the full balance
\[
 Z_{\rm in}=8\int wH\,d\tau+2\int Y\,dR .
\]
Both the independent higher angular modes and the separate radial waist requirement remain in the closing problem.
