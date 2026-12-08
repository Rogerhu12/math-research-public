# A circular part of a flat waist forces the subsequent negative-curvature development

Let a spatial $C^2$ immersion on the positive side of a waist have first fundamental form $dl^2+J(l)^2ds^2$, where $J(0)=1$, $J'(0)=0$, $K=-J''/J=-d^2$. Suppose $d$ is continuous at zero with $d(0)=0$, positive and $C^1$ on $(0,L]$, and nondecreasing. Assume the immersion agrees to second order at the waist with the given unit-speed planar cylinder. Its section contains an open circular arc of radius $A$ and arclength $2a$. Choose the normal making the circumferential second curvature positive there. Put
$$
 D=1-A^2 J'^2,\qquad
 C(l)=\int_0^l \frac{A d(v)}{\sqrt{D(v)}}\,dv .
$$
As long as $D>0$ and $C(l)<a$, the open section within initial angular arclength $a-C(l)$ of the arc center has precisely the second form of the circular surface of revolution. In particular, its meridian principal curvature is $AJK/\sqrt D$. This is a conditional local statement about every putative realization of the fixed metric at the registered arc. It makes no convexity or analytic regularity assumption on the rest of the surface.

## Transport with a continuous second fundamental form

In the orthonormal angular and meridian frame write the shape entries $k,m,n$ and $h=J'/J$. For a $C^2$ immersion, Gauss gives $kn=m^2-d^2$ pointwise and Codazzi gives, in distributions,
$$
 (Jk)_l=m_s+J'n,\qquad (Jm)_l=n_s-J'm.
$$
These follow by commuting distributional derivatives of the $C^1$ tangent and normal frame. On a compact subarc of the circle $k(0)=1/A$ and $m(0)=0$. By continuity, initially $k>0$. Define $\rho=Jk$, $R_\pm=(m\pm d)/k$, and $b_\pm=-(m\mp d)/(Jk)$. We have the two pairs of balance laws
$$
 \partial_l\rho+\partial_s(\rho b_\pm)=J'n,\qquad
 \partial_l(\rho R_\pm)+\partial_s(\rho b_\pm R_\pm)
       =-J'm\pm(J'd+Jd').
$$
The second flux is exactly $-n$. No derivative of any continuous shape component was multiplied by another such component.

For each sign separately, on a small rectangle with $\rho>0$ choose an interior reference $s_*$ and set $y(s,l)=\int_{s_*}^s\rho(\xi,l)d\xi$. Its $l$ derivative is the continuous function $-\rho b_\pm(s,l)+\rho b_\pm(s_*,l)+\int_{s_*}^sJ'n\,d\xi$. The transported speed in this chart is
$$
 B_\pm(y,l)=\rho b_\pm(s_*,l)+\int_{s_*}^{s(y,l)}J'n\,d\xi,
 \qquad \partial_y B_\pm=J'n/\rho.
$$
The additive terms at $s_*$ depend on the sign. The transformed speed is locally uniformly Lipschitz in $y$ even when the original shape is only continuous. Use compact test functions in the mass chart and $dy=\rho ds$. The second balance law becomes $\partial_l R_\pm+\partial_y(B_\pm R_\pm)=f_\pm/\rho$, where $f_\pm=-J'm\pm(J'd+Jd')$. A $C^1$ change of coordinates suffices for these continuous fluxes by test-function approximation. The Lipschitz flow of $B_\pm$ now gives absolute continuity along every characteristic and derivative $(f_\pm-J'nR_\pm)/\rho$. To see the every-characteristic statement, first use the characteristic Jacobian to obtain the integrated law almost everywhere, then use continuity of $R_\pm$, of the flow and of the spatial dependence of the right side. Its time dependence at zero is controlled by the integrable function $1+d'$. Equivalently,
$$
 (\partial_l+b_\pm\partial_s)R_\pm
    =\pm d'/k-hR_\mp(1+R_\pm^2)
$$
along these characteristics. Rectangles and reference points may be changed locally.

Initially the speeds tend to zero uniformly on compact circular subarcs, so these short backwards characteristics stay on the prescribed arc. Since $1/k\to A$ uniformly there, the time integral of $d'/k$ is $d(l)(A+o(1))$. Also $|h|\le C l d(l)^2$ near zero by $J''=d^2J$ and monotonicity of $d$. The integral of the bounded-shape source multiplied by $h$ is $o(d(l))$. Consequently $U=R_+/d$ and $V=-R_-/d$ tend uniformly to $A$. This trace uses continuity of the original second form and does not assume a Hölder rate for $m$.

