# R901. A uniform four-moment reserve on the actual five-arc deformation

In Run99, short/middle/long GC data can have a well-interior true four-corner base while a smooth yaw deformation drives a solved physical moment almost onto a face. In returned middle-GC stage 13, the outer base minimum was .007155006247810968; the deformed minimum was \(1.9949319973733282\,10^{-17}\). Thirty-two of its 33 separate endpoint samples returned the finite density. The full physical validation failed in the broadened four-mass solve. The original report SHA-256 is 0a22c29283e38f9ef41cb33a43404b232e92867c94bc43832e2f6656a84beaa5. The following change retains interior mass throughout a genuine deformation. It applies independently to the two real incoming CK tangents and to all material labels satisfying the stated hypotheses.

## 1. The four genuine initial masses

Use the R895 finite core and the actual incoming *unit* tangent after the CK and matching intervals, with horizontal magnitude \(p\) and vertical component \(z\), \(p^2+z^2=1\). In the material frame the full target displacement of the central arc is \((-Hz,Hp,0)\), \(H=.50\). The original total physical length is \(L=.96\). The three CK widths are .008, .015 and .022, the adjacent matching width is .004, and the remaining physical lengths \(L_c=L-2(\mathrm{width}+.004)\) are .936, .922 and .908. The family-specific yaw intervals are [.020,.029], [.023,.036] and [.028,.040]. The geometrical radius reservation remains \(r=.17\) on all five arcs.

Set the two internal yaw displacements to zero, maintaining the actual polar angles \(\pi/4+x_L,3\pi/4+x_R\), \(|x_L|,|x_R|\le.28\). They subdivide the two outer meridian arcs without changing their length or vector integrals. The middle geodesic joins \((0,\cos\theta,\pm\sin\theta)\) on the equatorial great circle. The total allocated length and second displacement are \(r(\pi+2\theta)\) and \(2r(\cos\theta+\sin\theta)\); the first and third components cancel. At nonzero deformation let \(M=L_c-\sum rd_j\) and \((X,Y,Z)=(-Hz,Hp,0)-\sum_j r\tan(d_j/2)(u_j+u_{j+1})\). The four anchor columns are the original actual directions \(+e_1,-e_1,(0,\cos\theta,\sin\theta),(0,\cos\theta,-\sin\theta)\), each augmented by its unit mass entry. Their unique coefficients are
\[
 w_{1,2}=\tfrac12(M-Y\sec\theta\pm X),\qquad
 w_{3,4}=\tfrac12(Y\sec\theta\pm Z\csc\theta).                  \tag{1}
\]
Let \(m=w(0)\) denote the *unmodified base at this same material, same phase and same word*. When \(p\ge .72\), both lower anchors obey
\[
 m_{3,4}={Hp-2r(\cos\theta+\sin\theta)\over2\cos\theta}
 >{.36-.34(1+.04)\over2}=.0032 .
\]
For the other pair, \(p\sec\theta+|z|\le\sqrt{1+\sec^2\theta}\), and
\[
 m_{1,2}\ge\tfrac12\{ .908-.17\pi+.34+
 .34(\tan\theta-\theta)-.5\sqrt{1+\sec^2\theta}\}>.0032 .
\]
For the last strict rational comparison use \(\pi<3.141593\), \(\cos(.04)>1-.04^2/2\) and square the positive quantities. These are *unnormalized* masses, not fractions of the residual length. The bounds are uniform over \(z\) of either sign, over both free polar subdivision words and over the permitted yaw families.

## 2. A safe deformation at fixed fraction of its own true base

