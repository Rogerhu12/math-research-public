# R922. A uniform half-surplus step on the physical four-moment deformation

At the two R910 prescribed interfaces, all twelve original yaw continuations can be taken while retaining at least half of every current surplus on each step. The final four pivot masses exceed a quarter of their own initial masses by more than \(5.859375\,10^{-7}\) in physical length units. The change acts on the actual continuous five-arc geometry and its arclength allocation. This bound holds simultaneously in phase and material angle. The complete shoulders and central lips still require their own same-initial-metric and normal-radius analysis.

## The physical four moments and their derivatives

Let \(T\) be the unit R910 exit tangent, \(z=T_z,\ p=(1-z^2)^{1/2}\). The actual two exit circles, both their true jets and the vertical translation \(-.5e_z\) are specified by R910. In the physical frame of either central lip this gives the length/vector target \((L_c,-.5z,.5p,0)\), with \(L_c\ge .908\). The R895 finite director bound gives \(p>.727\) uniformly at these prescribed circles. This uses the donor and those circles directly; it imposes no conclusion about the incoming CK terminal values or their comparison to the prescribed exits. Let \(.02\le\theta\le.04\) be the family yaw and \(r=.17\). Reserve length \(rd\) and vector \(r\tan(d/2)(U+V)\) on each of the five spherical arcs with actual endpoints \(U,V\) and distance \(d=\arccos(U\cdot V)\). Call the four residual moments \(M,X,Y,Z\). The augmented columns of the four actual anchors \(e_1,-e_1,(0,\cos\theta,\sin\theta),(0,\cos\theta,-\sin\theta)\) have unique coefficients
\[
 w_{1,2}=(M-Y\sec\theta\pm X)/2,\qquad
 w_{3,4}=(Y\sec\theta\pm Z\csc\theta)/2 .
\]
At zero excursion of both moving interior yaws let \(m_i=w_i(0)\), evaluated with this same physical goal and word. The two affected meridian subdivisions combine exactly. Section 1 of R901 gives \(m_i>.0032\) over these ranges. In particular the production activation is identically one here. Its derivatives vanish throughout this uniform domain.

