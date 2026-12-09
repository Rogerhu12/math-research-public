# Two complete cap arms of the original physical meridian subspace

Use normalized angles \(X=3\theta\), \(\Phi=3\phi\), and \(Z\) for the material, curvature and true locked endpoint circles. Circle measures have total mass one. At either original R607 turning point prescribe an arbitrary material height \(f\), supported in \(0,\ldots,354\) in the original reflection-even sector, with \(\|f\|_{L^2_X}\le1\). Its input pressure is the true Dirichlet-to-Neumann response of the complete type-fixed positive wing and regular polar disk, with its own canonical inward sign. Propagate this exact pair over the whole negative band. Pair the arrived height and momentum against the complete physical cap state at the opposite root whose original standardized slow test has Fourier support \(|j|\ge J\) and norm at most one. Write \(T_S(J)\) for the norm of this mixed form starting in the south, \(T_N(J)\) starting in the north. Equivalently the latter uses the test launch from the north by the material Green identity. Arbitrary intermediate physical angles, including the mean, and both temporal directions are retained.

| Least exterior magnitude \(J\) | \(T_S(J)\) | \(T_N(J)\) |
|---:|---:|---:|
| 45000 | \(4.39\,10^{18}\) | \(2.77\,10^{19}\) |
| 524288 | \(7.59\,10^{-41}\) | \(9.21\,10^{-33}\) |

All four are strict upper bounds. Their joint use gives an error below \(2.021\,10^{-12}\) in the **entire original material \(355\)-by-\(355\) Schur form** when removing exterior *leg endpoints* at \(|j|\ge524288\) from both arms of its feedback product, while retaining the original inverse on the complete exterior. The first four exterior groups and all their mutual feedback must still be evaluated. The bound uses the original \(L^2_X\) norm on each low physical trace; a differently scaled low basis requires its actual two conversion norms.

## The pressure of a genuine low cap input

Write \(X=X_e(Z)\), \(\psi(Z)=\Phi_e(X_e(Z))\), \(h=wW\), and \(p_Z=(p\circ X) X_Z\), the physical conormal as a density in the original normalized optical measure. The underlying translated cap estimate holds for the signed common shifts \(Z\mapsto Z\pm iy\) for \(0\le y\le s=.00075\). The transformed bilinear form between arbitrary incident and test lifts costs \({\rm MU}_S<398,\ {\rm MU}_N<1034\) in their full cap energies. Translations and the two complete Poisson solves include the true far wings and regular polar graphs. For the unnormalized physical boundary height expressed as a function of the cap coordinate \(Z\), a linear tent of length \(l\le .005999\) and boundary function \(g\) costs at most
\[
 {\cal T}_{e,l}(g)=\left[(l^{-1}+l/3)\|g\|_2^2+
                 k_{t,e}l^2\|3g_Z\|_2^2/12\right]^{1/2},
 \quad k_{t,S}=25,\quad k_{t,N}=60.
\]
Here the frequency factor three is applied once. The Frobenius multiplier is needed when the test is standardized; no such multiplier occurs when both inputs are specified physical heights. [Translated variational form and its tents](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md) · [Original common translation](2026-12-08-e68bc6c3-R619-four-derivatives-on-the-physical-source.md).