Fix \(\gamma=1/4\). In each original step use the *surplus* \(s_i=w_i-\gamma m_i\). The desired directions \(b=(b_L,b_R)\) are unchanged, including their finite original twelve-way splitting. Define \(A\) to majorize \(\max_i|w'_i|/s_i\) and \(B^2\) to majorize \(\max_i H_i\|b\|^2/(2s_i)\), where \(H_i\|b\|^2\) bounds the second derivative of \(w_i\) along this linear step. The implemented smooth choices are
\[
 A=\sqrt{10^{-24}+\sum_i(w'_i/s_i)^2},\qquad
 B=\sqrt{10^{-24}+\tfrac12\|b\|^2\sum_i H_i/s_i},
 \qquad t=(1+A+B)^{-1}.                                            \tag{2}
\]
Take the full geometric displacement \(tb\). Then \(tA+t^2B^2<1\); for \(tB<1\), this is bounded by \(t(A+B)<1\). Taylor's theorem gives \(w_i(tb)>\gamma m_i\) at the end of the step and also along its whole interior. Initially \(s_i=(1-\gamma)m_i>0\). Induction over all twelve steps proves \(w_i>\gamma m_i>.0008\) wherever the conditions in Section 1 hold. Even without the .72 threshold, the same proof applies with the actual pointwise bound \(\gamma\min m_i\) whenever all four actual base masses are positive. If the smaller four-corner base is not positive, the original genuine six-vertex solve and its own failure reporting remain available. No point is discarded or assigned positive mass by clipping.

For the constants, the four affected spherical arcs each have length between .50 and 1.21. Their polar separation is at least \(\pi/4-.28>.50\); the largest meridian distance plus the allowed yaw displacement is below \(\pi/4+.28+.14<1.21\). A single moving waypoint affects two arcs and has spherical speed and acceleration bounded by its yaw rate and its square. Thus \(|d'|\le |b_j|\) and \(|d''|\le 2|b_j|^2/\sin(.50)<4.3|b_j|^2\), by twice differentiating the actual endpoint dot product. In \(I=r\tan(d/2)(u+v)\), the scalar \(\tan(d/2)\), its first and second derivatives in \(d\) are bounded by .70,.75,.53 respectively. Hence \(\|I''\|<.17(2\cdot.53+2\cdot.75\cdot4.3+2\cdot.75+.70)|b_j|^2<1.7|b_j|^2\). The middle arc does not change along this step. In (1) valid constants are \(H_{1,2}=.8+1.7(1+\sec\theta)\) and \(H_{3,4}=1.7(\sec\theta+\csc\theta)\). Here the allocated length contributes at most \(r\,4.3<.8\) after the factor \(1/2\) and the two arcs incident to each moving waypoint. Each accepted step is in the direction of its originally requested yaw, its multiplier is at most one, and so all intermediate absolute yaw bounds used above hold.

## 3. Real broadened columns, density, and six-vertex distance

Let \(A_0\) be the actual four mass-plus-moment columns at the anchor nodes, \(G\) the four normalized smooth-window columns integrated on the *actual five-arc trace*, \(w=A_0^{-1}b\) the true residual masses, and \(D=\operatorname{diag}(w)\). For \(E=A_0^{-1}(G-A_0)\) the original broadening chooses \(\eta=.8/(1+2n)\), where \(n=2(10^{-26}+\|D^{-1}ED\|_F^2)^{1/2}\). Thus \(\|\eta D^{-1}ED\|_\infty<.4\) since the row contains four entries. In the true widened matrix \(B=A_0+\eta(G-A_0)\) the physical coefficients \(u=B^{-1}b\) satisfy
\[
 \|D^{-1}u-\mathbf1\|_\infty<.4/(1-.4)=2/3,\qquad
 u_i>\tfrac13 w_i>\tfrac1{12}m_i>.0002666666 .                  \tag{3}
\]
This is the full four-dimensional moment matrix on the actual trace. Positivity of its face coefficients is independent of the additional smooth free-density word. The original density construction then combines the broadened coefficients with a positive normalized free density. It still measures the final actual four moment residuals. Bound (3) concerns \(u\); the subsequently reallocated mixture coefficients and the covariance are separately measured and are not identified with \(u\).

There is a separate geometric distance inside the full six-direction hull. In unnormalized coordinates scaled vertically by \(1/\sin\theta_{\rm ref}\), the absolute residual mass distance to each face of the four-anchor tetrahedron is \(w_i/\|\nabla w_i\|\). From (1) these gradient norms are \(\sqrt{1+\sec^2\theta}/2\) or \(\sqrt{\sec^2\theta+(\sin\theta_{\rm ref}/\sin\theta)^2}/2\). Throughout the allowed interval the latter ratio is at most \(\sin(.04)/\sin(.02)<2\). Both norms are less than 1.12. The tetrahedron is contained in the six-vertex hull, since the two other waypoints are merely additional vertices. Hence the actual scaled mass times the normalized six-hull distance exceeds \(.0008/1.12> .000714\) under the stated circumstances. The numerical facet computation is retained as an independent observation; it is not overwritten by the analytic bound.

## 4. Differentiation and scope on the closed physical surface

The floor \(\gamma m_i\) is held fixed **during one interior yaw continuation for its given input**. It is a moving function when the original word, true end tangent or geometry changes. In a directional derivative use
\[
 \dot{s}_i=\dot w_i-\gamma\dot m_i,\qquad
 \dot m=Dw(0)[\dot\theta,\dot x_L,\dot x_R,\dot L_c,\dot X_0,\dot Y_0,\dot Z_0].
\]
In the exact ideal base the subdivision polar derivatives cancel; \(\dot m\) retains the actual parameter-dependent angle, residual vector, arclength and endpoint dependence. Equation (2) uses these \(\dot s_i\) throughout, including in every denominator. The implemented parameter JVP perturbs the original input *before* building the actual base and before all twelve steps, with the same local real branch of the positive square roots. It carries the complex perturbation of \(m\) through every stage. The linearized physical central field reuses its original Cartesian basis transpose; density derivatives and their adjoints still solve the widened physical matrix. This gives the corresponding numerical JVP/VJP for all active optimization words. Conditional branches at loss of a four-corner domain are not asserted differentiable there. Material and time derivatives of the public field continue to be taken from the new actual Cartesian position, not from this optimization derivative.

All-angle and all-time uses of the numerical constants in Sections 1–3 require the same actual CK endpoint to satisfy \(p\ge.72\) on that full set. The R895 two-core normal estimate concerns the actual core annuli alone. The Run108 observer can use the returned cubic CK coefficient enclosure to prove full-angular coverage at each returned physical phase. A finite phase list alone cannot prove continuous-time coverage between those returns. The continuous-time conclusion is therefore conditional unless a separate uniform CK enclosure is supplied on the true interval. The actual root residual, minimum initial/moved/widened masses, six-hull margin, domain coverage, fixed true phase-zero Gram, whole-surface principal curvatures, normal pairs and terminal meshes all retain separate outputs. The margin changes the actual family of spatial word deformations and requires a new full physical run.
