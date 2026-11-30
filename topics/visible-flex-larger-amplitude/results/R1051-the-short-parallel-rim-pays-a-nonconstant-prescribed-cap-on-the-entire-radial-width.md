# R1051. Lifting the actual nonconstant cap across one whole radial width by a moving rigid tangent frame

Use exactly the R1048 analytic input, with the true gap 4.70, two bridges of length .05, and the R1035 angular and radial changes. On each of the twelve previously identified axial, longitudinal and angular components there exists an explicit Cartesian immersion of the *entire* material sector \(0\le u\le L\), simultaneously for \(0\le\tau\le1\). At its cap end it agrees with the true nonconstant developed cap, including an open flat lip. At phase zero it is exactly the given initial immersion. Its operator error in the relative first form is less than \(5.1\,10^{-7}\). Its two absolute principal curvatures are less than .990. The result is uniform even at angular clock stops and small positive phases.

The construction selects the other radial end freely. Its mismatch with the independently prescribed R1035 central cross-section can be measured explicitly. It does not solve that additional boundary condition. It gives an actual two-dimensional field on each indicated sector, including the parts where \(K\) changes sign in the radial variable, and a scale for corrections that match the nonconstant cap. The extension is a new analytic trial for a two-ended free shoulder, not a general obstruction or a numerical result.

## Actual short angular arclength at the rim

Let \(u_f=L-.001\), \(x=u_f-u\), \(W=q(s)+d(u)j(s)\), \(Y=p_L-p(u)\), and \(g_*=du^2+H^2ds^2\) with \(H=1-\kappa(s)d(u)\) as in R1048. The inward cap normal at zero phase is \(-\sigma e_Y\) on side \(\sigma=\pm1\). Use the primitive of the actual cap \(P_\tau(W)\), its actual normal \(n_\tau(W)\), and its planar material shape operator \({\cal S}\).

