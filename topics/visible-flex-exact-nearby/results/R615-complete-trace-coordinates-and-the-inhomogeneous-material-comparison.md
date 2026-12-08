# R615. Complete trace coordinates and the inhomogeneous meridional comparison

Let \(F\) be any finite complement of optical Fourier orders that contains the entire head \(0,\ldots,16383\), in the threefold reflection-even sector. Write \(H=F^\perp\) for the exterior input or test modes. At **each** of the R596 and R607 fields and **each** physical turn one may replace 355 directions in \(F\) by the true physical material height orders \(0,\ldots,354\), keeping all directions in \(H\) unchanged. The smallest singular value of the 355 columns restricted even to the first 16384 optical orders exceeds **.0174680**. This is a statement in the normalized slow-coordinate \(\ell^2\) space, at the two independently certified fields.

At R596 the full published polar-wave return has a high compression inverse \(<2.138781\) with at most 47763 complementary real magnitudes. The new coordinates leave at most **47408 additional finite trace directions** besides the 355 material heights. With the two existing parameters and an independent phase row/control the finite boundary system has at most 47766 scalar unknowns. These are counts of actual data, not an estimate of the missing finite inverse. At R607 the change of coordinates uses its own [physical rotation](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), [characteristic labels](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) and [turning symbols](R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md). The high compression estimate and the Cauchy propagation price below are asserted at R596.

## The material columns inside the optical head

