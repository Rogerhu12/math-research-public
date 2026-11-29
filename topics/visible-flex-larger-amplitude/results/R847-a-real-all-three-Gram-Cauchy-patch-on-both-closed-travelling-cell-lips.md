# R847. A real all-three-Gram Cauchy patch on both closed travelling-cell lips

Normalize the R834 ruled core by \(S=1\). Keep the two real cores \(P+s u+.20e_z\) and \(P+s u-.20e_z\), with the original \(d=10^{-7}\), \(h\), spherical speed \(\lambda\), material angle \(\psi\), two smaller markers and broad moving packet. The upper-to-lower chord of each joining lip is \(-H e_z\), \(H=.40\). This note gives a new background lip, a concrete obstruction for the previous planar class, and a finite three-dimensional construction on the actual closed torus. On each broad crest the latter attains all three target metric entries for the *entire* physical lip. On every compact interior transverse subinterval it can be made to attain all three on a strip of positive angular width as well. The full remaining cell is still a boundary value problem.

## 1. A thickness-dependent two-line obstruction

Write \(p_i=\cos\beta_i,\ z_i=\sin\beta_i\), with \(i=B,*\) denoting the background \(\beta_B=.10\) and broad crest \(\beta_*=.60\). Consider a lip of the planar form
\[
 F=P+R(l,\beta)e_r(\tau)+Z(l,\beta)e_z,\qquad |F_l|=1,\qquad R>0 .
\]
Vertical constants can be included in \(Z\). The two real rim tangents in the upper-to-lower traversal are \(e u\) and \(-e u\), where \(e=+1\) outside and \(-1\) inside. At both angular ordinates \(\beta_\psi=0,\ \tau_\psi=\lambda/p_i\), and \(P'=hu+d w\), with \(w=-z_i e_r+p_i e_z\). In particular
\[
 G_i=|F_\psi|^2=m_P^2+(\lambda R_i/p_i)^2,\qquad m_P^2=h^2+d^2 .
\]
Exact static equality forces \(R_*=kR_B,\ k=p_*/p_B<.830\). The end values of \(Z_{*,l}\) have opposite sign. At a zero \(l_0\) inside the lip one has \(|R_{*,l}|=1\), whereas \(|kR_{B,l}|\le k\). This rules out the exact static solution in this class, including arbitrary nonlinear dependence on latitude and actual nonzero skew. A longitudinal shear with an independent odd angular derivative is outside the hypothesis.

Here is a finite lower bound with explicit physical hypotheses. Assume \(R_i\in[.4,2.7]\), the complete closed field at the crest has reach at least .03 times its initial diameter, and \(D_0\ge3.2\). For the original cores the latter follows from opposite half-period copies of the upper outer background direction, using \(p_B>.995-10^{-5}\) and \(|P|\le\pi m_P\). In the crest meridian the unit surface normal has absolute component in the plane-curve normal direction at least
\[
 { \lambda R_*/p_*\over\sqrt{m_P^2+(\lambda R_*/p_*)^2}}>.999 .
\]
Normal curvature is bounded by reciprocal reach. Thus the actual curvature of the unit crest plane curve is below 11, with no derivative hypothesis on its Gram error. From either endpoint the tangent makes angle at least .60 with the horizontal direction at \(l_0\), so both halves contain an interval of length \(.50/11\) adjoining \(l_0\). On their union, for the fixed sign of \(R_{*,l}(l_0)\), the signed derivative of \(R_*\) is at least \(\cos(11|l-l_0|)\). Integrating both sides of \(l_0\) gives
\[
 \|R_*-kR_B\|_\infty\ \ge\ {\sin(.50)-k(.50)\over11}>.0058 .
\]
If the actual static angular relative error is \(\epsilon= \sup|G_*/G_B-1|<.1\), then
\[
 |R_*-kR_B|\le {\epsilon\,[k^2R_B^2+(p_*m_P/\lambda)^2]\over R_*+kR_B}
 \le\epsilon\left(kR_B+{(p_*m_P/\lambda)^2\over kR_B}\right)<2.25\epsilon .
\]
Consequently \(\epsilon>.0025\). If a full travelling family of this type met a true-initial tolerance \(10^{-6}\), R844 would require its static discrepancy to be at most \(10^{-6}/(1-10^{-6})\), contradicting the estimate. A curvature bound for a general material curve does not follow from reach alone. The explicit normal projection at the symmetric planar crest is essential here.

## 2. A real common-length lip with positive interior turning and prescribed endpoints

Take \(L=.72,\ r=.145,\ \eta=.001,\ \delta=.025,\ \gamma=.0005\). For each latitude \(\beta\) and each side let \(u=p e_r+z e_z,\ w=-z e_r+p e_z\). In the meridian plane use the orthonormal frame \((e u,-w)\). The upper-to-lower chord in that frame is \(D=(-eHz,Hp)\). Our unit tangent will be
\[
 T=e u\cos\theta-w\sin\theta,\qquad 0\le\theta\le\pi .
\]
Construct the inverse arclength density
\[
 p_e(\theta,\beta)={dl\over d\theta}=r+{\eta\over\sqrt{\theta(\pi-\theta)}}+
 M\sum_{j=1}^3 a_j J_{s_j}(\theta),\qquad M=L-\pi r-\pi\eta .
 \tag{1}
\]
Here \(J_s(\theta)\) is the probability density on \([0,\pi]\) proportional to \(\sin^2\theta\,\exp(-((\theta-s)/\gamma)^2)\). Set \(d_1=\int_0^\pi\sin\theta/\sqrt{\theta(\pi-\theta)}\,d\theta\), \(t=(D_x,D_y-2r-\eta d_1)/M\), and
\[
 s_1=\delta,\qquad s_2=\pi-\delta,\qquad s_3=\arccos(t_x).
\]
The positive barycentric coordinates \(a_j\) of \(t\) are taken with respect to the three actual moment vectors \(v_j=\int J_{s_j}(\cos\theta,\sin\theta)\,d\theta\). The following bounds verify this choice for *every* parameter, without a small-amplitude limit.

One has \(.261<M<.262,\ 0<d_1\le\pi,\ |t_x|<.867,\ .14<t_y<.42,\ |t|<.90\). For the last bound, \(Hp-2r-\eta d_1>0\), and \(\sqrt{H^2+4r^2-4Hr\cos(.60)}<.233\). The integrals defining \(J_s\) have normalization at least \(.74\gamma\sin^2s\), by restriction to \(|\theta-s|\le\gamma/2\). Setting \(x=(\theta-s)/\gamma\), the ratio \(\sin\theta/\sin s\) is at most \(1+.021|x|\). The elementary integrals against \(e^{-x^2}\) give \(\|J_s\|_\infty<3000\) and \(\int|\theta-s|J_s\,d\theta<.001\). Each true vertex therefore differs from its unit semicircle center by less than .001. The lower edge has height below .027. Before perturbation the upper vertex at abscissa \(t_x\) is above \(t_y\) by at least \((1-|t|^2)/(1+.42)>.13\). Its two adjacent edges have slopes in magnitude below 8 after perturbation, since their horizontal extents exceed \(\cos(.025)-.867-.002>.13\). The upper edge above the exact abscissa \(t_x\) stays more than .12 above the target. These strict inequalities put \(t\) inside the true triangle. The barycentric formulas are smooth and real analytic in \(\beta\).

The zeroth, cosine and sine moments of (1) are now exactly \(L,D_x,D_y\). Integrating the unit tangent gives the actual upper-to-lower displacement \(-He_z\), every side and every angle. The curvature \(\kappa=\theta_l=1/p_e\) is positive on \(0<l<L\) and at most \(1/r\). At either end it vanishes. Writing \(y=\sqrt\theta\) near the upper end, \(dl/dy=2\eta/\sqrt{\pi-y^2}+2ry+O(y^5)\), with the latitude dependence first occurring in the \(O(y^5)\) term. The inverse is analytic in \(l\) there, \(\theta(l)=\pi l^2/(4\eta^2)+O(l^3)\). The same statement in \(L-l,\pi-\theta\) holds at the lower end. Thus the radial first and second jets agree with the true straight rulings and the third normal derivative has a nonzero jump there. In particular the end markers here are the actual four rim curves, not the support edges of a modifying word.

For the uncorrected field formula \(F=P+(a+eX)u-Yw+.20e_z\), \(a=2,1\), \((X,Y)=\int_0^\theta p_e(v)(\cos v,\sin v)\,dv\), gives the whole lip. The height coordinate \(Y\) increases from zero to \(Hp\). The transverse arc is simple and stays between the two translated core planes in each source meridian. The outer arc has \(X\ge-Hz\), and the inner arc \(X\ge0\), by the single sign change of \(\cos\theta\). Their along-\(u\) intervals are disjoint. For either side
\[
 X\le r+(M+\pi\eta+D_x)/2 ,
\]
since the nonnegative extra density of mass \(L-\pi r\) has cosine moment \(D_x\). In particular all azimuthal radii \(R=(a+eX)p+Yz\) exceed .4. Distinct source meridians cannot meet on these positive radii, including the true skew primitive. For a fixed possible horizontal intersection \(y\), one must have \(e_\phi(\tau)\cdot(y-P_{xy}(\tau))=0\) and \((y-P_{xy})\cdot e_r>.4\). Since \(|P|\le\pi m_P\), all such roots lie within \(2\pi m_P/.39\) of the longitude of \(y\); throughout this interval the derivative of the scalar equation is strictly negative, using \(|P_\tau|\le 1.43m_P/.825\). Each full body is embedded and the planar baseline is strongly \(C^2\).

For \(A=a+eX\), the squared centered norm before adding \(P\) is \(A^2+Y^2+.04+.4(Az-Yp)\), and \(Y(Y-Hp)\le0\). On the outer lip \(A+.2z\le 2+r+(L-\pi r)/2<2.278\), on the inner lip \(A+.2z\le1.114\). The cores satisfy the same radius bound. Hence \(D_0<4.58\) including \(P\). Every lip point lies on or below the upper ray in its source meridian. R840's full final-image ray estimate applies unchanged to this baseline, giving held Hausdorff distance above .9587 and an open fixed grip of diameter at least one. The seam third derivative is in the meridian direction \(-w\), with nonzero projection on the real core normal as in R843. Away from the four rims the field has at least three continuous derivatives. Their two unequal lengths and the R834 noncongruence of the actual rim curves distinguish complete images at distinct phases, including reflections. These statements do not yet bound the reach of this complete torus.

## 3. All three real rows along a whole crest and a genuine closed field realizing them

For the previous planar field put \(T_i=F_{i,l}\), \(n_i=\partial_\theta T_i\), \(b_i=e_\phi(\tau_i)\). The actual pure-background metric is
\[
 G_B=\begin{pmatrix}1&f\\ f&g\end{pmatrix},\quad
 f=T_B\cdot P'_B,\quad g=m_P^2+(\lambda R_B/p_B)^2,\quad w_B=\sqrt{g-f^2} .
\]
In particular \(f_l=\kappa_B n_B\cdot P'_B\). At a crest use the real unit planar curve and prescribe its transverse velocity by
\[
 j=f_l/\kappa_*,\qquad
 V=fT_*+j n_*+\sqrt{g-f^2-j^2}\,b_* .                                  \tag{2}
\]
There is no singular division on the open lip. We verify bounds and endpoint extensions explicitly. Write \(t_0=\min(l,L-l)\), \(s=\min(\theta,\pi-\theta)\). From (1), \(p_e\le C+\eta\sqrt{2/\pi}/\sqrt{s}\) with \(C=800\) and \(p_e\ge r\). Integrating from the nearer angular endpoint gives \(t_0\le Cs+2\eta\sqrt{2/\pi}\sqrt{s}\). From both ends one also has \(t_0\ge 2\eta\sqrt{s/\pi}\) and consequently \(p_e\ge A=2\eta^2/(\pi t_0)\). Either \(Cs\ge t_0/2\) or \(2\eta\sqrt{2/\pi}\sqrt{s}\ge t_0/2\); these imply \(p_e\le C+\max(\sqrt{2CA},4A)\). Comparing any two angles at the same \(l\) yields
\[
 {\kappa_B\over\kappa_*}={p_{e,*}\over p_{e,B}}<
 C/r+\sqrt{2C/r}+4<5700.
\]
Thus \(|j|<.0058\), whereas \(w_B\ge\lambda R_B/p_B>.33\). At the ends the inverse expansions in Section 2 yield \(\theta_*-\theta_B=O(t_0^7)\) when measured from the corresponding end angle, and \(\kappa_B/\kappa_*=1+O(t_0^5)\). The ratios extend analytically. In particular the root in (2) stays strictly positive everywhere.

Equation (2) gives \(|V|^2=g,\ T_*\cdot V=f,\ T_*\cdot V_l=0\). The last identity follows by differentiating the second and using \(T_{*,l}\cdot V=\kappa_*j=f_l\). At each rim it also gives the actual angular derivative of that rim. For the detailed matching, the two components of \(P'_i\) in \((T_i,n_i)\) are \(e h\cos\theta_i-d\sin\theta_i\) and \(-e h\sin\theta_i-d\cos\theta_i\), independent of latitude at common \(\theta_i\). In the baseline \(V_i^{\,0}=F_{i,\psi}=P'_i+(\lambda R_i/p_i)b_i\). Near the upper end \(R_i/p_i=a+eX_i+Y_i\tan\beta_i\). The \(X_i\) agree to order at least six, and \(Y_i=O(l^3)\). The lower version follows by integrating backwards from the true translated endpoint, whose horizontal radius is the same. Therefore
\[
 V-V_*^{\,0}=O(t_0^3),\qquad V_l-(T_*)_\psi^{\,0}=O(t_0^2)
 \tag{3}
\]
including the actual upper and lower angular jets. In particular \(\int_0^L [V_l-(T_*)_\psi^{\,0}]\,dl=0\).

This angular derivative is attainable on one actual unit-speed field, with both exact real endpoints. We give the construction to distinguish it from formal data on one line. In the first static cell let \(\xi=\psi-\psi_c\) and \(\Delta(l)=V_l-(T_*)_\psi^{\,0}\). This is orthogonal to \(T_*\). For a real scalar \(s\) use the R843 normalization
\[
 \widetilde T={T^0+\Pi(s\Delta)+a(l)\Pi c\over
 |T^0+\Pi(s\Delta)+a(l)\Pi c|},\qquad \Pi=I-T^0(T^0)^\top .
\]
Here \(\Delta\) may be expressed in the center's fixed world basis on this one cell. Take \(a\) smooth, nonnegative, compactly supported in the interior and positive on an interval with two noncollinear tangents. The \(3\)-vector \(c\) is chosen to give \(\int\widetilde T\,dl=-H e_z\). The derivative in \(c\) at zero is \(\int a\Pi\,dl>0\) as a matrix; continuity gives the smooth root uniformly near \(\xi=s=0\). At the crest its \(s\)-derivative vanishes since \(\int\Delta=0\). Integrating from the actual upper rim gives a spatial map \(Y(l,\xi,s)\). It equals the original at \(s=0\), and \(Y_s(l,0,0)=V(l)-V_*^{\,0}(l)\) by (3). Take \(F^c(l,\xi)=Y(l,\xi,b(\xi))\), with \(b(0)=0,b'(0)=1\). This realizes the entire velocity (2) with the entire original spatial crest unchanged. The word (3) has second-order vanishing at both transverse ends, so it leaves the unit tangent and its first \(l\)-derivative there unchanged at *every* angle. The full displacement always closes. The assembled torus has its genuine two-jet at all four seams.

The function \(b\) can be smooth, supported arbitrarily near zero, with \(-\sigma\le b'\le1\) for any prescribed \(\sigma>0\) and \(\|b\|_\infty\) arbitrarily small. For instance integrate an even positive narrow central bump of height one and two broader negative side bumps with equal half-line integrals and heights below \(\sigma\). For sufficiently small \(\sigma\) and then small supports, the resulting fields are embeddings. Here are details since small displacement alone does not ensure immersion. In the correction zone the two derivative columns approach uniformly the baseline transverse column and the angular column
\[
 (1-b')V_*^{\,0}+b' V ,
\]
evaluated at the same \(l\) and center meridian, with errors tending to zero with the support width. This follows by differentiating \(Y\) as a smooth function of the *independent* variables \(\xi,s\) before composition; only \(b'\), not \(b''\), occurs in the first derivatives. For \(0\le b'\le1\) the projected oriented area on the original tangent plane is strictly positive uniformly. Indeed in the \((n_*,b_*)\) components the second component of both vectors exceeds .32 and the first components have magnitudes below .0058. Their dot product is positive, as are the squared lengths, so the same property holds for every indicated convex combination and for \(-\sigma\le b'\le0\) by compactness. Orthogonal projection onto the embedded original torus is defined for sufficiently small position error. Its composition with the new field is an orientation-preserving local diffeomorphism of the closed torus. It is homotopic to the identity by projecting the straight position homotopy in that same tube; a covering of degree one is injective. This proves embedding for every phase, without invoking the desired .03-diameter reach.

Transport the same static correction by the actual R844 screw/translation rule on both copies of the moving cell, and do this on both lips. The grip remains unchanged. The position errors can be arbitrarily small, preserving the strict held and grip ratios relative to the actual new diameter. The third normal rim jump remains nonzero: the new transverse tangent perturbation is \(b(\xi)O(t_0^2)\) near the rims, the end moment correction is supported away from them, and the true common surface normal at the rim is unchanged. Shrinking \(\|b\|_\infty\) makes the perturbation of the third normal jet uniformly small even if some interior second angular derivatives are large. No new failure of \(C^3\) occurs elsewhere. Thus the full closed image still has the R834 rim distinction. This field pays the initially specified \(G_B\) on every crest meridian, on the entire background and on both real rims, and the exact \(g_{ll}=1\) everywhere; the other two rows off these sets still require work.

## 4. Noncharacteristic all-angle Gauss--Codazzi development and actual attachment

On the open crest define \(E_1=T_*,\ E_2=(V-fT_*)/w_B,\ \nu=E_1\times E_2\). Set
\[
 A=T_{*,l}\cdot\nu,\qquad B=V_l\cdot\nu .
\]
They are real analytic on the full open lip by (1),(2) and analytic inversion. One has \(|A|=\kappa_*\sqrt{1-j^2/w_B^2}>0\), including on portions where the background changes Gaussian curvature sign. The actual intrinsic connection along this Cauchy curve matches the chosen frame: \(\langle (E_1)_l,E_2\rangle=f_l/w_B\), which follows from \(T_{*,l}\cdot V=f_l\). Together with \(T_*\cdot V_l=0\) and \(\partial_l|V|^2=g_l\), these are exactly the tangential parts of the two \(l\)-direction Gauss formulas for the prescribed metric.

Let \(\Gamma\) and \(K\) be the connection and curvature of the fixed analytic \(G_B(l)\). Give the symmetric second tensor entries the names \(b_{11}=A,b_{12}=B,b_{22}=C\) with indices \(1=l,2=\xi\). The actual Gauss equation determines
\[
 C=(B^2+K\det G_B)/A .
\]
The two Codazzi equations \(\nabla_2 b_{11}=\nabla_1 b_{21}\), \(\nabla_2 b_{12}=\nabla_1 b_{22}\) solve respectively for \(A_\xi,B_\xi\) in terms of \(l,A,B,A_l,B_l\). They have leading derivatives \(B_l,C_l\), with the remaining terms linear in the three tensor entries and analytic in \(l\). Substitution for \(C\) gives analytic noncharacteristic Cauchy equations where \(A\ne0\). The Cauchy--Kowalevski theorem provides the analytic solution about each interior point with the above crest trace. Uniqueness glues the germs, so every compact interior transverse subinterval has a common positive angular width. Integrating the flat Gauss--Weingarten connection and then the closed spatial differential gives an actual three-dimensional immersion there. Its position and first frame are initialized with the real crest at one point; the verified tangential relations and \(A,B\) force the entire real crest and \(V\) by uniqueness of the frame ODE. This local world immersion has *all three* entries exactly \(G_B\) on the same finite-latitude crest input, not just first-order vanishing of the two residuals.

The exact patch on a prescribed compact \(I\Subset(0,L)\) can be incorporated in a genuine closed field with the exact transverse row, the preceding whole crest, and both exact real rims. Choose a larger compact collar of \(I\) inside the analytic development, leaving true intervals on both ends. On the larger collar interpolate the old and developed *unit tangents* by a transverse cutoff equal to one on a neighborhood of \(I\), normalizing the result. Apply an angular cutoff equal to one near zero and zero before the development ends. The two tangent fields agree through first order in \(\xi\) at zero because their spatial values and angular derivatives there are identical for *all* \(l\). The resulting interpolation and the analogous cutoff target position at one entrance \(l_a<\inf I\) in the region of full transverse cutoff therefore differ from the old values by \(O(\xi^2)\), with first angular derivative \(O(|\xi|)\). Use two independent projected three-vector moment corrections supported respectively strictly before \(l_a\) in the unchanged old segment, and strictly after \(I\) in the other unchanged end segment. Each has positive definite derivative \(\int a\Pi\), since the original crest curvature is strictly positive on *every* interior subinterval. The first imposes the full interpolated spatial entrance position; the second imposes the actual lower-end displacement. The implicit corrections and their first angular derivatives vanish at the crest, and vanish where the angular cutoff is zero. On the inner angular plateau the integrated field agrees *exactly* with the developed field from its matched entrance through \(I\). Narrowing the angular support makes this additional modification arbitrarily small in \(C^1\) (choose cutoffs with derivative proportional to inverse width). Thus the genuine embedding, seam data, compact grip and finite image margins of Section 3 persist. The material clock on the lips may be the R843 common clock with total physical length \(L\), derivative one and second derivative zero at each end. The same whole static choice is transported at all phases.

This proves exact static two-row matching on a real positive-width strip on both lips, with both independent ends separately attached, and on each entire crest. The construction does not give a lower width encompassing the full broad packet. The Cauchy formulation becomes characteristic at the transverse rims, where \(A=0\); attachment away from the matched strip only corrects ordinary spatial moments and the transverse metric. The transverse curvature bound \(1/.145\) for the planar input also does not bound the other normal curvatures or off-diagonal normal chords of the complete modified family. Full static matching through the remaining angular cell and the required global reach remain open.
