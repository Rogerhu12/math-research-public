# R974. Six curved former residence intervals with exact length and spatial moments and two independent mixed-metric contrasts

## Physical field and sources

Start from the actual central arclength curve on either lip in R971. At a fixed material longitude \(q\) and time \(\alpha\), its five joined nonlinear turns are interspersed with six lengths \(d_i\) previously spent on straight segments with unit directions \(V_i\). Work in the incoming orthonormal frame before applying its common R971 rotation. The four strictly positive anchors have indices \(K=(0,5,2,3)\) and directions \(e,-e,(0,c,s),(0,c,-s)\), with \(c=\cos\theta,\ s=\sin\theta\) and \(.02\leq\theta\leq.04\). All \(d_i\) are the physical lengths **after** R950 and R971 compensation. The remaining two may vanish. Let \(L>0\) be the entire central material length, including the five old turns. Old fields, incoming frames and words may vary with \(q,\alpha\). All are taken at the same values of those variables throughout the construction. At zero new words this includes the complete R971 field, and at zero common roll it includes the actual R950 field.

Let \(N_{i1},N_{i2}\) be a smooth orthonormal basis of \(V_i^\perp\) in these local coordinates. One choice normalizes the perpendicular projection of \(e_z\), then takes the cross product with \(V_i\) to obtain the second direction. The stated yaw ranges and \(\theta\le .04\) give \(|V_i\cdot e_z|\le\sin(.18)<.18\) for all six directions. The denominators thus stay positive on the whole material circle and every phase. The eventual incoming frame and any old common rotation act on these vectors and on the almost everywhere nonstationary old point. Material differentiation includes those rotations.

## A polynomial position primitive with an actual arclength inverse