Use \(X=3\theta\); let \(Z\) be the actual optical label and \(\psi(Z)=\Phi(X(Z))\) its inverse curvature coordinate, \(\Phi_X=Q/q,\ q=\langle Q\rangle\). Put \(a_0=q/(wW)\), \(\beta=(|k'_e|/q^2)^{1/3}\). Equations (8), (13), (16) of the [complete Frobenius trace](R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) identify the standardized **slow input** of a material height \(f\) with
\[
 V_e f=d(D_Z)b,\qquad b(Z)=(\psi'(Z))^{1/6}\sqrt{a_0(\psi Z)\beta}\, f(X(Z)),
 \qquad d(j)=(2/3)^{1/3}D_j^{-1/2}\sqrt{R_*(3j)}.                     \tag{1}
\]
Here \(D_j=\max(1,|j|)\) in the physical return. The estimates also allow \(D_j=1+|j|\). The outgoing adjoint height has the same weight; its conormal is obtained from the full adjoint pole graph. The nonzero branch for the one-sixth power is fixed by the positive real density and the analytic coordinate change. No projected conormal is substituted for a complete one.

At R596 the [R592 physical labels](R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) and the [common-anchor inclusion](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) give \(|\psi'|<1.671\) on width .00384893; the 2952-row [actual inverse-density bound](../notes/2026-12-08-e68bc6c3-R606-reference-curvature-and-foot-energy.md) is \(<1.976\). At R607, R609 gives the common width .000487 and \(|\psi'|<1.682\). The root-density ratios in its final comparison have log modulus \(<.00003\), so \(1.976e^{.00003}<2\) bounds the new reciprocal density on the endpoint comparison strip. R612 gives \(q<1.008\) at either end, with the same bound from R590 at R596. The moving metric germ gives \(1<\beta<3\) at both fields: \(2.19<|k'_e|<20.58,\ .919<q<1.008\). Hence \(X_Z=q\psi'/Q\) costs \(<3.391\), with \(|\Im X|<.00163\) from either real axis on \(|\Im Z|\le r=.00048\). The original R592/R609 inverse charts and the material strip inputs contain this ordinate. The two independent [physical strip boxes](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) give \(\Re W>.56,\ w>.89\) there. On the real axis \(w<1.73,\ W<4.5\): at R596 use the [real impulse boxes](../notes/2026-12-08-e68bc6c3-R590-interior-graph-impulse.md); at R607 add its signed \(|\Delta W|<2.343\,10^{-8}\) in the real physical comparison to the same original datum. All these comparisons take place at the true roots. The small positive Cauchy collars at the remote cuts do not move either metric germ.

Changing measure in the real norm before applying the diagonal gives the exact identity
\[
 \|b\|_2^2=\int \beta\,{Q\over wW}\,(\psi')^{-2/3}|f(X)|^2\,{dX\over2\pi}.
\]
Thus \(\|b\|>.21309848\|f\|\) for nonzero \(f\). For a unit material height, its 355 cosines (including the constant) cost at most \(\sqrt{709}\exp(354\cdot3.391r)\) pointwise. Including both positive factors in (1) gives \(|b|<135\) on the two displaced contours. Separate the two Fourier signs and apply Parseval on each contour; for every \(K\ge1\),
\[
                 \|\mathbf1_{|j|\ge K}b\|_2 <\sqrt2\,135 e^{-rK}.
\]
For \(v=3|j|/\omega+1/6\), log convexity gives \(v/(v+2/3)^{1/3}\le\Gamma(v+2/3)/\Gamma(v)\le v^{2/3}\). Use \(3<\omega=3/|\alpha|<6\) and \(.72<r_c=(3/2)^{2/3}r_A<2\) from the [directed Airy slope](../notes/2026-12-07-e68bc6c3-R556-raw-radial-airy.md). Formula (15) of R530 implies \(.44(1+|j|)^{-1/6}<d(j)<2\), including zero. Indeed \(v/(v+2/3)\ge1/5\), \(\omega v\ge(1+|j|)/2\). Taking \(K=16384\) proves the stated singular bound by Pythagoras, and \(\|(P_FV_e)^+\|<57.247461\). The whole exterior tail of \(V_e\) beginning at 34816 costs \(<.000021090572\). The [directed scalar calculation](../notes/2026-12-08-e68bc6c3-R615-trace-and-causal-coordinates.mjs) uses the unrounded constants.

Put \(F_e^0=F\ominus{\rm ran}(P_FV_e)\). The trace map
\[
       (s,b,h)\longmapsto V_e s+b+h,\qquad b\in F_e^0,\ h\in H
\]
is onto and one-to-one. Its inverse takes \(s=(P_FV_e)^+P_F y\), \(b=P_Fy-P_FV_es\), \(h=P_H y-P_HV_es\). In particular every exceptional finite direction is retained. The same constructions at the two ends are independent. They preserve the natural maximal return domain: the added 355 columns are analytic and belong to that domain, and the exterior coordinate is left intact. The high-to-high compression of the boundary form is therefore unchanged. For the count at R596 use the [physical two-cap return](../notes/2026-12-08-e68bc6c3-R596-physical-two-cap-high.md), which includes 12947 finite exceptions besides the first 34816 indices. This statement concerns the full boundary return; the additional meridional summand in the distinct mixed theorem [R610](R610-a-mixed-material-and-optical-inverse-with-complete-polar-data.md) is not required in this coordinate count.

## Complete forced shooting and its two-sided defect

Use the annular weak form with its two complete original polar maps. In its augmented version write \({\mathfrak A}\) for the field form, both parameter loads and both original gauge tests. A further scalar control and phase test may be included when its actual linear row and column are specified; its distributed scalar derivative belongs with the adjoint load, and its direct metric terms with the finite output. Keep any fixed-target zero-mean conjugacy equation and its own regularity estimate when reconstructing the full phase system.

At a field with both zero-turn positive wing problems well posed, prescribe the complete physical southern height and exterior parameters. Solve the southern positive Dirichlet problem with its actual cut loads, propagate its forward conormal and the volume source through the negative band, then solve the northern positive Dirichlet problem at the arrived height with its actual cut load. The positive-wing lifts project neither the polar maps nor their intermediate angular traces. The mismatch of forward conormal against that northern Dirichlet solution and the gauge values constitute the output. For the adjoint start at the north and use the full transposed polar operators and actual gauge weights, including any interior gauge point load. Green's identity gives equivalence with all original tests: tests with zero northern height give the forced equations and the two original cuts; arbitrary northern heights give exactly the remaining jump. The southern initial height is a free input. All smooth solutions of the original problem arise this way by uniqueness of the one-sided solves. For general loads use the graph domain of one-sided shooting: the two forced polar-wing Dirichlet lifts have finite natural energy, their height and conormal are admissible wave data, and the resulting wave and its opposite-end reads belong to the indicated return/test domain. Equivalence follows on this domain or its graph completion. On the negative band the concrete derivative-slot class and its loss are given below (3). An unrestricted material \(H^1\)-dual to strong-solution estimate is a separate question. At R596 the complete positive-wing bounds and actual two-ended evolution used in R610 supply these solves on smooth angular data. At R607 [the complete wing estimate](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) leaves absolute Riccati margins .002753838 and .002776110 with both genuine polar graphs. Restriction to all 355 material heights consequently gives the two Dirichlet solves in [R611](R611-material-weyl-reads-at-the-two-physical-turning-circles.md). Its entire 357 by 357 matrix \(C=T_S J_U^{-1} B_N^*\) at this field is invertible and \(C^{-1}\) is precisely the southern-turn-to-northern-jump and two-gauge shooting map there: for any southern height and the two parameters construct the unique meridional field by those wing solves and the regular finite Hamiltonian, and apply the actual R608 inverse to its resulting northern load and gauge readings to recover those inputs. The optional [R613 phase extension](https://github.com/Rogerhu12/math-research-public/commit/b9ca6fa1d79fe2b2c39dcb057929314450e8faca) uses its own additional control. The quantitative fully angular propagation estimate (3) concerns R596.

For given southern height and parameters, let \(X\) denote this exact homogeneous-in-the-external-data trial including its scalar coordinates. Let \(X_0\) have the same southern height and the same parameter coordinates, with all original cut traces retained. Given a northern test height and all gauge weights, define \(Y,Y_0\) in the reverse orientation. Let \(G_S\) solve the forced field with southern height zero and parameter coordinates zero, returning its field and leaving the northern turn mismatch as an **output**. Its forcing is a functional on fields of zero northern height. Define
\[
 r_R(w)={\mathfrak A}(X_0,(w,0))\quad(w_N=0),\qquad
 r_L(v)={\mathfrak A}((v,0),Y_0)\quad(v_S=0).
\]
Then \(X-X_0=-G_S r_R\). For the full terminal matrix and its candidate pairing,
\[
       {\mathfrak A}(X,Y)={\mathfrak A}(X_0,Y_0)-r_LG_Sr_R .         \tag{2}
\]
Indeed \({\mathfrak A}(X,Y-Y_0)=0\) and \({\mathfrak A}(X-X_0,Y)=0\). Both hold before applying any Fourier projection, including the two scalar tests. For the 355 low heights, choose \(X_0,Y_0\) to be the actual respective material Galerkin shoots. Their pairing is the finite projected shooting matrix, and \(r_R,r_L\) annihilate their corresponding full material \(0,\ldots,354\) tests of zero opposite height. They therefore retain only physical complementary forcing, in the wings, transitions, body, cuts and any point loads. This is an exact 357-column correction to the material boundary candidate. The Schur complement must also include both crossed finite blocks, the remaining finite block and the genuine exterior inverse. Formula (2) extends to any further finite candidate wave that realizes its given boundary height. It prices signed pairs of defects instead of accepting a small residual on one side alone.


## Arbitrary interior sources at R596

Use the actual physical Hamiltonian \(y_t=ap-cy_\theta,\ p_t=-\partial_\theta(cp-dy_\theta)-Vy\), \(a=W^{3/2}/(-C)>0,\ c=-M/C,\ d=c^2G^{tt}-G^{\theta\theta}\). Denote its homogeneous propagator by \(T(t,s)\), use \(\omega((y,p),(h,q))=\langle p,h\rangle-\langle y,q\rangle\), and put \(E=H^1_\theta\oplus L^2_\theta\) for Cauchy tests. Between any two material times, including either true turn,
\[
 |\omega(T(t,s)x,z)|\le5785.702\|x\|_E\|z\|_E.                      \tag{3}
\]
In the ordered height/impulse slots the four individual prices are \(484.796,1132.908,1132.908,5543.577\). This is a weak Cauchy estimate \(E\to L^2_\theta\oplus H^{-1}_\theta\) on the real angle. It includes the constant height and the independent constant conormal.

Propagate each initial state inward to the same middle section, even when the original two times lie on one half. Use the [matched strong and primitive energies](../notes/2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md), with gains \(6.088852,6.646967\) and middle strong/primitive Wronskian price .3951. A pure height starts with strong norm at most \(\max(\sqrt{\sup D},2/\sqrt{\inf a})\|h\|_{H^1}\), and primitive norm at most \(\|h\|_2/\sqrt{\inf a}\), where \(D=[w^2(-C)\sqrt W]^{-1}\). Here \(W>.627,-C<7.526,w>.89,-C>.385\), hence \(a>.627^{3/2}/7.526,\ D<4.15\). The resulting middle norm factors are below 47.413 and 25.880. For the mixed entry keep the [permanent drift lift](../notes/2026-12-08-e68bc6c3-R596-physical-height-history.md) of the impulse through the whole inward leg. In original time it is \((0,\Xi_*p)\); its primitive-energy discrepancy starts at zero and has only a height source. Its middle factor costs
\[
 6.646967(1.56)\sqrt{1.726(4.427)(1.976)(1.292)}<45.799 .
\]
At the middle the lift still contributes \(\langle y_h,\Xi_*p\rangle\), bounded by \(\frac12\sqrt{3.1}(47.413)\sqrt{17(1.976)(1.292)}\|h\|_{H^1}\|p\|_2\). This uses the density Jacobian at the actual starting time and preserves its mean. Combining the two contributions with their unrounded factors gives \(1132.908\). The pure impulse entry is the previously proved two-sided real bound. Taking the larger eigenvalue of the symmetric \(2\times2\) positive majorant gives (3).

For a distributional bulk force \(\ell_0-\partial_t\ell_t-\partial_\theta\ell_\theta\), put \(p=G^{tt}y_t+G^{t\theta}y_\theta+\ell_t\). Its first-order source is
\[
          \Gamma_\ell=(-a\ell_t,\ \ell_0+\partial_\theta(c\ell_t-\ell_\theta)).
\]
The purely negative-band contribution of two such loads has both a retarded Wronskian pairing and the direct term \(-\int a\ell_{Lt}\ell_{Rt}\). In fact the left load on the state is \(-\omega((y,p),\Gamma_L)-\langle a\ell_{Lt},\ell_{Rt}\rangle\) after integrating once in angle. Thus one may use the right and left time-ordered \(L^1_t(E)\) norms of \(\Gamma\) in (3) and separately the \(L^2\) norm for the contact term. Inputs with one angular derivative of all weak slots in \(L^2\) qualify on a finite time interval. The incoming conormal including any endpoint trace of \(\ell_t\) is the shifted one in this calculation. The complete \(G_S\) in (2) also includes the positive Dirichlet volume solutions and cut loads, their two boundary readouts, and the initial conditions of the wave. None of these is included merely by applying (3) to the bulk.

## The constrained causal kernel

There is also an exact propagation on physical \(Q=I-P\) **throughout** the interior. For the homogeneous \(Q\)-projected problem in (3) of R611 take \(x=(v,r)=(Qy,Qp)\), write \({\cal G}(v,r)=(ar-cv_\theta,-\partial_\theta(cr-dv_\theta)-Vv)\), and put
\[
 \Xi x=(u,b)=(-(PaP)^{-1}P{\cal G}_1x,\,-P{\cal G}_2x),\qquad
 \Gamma(u,b)=(au,-Q\partial_\theta(cu)+b).
\]
Then \(x_t={\cal G}x+\Gamma\Xi x\). The \(P\) part of each derivative is exactly zero, and the reconstructed physical conormal is \(p=r+u\). These identities hold at the weak turning circles since the only mass inversion is \(PaP\), with \(\|(PaP)^{-1}\|<16\). A prescribed nonzero material history, weak volume force or incoming state adds the corresponding affine terms of R611(3). With \(x_0(t)\) the full unprojected causal solution of the given additive part, the only new interior unknown is two real 355-component histories:
\[
 h(t)=\Xi(t)x_0(t)+\int_s^t\Xi(t)T(t,r)\Gamma(r)h(r)\,dr,\quad
 x(t)=x_0(t)+\int_s^tT(t,r)\Gamma(r)h(r)\,dr .                       \tag{4}
\]
Integration is oriented for reversed time. The reverse weak pairing uses the transposed operators in reverse order. The formula contains the mean, both physical first-order slots and every intermediate angular order in \(T\). It supplies the exact constrained causal solution on smooth data, with the usual extension to the classes for which the displayed sources and tests are continuous. It does not impose a northern boundary condition.

For an explicit existence bound take \(N=1062\), the maximum physical frequency of \(P\). On the negative band the real suprema of \(a,|c|,|d|,|V|\) are below \(25,3,53,133\); the first physical angular derivatives of \(a,c,d\) cost \(21000,1275,14400\). To see the derivative bounds, on the R595 material strip of width .0037 use \(|a|<7.003^{3/2}/.2431,\ |c|<1.142/.2431,\ |d|=|K/[(-C)\sqrt W]|<9.583/(.2431\sqrt{.5688})\), then Cauchy. These are the actual R596 inputs, not estimates inferred from its projection.

For a unit \(u\), the height/impulse \(E\) slot costs of \(\Gamma(u,0)\) are
\[
 g_h=\sqrt{25^2+(21000+25N)^2},\qquad g_p=1275+3N ;
\]
for \(\Gamma(0,b)\) they are \((0,1)\). Testing the first component of \(\Xi\) has Wronskian slot costs \((16g_h,16g_p)\), by angular integration by parts after the finite inverse mass. For its second component they are
\[
 (\sqrt{(3N)^2+(1275N+3N^2)^2},\ 14400N+53N^2+133).
\]
The actual block bounds obtained with the four entries of (3), rounded upward, are
\[
 \begin{pmatrix}2.701\,10^{13}&1.258\,10^9\\6.035\,10^{15}&4.216\,10^{11}\end{pmatrix}.
\]
In the history norm \(\max(\|u\|,\|b\|/2200)\) the unrounded matrix costs \(<2.977\,10^{13}\). Measurability and absolute convergence of the causal iterates now follow even through the turns: at time distance \(d_t\) the \(n\)-th ordered power costs at most \((2.977\,10^{13}d_t)^n/n!\). This last large envelope establishes the domain of the constrained causal construction. It is not a terminal stability constant and is not used in the numerical defect formula as a substitute for the actual return.

## Physical trace loads in the meridian mesh

The [R611 reader](../notes/r508_physical_material_integral/material_true_turn_ports.py) ran on the actual 4119 cells, with the same two certified root intervals at both fields. The southern point is in cell 1216 at local \(u\in(.2464916720,.2464916752)\); the northern is in cell 3159 at \(u\in(.6216996840,.6216996935)\). All seven integrated-Legendre shape values with signs are stored in [run 48073984818](https://github.com/Rogerhu12/math-research-public/actions/runs/48073984818), artifact 16172742978, ZIP SHA256 \(\mathtt{71131d413ebcb69c057561960c83352e98f3ffa3d10530af231aae4ef15798a4}\).

In a cell of width \(h\) the squared norm of point evaluation on the full unresolved radial derivative space is exactly
\[
 h\left[u-u^2-\sum_{k=1}^5 (2k+1)
    \left(\int_0^u P_k(2s-1)\,ds\right)^2\right].
\]
Indeed the representer for the derivative is the indicator of \([0,u]\) projected off degrees 0 through 5. Root uncertainty adds at most the square root of its physical time radius to the norm by Cauchy–Schwarz. The resulting all-mode evaluation bounds are .003014218716 south and .004949155957 north. This gives the actual two missing radial components of the passive port measurements; the two-sided comparison matrices themselves remain uncomputed.