The exact endpoint bounds from the four-head map on \(|\Im Z|\le s\) give \(|\psi'|<1.66\). The formula \(X_Z=q_e\psi'/Q\) then gives \(|X_Z|<3.4\) and \(X_Z> .14\) on the real axis using \(.919<q_e<1.008\), \(Q<5.227,\ |1/Q|<1.977\), and \(\psi'>.81038\) there. The continuation is justified by the collar calculation itself; equivalently continue from the real axis using \(3.4s<.0054\), inside the physical coefficient strip. For degree \(K=354\), the two-contour composition lemma, applied to \(X(Z)\), bounds the single contour norm of \(f\circ X\) by \(c=\sqrt{2/.14}\exp(3.4sK)\). The same argument applied to the derivative of \(f\) gives \(\|\partial_Z(f\circ X)\|\le3.4Kc\). These are bounds for any unit superposition in the full physical subspace. [Four-head endpoint source, including its delta formula](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs) · [Two-contour composition and full propagation](2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md).

To read one Fourier sign of \(p_Z\) with absolute exponential weight \(a=.00070\), use a trigonometric-polynomial unit \(L^2\) test of that sign and shift the cap form by the appropriate \(s\). The test then carries the decaying multiplier \(\exp[-(s-a)|j|]\). Its norm is at most one and its physical angular derivative costs at most \(3/[e(s-a)]\). In the opposite sign choose the other common shift and include the mean only once. Density in the two Hardy spaces follows by finite tests and passage to the limit. With \(l_i=.005999,\ l_p=.00055\) this proves
\[
 \|p_Z\|_a \le \sqrt2\,{\rm MU}_e\,c
 \sqrt{l_i^{-1}+l_i/3+k_{t,e}l_i^2(3\cdot3.4K)^2/12}
 \sqrt{l_p^{-1}+l_p/3+k_{t,e}l_p^2(3/[e(s-a)])^2/12}.
\]
This is a direct complete cap estimate for its genuine pressure. It does not extend an \(H^{-1/3}\) error ball to a complex contour.

In curvature coordinates the input to the material proof is
\[
 P=(\sqrt h/\psi')\circ\psi^{-1}\,(p_Z\circ\psi^{-1}),
 \qquad rY=r\,y_\phi/\sqrt h,\qquad M u=M y/\sqrt h .
\]
At \(a=.00070\), the original delta formula yields \(a\inf\Re\psi'>.000495\) south and \(>.000585\) north. Denote these last two radii by \(A_e\). On the corresponding inverse strip \(|\sqrt h/\psi'|<5\). The real Jacobian cost of the inverse in the two-contour lemma is at most \(\sqrt{1.529223}<1.237\). Bound \(rY,Mu\) directly as follows. The inverse of the material curvature map on this strip stays inside \(|\Im X|<.0054\) and has real derivative at least \(.9109/5.227>.174\). The full angular derivative costs \(3K(1.017)(1.977)\) times \(\exp(.0054K)/\sqrt{.174}\). The multiplier \(1/\sqrt h\) costs at most \(1/\sqrt{1.0019(.612)}\). Thus the largest of these three initial norms is bounded explicitly by the checker. No finite angular or radial projection occurs in these wave or pressure steps.

## Arrival and both infinite exterior arms

Use the complete material clock estimate with the smaller starting radius \(A_e\). Its proof applies without change on every smaller substrip, losing at most .00002 in the starting scale and the factor .7654 over the full travel. The two arrived norms \(P,Mu\) in curvature coordinates are bounded by \(U=13000000\) times the preceding initial maximum. Define
\[
 (b,\alpha)=(.000311,.000285)\quad(S\to N),\qquad
             (.000273,.000250)\quad(N\to S).
\]
On each receiving endpoint \(b\sup|\psi'|<(A_e-.00002)(.7654)\) by the same original delta formula. The map \(\psi(Z)\) therefore sends the entire receiving strip to the available curvature strip. Now \(y_Z^{\rm ht}=(\sqrt h\,u)\circ\psi\) is the arrived physical height in \(Z\) coordinates and \(p_Z=\psi'(P/\sqrt h)\circ\psi\) is its physical conormal density. This \(p_Z\) includes the change of measure. Since the inverse real-Jacobian norm costs at most \(1/\sqrt{.81038}\), these two Hardy norms on width \(b\) are below \(Y=4.3U,\ P_o=2.5U\). Only the endpoint height and pressure norms of the material estimate were used. Angular differentiation of the final height consumes the explicit additional loss \(b-\alpha\).

Let \(l_f=.00034\). The height's receiving lift on either displaced \(\alpha\)-contour costs
\[
 L_y=\sqrt2 Y\sqrt{l_f^{-1}+l_f/3+
       (k_{t,e}l_f^2/12)(3\sqrt2/[e(b-\alpha)])^2}.
\]
For the remaining standardized high test \(u_h\), its physical height at the receiving root is \(m^{-1}d(D)^{-1}u_h\) in the true optical label. Both signs and the mean normalization use the original R615 trace map; in particular \(d(j)^{-1}<(1+j)^{1/6}/.44\). The R607 multiplier bounds on the shifted contour are \(|m^{-1}|<3,\ |3\partial_Zm^{-1}|<30000\). The latter follows by Cauchy from its .00079 outer bound. With \(l_J=.00017\) at \(J=45000\) and \(l_J=.000035\) at \(J=524288\), put
\[
 L_J=3\sqrt{l_J^{-1}+l_J/3+k_{t,e}(3J)^2l_J^2/12}
           +30000l_J\sqrt{k_{t,e}/12}.
\]
For either exterior Fourier sign, the largest modulus of every decaying diagonal factor in this lift occurs at \(J\), since \(\alpha J>7/6\). Taking the two orthogonal signs and both terms of the material cap-minus-flux pairing gives
\[
 T(J)\le {\sqrt2(1+J)^{1/6}\over .44}\,e^{-\alpha J}
           \bigl[{\rm MU}_e L_y L_J+3\sqrt2 P_o\bigr] .
\]
The first term includes the entire opposite true cap acting on the propagated height. The second reads the true arrived momentum; no further \(X_Z\) multiplies the density \(p_Z\). The complete homogeneous physical wave, including all source-free histories of the actual weak potential, was already used in bounding \(Y,P_o\). [Physical trace units](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [Direct terminal identity](2026-12-09-e68bc6c3-R634-ten-true-cap-incidences-and-all-critical-pressure-errors.md).

## What is removed from the Schur feedback

Use \(W\) for the physical Wronskian form between the full southern graph and the transported northern test in Wronskian-one slow/fast coefficients, \(D_j=\max(1,|j|)\), and \(B=D^{1/2}W D^{1/2}\). We record the convention explicitly. In R530 (8) the inward material coordinate \(s\) gives \(x_c=\beta s+O(s^2)\), \({\cal A}_0=a_0\beta\), \(Z=\sqrt{\cal A}\,y\); hence \(Z_0=\sqrt{a_0\beta}\,y\), \(Z_1=\sqrt{a_0\beta}(\partial_s y-\sigma y)/\beta\) in the common drift-removed curvature chart. Their exterior product is precisely \(a_0(y_1\partial_s y_2-\partial_s y_1\,y_2)\). It equals the original material height/conormal pairing in the normalized physical measure: in curvature angle the inward pressure equals \(a_0\partial_s y\), and the density and angular measure transform inversely. The common shift cancels between the two arguments. The slow/fast factors of (13) multiply to \(3/2\), canceled by the indicial Wronskian \(5/6-1/6=2/3\). The two label transformations carry respective powers \(1/6,5/6\), whose sum gives the single measure Jacobian. Changing to the two Wronskian-one columns (16) thus preserves the physical bilinear pairing with its inward sign at that end. On a prescribed height the first coefficient is
\[
 c_1=(2/3)^{1/3}\sqrt{R_*(3D_Z)}\,m(y\circ X),\qquad
 V_e y=D^{-1/2}c_1 ,
\]
where \(R_*(3D_Z)\) means the Fourier multiplier evaluated at \(3|j|\), including \(R_*(0)\). Therefore both exterior halfweights in \(B\) are necessary when pairing the two R615 material-coordinate columns. The mean retains \(D_0=1\). [Physical turning transformation (8), (13), (16)](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) · [Original slow coordinate (1)](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md).

There is also a fixed **row** normalization in the original raw \(A\). R518 defines each of the incident and observing physical lines with prefactor \((2\sqrt3)^{-1/2}\), tests minus the Wronskian, and multiplies that row by \(2e^{-inS}\), \(n=3|j|\). Thus the raw row is \(A=L B\), where on the nonzero exterior \(L_j=-e^{-inS}/\sqrt3\) for the displayed Wronskian orientation. Reversal of the defining Wronskian changes both signs. Any subsequent diagonal sign or dephasing for the real coercivity test is a row isometry. The fractional compensator on an earlier exterior is a different operator; the smaller eight-group inverse used here is for the **raw** \(PAP\). For the physical bilinear calculation use
\[
 T_B=(P B P)^{-1}=(PAP)^{-1}L_P,\qquad \|T_B\|<50 .
\]
All members of \(P\) have \(|j|\ge45000\), so the displayed prefactor is needed only on its original nonzero Fourier convention. Multiplying physical observation rows by \(L\) gives the equivalent original normalized system; to recover a specified physical test from \(A\) one must undo that left factor before applying \(V_N^*\). It need not commute with \(V_N^*\). Equivalently perform the whole mixed calculation in \(B\) as below. No gauge or parameter functional is rescaled here. [Two reference line factors and left phase](../results/R518-the-complete-negative-band-return-at-angular-order-minus-one.md) · [Physical row and the separate compensation](../results/R634-a-signed-block-of-the-physical-finite-matching-matrix.md) · [Eight-group raw inversion](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md).

Set \(G=P\mathbf1_{\{|j|<524288\}}\), \(F=P-G\). The complete two mixed form reads just proved bound \(PBV_S\) and \(V_N^*BP\) in their respective orientations, including physical constants in both input subspaces. The exact difference in their feedback satisfies
\[
 \left\|(V_N^*BP)\,T_B\,(PBV_S) -(V_N^*BG)\,T_B\,(GBV_S)\right\|
 \le50\,[T_N(524288)T_S(45000)+T_N(45000)T_S(524288)].
\]
Split the difference as \(FT_B P+GT_B F\) between the two full arms. The inverse retains all interior \(F\) returns. For the low coordinates \(YV_e=(I-P)V_e\), expanding and canceling the explicit exterior lifts in the full Schur expression gives the same mixed identity in terms of \(V_e\). The remaining low coordinates, the two gauges, the phase, the independent parameter rows and their interactions require their original equations. The above bound does not invert \(GBG\) or reduce the 61970 count. [Exact two-arm rational checker](r508_physical_material_integral/r634_whole_meridian_far_arms.py).
