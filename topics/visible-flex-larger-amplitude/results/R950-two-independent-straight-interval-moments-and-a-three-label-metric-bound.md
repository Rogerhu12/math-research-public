# R950. Two independent changes of straight-interval length that preserve the full endpoint

## An observed material address

The first promoted short-gc field in Run115 (stage 09, seed 87683) returned 17 validation phases and eleven accepted updates. The largest inner central operator norm was 4.90316335168061 at chart coordinate 3.4853846153846155, longitude 3.174972075534185, phase .9375 and physical upper-to-lower arclength .49400641025641034. The actual position routine identified interval 4, the straight interval at waypoint $V_2$. It placed the material point .004802107413517387 after the start of this interval of length .04187993097721059. The three physical changes $(\Delta g_{ll},\Delta g_{lq},\Delta g_{qq})$ were $(0,-.9861597804912867,-.011525544704836632)$. The two eigenvalues in the phase-zero metric were $-.8149801467747424$ and $4.90316335168061$. These are measurements of one field. Both the location and the active straight interval can change with optimization or refinement.

The complete published observation is notes/run115-nonplanar-arclength-counterdwells-46251774404-1.json, Git 8199e3b01fa1d61eb4475dd4dd1a42deb09ef644 at main 6271bc81ac3349f58514dd6aed204148b6fa37e6, observed 2026-11-29 11:17:01 UTC (39464 bytes, SHA256 de2e92eb482a53911799f53dd6237c5a6fd5d6669b6b5d237af5ec4a843b78a9). Its current_actual_nonplanar_response entry for stage-09-return.json supplies the two coordinate systems, the signed eigenvalues, the material position and the straight-interval length. Its stage-09 report SHA256 is 396f01047615f8096744cdd9e1c25f067c0b3c7e7ebddb95843bb06d7509c2bf and its coefficient-point SHA256 is 01407b3e4ab5a81ef1c89d24979d091238889b6327d791c0026fe8bf470267b0.

## The full two-dimensional fibre of six straight intervals

Fix a represented R942 central lip at longitude $q$ and phase $t$. A straight interval, or dwell, traverses a fixed unit direction at this $q,t$ at unit longitudinal speed. That direction generally varies with longitude. Retain the same true start frame and all five physical turn functions, including their out-of-plane modes, shape coefficients and integrals. In the moving start frame put $A_i=(1,V_i)^T$. For the four indices $K=(0,5,2,3)$ the columns are $(1,\pm1,0,0)^T$ and $(1,0,c,\pm s)^T$, where $c=\cos\theta,\ s=\sin\theta>0$. Thus, with $b=(M,X,Y,Z)^T$,
\[
 A_K^{-1} b=\tfrac12(M-Y/c+X,\ M-Y/c-X,\ Y/c+Z/s,\ Y/c-Z/s)^T .
\]
Write $a^j=A_K^{-1}A_j$ for $j=1,4$. Let $d_i$ be the six R942 lengths **after** its two end deductions. The full two-dimensional family of changes with zero net length and zero three-dimensional displacement is
\[
 d'_j=d_j+e_j\quad(j=1,4),\qquad
 d'_i=d_i-a_i^1e_1-a_i^4e_4\quad(i\in K).
\]
Indeed the two columns lie in the nullspace of the four moment equations and are independent on rows 1 and 4. The full matrix has rank four. The four identities hold for every $q,t$, so they can also be differentiated in longitude, time, or a physical parameter where the original represented field is smooth.