For each short continuation the requested vector \(b=(b_L,b_R)\) is one twelfth of the two full desired yaw excursions. Other coordinates are held fixed along this short trial. At its start set \(s_i=w_i-m_i/4\), \(v_i=D_bw_i\),
\[
 H_{1,2}=.8+1.7(1+\sec\theta),\qquad H_{3,4}=1.7(\sec\theta+\csc\theta).
\]
As long as each progress multiplier is in \([0,1]\), every intermediate trial lies within the original absolute yaw bounds. Throughout this rectangle \(|D_b^2w_i|\le H_i|b|^2\). For completeness each of the four affected arcs is incident to exactly one of the two displaced vertices and has \(.50<d<1.21\). Its moving endpoint has speed at most \(|b_j|\) and acceleration at most \(|b_j|^2\). Twice differentiating their actual dot product gives \(|d'|\le|b_j|\), \(|d''|\le2|b_j|^2/\sin(.50)<4.3|b_j|^2\). The successive bounds on \(\tan(d/2)\) and its first two derivatives in \(d\) are \(.70,.75,.53\). The second derivative of the reserved vector consequently has norm at most
\[
 .17(2\cdot .53+2\cdot .75\cdot4.3+2\cdot .75+.70)|b_j|^2<1.7|b_j|^2.
\]
Taking the four displayed linear functionals, summing the two incident arcs per vertex with the pivot factor \(1/2\), and bounding the total reserved-length term by \(r\,4.3|b|^2<.8|b|^2\) gives the stated constants. The middle arc contributes zero to these yaw derivatives.

## The safeguarded fraction

Take
\[
 A=(10^{-24}+\textstyle\sum_i (v_i/s_i)^2)^{1/2},\qquad
 B=(10^{-24}+\tfrac12|b|^2\textstyle\sum_i H_i/s_i)^{1/2},
 \quad x=A+B,\quad d_0=(1+x)^{-1}.
\]
Advance by \(hb\), with \(h=d_0(1+d_0)/2\). For every \(0\le t\le h\), Taylor's theorem on the entire real segment gives
\[
 \frac{w_i(g+tb)-m_i/4}{s_i}
 \ \ge\ 1-tA-t^2 B^2
 \ \ge\ 1-h(A+B)
 \ =\ \tfrac12+\tfrac1{2(1+x)^2}>\tfrac12 .
\]
Here \(hB<1\), and the bound applies even if the signed first-order variation points directly at the protected face. Induction over all original steps gives
\[
 s_i^{(j)}\ge 2^{-j}s_i^{(0)},\qquad
 s_i^{(12)}\ge 3m_i/16384>5.859375\,10^{-7},
 \qquad w_i^{(12)}\ge m_i/4+3m_i/16384 .
\]
This lower bound addresses cancellation in the subtraction defining \(s_i\). The preceding reciprocal alone yielded strict positivity without a fixed relative reserve per step. An actual retained-mass arithmetic exception on a predecessor is evidence about that numerical evaluation. It does not identify the CK tangent as sub-threshold or rule out a feasible exact endpoint. No upper bound on every binary64 rounding operation is claimed.

The final unnormalized masses exceed .0008. The four-corner region of the continuous R905 allocator is therefore active, so its two other dwell segments have zero length. If \(v_i^f\) are the four pivot coefficients for the normalized continuous free measure, define \(y_i=v_i^f/w_i\), \(a=.75/(1+\sum_i\operatorname{sp}(y_i-1))\) and \(\operatorname{sp}(x)=(x+\sqrt{x^2+.0001})/2\). The identity \(\operatorname{sp}(x)-\operatorname{sp}(-x)=x\) makes the four remaining lengths \(w_i-a v_i^f>w_i/4>.0002\). The code evaluates the algebraically equal sum of positive terms. The new continuous arcs plus these dwell intervals solve the original length and vector moments in real arithmetic. By R905 their ordinary unscaled full-length covariance about the returned mean exceeds \(1.59\,10^{-7}I\). The central transverse curvature reserve, true start and end six-jets, and the positive arclength inverse hold at the actual material endpoints. These results by themselves give no quantitative upper bound on the mixed and angular components of the full second fundamental form.

## Angular jets, coefficient JVP and transpose of the same position

The step is smooth throughout the stated domain and
\[
 h_x=-d_0^2(1+2d_0)/2,\qquad h_{xx}=d_0^3+3d_0^4 .
\]
Thus \((hb)_q=h b_q+h_x x_q b\) and
\[
 (hb)_{qq}=h b_{qq}+2h_x\,x_qb_q+
           (h_{xx}x_q^2+h_x\,x_{qq})b .
\]
The derivative of every denominator includes \(\dot s_i=\dot w_i-\dot m_i/4\) for the current goal and word. The code also differentiates \(D_b w_i,\theta,b,H_i\) and both positive square roots. At zero requested excursion every physical position agrees with its base; for the regularized formula the multiplier evaluated there is \(h(2\cdot10^{-12})\).

On a rotating arc let \(S(t,q)\) be true cumulative arclength, \(X(t,q)\) its true position primitive, and \(l_-(q)\) its incoming station. At fixed material \(l\) the invertible equation is \(S(t,q)=l-l_-(q)\), with positive \(S_t\). Thus
\[
 t_l=1/S_t,\quad t_q=(-l_{-,q}-S_q)/S_t,\qquad
 t_{qq}=(-l_{-,qq}-S_{qq}-2S_{tq}t_q-S_{tt}t_q^2)/S_t .
\]
The physical world position contains its true initial circle, rotating local frame, cumulative displacement of earlier segments and \(X(t,q)\). Its derivatives use all four contributions. In the moving frame the \(l\) derivative of the arc primitive is its actual tangent, and the \(ll\) derivative is \(T_t/S_t\). At an incident positive dwell both positions and tangents agree, while \(T_t=0\) by the stopped clock. Differentiating the position and tangent matching identities along the moving station gives the same mixed and twice-angular derivatives on both sides. This proves the required spatial \(C^2\) matching. The central positive free speed does not regularize errors in the separate developed shoulders.

For a frozen physical phase, denote the scalar local amplitude words by \(u_j(q)\). On each smooth physical branch let \(C_j\) be the partial derivative of the Cartesian position with respect to a constant increment of \(u_j\) before all twelve moment steps. The implementation rebuilds \(m_i\) and every later quantity for each such complex-direction perturbation. It uses the same positive roots and a complex correction of the real bracketed arclength inverse. Differentiating the six physical spatial entries gives numerical columns for the material six-jet of \(C_j\). For a basis perturbation \(v_j(q)\) the coefficient JVP is the jet of \(\sum_j C_jv_j\); in particular its angular entries include
\[
 \delta F_q=\sum_j(C_{j,q}v_j+C_jv'_j),\quad
 \delta F_{lq}=\sum_j(C_{j,lq}v_j+C_{j,l}v'_j),\quad
 \delta F_{qq}=\sum_j(C_{j,qq}v_j+2C_{j,q}v'_j+C_jv_j'').
\]
The transpose uses the very same numerical columns, contracts against all six test covectors for \(v_j,v'_j,v''_j\), then applies the transposes of the three angular evaluation matrices and the actual temporal basis. It is the transpose of the computed JVP. Two independent real directional secants and the contraction residual are reported. At a material point exactly at a moving dwell boundary a coefficient derivative of the second spatial jet may be one-sided; continuity of the spatial two-jet does not imply that this latter derivative is two-sided. The implementation uses its selected real segment there.

## Recorded scope

The new finite measurements include the minimum observed next-to-previous surplus ratio, the least surplus over all twelve steps, the final surplus and its ratio to its own original value, and the maximum of half the preceding surplus minus the next. These use successive fresh evaluations of the four physical masses. Fully protected and examined material-label counts are returned. Exact all-angle and all-phase statements above use R910's analytic input; finite returned extrema refer to their stated physical samples. The native CK, matching shoulders, whole-surface true initial-relative Gram, both principal curvatures, normal pairs, grip and motion remain independently evaluated. The R895 physical divisor identifies each represented donor and its own \(F_0\); changing the divisor changes the physical input. The original eighteen stages, each family's three fixed refinements and all three sets of 69 phases and seven true meshes remain requested.
