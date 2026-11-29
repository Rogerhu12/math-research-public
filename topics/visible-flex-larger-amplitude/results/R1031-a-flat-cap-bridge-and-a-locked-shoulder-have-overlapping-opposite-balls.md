# R1031. A cap inner ball meets a locked shoulder outer ball in the short-gap input

Consider the terminal phase \(t=.9,\tau=1\) of R1019, on the positive axial half \(\sigma=+1\). The second half of the closed angular section contains the *lower* signed arm \(j=-1\). This is different from choosing the negative axial half. Take its right longitudinal coordinate \(s_0=A_0+.2951=5.0951\) at the boundary of the first of its two prescribed positive-curvature islands, and radial coordinate \(u=u_1=.3537\). The global periodic material station in the source is \({\tt cuts}[4]+S_e-s_0\). Compare its outward ball with an inward ball of the complete upper cap, on the actual right pair's inserted flat bridge. At the radius \(r=.903\) the two center distances are strictly below \(1.76<2r=1.806\). The target initial diameter obeys \(D_0>30.10\), so the same two material labels violate the required opposite-ball inequality at \(.03D_0\).

This is a cross-piece obstruction. R1027 and R1030's complete individual cap estimates allow it. The two objects here belong to different portions of the upper half of the sphere.

## Fixed shoulder label, its orientation and the displacements of the first pulse

At this angular station the lower positive band ending at \({\tt SCUT}[1]\) is one, including the stopped two derivatives. The radial prefix is one at \(u_1\) with both derivatives zero. The negative-curvature wave starts at \(u_1+.002\). The longitudinal exterior mask and the condition at the radial cap end are inactive. The axial-clock change starts at \(u_1+.010\), and the interpolation to the cap starts at \(u_1+.055\). Therefore every free shoulder displacement and its first two derivatives vanish at the label. The prescribed value is the real radially offset lower middle curve. In horizontal coordinates \((X,Z)\) its position, inward planar normal and spatial outward unit normal are
\[
 P=(d'+P_x,-3.05+b'+P_z),\quad N=(-\sin\theta,\cos\theta),\quad
 (n_{\rm horiz},n_y)=(-\cos\alpha\,N,\sin\alpha)
\]
where \(P_x,P_z\) are the integrals of the true moving tangent from the arm's center to \(s_0\), \(\theta=.25-.020001=.229999,\ \alpha=.34\). The shoulder surface point has horizontal position \(P+d(u_1)N\) and axial coordinate \(B+p(u_1)\), \(B=.03\). Its outward ball center thus has horizontal coordinates
\[
 (X_i,Z_i)=P+[d(u_1)-r\cos(.34)]N,\qquad
 Y_i=B+p(u_1)+r\sin(.34).                                      \tag{1}
\]
The signs follow directly from the lower graph's upward inward normal. The outward center travels horizontally downwards on this graph and upwards in the axial \(Y\) coordinate. At the indicated two original knots the material angle, the angular tangent and the radial tangent are shared endpoint data of the finite Hermite position. The angular curvature rate vanishes there, so the parallel direction and the original tangent agree exactly. No positive-phase endpoint correction acts on this first portion of the arm.

Here are bounds that allow up to .025 of material-arm integration error in each estimated horizontal component. The original unshifted R940 cap loss and the R1019 bridge correction give \(3.71<d'<3.751\) and \(.737<b'<.756\). The lower-arm tilt in the two-moment solve is \(-.02\), so its horizontal goal \(d'\cos(.02)-b'\sin(.02)>3.69\). The two pulses' increasing loss at .97 is less than 3.68, by the eased-turn integral in R1018. Therefore \(.97<\mu\le1\). The positive transverse difference for this lower arm gives
\[
 h=\frac{d'\sin(.02)+b'\cos(.02)}{2\sin(\mu\,1.18)},\qquad .40<h<.47 .
\]
This lower \(h\) is distinct from the earlier upper-arm value. The first pulse completes at \(A_0\), before our mark. Its two ramps have intrinsic angular measure \(1.05\,d\phi\) plus positive mass .001 each, and the intervening plateau has length \(2.25-h\in(1.78,1.85)\). The second pulse starts after all three S turns.

