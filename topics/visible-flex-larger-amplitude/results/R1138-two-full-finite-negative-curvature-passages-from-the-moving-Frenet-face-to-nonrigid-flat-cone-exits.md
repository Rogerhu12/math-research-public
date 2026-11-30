# R1138. Two full finite negative-curvature passages from the moving Frenet face to nonrigid flat-cone exits

We release the physical normal-offset coordinate of the curved return in R1135. There is a single new closed comparison with a definite physical width of exactly solved curved material on both sides of its upper flat band. Each passage starts at the *actual* nonrigid spatial geodesic, has negative Gaussian curvature on its whole open circular cylinder, and continues into a second exactly flat band with nonzero intrinsic angular holonomy rate. Both of its terminal curves and all six Cartesian jets are obtained by integration, not prescribed independently. At a genuinely moving planar mark the new physical normal coordinate has leading coefficient inversely proportional to the actual incoming curvature. Keeping the old coordinate through the bend would miss this phase dependence.

All estimates are uniform on the original *finite* phase interval \(0\le t\le\pi/2\). A separate small positive parameter fixes the intrinsic size of the curved perturbation once, not the visible amplitude or a refinement sequence. The last two connecting curved walls of the closed comparison are still not fully isometric. In particular we do not identify either of the new nonrigid cones with the lower flat face by an unverified placement.

## 1. True incident data, fixed length and the new metric

Retain the smooth nonplanar ovals, two packets, genuine arclength labels, and both upper and lower offset charts of R1135. The only initial change needed in its transverse convex seed is to replace the endpoints \(\pm.015\) of its two straight sides by \(\pm.265\); its two smooth arcs still have length .004 before the .170 outer parallel. Keep the old true rectifying upper face at \(-.015\le p\le.015,\ q=0\). On each side use the actual spatial curve at \(p_*=+.015\) or \(-.015\). Label \(s\) by the upper face developed arclength of period \(L\), and write \(e=+1\) or \(-1\), respectively. The new outward physical distance parameter is \(u\) (corresponding to \(p=p_*+eu\) in the old upper face) and goes from 0 to .25. Put \(W=.21\), leaving a final width .04.

