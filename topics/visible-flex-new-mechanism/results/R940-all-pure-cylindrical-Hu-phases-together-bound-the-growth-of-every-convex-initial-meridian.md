# A complete interval of half-open Hu cylinders restricts every convex initial meridian

Let an actual initial Hu bend have unit-speed transverse meridian \((x(v),z(v))\), horizontal longitudinal curvature \(k>0\), and metric \(J(v)^2ds^2+dv^2\), where \(J=1-kx\). Write \(x'=-\sin\theta\), \(z'=\cos\theta\), with \(\theta(0)=0\). Suppose the initial surface and every surface in the proposed exact motion have reach at least \(R>0\). At every \(h\in(0,k)\) there is an actual phase having a homogeneous pure cylindrical seam on an open longitudinal interval of length at least \(2L\), with tangential, mixed and transverse second-form entries \((h,0,0)\) in the orthonormal seam frame. The interval may be different at different phases. The assigned meridian metric is the same in all phases. Only the patch from the seam through a given positive transverse station is used.

Assume \(J(0)=1\), \(J'(0)=0\), and \(J''>0\) on the open transverse interval used below. Impose the hypotheses of the [C² causal uniqueness calculation](R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md) there. For instance a smooth positive coefficient in \(J''(v)=v^p a(v)\), \(p>0\), \(a(0)>0\), gives a monotone birth and the necessary bound on its logarithmic derivative. A later zero or flat strip requires its own uniqueness argument.

## Eliminating the phase separately at every meridian station

Set \(C(v)=\int_0^v\sqrt{J''(u)/J(u)}\,du\) and \(h_*(v)^2=J'(v)^2+[C(v)/L]^2\). Fix a station with \(h_*<k\). Select an actual phase with \(h_*<h<k\). The homogeneous solution with the specified seam has
\[
 n=\frac{\sqrt{h^2-J'^2}}{J},\qquad m=0,\qquad l=-\frac{J''}{\sqrt{h^2-J'^2}}.
\]
Its two characteristics move longitudinally by the same distance on opposite sides. Since \(J'\ge0\) is nondecreasing, the displacement on either side is at most
\[
 \int_0^v\frac{\sqrt{J''/J}}{\sqrt{h^2-J'(u)^2}}\,du
 \le \frac{C(v)}{\sqrt{h^2-J'(v)^2}}<L.
\]
There is consequently a positive longitudinal margin around a midpoint of the seam. On the inward characteristic domain the actual second form equals the homogeneous one, by the cited uniqueness at birth and continuation in the strictly negative region. The allowable neighborhood and characteristic buffers may depend on the selected phase. No phase-independent lower bound for their size is needed. The geometric reach condition implies \(R|l(v)|\le1\). Letting \(h\downarrow h_*\) now gives
\[
                  RL J''(v)\le C(v).
\]
This estimate couples an entire interval of attainable cylindrical traces. Each station can select a different actual phase.

Since \(J\ge1\), one has \(C'\le\sqrt{C/(RL)}\). Integrate using \(\sqrt{C+\delta}\) and then send \(\delta\downarrow0\). A second integration yields
\[
 C(v)\le\frac{v^2}{4RL},\quad
 J''(v)\le\frac{v^2}{4R^2L^2},\quad
 J'(v)\le\frac{v^3}{12R^2L^2}.
\]
These hold through every station up to which the two explicit upper bounds for \(h_*\) give \(\big[v^3/(12R^2L^2)\big]^2+\big[v^2/(4RL^2)\big]^2<k^2\). Indeed \(h_*(0)=0\), and the preceding inequalities contradict a first equality before this strict upper limit. Where \(C=0\) on the initial point, passage from positive \(v\) avoids division by zero. As an immediate local restriction, a positive birth \(J''\sim a v^p\) needs \(p\ge2\), and \(p=2\) needs \(2RL\sqrt a\le1\).

## The actual bend dimensions

Use \(R=.270259\), \(k=.997/.31\), and a symmetric initial bend of transverse length \(b=.4\pi\), so that \(\theta(b/2)=\pi/2\). Require the convex negative-curvature prefix only through \(v=.30\). In the full-width calculation \(L=.4\). At \(v=.30\), the three explicit bounds are \(C<.208134\), \(J'<.192532\), and \(h_*<.554812<k\). The branch of \(\theta\) issuing from zero stays on the small side of \(\pi/2\) because \(J'=k\sin\theta<k\) throughout the prefix. Thus \(\theta(.30)<.061\). The actual initial meridian is a normal section of the initial bent cylinder: its unit tangent rotates in the plane orthogonal to the longitudinal tangent. Reach therefore gives \(|\theta'|\le1/R\) on all of the remaining meridian. It follows that
\[
 \theta(b/2)< .061+\frac{.2\pi-.30}{.270259}<1.276<\pi/2.
\]
All these inequalities have slack with \(333/106<\pi<355/113\) and \(\sin x\ge x-x^3/6\).

Even a patch of total longitudinal width \(.34\) at each phase is excluded under the same hypotheses. With \(L=.17\), the corresponding bounds at \(.30\) are \(C<.489727\), \(J'<1.065920\), and \(h_*<3.071623<.997/.31\). Since \(k\sin(.35)>1.065920\), the terminal turn is now less than \(.35+(.2\pi-.30)/.270259<1.565<\pi/2\). No choice of the meridian profile under these conditions completes the prescribed turn and the exact motion. The argument gives a constraint on the initial shape, the available longitudinal interval, and all cylindrical traces together. It does not assign a numerical error floor at a finite metric tolerance. A motion whose near face genuinely varies along the longitudinal material coordinate remains outside the homogeneous-trace assumption.

## Curvature may vary along each cylindrical seam

Assume at every \(h\in(0,k)\) that there exists a single phase and an entire interval of width \(2L\) on which the near face is an extrusion of a planar curve, with \(m_0=0\) and \(h\le\kappa(s)\le D h\). For example, on a fixed interval the minimum of the actual seam curvature varies continuously if the family is continuous in spatial \(C^2\). Require the stated contrast bound at the phases used. In addition to the previous hypotheses, assume \(J^3J''\) is nondecreasing on the convex prefix. This condition gives comparison for the spatially varying traces.

Indeed write \(a=J'\), \(c=\sqrt{J''/J}\), \(d\tau=dv/J\), and use the [two characteristic quantities](R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md) \(P=q+w/c\), \(Q=q-w/c\), where \(q=1/n\), \(w=m/n\). The derivative of the source of \(P\) with respect to \(Q\) is \(a(1+c^2P^2)+c_\tau/(2c)\), and the other off-diagonal derivative interchanges \(P,Q\). Both are nonnegative since \(a\ge0\) and \((J^2c)'\ge0\). At birth both variables have the continuous initial value \(1/\kappa(s)\). The same characteristic comparison on an inward domain therefore bounds both variables between \(q_{Dh}\) and \(q_h\), where \(q_H=J/\sqrt{H^2-J'^2}\). The formal upper-curvature comparison \(q_{Dh}\) is defined even if \(Dh>k\). These comparison fields are independent of \(s\), so moving their characteristics introduces no extra spatial derivative in the inequalities. The singular birth comparison follows first from the integrated trace and then from the scalar positive-part bound on the most violated component, as in the cited proof.

The upper bound controls both side speeds by the same integral used before to select \(h>h_*\). The lower bound gives \(|l|=2c^2PQ/(P+Q)\ge c^2q_{Dh}\). Thus the same elimination gives
\[
 R^2(J'')^2\le (D^2-1)(J')^2+D^2 C^2/L^2.
\]
Set \(A=D/(RL)\), \(B=\sqrt{D^2-1}/R\), \(Z=AC+BJ'\). The displayed inequality gives \(J''\le Z\). Consequently \(Z'\le A\sqrt Z+ BZ\) and
\[
 \sqrt Z\le S(v):=\frac{A}{B}(e^{Bv/2}-1),\quad
 C(v)\le\int_0^v S(u)\,du,\quad J'(v)\le\int_0^v S(u)^2\,du.
\]
Use the continuous limit \(S(v)=Av/2\) for \(D=1\). The inequalities again continue while the explicit upper bounds keep \(h_*<k\).

For the actual \(L=.4\) and \(D=43/25=1.72\), 64 right-end rectangles at \(v=.30\) give \(C<.480384\), \(J'<1.095410\), hence \(h_*<1.626<k\). They imply \(\theta(.30)<.35\) and total turn \(<1.565<\pi/2\). The [exact integer check](../scripts/r940_bound_all_longitudinal_Hu_seam_curvatures_in_one_real_phase_and_enclose_the_remaining_turn.js) bounds both coefficients in \(S\) from above, uses a positive Taylor series with a geometric tail, and verifies the final turn with rational bounds on sine and pi. This excludes the specified class even when the longitudinal curvature at each selected phase ranges by 72 percent. The actual exponential opening front with much larger contrast and the two-seam Cartesian correction are different cases.