One admissible smooth parametrization uses $\gamma=1/2$, $\epsilon>0$, central length $L_c>0$, and two scalar words $z_1,z_4$ on each lip. Define
\[
 x_j=L_c\sin^2(\pi t/2)\tanh^2 z_j,\qquad
 b_j=\sum_{i\in K}\frac{\sqrt{\epsilon^2+(a_i^j)^2}}{\gamma d_i},\qquad
 s_*=(1+b_1x_1+b_4x_4)^{-1},\qquad e_j=s_*x_j .
\]
Here all four original anchor lengths must genuinely be positive. For each anchor, $\sum_j |a_i^j|e_j<\gamma d_i$, and therefore $d'_i>(1-\gamma)d_i$. Both optional lengths are nonnegative, including an original length of zero. The estimate is pointwise on every admissible original field and hence holds throughout any entire angular/temporal domain where that field satisfies its original four positive-anchor conditions. It needs no finite-grid minimum. The lower bound obtained by multiplying the smallest of the four anchor masses by their fixed-direction scatter and dividing by $L_c$ retains at least half its previous value. The actual covariance includes all six lengths and all curved parts and is re-evaluated.

At fixed old data the Jacobian of $x\mapsto e$ is $s_*I-s_*^2xb^T$ with determinant $s_*^3>0$. For $t>0$ and both $z_j$ finite and nonzero the two scalar directions are independent. At $z_1=z_4=0$ the original field is recovered exactly; the differential of the squared map vanishes there. A two-sided differentiable variation through an old zero straight length cannot have a nonzero first derivative in that length while preserving nonnegativity. A nonzero start for these new words moves into the interior at positive phases, where two-sided updates are legitimate. At phase zero the changes and all their longitude derivatives vanish for any choice of new words. Holding the old coefficients fixed therefore fixes the entire old phase-zero surface and its metric. Reoptimizing an old coefficient affecting phase zero still requires evaluating the initial metric of the resulting coefficient point.

## The moving spatial two-jet

Let $m_k,D_k$ denote the successive new lengths and integrated displacement vectors over six straight intervals and five unchanged turns. Form $S_k=\sum_{h<k} m_h$ and $P_k=\sum_{h<k}D_h$. At a fixed material label $l$ locate its interval with the **new** cumulative lengths. For a straight interval the point is $P_k+(l-S_k)V$. For a turn it is $P_k+X_k(l-S_k,q,t)$, with $X_k$ the same represented inverse-arclength primitive as before. Apply the actual start-frame rotation and translation to this point. Its two spatial derivatives must include those of every $a_i^j,d_i,b_j,s_*,P_k,S_k$, the start frame, and the implicit turn clock. Keeping an old piece index can evaluate another surface at that material address.

At a junction $l=S(q,t)$ the positions and $F_l$ match, and both one-sided $F_{ll}$ vanish by the clamped turning law. Differentiating the position identity along this curve and subtracting $F_l S_q$ proves equality of $F_q$. Applying the same derivative to the identity for $F_l$ gives equality of $F_{lq}$; twice differentiating position then gives equality of $F_{qq}$ since $F_{ll}S_q^2+2F_{lq}S_q+F_l S_{qq}$ agrees. When one optional length vanishes the successive turns terminate and start at the same direction, with zero turn acceleration. The intervening smooth straight extension gives the same two-jets along each of its two moving boundaries and hence at their coincident limit; both full extensions are regular since the true turn speed is positive. This proves the spatial $C^2$ matching including the birth of a zero dwell. The calculation likewise applies to time derivatives where the original fields are twice differentiable in time. Total length and the first/last endpoint frame are unchanged as functions. Strictly positive straight intervals adjacent to both ends have the old tangents and zero $F_{ll}$ there. Both original Cauchy matching shoulders consequently retain their boundary position and full six-jets.

The curvature of each turn at the corresponding internal parameter is unchanged. A material label may lie on a different turn or straight interval, and angular derivatives of the surface change. The complete second fundamental form and nonlocal normal radius require independent evaluation.

## The mixed response at the observed straight interval

