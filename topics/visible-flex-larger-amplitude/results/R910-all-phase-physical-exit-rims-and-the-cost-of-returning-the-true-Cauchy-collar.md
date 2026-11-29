# R910. Two prescribed physical exit circles, an all-phase continuous moment closure and the cost of its Cauchy matching strips

Use the actual corrected R895 position and director \(P_N(q,\alpha),u_N(q,\alpha)\), with the same divisor, primitive, skew correction and material longitude in every occurrence. Use the R905 arclength construction on the central part of each lip. We change the *physical endpoints* of that construction. The old Run110 retains its own Cauchy-derived frames and positions. The new design makes the central endpoint domain accessible for every material angle and every phase and permits a direct independent test of each finite Cauchy shoulder. Its complete metric tolerance and whole-image reach remain open.

## 1. Geometry of the two actual interfaces

Let \(a=2,e=1\) for the outside lip and \(a=1,e=-1\) for the inside lip. In the upper world frame write
\[
 B(s,q,\alpha)=P_N(q,\alpha)+(a+es)u_N(q,\alpha)+h\,e_z .
\]
Here \(h\) is the actual fixed height of the selected seed. The lower frame in the same radial band is its translate by \(-H e_z,\ H=.50\). The material radial coordinate of a lip runs from \(0\) to \(L=.96\) before the common periodic chart clock. Keep the true native Cauchy width \(w=.008,.015,.022\) of the three inputs, respectively, and their original fixed numerical equations through their entire respective widths. Their common material matching width is \(p=.004\), ending at \(e_m=w+p\). Give the matching bands genuine developed widths \(d=.004,.024,.052\), respectively. Then the original central lengths \(L_c=L-2e_m=.936,.922,.908\) remain available to the actual central primitive. The sums \(2w+2d+L_c=.960,1.000,1.056\) are *reference developed radial extents*. Actual arclength in a deformed matching band is the integral of its measured speed. The reference radius of the inner exit remains at least \(1-.022-.052=.926\).

On both interfaces prescribe the complete actual fields
\[
 C=B(w+d),\quad \underline C=C-H e_z,\qquad T=e u_N.
\]
In the upper-to-lower physical radial coordinate the upper spatial six-jet is
\[
 (C,T,C_q,0,T_q,C_{qq}),
\]
and the lower is \((\underline C,-T,C_q,0,-T_q,C_{qq})\). All six entries come from the same finite donor and primitive. The true derivative \(C_q\) includes the periodic skew correction in \(P_N\). Differentiating a radial or angular tag separately would not define these circles. These prescribed positions and tangent fields can be evaluated directly on the complete material circle even at a phase where the independent numerical Cauchy propagation fails.

The R895 finite polynomial latitude obeys \(\|f_N\|_\infty<.941\), including the allowance for the actual stored polynomial controls. Its unit director has horizontal length \((1+f_N^2)^{-1/2}>.727\); the strict scalar comparison is \(.727^2(1+.941^2)<1\), with ample room for the R895 rounding bound. The assertion holds at every moving physical longitude. Pulling it back to material angle leaves its uniform lower bound unchanged. Both signs \(e\) and the constant vertical translation leave the horizontal length unchanged. This proves \(p_h>.727>.72\) for the *actual new input* at both interfaces for all angles and all phases. This step uses no terminal CK spline or phase sampling.

Choose the same other central data as R905. For every allowed angular/temporal word the five waypoint parameters use smooth bounded real maps; the yaw lies in the same compact positive interval with upper endpoint .04. In the actual \(T,N,B\) frame the difference of the two circles is the true length-vector goal \((-H T_z,H p_h,0)\). Thus R901 and the actual retained four-mass construction in R905 apply simultaneously to all labels and phases here. After rotation reserve the initial four masses exceed .0032, their deformed masses exceed .0008, and the four positive *physical dwell lengths*, after the continuously integrated free density, exceed .0002. There is an entire uninterrupted continuous first moment and scalar length closure at every such point. The ordinary physical arclength covariance, about its actual mean in the unscaled frame, exceeds \(1.59\,10^{-7}I\). This is the four-dwell scatter bound from R905. No comparison merely at integration nodes is needed for that implication. Positivity here concerns transverse arclength. It supplies the real implicit inverse and the local transverse curvature bound \(1/.17\), while a mixed or angular curvature can violate the required reach bound.