## Comparison inside the cone of dependence

The normalized characteristic equations are
$$
 (\partial_l+dV J^{-1}\partial_s)U
    =\tfrac{d'}{2d}(V-U)+hV(1+d^2U^2),\qquad
 (\partial_l-dU J^{-1}\partial_s)V
    =\tfrac{d'}{2d}(U-V)+hU(1+d^2V^2).
$$
For the explicit circular immersion with horizontal radius $AJ(l)$ and meridian height derivative $\sqrt D$, both normalized quantities equal $Z=AJ/\sqrt D$. In particular $Z'=hZ(1+d^2Z^2)$ and the two absolute characteristic speeds are $c=dZ/J$.

Work first from $l=\epsilon>0$ in a space-time interval whose two sides move inward faster than the two actual speeds. Let $E(l)$ be the supremum of $|U-Z|,|V-Z|$ there. In the characteristic formulas the terms with $d'/(2d)=b\ge0$ damp each component and give it at most $bE$ from the other. The remaining difference is bounded by $K_1|h|E$ on compact bounded ranges of the variables. Integrating with the scalar factor $\exp(\int b)$ then applying Grönwall gives $E(l)\le E(\epsilon)\exp(K_1\int_\epsilon^l|h|)$. In particular the resulting constant is independent of $\int_\epsilon^l b$, which can diverge as $\epsilon\downarrow0$. The two true traces at zero imply equality with the circular solution in the small cone.

For the continuation, fix any interior target point with a positive margin to the proposed sides. Move both sides inward from slightly inside the initial endpoints at speed $c+\eta$, with $\eta>0$ small enough that the point remains inside. Near zero the continuous actual speeds tend to zero and are dominated by $c+\eta$. Whenever equality has held through time $l_*$, both actual speeds at the closed cross-section equal $c(l_*)$, and $k=\sqrt D/(AJ)>0$ there. By uniform continuity these speed and positivity tests continue on a short further shrinking interval, now using the actual solution to justify the characteristic comparison. Equality is closed by continuity. This extends it up to the target point, without inserting a reference speed in an unknown transport cone. Taking arbitrarily small margins proves the assertion on the open cone. There $k=\sqrt D/(AJ)$, $m=0$ and $n=AJK/\sqrt D$. Integrating the frame and position from the common circle also identifies the actual local immersion up to its fixed initial rigid frame.

A contradiction with $|n|\le1/r$ rules out a $C^2$ realization with reach at least $r$. A weak $C^{1,1}$ limit of a sequence has only essentially bounded shape in general; the positive continuous mass chart and the waist trace of $1/k$ used above are additional hypotheses for such a limit. The conclusion here makes no quantitative assertion about the metric error of individual approximate realizations.

## The flux-screened spline fails this separate local test

For the [new target on the twentieth physical sphere](R940-a-single-new-material-metric-on-the-twentieth-physical-sphere-passes-the-full-waist-flux-and-curvature-tests.md) the true circular radius is $A=300$ and $a=3.10$. On $399/400\le t\le1$ its curvature derivative satisfies $K_t>4.513635$. Since $K(1)=0$ and $t$ decreases along the meridian, $d=\sqrt{-K}$ increases from zero. The whole 192-box cover gives $300|J'|<0.010131$ and $C(l)<0.080730$. At the material endpoint $t=399/400$, $0.00376085965<l<0.00376107862$, $-0.0113602910<K<-0.0113602909$, and
$$
 -3.408157743408<\frac{300JK}{\sqrt{1-300^2J'^2}}<-3.408157743407.
$$
Every $C^2$ exact realization satisfying the circular seat therefore has reach below $0.293413650$. The two weak arc endpoints have fixed chord $600\sin(6.20/600)$, hence the requested radius already exceeds $0.61998$. Inserting any extra cylinder before the same cap simply moves the starting waist for this proof. Source `0e9079410574cdb832b2e963bd5429f059f98055`, trigger `5ebe6c56dbed7e10f42a3ffb6a70f6cd59cb9eb3`, run `48106815220`, job `147620705552`, artifact `16189375453` (882 bytes, SHA-256 `d29914b49d5e8ac4603b6cb49e03b5f0346c324fc3247a7524213afe9a83aa18`).

The same target passed the entire family of nonnegative angular tests of the one-sided Codazzi flux. In fact, set $a_0=r^2JK-\mathrm{TV}(J)$ and $B=l-r^2\int_0^lK$. The complete-circle inequality is $a_0\le r/R$ and the proper-interval inequalities are $\int_I(a_0-r\kappa_\Gamma)\,ds\le B$. Layering a nonnegative angular test by its superlevel sets gives these same inequalities, since a proper interval has two boundary points. Assume the signed curvature has half-period, turning $\pi$ per half-period, satisfies $\kappa_\Gamma\ge1/300$, and satisfies $\kappa_\Gamma\ge1/R$ outside a set of length at most 6.44 per half-period. Subtracting a full half-period adds no positive contribution. Over the remainder the positive contribution is bounded by $6.44(a_0-r/300)_+$. All 32,790 directed radial boxes have full-circle and unrestricted-interval reserves greater than $0.19529599$ and $0.00317414$ at $r=24/25$. These curvature-distribution hypotheses must be checked for each changed initial curve. Source `2a13af461e7fa6678f7b6783f5171d37dcdf817b`, run `48105550450`, job `147616184392`, artifact `16188655705` (979 bytes, SHA-256 `e34449f1cfd3cd681d9248161aa29fe42828e5045561b2f6aead663b17ea5645`). Initial attempt `48105174806` stopped at the conversion of an exact control and integrated zero cells.

## Physical states retained

The previously running world experiment continued the same twentieth sphere through seven accepted physical maps. The two horizontal section angles leave every affected point's Euclidean radius unchanged; the composed height, scale and orbit controls have their own geometry tests. The resulting twenty-seventh field has numerical diameter budget $9.3529011348$, half-areas $104.69324904$ and $104.71947624$, and four numerical norms $0.11293188,0.27789112,0.10770470,0.22552517$. These seven steps do not evade the exact fixed-target exclusion. The actual field and Green coefficients remain available for a different target. Run `48103792264`, job `147609886756`, artifact `16187763462` (74,941,811 bytes, SHA-256 `2f2e83cdbfa836bd8781f1ac167b8b4b9b890f62de11c5c7d43fe151e492a9b9`), member `full-current-transverse-scale-world-and-frozen-target-green.npz`.

## The full periodic shoulder is forced by any smooth reference development

Suppose the entire initial curvature $\kappa_\Gamma(s)$ is positive, and a reference solution $\bar U,\bar V$ on the full circumference has positive bounded $\bar k$ and bounded first angular derivatives of its normalized states. On every compact subinterval where $d$ is nondecreasing and the reference retains these bounds, any other $C^2$ isometric immersion with the same complete initial frame and shape has the identical full shoulder. Indeed the short starting characteristics reach initial coordinates converging uniformly to their current coordinate. The same integrable-source calculation now gives the two uniform traces $1/\kappa_\Gamma(s)$. In the relative equations, evaluating $\bar U,\bar V$ along the actual characteristics adds terms bounded by
$$
 \frac dJ\max(|\partial_s\bar U|,|\partial_s\bar V|)\max(|U-\bar U|,|V-\bar V|).
$$
This is integrable at zero. The preceding cooperative estimate applies on the entire circle, and the strictly positive reference $\bar k$ continues the comparison. On later intervals bounded away from zero the same proof permits either sign of $d'$ if $|d'/d|$ is integrable. The [long physical shoulder](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) supplies the initial development and angular derivative bounds for the actual $d=0.12l$ on $[0,0.43]$. This fixes both physical boundary circles of the still unknown caps.

One common coordinate also removes the two different nonlinear leading speeds. At a mirror meridian let $m(0,l)=0$. Put $y(s,l)=\int_0^s Jk\,ds$, $M(l)=y(P,l)$, $p=1/k$, $q=m/k$ and $h=J'/J$. The speed offset $H$ is determined by
$$
 H(0,l)=0,\qquad H_y=h(q^2+Kp^2),\qquad M'=H(M,l).
$$
Then $y_l=m+H$ and the two characteristic speeds in $y$ are $H\pm d$. Adding the transformed conservation laws and taking their difference gives the equations at fixed $y$
$$
 p_l+(Hp+q)_y=h p,\qquad q_l+(Hq-Kp)_y=-h q.
$$
Alternatively, the first follows immediately from $s_y=p/J$ and $s_l=-(q+Hp)/J$, and the second is the weak second Codazzi balance. The conservative equations hold wherever $k>0$, including $K=0$, by a change of coordinates in the original continuous fluxes. For a true realization, $M\langle p\rangle_y=JP$, where the mean is normalized on $[0,M]$. Geometry is recovered from $F_y=pE$, $E_y=N-hpV$, $V_y=hpE+qN$ and $N_y=-E-qV$. A periodic shape computation alone still has to respect the initial frame, frame holonomy and position closure. These formulae do not postulate a positive $k$ across an entire polar disk.
