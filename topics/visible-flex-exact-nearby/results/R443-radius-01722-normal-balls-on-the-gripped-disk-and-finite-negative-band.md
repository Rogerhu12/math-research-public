# R443. Radius 0.1722 ordered normal balls on the complete gripped disk and finite negative band

The genuine finite negative continuation attached to a sufficiently small fixed R435 gripped disk in R436 has
\[
 |q-p|^2\ \ge\ .3444\,|N(p)\cdot(q-p)|
\]
for every ordered pair of points in the complete enlarged disk, including its boundary. A subsequent closed surface of diameter at most \(5.74\) already meets the \(0.03D\) surface-normal test on these pairs. Pairs involving the remaining closure still require checking.

## Frame on the true full angular and time boxes

Use the notation of R436, so that the physical invariants are \(Q_c=wC\), \(P_c=wM\), \(S_c=wL=(P_c^2-\kappa^2)/Q_c\), with \(\kappa=.39\). For orthonormal tangent vectors \(e_s,e_\theta\) and the upward unit normal \(N\), put \(U=e_s\cdot e_z,\ V=e_\theta\cdot e_z,\ n=N\cdot e_z\). The meridians are geodesics and the intrinsic angular unit vector is meridian-parallel. At a fixed *material* angle the frame therefore obeys the skew-symmetric system
\[
 U_\tau=S_c n,\qquad V_\tau=P_c n,\qquad n_\tau=-S_c U-P_c V.
\]
In particular \(|U|,|V|,|n|\le1\) on every time leaf. R436 already proves the positive sign of \(n\) on the whole band. For its Riemann invariants \(A,B_-\), the exact coefficients used here are
\[
 P_c=\kappa(A+B_-)/(A-B_-),\qquad S_c=2\kappa A B_-/(A-B_-).
\]
All enclosures include the parent certificate's \(10^{-5}\) physical-field error.

On the incoming developable shoulder, a ruling starts at frequency-four angle \(v\) on the unit circle. The R433 data give the initial components
\[
 U_0=(a+b\cos v)/\sqrt E,\quad V_0=-4f\sin v,\quad
 n_0^2=1-(a+b\cos v)^2/E-16f^2\sin^2v
\]
at its foot. The symbols \(a,b,f,E\) are the exact R433 parameters. The normal is unchanged along the ruling. The receiving material frequency-four angle at \(w=1.55\) is \(v+4\sqrt E\,\delta\) with \(\tan\delta=\ell\sin\beta/(\sqrt E+\ell\cos\beta)\), the exact ray development in R436. In the flat developed plane the outgoing radial coordinate frame is rotated by \(\delta\) from the foot frame. Hence the two incoming height components at the negative band are \(U_0\cos\delta+V_0\sin\delta,\ -U_0\sin\delta+V_0\cos\delta\).

The [integer observer](../notes/2026-12-06-e68bc6c3-fourfold-negative-frame-normal.mjs) checks all material angular cells. For a trial foot at each cell center it bounds the actual outgoing-angle residual by the original integer trigonometry. The proven lower derivative \(0.222\) of the ray map converts the residual plus the material half-cell width into a foot enclosure. Thus the initial floating bisection only chooses trial centers. The polynomial in \(c=\cos v\) for \(n_0^2\) is strictly decreasing on \([-1,1]\). Its lower bound at \(c=1\) is included even in cells touching that extremum.

On one closed time leaf of width \(h\), let \(P_c,S_c\) denote the full leaf intervals. Starting with interval components \(I_U,I_V,I_n\), enlarge \(I_U,I_V\) by \(h|S_c|,h|P_c|\), respectively, and \(I_n\) by \(h(|S_c|+|P_c|)\), intersecting with the unit-component intervals. These boxes contain every intermediate point by the skew system. Evaluating the three right-hand sides on these boxes, a further interval integration with \(h\) encloses the end frame; multiplying the third derivative by \([0,h]\) bounds the normal on the *entire* leaf. The original Chebyshev time cells run from right to left in the storage order, so the observer walks them in reverse and encloses their individual widths using the integer cosine table. It uses the true R436 space-time polynomial enclosures without rerunning its successful nonlinear residual test. Its fixed input is pinned by SHA-256.

A native run on 1024 angular cells and eight full time leaves on each of the six slabs reported the following lower endpoints, with the threshold comparison carried out on the integers:
\[
\begin{split}
 \inf_{\text{all six slabs}}n &> .39430094,\\
 \inf_{\theta}n_{\text{six consecutive ends}} &>
 (.40245907,\ .41045664,\ .41637159,\ .42105469,\ .42496481,\ .42838552).
\end{split}
\]
The rounded output before shortening was
~~~json
{"angularCells":1024,"slabTimeCells":8,"initialMinimum":0.39430094182826503,"wholeStripMinimum":0.39430094182826503,"slabEnds":[0.40245907580710427,0.41045664901522705,0.41637159268540996,0.4210546919627919,0.42496481613418247,0.4283855225948943]}
~~~
The norm and true angular traces converge in the R436 connector and fixed strictly negative evolution when the incoming R435 hole and the two joining widths are sufficiently small. The zero-width limiting entrance is the computed shoulder frame. The connector frames stay close to that entrance throughout their lengths. All actual shoulder and belt vertical normals can therefore be kept above \(0.3941\), with the whole core above \(0.381\). These strict estimates apply to the complete negative continuation and any earlier truncation, including the R440 transverse zero. They persist on the R442 replacement if its new pieces are sufficiently short, since those frames start at a late negative-band section with a strict margin and change continuously.

## Complete ordered pairs on the actual disk

On the old R435 core and shoulder the R437 curvature observation and the R435 construction give \(\|{\rm II}\|<3.23\). The temperate Hu core and exterior sleeve have limiting respective bounds \(1,2H<2.04\). The original outer positive core and flat shoulder use the R437 physical bounds with strict slack. On the short flattening join \(L=(M^2+K)/C\) is affine in \(K\) at the limiting entrance \(C,M\); convexity of the shape norm preserves the bound between its two limiting endpoint matrices. The R436 negative pieces and their connector obey \(\|{\rm II}\|<3.58\). In the R442 replacement the convex interpolation bound and its shorter continuation yield the same estimate.

Let \(b=.1722\). For \(|q-p|\ge2b\) the assertion follows from \(|N|=1\). Both points in the old R435 disk already satisfy the stronger radius \(.185\) ordered inequality of R437. This includes all old boundary pairs.

If one endpoint is on the new pieces, its height is \(>1.37\); the other endpoint's height exceeds \(1.37-.3444=1.0256\). The complete actual domain still projects to a convex region. Its lifted straight segment has length \(<.3444/.381<.904\). The same upper bound holds for a minimizing geodesic on the complete disk, again by strict intrinsic boundary convexity. Any path reaching the original inner cut, of height \(<.627\), would have length \(>(1.37-.627)+(1.0256-.627)>.904\). The same argument excludes the arbitrarily short original flattening connector, increasing the cut height slightly within this strict margin. Thus *both* the lifted segment and the minimizer stay on the true outer shoulder or new pieces. The former now has the improved length bound \(.3444/.3941\) by the stronger normal estimate. The latter obeys that same bound by minimality and has curvature below \(3.58\) along its entire length. Since \(3.58(.3444/.3941)<\pi\), the short-geodesic inequality gives \(|N(p)\cdot(q-p)|\le 3.58\,|q-p|^2/2\). This implies the claimed ordered normal balls since \(3.58b<1\). Interchanging the endpoints gives the reverse order too. The argument concerns the actual fixed gripped disk after perturbation, with its own positions and minimizing paths.