The positive first and last dwell intervals make the actual six-jets of the central primitive equal to both displayed interface jets. Periodicity and continuity in phase follow directly from the same data, the quantitatively positive inverse arclength derivative for each fixed bounded control word, and the stopped rational turn at the moving dwell boundaries in R905. Under the declared stored-coefficient interpretation the inequality on the donor is for the represented R895 field; finite evaluations at binary64 precision still carry ordinary arithmetic errors.

## 2. An actual C² strip from the Cauchy position into those circles

The native finite position is \(F_{\rm CK}=B+Y\) on \(0\le s\le w\). Let \(y=Y(w),\ v=Y_s(w),\ a_2=Y_{ss}(w)\), with their first two angular derivatives taken from the *same last Cartesian element*. A degree-five radial element and a periodic \(C^2\) angular spline make those derivatives available even for \(a_2\). For each component define the physical correction \(Z(t)\), \(t=(s-w)/d\in[0,1]\), by its six Bernstein controls
\[
 y,\quad y+dv/5,\quad y+2dv/5+d^2a_2/20,\quad0,\quad0,\quad0 .
\]
Take \(F=B(w+dt)+Z(t)\). At the CK edge \(Z=y,Z_s=v,Z_{ss}=a_2\). At the new exit all three vanish. Applying the same identities to their material-angular derivatives proves both mixed/longitudinal traces. Thus the upper and translated lower matching bands really have the prescribed positions, frames and two-jets of Section 1, wherever the native CK has returned. There is no spatial alignment by detached frame data. For the lower half reverse the first and mixed radial derivatives. Use the original two true core charts and matching of their true six-jets at the physical cores.

To realize the enlarged developed widths in the common material coordinate \(l\), put \(x=(l-w)/p\) and
\[
 s=w+px+(d-p)(10x^3-15x^4+6x^5).
\]
This is an increasing \(C^2\) clock since \(s_l=1+30(d/p-1)x^2(1-x)^2\ge1\); at both endpoints \(s_l=1,s_{ll}=0\). The returned material six-jet uses \(F_l=s_lF_s,\ F_{ll}=s_l^2 F_{ss}+s_{ll}F_s,\ F_{lq}=s_lF_{sq}\). In particular the potentially large \(s_{ll}F_s\) is tangential. Dividing the entire second derivative by \(s_l^2\) and interpreting it as a physical acceleration would introduce a spurious curvature. Since the material pullback is independent of physical phase, the generalized eigenvalues of the relative Gram comparison and the two principal curvatures are invariant under this common coordinate change. Enlarging \(d\), however, genuinely changes \(B,Z\), the physical surface, and its own true phase-zero metric. Holding the initial field of another width fixed would be an incorrect comparison.

The CK source follows its actual finite equations at their full prescribed widths. If its integration or Cauchy data fail at a phase, the code must retain that failure and the missing whole-surface result separately. Formula (1) still gives genuine physical endpoint and central data there. A globally explicit comparison connects the same two faces with \(Z=0\) and the affine native extension \(B\) on \(0\le s\le w\). That comparison supplies a constructive ambient placement with the stated central data at every phase. Its simpler native shoulder has its own initial metric; it provides no missing CK result.

## 3. The size of the actual curvature and metric cost