For the fixed phase let \(T,N,B,\kappa,\tau,\eta=\tau/\kappa\) denote the actual true Frenet data of the center curve, evaluated at the inverse \(\xi+p_*\eta(\xi)=s\). The incident position is exactly (6) of R1133 at \(p_*\), and its unit tangents in the \(s,u\) directions are \(T,eB\). Use the unit normal \(N\) to describe the scalar second form on each passage, regardless of material chart orientation. Its incoming covariant components are
\[
 a_*=\frac{\kappa}{1+p_*\eta'},\qquad
 b_*=-\frac{e\tau}{1+p_*\eta'},\qquad
 c_*=\frac{\eta^2\kappa}{1+p_*\eta'} .
\]
These are full functions of the actual mark and phase; \(a_*\) has a common positive lower bound. The full unmodified upper face extended to \(p=\pm.265\) is a nonsingular known flat reference. Choose the nonzero heights of the two packets small enough that \(1+p\eta'>1/2\) throughout this extended interval. This is possible uniformly since the original plane curves have positive curvature and zero torsion and the fixed packets converge smoothly to them. Other strict geometric margins of R1135 persist after this initial choice, with the changed axial diameter evaluated in §5.

For *both* passages and all phases now prescribe
\[
  g=du^2+H(u)^2ds^2,\qquad H(0)=1,\quad H'(0)=0,\qquad
  H H''=\beta^2,\quad
  \beta(u)=
  \begin{cases}\epsilon u(W-u),&0\le u\le W,\\0,&W\le u\le.25.\end{cases}       \tag{1}
\]
For \(u<0\) the adjoining upper flat face has \(H=1\). Here \(\epsilon>0\) will be chosen sufficiently small once. The scalar ODE with \(H\ge1\) is regular, and \(H'=O(\epsilon^2)\), \(H-1=O(\epsilon^2)\) on the full fixed interval. \(H''\) vanishes at the seams, with continuous first derivative there; no analytic gluing is assumed. \(K_g=-\beta^2/H^2\) is strictly negative on \(0<u<W\), and zero on the exit \(W<u<.25\). On that exit \(H\) is linear with \(H'>0\), so it is a flat conical annulus, not the old flat cylinder of the same circumference. These statements concern the actual induced metric, as shown below. At both beginning and end of the curved passage we use the same material \(s\), not a new angular normalization.

## 2. Codazzi across the entire circle and the two truly degenerate seams

Let \(a,b,c\) be the covariant second-form components in the \(ss,su,uu\) directions. In this section \(b\) denotes this component, not the scan-step parameter of R1133. Gauss is \(ac-b^2=-HH''=-\beta^2\). The two real Codazzi equations are
\[
 a_u=b_s+h a+HH'c,\qquad b_u=c_s-hb,\qquad h=H'/H .
\]
Write \(v=1/a,\ w=b/a\). Equivalently \(c=(w^2-\beta^2v^2)/v\), and for \(v>0\) the equations become
\[
 \begin{split}
 w_u-w w_s+\beta^2 v v_s&=-2hw-HH'w(w^2-\beta^2v^2),\\
 v_u-w v_s+v w_s&=-v[h+HH'(w^2-\beta^2v^2)].                         \tag{2}
 \end{split}
\]
There is no division by the unknown transverse normal curvature \(c\). At \(\beta=0,H=1\) the actual extended rectifying face solves (2), with its true variable incident \(w_*,v_*\). Denote that known smooth solution by \(w^0,v^0\). On the full fixed .25 interval all its angular derivatives up to any prescribed finite order have uniform bounds and \(v^0\) has a positive lower bound. This is where the true inverse \(1+p\eta'>1/2\) matters.

We give the weakly hyperbolic argument rather than invoking Cauchy–Kowalevski for the nonanalytic packet edges. Work on the fixed \(s\)-circle and take, for example, the integer angular Sobolev order \(k=7\). All indicated data admit the additional finite derivatives below. Construct an approximate \(\widetilde w,\widetilde v\) by starting with \(w^0,v^0\). At \(u=0+\), successively differentiate (2) to compute its one-sided Taylor jets through order 8 from the true Cauchy data. Add to the flat solution the polynomials of the *differences* of those Taylor coefficients, multiplied by a fixed smooth cutoff equal to one near zero and zero before \(W/2\). At \(\epsilon=0\) the jets are exactly the flat jets. Every added coefficient and its finitely many required \(s\)-derivatives are \(O(\epsilon^2)\) by (1) and the recurrence; the operations in (2) are differentiations and smooth polynomial products in the unknowns. In the original two equations the residuals therefore satisfy
\[
 \|R_w\|_{H^k}+\|R_v\|_{H^k}\le C\epsilon^2 u^7\quad\hbox{near }0,
 \qquad \|R_w\|_{H^k}+\|R_v\|_{H^k}\le C\epsilon^2
                              \quad\hbox{on }[0,W].
\]
The first estimate follows by Taylor's formula on the positive side; the jets of the residual through at least order 7 vanish, and the bounded higher derivatives of its difference from the zero-\(\epsilon\) residual are \(O(\epsilon^2)\). We only need the displayed weaker order 7. All constants are independent of small \(\epsilon\) and of phase.

On \(\lambda\le u<W\), \(\lambda>0\), solve (2) from the approximate values at \(\lambda\) and use \(z=\beta v\). The two principal equations in \(w,z\) have the symmetric matrix
\[
              \begin{pmatrix}-w&z\\z&-w\end{pmatrix}
\]
multiplying their \(s\)-derivative vector. The ordinary source is the smooth function
\((-2hw-HH'w(w^2-z^2),-z[h+HH'(w^2-z^2)])\);
the sole singular term is \(+(\beta'/\beta)z\) in equation two. On compact subintervals with \(\beta>0\), the usual local periodic energy construction follows by smooth iteration of the linear symmetric equations (equivalently by Fourier projection, energy bounds and the lower-order difference estimate). The derivative of the energy of the difference from \((\widetilde w,\beta\widetilde v)\), in the combined squared \(H^k\) norm and then taking the square root \(Y_k\), gives under the bootstrap \(Y_k\le1\)
\[
       Y_k'\le \{\max(\beta'/\beta,0)+C\}Y_k
                       +C(\|R_w\|_{H^k}+\beta\|R_v\|_{H^k}).          \tag{3}
\]
Indeed commuting \(s\) derivatives, the two top-derivative transport terms integrate together by parts on the circle. The remaining products are bounded by the one-dimensional product estimate, \(\|f_s\|_\infty\lesssim\|f\|_{H^k}\) and the known \(H^{k+1}\) approximate field. The difference of the ordinary sources is bounded in the same norm. Since \(\beta'/\beta\) is constant in \(s\), the exact signed contribution to half the squared energy is \((\beta'/\beta)\|\delta z\|_{H^k}^2\). No term of size \(|\beta'/\beta|Y_k\) is needed on the *decreasing* side. This last sign is essential for reaching the flat exit.

Now \(\max(\beta'/\beta,0)\le1/u\) and is zero beyond \(W/2\). Starting at \(Y_k(\lambda)=0\), the factor \(u/\lambda\) from the growing side is absorbed by the residual's high-order vanishing. In particular \(Y_k\le C\epsilon^2 u^8\) near zero, and \(Y_k\le C\epsilon^2\) on the complete remaining interval. Close the bootstrap with one positive bound on \(\epsilon\). To recover the *unweighted* \(v\), use the second equation (2) as a transport equation with velocity \(-w\) and coefficient \(-w_s-h-HH'(w^2-z^2)\). In \(H^{k-1}\) the difference from \(\widetilde v\) obeys the elementary transport bound with forcing \(C(Y_k+\|R_v\|_{H^{k-1}})\), giving \(O(\epsilon^2u^8)\) near zero and \(O(\epsilon^2)\) on the full interval. This neither divides by small \(\beta\) nor assumes an endpoint trace for it. It also preserves the uniform positive lower bound on \(v\). These bounds continue the regular solution through any interior \(u<W\).

For completeness the limiting Cauchy solution at \(u=0\) is obtained without assuming uniqueness for arbitrary rough characteristic data. Compare the solutions initialized at \(0<\lambda_1<\lambda_2\) at their common \(\lambda_2\). The preceding estimates bound their difference there by \(C\epsilon^2\lambda_2^8\). The homogeneous version of (3) at order \(k-1\) (using the common one-higher bounds) propagates this to \(O(\epsilon^2\lambda_2^7)\) uniformly up to \(W\). The unweighted \(v\) comparison in \(H^{k-2}\) gives the same convergence. The constants are uniform in the external phase. Thus there is a limit with these actual Cauchy values, and continuous phase dependence follows from uniform convergence of the regular phase-dependent solutions. At \(W\), (2) gives bounded one-sided \(u\) derivatives in the lower norms from the unweighted bounds; this supplies genuine limits of \(w,v\). The right-hand side in (2) itself is continuous through \(\beta=0\), giving the matching first \(u\) derivatives. These finite regularity estimates suffice for the Cartesian jets below.

For \(W\le u\le.25\) simply solve (2) at \(\beta=0\) by characteristics. First \(w_u-w w_s=-2hw-HH'w^3\) is scalar, then \(v\) obeys its linear transport. The flat reference has a uniform characteristic diffeomorphism and bounded higher norms on this full interval. The \(O(\epsilon^2)\) initial errors at \(W\) in the above norms and \(O(\epsilon^2)\) coefficients keep the characteristic map and its first derivatives close on the entire remaining width. Equivalently integrate the smooth two scalar ODEs for position and \(w\) along each characteristic and differentiate in its label. Thus both the positive-curvature-of-the-center-curve data and a true outgoing \(a=1/v>0\) are retained. At \(W\) Gauss automatically gives \(c=b^2/a\), as required for the real flat conical continuation. No elliptic Cauchy theorem was used anywhere on the compact angular circle.


## 3. The physical frame, position and both entire nonrigid exits

Reconstruct the angular unit tangent \(P\), outward unit tangent \(E\), and chosen normal \(n\), by the actual skew frame equations
\[
              P_u=(b/H)n,\qquad E_u=c n,\qquad
                          n_u=-(b/H)P-c E .
\]
Start with \(P=T,\ E=eB,\ n=N\) on the true incoming mark, and integrate \(F_u=E\) from the actual incoming position. All these are periodic functions of \(s\). The angular frame equations are
\[
              P_s=-H'E+(a/H)n,\qquad
              E_s=H'P+b n,\qquad n_s=-(a/H)P-bE .
\]
Their residuals under the \(u\) evolution obey the homogeneous frame compatibility equations because (2) is exactly Codazzi and \(ac-b^2=-HH''\). Their initial values vanish by the actual incident Frenet frame. Thus the reconstructed frame satisfies them on the full passage. Also \((HP)_u=H'P+b n=E_s\), so \(F_s=HP\) at every point, with no lost translational constant or unclosed angular deck. This proves the full Cartesian metric (1), including across its two degenerate seams. The six Cartesian jets are explicitly \(F,HP,E,\ F_{ss}=-HH'E+a n,\ F_{su}=H'P+b n,\ F_{uu}=c n\). At \(u=0\) they coincide with the true upper-face jets with respect to the outward coordinate.

In particular this produces *two* whole periodic exit curves and all their marked jets by evaluating these same integrals at \(u=.25\). The whole circumference there is \(LH(.25)\), with positive \(H'(.25)\); the entrance and exit are different geometric traces. They have not been made to coincide by fitting a pose afterwards. Sections on either side remain genuinely nonrigid at the two endpoint phases: the entire position and jets are \(O(\epsilon^2)\)-close to those of the real extended rectifying band, throughout \([0,.25]\). This follows from the uniform difference of \(a,b,c,H,H'\) by the skew ODE and the angular equations. At the planar design limit each terminal curve is the actual original planar oval translated in its axial direction. Its diameter separation between the two phases exceeds .11. Choose the fixed true nonplanarity and then \(\epsilon>0\) small enough to retain a strict separation for both true exits, including both of their incident faces. This uses a continuous finite phase family of true positions, not only a curvature solution on its universal cover.

## 4. The true outward clock changes at the moving seam

One can see directly which material coordinate has been released. Consider an open interval of marks where the incoming packet is planar and away from the two raised bumps, so \(\eta=\tau=0\) identically there. This can include marks of nonconstant planar curvature belonging to the smooth transition into the moving packet. The ordinary true \(q\) coordinate of (1) in R1135, in a neighborhood of this material patch, is the signed *outward plane distance* from the center oval in horizontal projection; it does not depend on axial height. Initially \(a_*=\kappa_t(s), b_*=c_*=0,\ E=e\,e_z\) on this interval. The actual one-sided jets of (2) at the seam give \(b=O(u^3),\ a=\kappa_t(s)+O(u)\), whence
\[
     c=-\frac{\epsilon^2W^2}{\kappa_t(s)}u^2+O(u^3),\qquad
     q_t(s,u)=\frac{\epsilon^2W^2}{12\,\kappa_t(s)}u^4+O(u^5).        \tag{4}
\]
For instance the \(b\) estimate follows from the Taylor recurrence for \(b_u=c_s-hb\) and \(\beta^2=O(u^2)\); the angular derivatives of the initially zero \(b,c\) vanish on the open planar interval. The approximate-jet estimate in §2 suffices for these low orders on any smaller subinterval. To get the second formula integrate \(F_{uu}=c n\) twice at fixed \(s\), with \(n(s,0)=N_C(s)\) inward and initial transverse tangent purely axial. The horizontal displacement is \(-\epsilon^2W^2u^4 N_C/(12\kappa_t)+O(u^5)\). The signed-distance differential is \(-N_C\) and its quadratic remainder is of higher order. Thus even though the fixed prescribed geometry (1) is independent of phase, the physical normal clock is not. At a planar mark where both phases are planar the leading ratio to phase zero is \(\kappa_0(s)/\kappa_t(s)\), exactly the direction of the obstruction seen by prescribing one common \(q(l)\). This derivation uses no error in the fixed first form: all three entries on these entire passages are exact.

## 5. Fitting the real exits into one thick closed comparison

On the elongated reference torus, retain the lower offset face of R1135 in full. Retain its upper central flat band through \(p=\pm.015\), and replace the remaining top intervals up to \(p=\pm.265\) by the two complete fields in §§1–3. The two original rounded return annuli now take the true conical terminal traces just found. The following explicit comparison specifies how all physical jets join without declaring those last walls isometric.

On each rounded return use the arclength \(v\) of its seed-parallel profile starting at its top edge and increasing down toward its bottom side. Orient \(v\) consistently with the outward \(u\) at its top. Let \(\Delta_j(s)\), \(j=0,1,2\), be the difference between the just-integrated field at \(u=.25\) and the old elongated R1135 field at its top edge, in the \(j\)th outward transverse derivative. Subtract the old true one-sided derivatives in that same physical material chart. On the old rounded wall add
\[
               \chi(v)[\Delta_0(s)+v\Delta_1(s)+v^2\Delta_2(s)/2],
\]
where a fixed smooth cutoff is one on a neighborhood of zero and zero before the middle of the return. The old field is the full developed R1135 wall with its circumferential perturbation; no resampling or identification by proximity is involved. This formula matches the marked position and all second partials on the top edge. Near the lower edge it is exactly the old field. With the established angular derivatives of the true frame and second form it is \(O(\epsilon^2)\) in \(C^2\) on the whole closed torus relative to the elongated comparison, phase uniformly. Thus there is one strong-\(C^2\)-continuous closed family with the angular and transverse material periods in position, derivative and second derivative. Let its actual initial metric be \(g_*=(F_0)^*e\). On the entire two negative-curvature passages, their two finite flat conical exits, and the upper central band, this \(g_*\) is exactly the metric already imposed. The entire lower flat face still has its exact three entries. The glued rounded returns do not receive a fixed Gram identity merely from this correction.

To check the global dimensions again, the planar elongated profile has \(|p|<.438,\ -.344<q\le0\). Its normal-product proof in R1135 is unchanged: the transverse .170 outer parallel has unique signed offsets through .157, the inward planar radius never reaches the original .65 radius, and the planar normal angle and level recover both true material labels. The elongated horizontal pieces alter axial extent, not either inversion. At zero nonplanarity the initial diameter is at most \(\sqrt{4.946^2+.876^2}<5.024\) and greater than 4.932. The final diameter is below \(\sqrt{4.820^2+.876^2}<4.900\). The support loss still exceeds 1.99999, and the stationary portion of the central upper strip still has two interior fixed points more than 2.33 apart. Choose first the nonzero heights of both packets and the original circumferential wave small enough, then the \(\epsilon>0\) of (1) small enough, that the same full family has
\[
    D_0<5.04,\qquad \operatorname{reach}\ge.153>.03D_0,\qquad
    \delta_{\rm hold}>1.98,\qquad
    \operatorname{diam}F_0(H)>2.3,\qquad \delta_E>.010 .
\]
The last strict inequality follows from a retained endpoint diameter difference greater than .020 under arbitrary Euclidean registrations including reflections. The fixed connected open \(H\) is in the unchanged central upper face near \(p=0\), with its original stationary arclength labels. The reach statement follows by \(C^1\) stability of the entire signed normal product on \([-.153,.153]\) inside the planar reference's genuine .157 product, not by a curvature estimate alone. Use inverse boxes for nearby pairs and the compact positive separation for all other material pairs and phases as in R1135. The glued fields are \(C^2\) globally, sufficient for that product and the true nearest-foot argument. These are simultaneous strict margins on one small but *fixed* selection of the design parameters, with the oval's full visible phase excursion unchanged.

The finite angular and transverse propagation here does not solve the remaining nonrigid two-boundary matching problem on the two rounded annuli. Their upper boundary is no longer even an intrinsic copy of the original parallel plane circle: it carries the explicit new \(H,H'\), position, and entire determined \(a,b,c\). Their lower boundary is the other complete original flat face with its own nonrigid trace. The displayed correction creates a closed geometric comparison and bears its actual Gram error in the intervening material. Replacing it by a solution of the whole fixed metric, with the true terminal data and the same finite geometric margins, remains necessary.
