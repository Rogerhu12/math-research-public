# R841. A full angular metric right inverse on a true fillet circle and the two other material components

R835 gives a registered Fermi strip with a scalar angular metric discrepancy, and R832 pays three integral constraints on genuine ring motions. The question here is different. Can a physically changed shape realize an arbitrary *function* of the angular label on a complete marked circle, while its first-order radial and mixed metric errors vanish throughout the annulus and both physical collars remain fixed? On the rigid late reference of R750 the answer is yes. There is an exact finite construction for all three components on a selected circle. The remaining open radial intervals still carry the original full metric target. A fixed nonzero R832 or R835 field does not have the reference's principal coordinates in general.

## 1. Actual reference material and a two-moment family

Use the arclength coordinates \((u,s)=(\ell,\sigma)\) of R743 and angular period \(P\). Work, for definiteness, inside each of three disjoint true radial intervals
\[
 (.628,.661),\quad(.673,.705),\quad(.726,.762),
\]
with centers \(u_i=.645,.689,.744\). All these intervals lie beyond the full .602 long meridian and inside the true .174 final fillet. On them the smoothed turn has constant derivative \(\theta'=\pi/(2\cdot .174\cdot.998)\), since its normalized argument lies strictly between .0015 and .9985. In particular \(U'=\sin\theta>0,\ x'=\cos\theta>0\), and both have positive lower bounds on each closed support used below. Throughout the whole physical phase interval the R750 reference on this strip is a proper rigid image \(Z_\lambda\) of the *same* original material. Its rotation and translation apply to the common-frame formulas below. The rest of R750 need not be isometric to the fixed source at a nonzero phase.

In the source frame
\[
 X=(x(u),\gamma(s)-U(u)n(s)),\quad \gamma'=T,\quad T'=k n,\quad n'=-kT,
 \quad h=1+k(s)U(u)>0 .
\]
Then \(E=1,\ F=0,\ G=h^2\). An oriented unit normal is \(n_*=(\sin\theta,\cos\theta n)\). Its second form is \(L=-\theta'\), \(M=0\), \(N=h k\cos\theta\). Both true U arcs have a nonempty constant, nonzero signed \(k\) subarc; the straight main platforms have \(k=0\). No division by \(N\) is permitted on the whole ring. The continuum R686 joins have flat smooth shoulders. The finite material programs must separately state which continuous representative they differentiate.

For a true spatial velocity \(V=aX_u+bX_s+f n_*\), the variations of \(E/2,F,G/2\) are
\[
 a_u-Lf,\qquad a_s+h^2 b_u-2Mf,\qquad
 h h_u a+h h_s b+h^2 b_s-N f.                                      \tag{1}
\]
Fix one interior point \(u_*\) and a smooth scalar radial function \(A\) compactly supported in its assigned interval. Put \(I_j(u)=\int_{\rm left}^{u}U(v)^j A(v)\,dv\), \(j=0,1\), and require **both full integrals zero**. For a real \(P\)-periodic function \(\varphi\) define
\[
 a=A h^3\varphi,\qquad f=a_u/L,\qquad
 b=-I_0\varphi'-I_1(k\varphi'+3k'\varphi).                           \tag{2}
\]
Indeed \(a_s/h^2=A[(1+kU)\varphi'+3Uk'\varphi]\). Thus both of the first two variations in (1) vanish pointwise on the entire strip and elsewhere by extension. Before and after the compact support the position velocity has all the required zero jets. Its angular periodicity is literal in the actual arclength, including the common world half-period registration of R750. No half-turn symmetry is imposed on \(\varphi\).

For the *actual* position \(Y=Z_\lambda+V\) the induced tensor on this support is exactly
\[
 Y_i\cdot Y_j-g_{ij}= Z_{\lambda,i}\cdot V_j+Z_{\lambda,j}\cdot V_i+V_i\cdot V_j .
                                                                    \tag{3}
\]
Thus its remaining radial error is \(|V_u|^2\), its mixed error is \(V_u\cdot V_s\), and its angular error has (1) plus \(|V_s|^2\). With several controls every mixed quadratic term is present. If the physical parent is \(X_b\) rather than \(Z_\lambda\), the same physical \(V\) gives the additional two cross terms with \(d(X_b-Z_\lambda)\) and the parent's entire true initial metric. In Fermi coordinates of some other actual immersion, cancellation of the first two variations would require \(b_u=(2M a_u/L-a_s)/h^2\); at \(L=0\) even this division is unavailable. Formula (2) is tied to the specified reference.

## 2. Full angular surjectivity with hard entry and exit

Choose two nonnegative smooth unit-mass bumps on separate intervals to the left of \(u_*\) and two more on separate intervals to its right, all separated from \(u_*\) and both window ends. If the bumps are centered at \(u_1<u_2\), the determinant for their zeroth and \(U\)-weighted integrals equals \(\int U\chi_2-\int U\chi_1>0\). A lower bound is \(\inf U'\) times the gap of their closed supports. Consequently a function \(A\) can be prescribed to have \((I_0,I_1)=(1,0)\) near \(u_*\) and \((0,0)\) at exit. It is exactly zero near \(u_*\). There the actual spatial field is \(V=-\varphi' X_s\), and
\[
 \frac{\dot G}{2h}=- (h\varphi')'.                                    \tag{4}
\]
In particular this covers every zero-mean real periodic function, including on the straight pieces where \(N=0\).

One more *independent* radial profile \(B\) is prescribed to be \(u-u_*\) near the circle, with a compact cutoff there. Add multiples of the two left bumps and the two right bumps. This sets \(I_0(u_*)=I_1(u_*)=0\) and \(I_0=I_1=0\) at exit while preserving \(B(u_*)=0,B'(u_*)=1\). Choose a nonnegative nonzero smooth \(\psi\) supported strictly in one of the real constant-turn U subarcs. Use (2) with \(B,\psi\) for this scalar velocity \(W\). At \(u_*\), \(a=b=b_s=0\), \(f=h^3\psi/L\); hence
\[
 d(s)=\frac{\dot G_W}{2h}=-\frac{k\cos\theta\,h^3}{L}\,\psi(s),
 \qquad \int_0^P d(s)\,ds\ne0.                                        \tag{5}
\]
The nonzero sign uses the *true* U and its physical fillet angle. No strictly convex global angular curve is assumed.

Given any real periodic target \(m(s)\) for \(\dot G/(2h)\), first take \(c=\int m/\int d\). Write \(n=m-cd\), \(H(s)=\int_0^s n(v)dv\). Equation (4) then requires
\[
 \varphi'(s)=\frac{c_0-H(s)}{h(u_*,s)},\qquad
 c_0=\frac{\int_0^P H(s)/h(u_*,s)\,ds}{\int_0^P 1/h(u_*,s)\,ds}.
\]
Take the periodic primitive with zero mean. This gives a unique solution in the chosen mean-zero gauge and a bounded linear inverse \(C^m_{\rm per}\to C^{m+2}_{\rm per,0}\times\mathbb R\) for each integer \(m\ge0\) within the smooth source. Bounds use the stated positive denominators, \(P\), \(h\) and finitely many derivatives. The three disjoint actual radial windows furnish their simultaneous independent full-circle inverses with the same zero hard-collar traces. At each circle this operates on every true angular label. There is no arbitrary continuum of radial right sides in this result.

## 3. Real finite amplitudes and a C2 radial trace extension

Take \(m=1\); for the three disjoint windows let \(V(\varphi,c)\) denote the sum just constructed, linear in \(\varphi,c\), with the prescribed phase rigid motion on its vector components. A supplied true \(C^2\) parent position \(X_b\) enters the actual mapping
\[
 \mathcal M_i(\varphi,c;X_b)(s)=
 \frac{|\partial_s(X_b+V)(u_i,s)|^2-h(u_i,s)^2}{2h(u_i,s)} .          \tag{6}
\]
It is a continuously differentiable (in fact quadratic in the new controls) map from a product of \(C^3_{\rm per,0}\times\mathbb R\) into three copies of \(C^1_{\rm per}\). Multiplication in \(C^1\) is bounded, and each \(V\) has a bounded \(C^2\) norm on the complete strip. At \(Z_\lambda,0\) the derivative is exactly the isomorphism (4),(5). For any sufficiently small actual \(C^2\) difference on the three windows and sufficiently small prescribed \(C^1\) target, (6) therefore has a unique small solution in these coordinates. A quantitative sufficient test is as follows. Write \(T=D\mathcal M(0;Z_\lambda)\), \(B=\|T^{-1}\|\) in those norms. On a radius \(r>0\) require \(\sup\|D\mathcal M(x;X_b)-T\|\le1/(2B)\) and \(\|\mathcal M(0;X_b)-m\|\le r/(2B)\). Then \(x\mapsto x-T^{-1}(\mathcal M(x;X_b)-m)\) preserves the closed ball and is a \(1/2\) contraction. Both sufficient tests are controlled by the actual parent tangents, selected radial profiles and (3); no guessed numerical admissible radius is assigned. For instance the first norm is bounded by a constant times \(\|X_b-Z_\lambda\|_{C^2}+r\), with a constant independent of the rigid phase rotation. The interval of admissible perturbations can therefore be chosen uniformly for \(0\le\lambda\le1\). The full original finite hard poses need not be made small.

On any chosen corrected circle let \(Y=X_b+V\), \(t=Y_s/|Y_s|\), \(w=Y_u-(t\cdot Y_u)t\). If \(|w|>0\) on that whole circle, choose the real vector
\[
 \Delta(s)=w/|w|-Y_u .
\]
It is \(C^1\), and it installs the actual radial tangent with \(E=1,F=0\) while keeping the attained \(G\). It does not set the remaining freedom to a prescribed material-space unit vector. For small fields from the reference, \(\inf|w|>1/2\) by compactness. When \(X_b=Z_\lambda\), (3) gives \(\|\Delta\|_{C^1}\le C\|(\varphi,c)\|^2\). For a different parent the actual two metric errors and their angular derivatives enter the bound.

A literal \(C^2\) matched extension is needed: multiplying a general \(C^1\) trace by the signed radial distance does not give a \(C^2\) function away from the circle. Put \(v=u-u_i\), fix a smooth even unit-mass compact kernel \(\rho\), and let
\[
 D(v,s)=\chi_i(v)\,v\int\rho(t)\Delta(s-vt)\,dt                        \tag{7}
\]
using periodic angular labels and a smooth compact radial cutoff equal to one near zero, with the three extensions in disjoint windows. For \(v\ne0\) the convolution is smooth in \(s,v\). At zero the value and its two pure second derivatives are zero, while \(D_v=\Delta,\ D_{vs}=\Delta'\) and \(D_s=0\). Here is a justification needing only \(\Delta'\) continuous. With \(f=\Delta'\), the \(s,s\) term near zero equals \(\int\rho'(t)f(s-vt)\,dt\). The mixed derivative is \(\int\rho f-\int(t\rho)' f\); the second term has integral zero and tends uniformly to zero. The \(v,v\) term equals \(\int[(t^2\rho)'-2t\rho]f(s-vt)\,dt\), which also tends uniformly to zero by evenness. Hence all asserted derivatives extend continuously, with a bounded \(C^1\to C^2\) extension on each fixed window. Adding these *actual* displacements pays all three Gram components exactly on every chosen circle of the continuum solution. The rest of each radial window has the metric of the same modified position.

Finite physical variation is genuine even at the unperturbed parent. To exhibit a nonplanar corrected latitude at original \(G=h^2\), first add a small extra smooth shape whose value at \(u_i\) is a chosen nonaffine \(x\)-direction bump in a straight open portion of the main sheet. Formula (6) solves the resulting metric defect. On that portion the unperturbed \(X_s\) is transverse to \(e_x\), so a pure \(x\) bump has zero first angular speed change. Its source horizontal circle lies in the plane \(x=x(u_i)\), with a noncollinear unaffected U. Thus the compensating \((\varphi,c)\) are \(O(t^2)\); the corrected circle is nonplanar for every sufficiently small \(t\ne0\), by the nonzero first variation of a four-point tetrahedron. The extension (7) has zero position on this circle and cannot alter that witness. Arbitrarily many disjoint circles within the true principal fillet admit the construction one finite set at a time; none of the estimates claims a uniform inverse as their radial gaps tend to zero.

## 4. Actual finite maps and the full remaining problem

For a general R835 output with nontrivial source motion and arbitrary finite gauges, the physical metric is evaluated from its own position. In particular its \(M\), launch curvatures, hard transports and even its material chart may differ from the reference. The exactly projected normal perturbations (2) can still be added as a nested family. With a preceding material map \(\Psi\), introduce one additional real scalar \(t\) and use the actual position \(X_{\rm old}\circ\Psi+(1-t)V+t(V\circ\Psi)\). At \(t=0\) the new field is installed on the original three marked circles of any true R835 parent. At \(t=1\) all original map controls act on the changed physical shape \(X_{\rm old}+V\); at general \(t\) every term in this displayed formula contributes. Zero new shape recovers every old field and column for all \(t\), including the genuinely zero \(t\) column. At finite coordinates all six spatial jets are obtained by differentiation of this one position; every original map derivative acts on its registered part. Full old mixed, squared and linear terms in (3), all three pointwise Gram components on the transition windows and both true physical shell observations are required.

In a finite program a periodic tensor interpolant of the sampled reference velocities is a separate, fully specified \(C^2\) spatial representative; its true derivatives should be checked against (1),(4),(5) on both grids, not declared identical to the continuum formulas. A finite angular sample fit, a single curvature value, or agreement on all of several marked latitudes gives no bound on the remaining intervals or on the all-phase shell. Source-stamped fields, all old and new columns and the actual finite trial thresholds are required for that next calculation. No new scientific execution is part of the proof.