Take norms in the world frame at an individual material angle and phase. Bernstein differences and the convex hull property give
\[
 |Z|\le |y|+2d|v|/5+d^2|a_2|/20,\quad
 |Z_s|\le5|y|/d+2|v|+d|a_2|/4,\quad
 |Z_{ss}|\le20|y|/d^2+12|v|/d+2|a_2|.
\]
Indeed, the cubic second-derivative controls in order are
\[
 a_2,\quad -20y/d^2-12v/d-2a_2,\quad20y/d^2+8v/d+a_2,\quad0 .
\]
The two factors on \((|y|,|v|)\) in the last estimate are \((1{,}250{,}000,3000)\), \((34722.23,500)\), \((7396.46,230.77)\), with the displayed nonintegers rounded up. A true CK displacement of only \(10^{-5}\) can cost 12.5 in this estimate in the original .004 band. The wider choices reduce those displacement factors by 36 and 169. None of these upper estimates gives an actual lower curvature or a pass. The data \(y,v,a_2\), the two angular derivatives, the normal projection and the actual first form are all needed. In particular increasing \(d\) can *increase* the \(d^2 a_{2,qq}\) contribution to the angular metric and second fundamental form. The whole original search must still exercise those costs.

There is a finite whole-transverse check for any fixed physical \(q,\alpha\). In developed \(s\) the six Cartesian entries on each strip are polynomials of degrees at most \((5,4,5,3,4,5)\) in \(t\). Write \(U=F_s,V=F_q,N=U\times V,W=N\cdot N\), \(g=\operatorname{Gram}(U,V)\), \(b_{ij}=N\cdot F_{ij}\). Compare to the corresponding \(g_0(t,q)\) from the actual new phase-zero strip. A continuous transverse relative tolerance \(\epsilon<1\) is equivalent to both matrix polynomials \((1+\epsilon)g_0-g\) and \(g-(1-\epsilon)g_0\) being positive semidefinite; for a symmetric \(2\times2\) polynomial use both diagonal signs and the determinant. This has no division by small eigenvalue whenever a separate lower bound on \(W_0\) proves immersion. Likewise the complete curvature bound for a given \(k>0\) and \(W>0\) is
\[
 k^2W^2g-b\,\operatorname{adj}(g)\,b\succeq0 .
\]
Indeed \(II=b/\sqrt W\) and the true normalized shape operator is \(g^{-1/2}II g^{-1/2}\). Its square is bounded by \(k^2I\) exactly when the displayed congruent inequality holds. This covers both principal curvatures and the mixed term on the actual strip.

Products of degree-\(m,n\) Bernstein controls use the weights
\(\binom mi\binom n{k-i}/\binom{m+n}k\). Exact products and dyadic subdivision therefore give rigorous checks of a strip with fixed input coefficients. Near a truly zero minimum a finite Bernstein subdivision need not decide a non-strict sign. For the finite run one may instead carry outward intervals through the actual first/second-form bounds on each prescribed transverse cell, retain the worst cell and a true pointwise lower witness, and leave inconclusive intervals open. Treating an actual binary endpoint data tuple as fixed dyadic data certifies motion along that *particular* model strip to the accuracy of its supplied data. It does not certify all angular labels, all phases, or the rounding in the preceding Cauchy solver. The endpoint lower bound in Section 1 has the stronger all-phase provenance because it uses the donor inequality independently.

## 4. What remains for the complete torus

On overlapping genuine straight material dwells, \(F=A(q,\alpha)+lT(q,\alpha)\), \(g_{ll}=1\), \(g_{lq}=T\cdot A_q\) and \(g_{qq}=|A_q|^2+2lA_q\cdot T_q+l^2|T_q|^2\). This quadratic identity applies on the actual overlap of the two phases' dwell intervals. A rotating arc meeting a dwell at the same material label requires its own implicit derivative from R905. The match alone puts no small upper bound on the remaining complete central Gram or full II.

The R895 finite core has its own actual initial metric. Earlier public measurements on the fixed finite donor and nearby collars reach the \(10^{-7}\) to \(10^{-6}\) scale. Sampling this same representation more finely cannot remove its own measured errors. Rebuilding its arclength and primitive at another physical divisor makes a different represented field with its own \(F_0\). Neither operation grants arbitrarily small same-input error. The R895 two-core reach bound remains scoped to those two annuli. The signed offsets on all four pieces and direct ordered-pair tests carried by the original torus protocol remain finite observations in their own domains. The new position must still pay for both lips' actual Gram, all shape operator entries, every material pair and the whole closed image on a single common field.