Use hats for vectors after the actual moving start rotation. At a fixed label belonging to the $V_2$ dwell of both fields, subtraction of their true primitives gives
\[
 \Delta F=e_1\widehat B_1+e_4\widehat B_4,\quad
 B_1=V_1-V_2-a_0^1(V_0-V_2),\qquad B_4=-a_0^4(V_0-V_2).
\]
Only straight directions 0 and 1 have been fully traversed at that label. The change of distance already traversed in direction 2 accounts for the subtractions of $V_2$. Thus $\Delta g_{lq}=\widehat V_2\cdot\partial_q(e_1\widehat B_1+e_4\widehat B_4)$. If one keeps the two values $e_j$ and the slope of $e_1$ at the address fixed while varying the slope of $e_4$, its coefficient in $\delta g_{lq}$ is $a_0^4$: $V_2\cdot V_0=0$ and $|V_2|=1$. A constant and a first sine/cosine pair control both the value and first slope of each word at a chosen longitude when its angular reparametrization has nonzero derivative. The invertible two-parameter law then permits the indicated slope variation at an interior point. It does not provide such a derivative at the old boundary $z_4=0$.

For the actual intermediate angle $\phi_4=3\pi/4+y,\ |y|\le .28$ and yaw $-\theta+k$, with $\theta\le .04,\ |k|\le .14$, direct substitution yields
\[
 a_0^4=\frac{\sin\phi_4}{2}\left(\cot(\phi_4/2)-
            \frac{\cos(-\theta+k)}{\cos\theta}\right)<-.0775.
\]
In fact $\phi_4>2,\ \pi-\phi_4>.5,\ \sin\phi_4>.47,\ \cot 1<.65,\ \cos(.18)>.98$. The last elementary bounds follow from the alternating Taylor inequalities for sine and cosine on $[0,1]$. This gives a direct physical mixed response in this material piece. The second angular row also contains $2F_q\cdot\delta F_q$. Its value, the response normalization, and the Jacobian scale must be measured at the same admissible point before drawing conclusions about either metric eigenvalue or an attainable finite reduction. A trial moving the label into a different piece must be evaluated by its new true formula.

## What changes of length alone cannot correct across a dwell