On the constant angular speed part of each descending S interval, \(\kappa=1/1.18\). The greatest entire angular arclength before taking the parallel is \(1.18(.5)+.0001=.5901\); the others have \(1.18(.25)+.0001\). There is only one soft end of length .0001 in each half arc. Since \(d_L>1.13\) and the final .001 has \(d'=1\), \(d(u_f)>1.129\) and \(H_f<.044\) throughout its constant-speed interior. Even in the soft ends \(0<H_f\le1\). If \(s_a\) is the material midpoint of that arc, the actual planar curve length from \(W_a=W(s_a,u_f)\) to any \(W(s,u_f)\) on this entire component is at most
\[
  .5901(.044)/2+.0001 <.014 .
\]
This short bound uses the *actual narrow parallel*. Measuring unweighted material \(s\) here would give a substantially different result. Since \(|W_u|\le1\), for \(0\le x\le.020\) the planar separation is at most .034. On the lip the flat part continues a further .001 in \(d\).

R1048 proves that throughout this physical region the cap foot lies strictly inside the shallow rising piece. In fact the straight planar segment from \(W_a\) to any \(W\) in the strip also lies there. To see this, choose fixed foot labels just outside the enlarged component foot interval but still on the shallow clock, as allowed by the strict inequalities in R1048. For a fixed label \(S_b\), each inequality \(X\lessgtr S_b+(Z-2)\eta(S_b)\) defines a half-plane. The intersection of the two appropriate half-planes and \(|Z-2|<4.6\) is convex. On it \(1+(Z-2)\eta_S>.999\) and the root lies strictly between the endpoint labels. This proves the claim without assuming that the original cap disk or the curved material sector is convex. R1048's bounds on this segment are \(\|{\cal S}\|<4.3\,10^{-6}=k_c\) and \(\|D{\cal S}\|<.001\). Write \(a=.020\).

## A single moving rigid frame per complete component

Define the rigid isometry of the three-dimensional plane-and-height material space by
\[
 A_\tau(W,Y)=P_\tau(W_a)+DP_\tau(W_a)(W-W_a)+Y n_\tau(W_a).
\]
The two columns of \(DP_\tau(W_a)\) are orthonormal, perpendicular to the true normal. Define also the two-dimensional, genuinely nonconstant cap extension \(B_\tau(W,Y)=P_\tau(W)+Yn_\tau(W)\). Let \(\chi(x)=1-S_5(x/a)\) for \(0<x<a\), one for \(x\le0\) and zero for \(x\ge a\), where \(S_5(v)=10v^3-15v^4+6v^5\). The actual whole-width position at \((s,u)\) is
\[
 F_\tau=A_\tau(W,Y)+\chi(x)\{B_\tau(W,Y)-A_\tau(W,Y)\}.
\]
One only needs \(B_\tau\) for \(x<a\). For deeper points the rigid affine formula for \(A_\tau\) applies directly on the whole material plane. Both first two derivatives of the cutoff vanish at the ends of its transition. At \(x=0\) and through the flat lip \(Y=Y_u=Y_{uu}=0\), so all six spatial jet components agree with the true cap read in the actual material coordinates. At \(\tau=0\) the two maps are the same rigid conversion of \((W,Y)\) back to the original physical coordinates. Thus the entire field at zero phase is the physical original, and the physical time path is spatially \(C^2\) throughout. The field extends through each open angular endpoint into a neighborhood with the same constants up to arbitrarily small slack.

We give quantitative estimates in the transition. Let \(D=B_\tau-A_\tau\) now denote a vector displacement. On the preceding straight planar segment \(|D^2P[v,v]|\le k_c|v|^2\), \(\|Dn\|\le k_c\). From \(0\le Y\le a^2/(2\cdot1.012)<.0002\) and \(|W-W_a|<.034\),
\[
 |D|\le \tfrac12 k_c(.034)^2+.0002\,k_c(.034)<2.52\,10^{-9}.
\]
For a unit tangent \((v,z)\) of \((W,Y)\), viewed as a graph in Euclidean three-space, the varying normal and the varying cap tangent give
\[
 |dD(v,z)|\le 2k_c(.034)+.0002k_c<2.94\,10^{-7}.
\]
The first term uses the physical difference of \(DP\) and its value at \(W_a\), and of \(n\) and its value there. It does not replace either by a parallel field without charging the error.

Let \(v_0=dA(e)\), \(v_1=dB(e)\) for any unit original tangent; put \(v_*=(1-\chi)v_0+\chi v_1\). Then
\[
 |v_*|^2=(1-\chi)|v_0|^2+\chi |v_1|^2-\chi(1-\chi)|v_1-v_0|^2 .
\]
The first norm is one. R1048 gives \(\big||v_1|^2-1\big|<1.6\,10^{-8}\). The remaining term is bounded by \((2.94\,10^{-7})^2/4\). The full derivative includes \(d\chi(e)D\), with \(|d\chi(e)|\le1.875/.020=93.75\). Consequently, with \(b=93.75(2.52\,10^{-9})\),
\[
 \big||dF(e)|^2-1\big|
 \le1.6\,10^{-8}+(2.94\,10^{-7})^2/4+
 2\sqrt{1+1.6\,10^{-8}}\ b+b^2 <5.1\,10^{-7}.
\]
This Rayleigh-quotient estimate is simultaneous for the full relative Gram operator, including mixed angular/meridional directions. Outside this transition the cap has its exact Euclidean material form on the flat lip or the entire underlying field is a rigid copy of the original. There is no other Gram cost.

## Entire second fundamental form and boundary responsibility

Throughout these angular components \(0\le\kappa\le1/1.18\) and \(0\le\alpha\le\pi/2\). The radial clocks have \(|\alpha'|\le1/1.012\), including the lengthened shallow part. Since
\[
 (d+\cos\alpha)'=\sin\alpha(1-\alpha')\ge0,\qquad d_L<1.135,
\]
the physical initial principal curvatures satisfy
\[
 |k_{\mathrm{rad}}|\le1/1.012,\qquad
 |k_{\mathrm{ang}}|=\frac{\kappa\cos\alpha}{1-\kappa d}
 \le {\cos\alpha\over .045+\cos\alpha}<.958
\]
also when \(\kappa=0\). This checks the full radial width rather than extending a terminal radial bound into the inner region without proof.

For any \(g_*\)-unit tangent \(e\), use an intrinsic geodesic with that initial velocity at the point. Its acceleration on the rigid field \(A\) is bounded by \(1/1.012\). On \(B\), R1048's ambient chain-rule estimate bounds the entire acceleration, including its tangential part, by
\[
 (1+.0018 k_c)/1.012+3k_c+.0018(.001+k_c^2)<.98817.
\]
In the transition \(H>.038,\ |H_u|\le1/1.18\). From \(\nabla_{e_1}e_1=-(H_u/H)e_2\) the Hessian of \(\chi\) has absolute operator norm at most
\[
 6/a^2+(1.875/a)(1/1.18)/.038<17100 .
\]
Here \(\max_{[0,1]}|S''_5|\le6\), by differentiating the quintic. Product differentiation along the geodesic then bounds the total acceleration on \(F\) by
\[
 .98817+2(93.75)(2.94\,10^{-7})+(17100)(2.52\,10^{-9}) .
\]
Its normal component divided by the actual squared speed is less than .990, using the Gram lower bound just proved. Deep in the shoulder the original curvature bound applies exactly, and on the flat lip both principal curvatures are bounded by the actual cap bound. Rotation of the cap normal and all derivatives of the cutoff have been included.

At the central end the value of this construction is \(A_\tau(q(s),p_L-p(0))\), with its differentiated angular and meridian tangents from that same expression. The R1035 center prescribes an independently moving curve and radial frame. They cannot be identified by relabeling a cap angular mark or dropping one translation. A global free-shoulder computation may use the affine continuation as an outer seed, retain complete vector-valued corrections in the connecting interval, and must remeasure its full three metric components, its actual second derivatives, every material endpoint and all nonlocal normal pairs. The present theorem gives a full-width isometry to the stated positive tolerance with **one prescribed end**. It assigns no such bound to an unspecified interpolation needed to match both ends, or to a finite cap based on another family of spline coefficients.

Sources: the actual transported cap development, three component ranges and flat-region crossing are in R1042 (Git 01b76b5b1960435ba6d0e617fd3f5391ac525688). R1048 (Git 41c26135ff7227a0b72d255e1eed2b8f0494303a) supplies the true cap material shape, its differentiated estimates and the uniform all-time normal lift used in this construction.