On the pulse the background lower angle differs from zero by at most .020002 and is negative. Thus \(1-\cos(\mu\phi+\theta_0)\le1-\cos\phi+1-\cos(.020002)\). Between the pulse end and \(s_0\), the lower background magnitude is below .231. A lower bound for the integrated longitudinal component, including the stated .025 allowance, is
\[
 P_x\ge s_0-2(1.05)(1.18-\sin1.18)-1.85(1-\cos1.18)
     -.002-.2951(1-\cos .231)-s_0(1-\cos .020002)-.025>3.36.
\]
The elementary upper bound is \(P_x<s_0+.025\). Since \(1.04(1-\cos .34)\le d(u_1)\le1.04(1-\cos .34)+.0001\), the horizontal-normal coefficient \(d(u_1)-r\cos .34\) is between \(-.795\) and \(-.788\), allowing \(10^{-5}\) in the radial position. Equation (1) gives
\[
                    3.52<X_i-d'<5.32 .
\]
For the vertical integral, a lower bound is \(2(1.05)(1-\cos( .97\cdot1.18))/.97+1.78\sin(.97\cdot1.18)-.020002s_0-.025\). The sine added on the two soft ramp overheads is nonnegative before the background angle is included. An upper bound is \(2(1.05)(1-\cos1.18)+.002+1.85\sin1.18+.2951\sin .231+.025\). Adding \(-3.05+b'\) and the vertical contribution in (1) gives
\[
                         -.39<Z_i<.14 .                         \tag{2}
\]
The decimal inequalities here and below follow from the alternating sine/cosine series on \([0,1.25]\), with the next term retained as a bound.

## A point inside the genuine material cap disk

Denote the first rising, plateau and returning lobe length by \(m=2(1.25\cdot1.04/\cos\delta+.001)+1.90\), \(\tan\delta=.20\), and the bridge length by \(\ell=1.9\). In the right material pair use the bridge subinterval
\[
       S=.5+m+\lambda,\qquad .025\le\lambda\le1.875 .
\]
Write \(T_m,D_m,\eta_m\) for the true frame and slope after transport round the lobe. Its normal is \(-e_y\); \(T_m,D_m\) are horizontal. The exact R1019 holonomy bound gives \(\|T_m-e_x\|,\|D_m-e_z\|<1.8\,10^{-7}\), and the true slope obeys \(|\eta_m-.20|<.00004\) (also directly from R1030 at \(r=0\)). The true right-pair reflection \(J={\rm diag}(1,1,-1)\) changes \(T_m,D_m,\eta_m\) to \(JT_m,-JD_m,-\eta_m\). Set \(E'=-JD_m-\eta_m JT_m\). It has \(E'_y=0,\ -.201<E'_x<-.199,\ |E'_z-1|<10^{-6}\). The bridge surface is horizontal throughout, even though its coordinates are sheared.

The cap's physical horizontal position and its inward center's axial position are
\[
 X_b=d'+.5+\gamma_x(m)+\lambda T_{m,x}+(Z-2)E'_x,\quad
 Z_b=2+b'-\gamma_z(m)-\lambda T_{m,z}+(Z-2)E'_z,
\]
\[
 Y_b=B+p_*+\gamma_y(m)-r .
\]
By the exact two signed end relations, \(\gamma_x(m)=m-d'/2+\ell(1-T_{m,x})/2\in(2.66,2.71)\) and \(b'=2\gamma_z(m)+\ell T_{m,z}\). Choose \(Z=Z(\lambda)\) uniquely so that \(Z_b=Z_i\) using the displayed affine equation with \(E'_z>.999999\). Using (2) yields
\[
                     -.80<Z(\lambda)<-.19.
\]
The original **planar material** coordinates for this physical point are \(Z(\lambda)\) and \(X=S-(Z(\lambda)-2)\eta_m\). They lie in \(5.3<X<7.7,\ |Z|<.81\). This entire rectangle belongs to the actual nonconvex disk. To see this, the initial upper and lower signed angular graphs through their first 11.8 arclengths have ordinate magnitudes at least \(3.05-(B_0-A_0)\sin(.271)>2.73\): the only intervals having adverse sine are the three S turns of combined length less than 1.181. Before the tail the signed planar abscissas have absolute value exceeding 11.7 at the tail start (the S loss and slow original angle cost less than .08 there). From there through the convex outer returns and vertical end sides the same longitudinal ends stay beyond 11 in magnitude. The portions with the opposite sign of abscissa cannot approach this rectangle. Hence the rectangle lies inside the original closed Jordan section with distance \(>1.13+.004\) to its boundary, in fact \(>1.9\) for the relevant branches. The simple inward parallel through the actual depth \(d_L<1.134\) cannot cut it off. This last conclusion follows either by the R945 inward normal-coordinate foliation, or by continuously contracting the original domain through those nonintersecting parallels. No convexity of the disk is assumed.

At the smaller bridge parameter \(X_b-d'<.5+2.71+.025+.201(2.80)<3.80\). At the larger one \(X_b-d'>.5+2.66+1.874+.199(2.19)>5.46\). The two horizontal functions at the chosen \(Z(\lambda)\) are continuous. If the desired \(X_i\) lies between their endpoint values there is a matching abscissa. If it falls below the first, use that first endpoint. Together with the bound in (1), this gives a genuine material cap point with
\[
                        |X_b-X_i|<.30,\qquad Z_b=Z_i .         \tag{3}
\]
For example a deterministic material choice is the least parameter in the displayed closed interval minimizing \(|X_b-X_i|\). This defines the marked pair without interpolation between unrelated physical points.

## Strict overlap, numerical representation and scope

At \(\tau=1\), \(T_y=-\cos\chi\sin r\) on the lobe. Relative to the constant-azimuth value \(-\cos\delta\sin r\) the angle error is below \(10^{-6}\) by R1030. The rising clock and plateau differ by at most \(2^{-18}\) from their full-height clock. The total negative axial excursion at the end therefore satisfies
\[
 -\gamma_y(m)\ \ge\ 2(1.04)(1-\cos 1.25)+1.90\cos\delta\sin1.25-.001>3.18 .
\]
The original 3.20 upper bound persists. The radial data satisfy \(6.453<p_*<6.459,\ p(u_1)>.346,\ p(u_1)<.354\). The axial center separation has the sign
\[
 0<Y_b-Y_i=p_*+\gamma_y(m)-p(u_1)-r(1+\sin .34)<1.73 .
\]
Equations (1)–(3) exhibit two points of the same prescribed configuration, and
\[
 |C_{\rm cap}^{\rm in}-C_{\rm island}^{\rm out}|<
       \sqrt{1.73^2+.30^2}<1.76<1.806 .
\]
If the centers have separation \(<2r\) at radius \(r\), then increasing the same two radii to \(R\ge r\) increases their separation by at most \(2(R-r)\). Thus the failure persists for every larger radius with the same points and normals, in particular the physical requirement \(.03D_0\). An embedded closed surface admitting both signed tangent balls through radius \(.03D_0\) cannot have overlapping interiors of its genuine inside and outside balls. Modifying the free shoulders while preserving the two prescribed position/normal pairs cannot remove the overlap. This pinpoints a thickness obstruction independent of a Gram error. It does not assert that the numerical threshold alone excludes some different problem in which these retained poses are also allowed to change.

For the exact-sample \(1/1536\) cardinal cap the four basis weights only see interior bridge coefficients at every selected \(\lambda\): the .025 buffer is larger than two grid steps. Consequently the affine bridge and its vertical normal are reproduced *exactly*. For R1030's phase-anchored polynomial coefficient alternative, R1027 instead supplies position error \(<4\,10^{-7}\) and normal error \(<.00029\) relative to the ideal cap; both fit strictly inside the .046 center-distance reserve. Its material root is evaluated in the same already proved material interior.

One can verify explicitly how much of the .025 horizontal allowance the actual real Hermite **formula** on the island needs. Up to \(s_0\) the positive first-pulse increment starts after the short initial ramp and ends at \(A_0\); its old background angle varies through at most \(10^{-6}\) on \([.068,A_0]\), with first and second derivatives each smaller than \(10^{-5}\). No second pulse or late actuator contributes. On a true cell of length \(k\), with second derivative bound \(M\) for its complex velocity, subtract the tangent-line Taylor polynomial at its left end. Quintic two-jet Hermite interpolation is exact on linear functions. The remainder and its right endpoint value are bounded by \(Mk^2/2\); the right first derivative of the remainder is bounded by \(Mk\), and the two second derivatives by \(M\). Absolute values of the two normalized value basis functions and all normalized first/second endpoint derivative basis functions are at most one (use their clamped quintic forms). The only nonzero value/first-derivative discrepancies are at the right endpoint. Thus the velocity error is bounded by \(4Mk^2\). This bound also holds for complex vectors via the Euclidean triangle inequality.

On the two constant-rate interiors \(M<1.1,\ k<.026\), combined length \(<2.48\). On the four .001 soft cells split into 48, \(M<1900,\ k\le .001/48\), total length .004. On the long plateau the increment is a constant turn times the very slowly rotating background, \(M<.001,\ k<.045\). Integrating these estimates gives first-pulse position discrepancy \(<.008\). The old fixed angular guide up to \(s_0\) costs \(<.001\) using its R1005 shared velocity bound. This part precedes its late correction interval. The radial \(u_1\) precedes the endpoint correction window as well; R1011's local radial position error is below \(10^{-5}\), or use the same \(4Mk^2\) bound on the two .0001 ramps and the constant-rate interior with \(k<.008\) and its exact exponential sixth-derivative Hermite remainder \(k^6/(720\cdot64)\) there. At \(s_0,u_1\) the true angular/radial tangents are the interpolation data at the knots. These real-formula bounds use the actual normalized subcell lengths, including the first pulse's own 48 equal ramp subcells. They justify the allowances used above for the fixed-guide real Hermite representation with its prescribed exact scalar inputs.

An unexecuted float file supplies no independent certified values for the lens samples, the endpoint pose solver, the parameters \(\mu,h,d',b',p_*\), or the accumulated Hermite prefixes and their rounding. The analytic obstruction applies to the prescribed real input and is stable to perturbations: a total perturbation \(e_P+r e_n\) in the two center positions/normals of less than .046 preserves the violation at the same radius. For actual stored arrays one must establish that bound for those arrays or use the actual two evaluated center vectors. No Run126 job, mesh, exit or measured collision is inferred here. R1018 remains the independent hard material-distance obstruction for the older Run124 input.

Sources. R940 1cebe66cd9bec5f55dc782fa488d734d35bb8272; R945 9ac8a92d281f809d67d2c71c694a4fcf2c096716; R1018 b20d13f0c1d33f36ccfba7df2a17e727ad54515c; R1019 aedd4d43695db80b5d57c6d0c889887af141be8c; R1027 ce18010fe5d96d7283d8984820af521dd1027e33; R1030 48f60a273e43b11398116a31f69c37b54c100b08. Registered Run126 input 8ff9ab4a9658d37612e81452463ac502a2517a20, delivery bb6f7734e4d4d516c44e649a587bc78ab60a827a. ShortGapLens bc4ec991227f48d38cf79dd2325cb8b447f17b3c, fixed-guide moving increments 82b30b31801f5dc5365aa9b34f01b8bbb9d90f6b, complete shoulder atlas 7bfc52e2a1c747a1d6e7a31bc1620da15dc103b4, complete finite cap 62133c010deee39f66e16c8f1ac42b8c19e188f9.