At fixed phase and longitude an entire current open dwell satisfies $F(l,q)=A(q)+l\widehat V(q)$, with the start translation in $A$. Its metric on that interval obeys
\[
 g_{ll}=1,\qquad g_{lq}=\widehat V\cdot A',\qquad
 g_{qq}=|A'|^2+2l A'\cdot\widehat V'+l^2|\widehat V'|^2.
\]
Changing only its lengths can change the material interval and the affine terms, but the quadratic coefficient is fixed for fixed original directions. Let $l_-,l_m,l_+$ be any three actual labels in one current dwell with equal spacing $h>0$. Evaluate the phase-zero six-jet of the same represented coefficient point at those three labels, regardless of their initial piece. Write $E$ for the largest absolute relative Gram eigenvalue over the three sites in their own positive-definite initial metrics. Then
\[
 E\ \ge\
 \frac{\left|2h^2|\widehat V'|^2-g^0_{qq}(l_-)+2g^0_{qq}(l_m)-g^0_{qq}(l_+)\right|}
 {g^0_{qq}(l_-)+2g^0_{qq}(l_m)+g^0_{qq}(l_+)}
\]
and
\[
 E\ \ge\
 \frac{\left|g^0_{lq}(l_-)-g^0_{lq}(l_+)\right|}
 {\sqrt{g^0_{ll}(l_-)g^0_{qq}(l_-)}+\sqrt{g^0_{ll}(l_+)g^0_{qq}(l_+)}} .
\]
Indeed $|\Delta g_{qq}|\le E g^0_{qq}$ and $|\Delta g_{lq}|\le E\sqrt{g^0_{ll}g^0_{qq}}$. The second material difference of $g_{qq}$ and the first difference of $g_{lq}$ give the two claims. Either lower bound can vanish. Both apply to actual material labels of a fixed field; neither supplies a positive obstruction for every possible fitted field. Complete image motion, relative Gram, principal curvatures and ordered normal-ball comparisons remain independent obligations.

## The first full validation return from Run119

The first short-gc Run119 field (stage 00, seed 87607) completed its eight accepted updates and eleven validation phases. The old marked longitude $q=3.1860985495156484$ and phase $t=.875$ were again the extrema of both lip sections. They were on different parts of the actual material curve.

| Lip | Physical upper-to-lower $l$ | Actual segment | Distance from its start / its total length | $\Delta g_{lq}$ | $\Delta g_{qq}$ | Larger signed relative eigenvalue |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| Inner | .5002314814814814 | turn 1 | .1149992542720063 / .12892297764422542 | −1.0358316085145065 | −.08343505119904748 | 4.684335284375766 |
| Outer | .353287037037037 | straight interval 2 | .022642713250687785 / .0998179154653628 | −2.4569212667182008 | .19415576358862996 | 2.892444975864949 |

At the inner site the actual out-of-plane height was $4.733458705583847\,10^{-7}$. The four reported scale terms were .0150497041, 1712.6003531, $3.4984\,10^{-10}$ and .0165871100. Both end straight lengths retained more than .999997 of their corresponding parent lengths. The sitewise eigenvalue JVP comparison gave a maximum real-secant discrepancy $1.0644\,10^{-10}$ and the transpose contraction discrepancy $7.05\,10^{-19}$. These values concern the original fitted curve and its R942 directions. The new straight-interval directions have yet to be measured on a Run120 curve.

For a regular fixed material label inside the *current* arc or dwell let $T=F_l$ be its actual tangent. Define $r_i^j=1$ for $i=j$, $r_i^j=-a_i^j$ at the four anchors and zero otherwise. The following formula applies at fixed physical $l$, with every turn function and its geometric displacement held fixed:
\[
 P_j=\frac{\partial F}{\partial e_j}
 =\sum_{i\ {\rm fully\ traversed\ dwells}} r_i^j(\widehat V_i-T).
\]
The completed straight pieces contribute the first term in each summand. Their changed traversal lengths shift the remaining arclength in the current unit-speed piece, giving the term $-r_i^j T$. This derivation uses the actual tangent at an interior turn. The two marks in the table have traversed straight pieces 0 and 1. At both marks
\[
 P_1=(\widehat V_1-T)-a_0^1(\widehat V_0-T),\qquad
 P_4=-a_0^4(\widehat V_0-T).
\]
At the outer mark $T=\widehat V_2$ and the mixed response to the independent physical slope $e_{4,q}$ is exactly $a_0^4$. At the inner mark the corresponding coefficient is $a_0^4(1-T\cdot\widehat V_0)$. The original published return supplies neither that dot product nor the response to a positive new input. Moving either mark to a different segment changes the traversed set and requires the actual new tangent.

With the two physical values $e_1,e_4$ held fixed at the label, the two independent angular slopes enter $(g_{lq},g_{qq})$ through the columns $(T\cdot P_j,2F_q\cdot P_j)^T$. Their determinant is $2(T\times F_q)\cdot(P_1\times P_4)$. Surface regularity alone does not ensure that this scalar is nonzero. At an interior pair of optional lengths the raw-word slope matrix follows by the ordinary chain rule with the invertible local map above. At a zero raw pair the derivative of the squared parametrization vanishes. Run120 therefore preserves the zero pair for the original seed and uses genuine interior starts for the other two seeds. It measures the two singular values of the slope matrix and both singular values of the complete value-and-slope matrix at each returned validation extremum. The three-site comparison uses three marks in each actual straight interval. It is separate from the turn-interior calculation and from the full-surface measures.

The original return is notes/run119-symmetric-tail-physical-extreme-gram-46257008692-1.json at Git 57405deaad2c3c4c52a3874c38fae82700e3b833, 35828 bytes, SHA256 840334b4d961fcfdd65b01aa7807d6d75efdb2fe70e79aa0e668fba3f675bbd9, observed 2026-11-29 12:06:53 UTC. Its original stage report SHA256 is 0126ca9d47560a3817f69135e46d475c350a264853fe30be60bea8e53bb99aef and the actual coefficient-point SHA256 is b132bbee5763a19af1b4f01a416e0e32e9cdfed35da292a98114e3c67f0707e0.