Use \(u\in[0,1]\) as a polynomial parameter within one formerly straight interval. Put
\[
 f_1(u)=u^2(1-u)^2(1-2u),\qquad
 f_2(u)=f_1(u)(u-\tfrac14)(u-\tfrac34).
\]
Both are odd about \(1/2\), and both their value and first derivative vanish at either endpoint. In independent real control words \(z_{ikm}(q,\alpha)\), form the normal-plane polynomial
\[
 Z_i(u)=\sum_{k,m=1}^2 z_{ikm} f_k(u)N_{im}.
\]
These four words per interval may vary smoothly and periodically with material longitude. Take positive fixed \(r=.17,\epsilon>0\), and
\[
 D=\Big(\sum_{i\in K} d_i^{-4}\Big)^{-1/4},\quad
 \delta={scD\over8L},\quad Q_i=\int_0^1 |Z_i|^2du,\quad M_i^2=\epsilon^2+4\sum_{k,m}z_{ikm}^2 C_k^2 ,
\]
where \(C_k\ge\sup_{[0,1]}|f_k'|\) can be the sum of absolute monomial derivative coefficients. These choices give \(|Z_i'|\le M_i\) everywhere, \(D\le \min_K d_i\le L/4\), \(0<\delta\le sc/32\). Set
\[
 w_i(u)=\sin^2(\pi\alpha/2)\,
 {d_i^2 Z_i(u)\over
 \sqrt{d_i^4(1+2Q_i/\delta)+(8rLM_i)^2}},\qquad
 B_i=\int_0^1 |w_i|^2du,\qquad k_i={1-B_i\over1+B_i}.
\]
The denominator is positive at \(d_i=0\). The formula, including its material derivatives, is smooth there. We have \(B_i\le\delta/2,\ \sup |w_i'|\le d_i^2/(8rL)\); the real phase-zero curve agrees identically with the incoming field for every value of the added coefficients. These constants use the actual squared-polynomial integral, a fixed four-term derivative bound and the four current physical lengths. They do not depend on an angular nodal density.

Let \(\widehat d_i\) denote the physical lengths to be calculated below. For \(\widehat d_i>0\), use
\[
 l_i(u)={\widehat d_i\over1+B_i}
 \int_0^u(1+|w_i|^2)d\sigma,\qquad
 X_i(u)={\widehat d_i\over1+B_i}\int_0^u
 [(1-|w_i|^2)V_i+2w_i]d\sigma .
\]
Both integrals are polynomial primitives with coefficients depending on the real words, as are both of their endpoint values. Point evaluation at material \(l\) in this interval means the unique inverse \(l_i(u)=l-b_i(q)\), where \(b_i\) is its actual updated start along the joined path. The strictly positive derivative \(l_{i,u}\ge\widehat d_i/(1+B_i)\) proves existence and differentiability of that inverse. The actual tangent is the stereographic unit vector \(T_i=((1-|w_i|^2)V_i+2w_i)/(1+|w_i|^2)\). Consequently \(|F_l|=1\), the total length spent is \(\widehat d_i\), and the endpoint vector is \(\widehat d_i k_iV_i\). Both independent normal components integrate to zero by the oddness of \(w_i\). This equality accounts for finite angular motion of the entire basis. It applies at positive finite amplitudes. At a zero interval prescribe zero position increment and no independent point in its interior.

## Four exact remaining endpoint equations and a quantitative positivity margin

Keep the two nonanchor lengths fixed. Write \(A=[(1,V_i)]_{i\in K}\), \(\widehat A=[(1,k_iV_i)]_{i\in K}\), and solve
\[
 \widehat A\, h=(0,\sum_{i=0}^5 d_i(1-k_i)V_i),\qquad
 \widehat d_i=d_i+h_i\ (i\in K).
\]
Because the five original turn primitives with their actual R942 displacement and complete R971 rotation are unchanged, the resulting curve has exactly the old total material length and the old three-component exit. Equivalently the six new arcs contribute exactly the former total \(\sum_i d_i V_i\) while spending exactly \(\sum_i d_i\). Applying the old common rotation and moving world frame therefore gives the original external target at every \(q,\alpha\).

For each row of \(A^{-1}\) the norm of the spatial part is at most \(1/(2sc)\). This follows directly from its four rows \((m-y/c+x)/2,(m-y/c-x)/2,(y/c+z/s)/2,(y/c-z/s)/2\). For the first pair use \(s^2(1+c^2)\le1\). Since \(0\le1-k_i\le\delta\), the row-sum norm obeys \(\|A^{-1}(\widehat A-A)\|_\infty\le 4\delta/(2sc)\le1/16\). For the given right hand side its image under \(A^{-1}\) has sup norm at most \(L\delta/(2sc)=D/16\). The geometric series bound gives \(\|h\|_\infty\le D/15\). Hence **each anchor retains at least \(14d_i/15\)** throughout the full angular and temporal domain. This proves joint, smooth solvability of all four true moments on the whole allowed control space. At \(\alpha=0\) or all new words zero, \(w_i=B_i=0,\ k_i=1,\ h_i=0\). The curve, its initial area element and its complete induced initial Gram matrix then coincide with those of the same original unmodified field.

For one material derivative \(\partial\), the actual response of the payment is
\[
 h_\partial=\widehat A^{-1}(v_\partial-\widehat A_\partial h)
\]
with \(v\) the four-component right side; a second derivative differentiates this same solve, paying both cross terms. The transpose of a linearized solve pairs \(\widehat A^{-T}\) with \(\delta v-\delta\widehat A\,h\). All derivatives of \(D,Q_i,M_i,V_i,N_{im}\) and \(\delta\) are part of these formulas. For coefficient complex-step extensions of this real construction use the complex bilinear polynomial continuation of the squared Euclidean norm about an already verified real tile, with positive-root branches continued from that tile.

## Finite transverse curvature, seams and disappearing intervals

The derivative of the unit stereographic tangent has norm \(2|w_i'|/(1+|w_i|^2)\). Therefore for the **same** physical position,
\[
 |F_{ll}|={2(1+B_i)|w_i'|\over\widehat d_i(1+|w_i|^2)^2}
 \le {15(1+\delta/2)d_i\over56rL}<1/r.
\]
The two nonanchors retain their exact previous length and satisfy the same bound. Both new endpoint tangents are precisely \(V_i\), and the true endpoint acceleration vanishes because \(w_i'=0\). Every adjacent unchanged turn has these same endpoint data. The two exterior mouths keep their entire original position and transverse two-jet. Agreement of the mixed and pure angular derivatives follows by twice differentiating the shared endpoint position and once differentiating the shared endpoint tangent along the actual moving interface. The time coordinate may be included as another parameter in these identities. Cross-sectional curvature of these new pieces is paid; the mixed and angular entries of the second fundamental form and the global normal-ball test still require the actual complete surface.

To evaluate all six spatial derivatives from this position, write \(H(u,l,q)=l_i(u,q)-l+b_i(q)\). At an interior point \(u_l=1/H_u,\ u_q=-H_q/H_u\). For \(a,b\in\{l,q\}\) we have
\[
 u_{ab}=-[H_{ab}+H_{au}u_b+H_{bu}u_a+H_{uu}u_a u_b]/H_u .
\]
Use these in the two chain rules for \(F=C(q)+E(q)[P_i(q)+X_i(u,q)]\), where \(P_i\) is the true prior cumulative displacement and \(E\) includes any old common roll. This determines \(F,F_l,F_q,F_{ll},F_{lq},F_{qq}\) together with all prefix derivatives. If \(\widehat d_i\) of a nonanchor tends to zero, \(\widehat d_i=d_i\), \(w_i=O(d_i^2)\), \(B_i=O(d_i^4)\). In coordinates normalized to the moving interval, the position deviation from its straight tangent is \(O(d_i^3)\), with the same order for its first two normalized-parameter derivatives. Its first and second derivatives with respect to an external parameter at fixed normalized parameter are respectively \(O(d_i^2)\) and \(O(d_i)\) on any smooth compact parameter neighborhood. Normalizing \(l-b_i\) by \(d_i\) costs \(O(d_i^{-1})\) for one derivative and at most \(O(d_i^{-2})\) for two; the additional change from \(u+\int_0^u|w_i|^2\) is uniformly smooth with derivative bounded below. Thus the correction and both true spatial derivatives converge to zero at the collapsing seam, also if \(b_i'\ne0\). The all-domain physical position extends \(C^2\) across the disappeared piece. The anchor solve remains uniformly invertible there.

## Explicit first variation of the actual two remaining metric components

Fix a straight unperturbed interval of positive length \(d\), in world coordinates with start \(A(q)\), material start \(b(q)\), unit direction \(V(q)\), and \(u=(l-b)/d\). A first-order normal word in a smooth unit direction \(N\perp V\) gives \(w=\varepsilon h(q)f(u)N(q)+O(\varepsilon^2)\). At positive time the finite scalar regularizer multiplying \(h\) is positive whenever \(d>0\). At the origin in the added words every \(k_i\), every four-anchor correction, and the normalized arclength clock have zero first variation. Thus for the real same-label world position
\[
 F=A+(l-b)V,\ \ F_l=V,\quad
 \dot F=2dh J(u)N,\quad \dot F_l=2h f(u)N,\quad J(u)=\int_0^u f(v)dv.
\]
Putting \(u_q=-(b_q+d_q u)/d\) at fixed material \(l\) yields
\[
 \dot g_{lq}=2h\{f(u)N\cdot A_q+d[uf(u)-J(u)]N\cdot V_q\},\qquad
 \dot g_{qq}=4F_q\cdot\{[(dh)_qJ+dh f u_q]N+dh J N_q\}.
\]
The cancellations of \(h_q,d_q,b_q\) from the first displayed response use \(N\perp V\) and \(V\cdot N_q=-N\cdot V_q\). The angular row retains all those terms. A value perturbation of one word can now change the physical mixed row at different labels by different amounts. A pure independent angular slope can affect the angular row wherever \(J F_q\cdot N\ne0\). These two formulas are properties of the shape variation of the same position field. They do not replace an actual torus-wide variational solve.

## Rank two for the two observed three-label mixed-metric contrasts

Take the three fixed material labels corresponding on this unperturbed field to \(u_-=1/4,u_0=1/2,u_+=3/4\). An old straight segment obeys \(g_{lq}=V\cdot A_q-b_q\) at every point on that segment. For the first mixed contrast, end value minus the other end value, the new first variation is
\[
 \dot g_{lq}(u_-)-\dot g_{lq}(u_+)=4h f(u_-) N\cdot[A_q+(d/2)V_q].
\]
At the middle label the projection of the bracket onto \(V^\perp\) equals that of the physical \(F_q\). Its squared norm is \(g_{qq}-g_{lq}^2\) at that very label. If the unperturbed metric there is nondegenerate, \(f_1(1/4)\ne0\) and one of the two allowed normal directions has a nonzero response.

For \(f_2\) all three label values of \(f_2\) vanish and \(J_2(1/4)=J_2(3/4)\). The end-to-end contrast has zero first variation. The second contrast, middle minus the average of the two end values, has variation
\[
 -2hd[J_2(1/2)-J_2(1/4)]\,N\cdot V_q .
\]
The integral over \((1/4,1/2)\) is strictly negative: \(f_1\) is positive there, while the product of the two shifted factors is negative. If the measured \(V_q\ne0\), choose a normal basis component with \(N\cdot V_q\ne0\). Hence the two contrast responses have rank two. The sites and the geometry may evolve under finite words; this is an explicit local first-order assertion at the old three labels, and does not assert that a prescribed finite discrepancy can be removed by a single finite step.

Both hypotheses hold with large strict margins on **each** of two actual positive-interior Run120 stage-08 long-gc records at \(\alpha=.5,q=3.1860985495156484\). On inner dwell 0 the three material labels are .11206207341837172, .19812414683674345, .2841862202551152; their measured initial mixed entries are about \(0,.0030395220,.2310773211\), versus three current values of absolute magnitude below \(3\times10^{-18}\). The midpoint's current angular norm squared is .5350222082554085. On outer dwell 5 the labels are .6760595187530575, .7620396791687051, .8480198395843526; the original mixed entries are about .5819341461, 0, 0, and the three current mixed magnitudes are below \(2\times10^{-17}\). Its midpoint has current angular norm squared 4.748717150348478. At each site the reported current squared world direction derivative is .9413955555111255. The corresponding R950 lower bounds .1507981272170074 and .13525447421452547 were genuine obstructions for a straight interval containing the stated markers. The two new independent contrast columns alter exactly that algebraic constraint on each old interval. The inner turn-3 and the outer dwell-2 *single-point* exercise in R971 used different times/labels. No conclusion here assigns those single-site ranks to these triples, proves a global \(10^{-6}\) fit, controls the full shape operator, supplies global reach, or establishes the existence of an embedded noncongruent material family.

## Six independent Gram entries at the same three labels

There is a stronger option within the same four-moment construction. In addition to \(f_1,f_2\) allow six further polynomial profiles in the same normal basis. Their endpoint first and second transverse jets and their **zero mean** suffice for the primitive and all moment calculations above. Oddness is one sufficient way to pay the mean and was used for the specific two-contrast argument. For these six other profiles it can be paid exactly by a polynomial derivative.

Let \(u_1=1/4,u_2=1/2,u_3=3/4\). Define
\[
 H_j(u)=u^3(1-u)^3\prod_{k\ne j}(u-u_k)^2,\qquad G_j=H_j/H_j(u_j),
\]
\[
 P_j(u)=(u-u_j)G_j(u),\qquad
 Q_j(u)=[1-(u-u_j)G_j'(u_j)]G_j(u).
\]
The polynomials \(P_j,Q_j\) vanish to order at least three at both ends. At the three measured labels they satisfy the Hermite cardinal identities
\[
 P_j(u_k)=0,\quad P_j'(u_k)=\mathbf1_{jk},\qquad
 Q_j(u_k)=\mathbf1_{jk},\quad Q_j'(u_k)=0 .
\]
The six added profiles are \(f=P_j'\) and \(f=Q_j'\); their primitives are precisely \(J=P_j,Q_j\) and their means are zero. To include both old profiles and all six new ones use the same definitions of \(B_i,\delta,k_i,X_i,l_i\) and the same four-anchor solve, with \(Z_i=\sum_{k=1}^8\sum_{m=1}^2 z_{ikm}f_kN_{im}\) and \(M_i^2=\epsilon^2+16\sum_{k,m}z_{ikm}^2 C_k^2\). Cauchy–Schwarz gives the same bound on \(|Z_i'|\); the earlier positivity, full displacement, speed, seam, collapsed-length and curvature proofs hold verbatim. The enlarged polynomial system keeps the first two profile functions and their rank-two calculation. Its new-field normalization uses the stated enlarged \(M_i\); the unbent reference itself is identical.

At the unbent reference, a value direction of \(P_j'\) has \(J=0\) at all three labels. The three mixed-row derivatives are thus zero at both other labels and equal
\[
 2 h\,N\cdot[A_q+du_jV_q]=2h\,N\cdot F_q(l_j,q)
\]
at label \(j\). If the measured Gram there is positive definite, one of the two fixed normal basis vectors has nonzero dot product with \(F_q\). Choose this component separately for each \(j\). These three **word values** yield a diagonal nonsingular mixed-row block. Their angular-row variations need not vanish. Separately choose **angular slopes** for the \(Q_j'\) words while holding their values zero at the current longitude. For each such direction \(\dot F_l=0\) there, and the actual fixed-label variation of \(F_q\) is \(2d h_q Q_j(u_k)N\). Its mixed row is zero as \(V\perp N\). Its angular row is \(4d h_q F_q\cdot N\) only at the selected label and zero at the other two. The normalization in \(w_i\) has a finite positive linear multiplier at zero new amplitudes for every positive interval and nonzero phase. A constant angular basis term and a sine/cosine pair can set a single word value and its first angular derivative independently at one longitude (for instance \(a+b\sin(q-q_*)\)). No three different slopes of a single word are being prescribed at that longitude. Consequently the full map to the six *actual* mixed and angular Gram entries at the three labels has a block-triangular rank-six differential. The radial entry stays exactly one. Where all these strict hypotheses hold, the ordinary inverse function theorem on six chosen coefficient directions supplies an open neighborhood of attainable six-vectors at these particular labels.

The same recorded Run120/08 numbers pay positive definiteness at all six physical labels. On inner dwell 0 all three current angular entries exceed .419 and all current mixed magnitudes are below \(3\times10^{-18}\); on outer dwell 5 the corresponding bounds are 4.39 and \(2\times10^{-17}\). The transverse norm is one, the interval lengths exceed .34, and \(\alpha=.5\). The differential statement applies separately to each triple, also simultaneously using independent words for the two lips. There is no bound here on the radius of its attainable neighborhood, on simultaneous control at an interval of longitudes, on post-fit curvature of the complete second form, or on global reach. In particular the finite required more-than-.5 change in an outer initial mixed entry cannot be inferred from invertibility alone.

The original primary observation is notes/run120-null-moment-straight-intervals-long-gc-46272412520-1.json at main 70b50d3d300bfefebc6804c321c883c50616ed58, Git 0050ed81cb8e06ffd6b6fff2aa2cd19ae3b7b273, 40517 bytes, SHA256 bbfecbb261589e8c98a37309d1cb4a20eb52bb38120ef7ac378f88081dc913ec. The exact rows are /scientific_documents/current_actual_nonplanar_response/stage-08-return.json/three_material_labels/inner/worst/mixed_lower and the corresponding /outer/worst/mixed_lower. The underlying stage-return identity is 217234 bytes, SHA256 19e5f5bdccaaa3cd8dcc92bf3bb19bf1fe60f733abdafc9fb727cf6bd41c91be; the closed physical point SHA256 is a5e0c2b796e453e78a4888e251ac2fedcb8d94c5f968a53287db27b6510bb8e1. No new numerical execution is represented by this deduction.
