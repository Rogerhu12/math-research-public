# R843. A closed macro torus with an exact transverse metric, true endpoint control and angular-period identities

Use the translated double-core layout of R840 with \(S=1,\ H=.40,\ r=.145,\ \delta_0=.012,\ \eta=.005\). The upper and lower large sheets are precisely the R834 family and its translation. The two new nonrigid lips give a strongly \(C^2\)-continuous closed family in which the entire transverse Gram row \(g_{xx}\) equals its true initial value at every phase. Both transverse endpoint poses and all seam two-jets close. The construction also preserves each complete parallel length and the area of each transverse strip. These integral identities do not impose pointwise equality of the other two Gram entries.

## 1. One common physical transverse length

Use the notation \(z=\sin\beta,\ p=\cos\beta,\ e=\pm1,\ T=e u,\ N=-w\) of R840. The displacement from upper to lower rim in this meridian frame is \(D=(-eHz,Hp)\). For each lip put
\[
 v=(-eHz,Hp-2r),\qquad l(\beta)=|v|=\sqrt{H^2+4r^2-4Hr\cos\beta},\quad
 \theta=\arg v,\qquad
 \delta(\beta)=\delta_0+\frac{l(.60)-l(\beta)}2.
\]
Build the circular-straight-circular path of R840, with arcs of radius \(r\), middle straight length \(l(\beta)\), arc angles \(\theta\), \(\pi-\theta\), and entering and exiting straight pieces both of length \(\delta(\beta)\). In the present recipe there is no subtraction from \(D_N\). The endpoint displacement is exactly \(D\). Its initial nominal arclength is
\[
 L_{\rm nom}=2\delta_0+\pi r+l(.60),
\]
the same number for every director, side, angle and phase. Elementary bounds give \(.112<l(\beta)<.233,\ \delta_0\le\delta(\beta)<.073\). Since \(Hp-2r>.040\) and \(|Hz|<.227\), each arc angle is at least \(\arctan(.040/.227)>.17\). The five segment lengths all exceed \(2\eta=.010\).

Extend the straight end rays and smooth in nominal arclength with the even unit-mass polynomial kernel of R840 on \([-\eta,\eta]\). The **actual** length after smoothing is still a common number. At an arclength more than \(\eta\) from every internal join, the smoothed speed is one on a line and
\[
 c_r=\int_{-\eta}^{\eta}J(v)\cos(v/r)\,dv
\]
on a circular arc. The two arc lengths sum to \(\pi r\), and the three straight lengths sum to \(2\delta_0+l(.60)\). Each of the four join neighborhoods has length \(2\eta\). Two are straight-to-circle and two circle-to-straight. On each, the integral of the smoothed speed depends only on the radius, the kernel and the order of the two segment types; rotations, translations and reversal preserve this scalar. The neighborhoods do not overlap and see no other break. Removing their widths from the total straight and circular lengths removes a constant amount of each kind. This proves the asserted constancy without treating nominal arclength as actual arclength. At each point the speed stays positive because all tangent directions in its convolution window differ by less than \(2\eta/r<.07\).

To mark the four actual seam circles, choose \(\ell_0=.003,\ E=2\cdot10^{-6}\) and
\[
 b(l)= E (l/\ell_0)^3(1-l/\ell_0)^4\quad (0\le l\le\ell_0),\qquad
 b(l)=0\quad(l>\ell_0).
\]
Add \(b(l)N\) on the initial straight and \(-b(L_{\rm nom}-l)N\) on the final straight. The supports lie wholly inside the exact straight pieces of the convolved curve because \(\ell_0<\delta_0-\eta\). Both additions preserve position, tangent and second derivative at the actual rim and preserve three derivatives at their inner support ends. Their additional actual lengths are both the same constant \(\int_0^{\ell_0}(\sqrt{1+b'^2}-1)\,dl\). Denote the resulting common total length by \(L_*>0\).

The two modified straight subarcs remain embedded: in either support the along-straight coordinate has unit slope, and their displacement is at most \(E\) to the inside of the two parallel supporting lines. No other part of this meridian approaches these short strips. For clarity, on the top straight choose its local \(T,N\) coordinates. During the first turn up to a direction change of \(\pi/2\) the \(T\)-coordinate is nondecreasing, and it is at least \(\delta_0-\eta>\ell_0\) once the true turn influence starts. If the turning angle reaches \(\pi/2\), its \(N\)-height there is at least \(r-2\eta>E\), and thereafter \(N\)-height is nondecreasing. If the first arc has angle less than \(\pi/2\), its following straight also has nondecreasing \(T\)-coordinate until the turning angle reaches \(\pi/2\). At that later time the unperturbed \(N\)-height is at least \(r\), since the two arcs up to this angle contribute \(r(1-\cos(\pi/2))\), and the middle straight contributes nonnegative height. The smoothing displaces positions by at most \(\eta\). Applying the same argument in reverse treats the final bump. Between the endpoint straight pieces the curve has monotone transverse height, strictly increasing except on pure end tangent lines. The inner and outer lips are separated by their along-\(u\) coordinates, using \(2-1-2H\sin(.60)-2r-2(.073+.005)>0\). The two markers stay between the parallel supporting lines, with possible equality only on the straight support portions. Small collinear continuations on these portions extend away from the appropriate core edge, so do not overlap the core. The bounds on positive horizontal radius and separation of different meridional planes from R840 still apply with \(\delta<.073\). These verifications give a genuine closed embedded torus.

For a physical lip point let \(\sigma(l)=\int_0^l |C'_{\rm marked}|\,d\xi\). Its inverse exists and varies \(C^2\) with the director and phase since the speed is positive. Use the same normalized material clock \(\sigma=t+(L_*-1)A(t)\) on both lips, with \(A\) from R840. The clock derivative at each endpoint is one, its second derivative is zero; the actual arclength inverse also has those endpoint jets. Thus all seam two-jets match the true upper and lower cores. With the lower-to-upper orientation reversed where needed,
\[
 g_{xx}(x,\psi,\alpha)=
 \begin{cases}1&\text{on the cores},\\[2pt]
 (1+(L_*-1)A'(t))^2&\text{on either lip}.
 \end{cases}                                                             \tag{1}
\]
This is pointwise equality to the actual initial metric, obtained after one material-freezing choice. In particular the width at the true moving upper and lower peaks has not been inferred from a time-dependent prescribed metric.

## 2. Whole geometry and the location of the new markers

For a common centered ball, enlarge R840's translated bound by using \(\delta<.073\). Every meridional point including both marks lies within radius at most
\[
 \sqrt{2.073^2+.145^2+.20^2+.40(2.073)\sin(.60)}
     +.145+.005+2E+\pi m_P <2.35 .
\]
Here \(m_P<1.01\cdot10^{-6}\) in the normalization \(S=1\). Both modified straight pieces stay on or below the initial upper supporting ray inside their true meridian plane. All intervening circular, straight and smoothed portions have the same property. R840's distance-to-every-final-ray proof therefore gives a real grip-fixed whole-image Hausdorff bound greater than \(.9587S\), including all new lip points. The open grip has diameter at least \(S\). As \(D_0<4.70S\), their ratios exceed \(.2039\) and \(.2127\) respectively.

The inner ends of the new mark supports are \(C^3\) since the polynomial has a fourth-order zero there. At the four actual rims it has a third-order zero with nonzero third derivative. Its direction \(N\), projected on the physical core normal, has nonzero magnitude by R840's formula \((s\lambda p-d\beta')/(W\ell)\). Inverting actual arclength cannot remove this normal jump, since at the rim the first derivative is one, the second vanishes and the third tangential contribution is annihilated by the surface normal. The graph-over-tangent-plane test of R840 now applies at the true four rim locations. The rest of the closed image is \(C^3\). Distinct rim lengths distinguish inner and outer; reflected and translated copies of the same-length rim obey the R834 curve marker obstruction at distinct phases. Thus the whole-surface distance modulo all of \(E(3)\) is strictly positive for every fixed distinct phase pair. The closed-body reach threshold is still an independent requirement.

## 3. All parallel lengths and all strip areas

In a lip the exact world formula can be written
\[
 F=P+R(x,\beta)e_r(\tau)+Z(x,\beta)e_z.
\]
The cap choice \(e\), the common clock, and fixed vertical constants are included in \(R,Z\). On a core one has the same form. Let \((\dot P_r,\dot P_\phi,\dot P_z)\) be the components of \(P_\psi\) in the rotating cylindrical frame. They depend only on \(\beta,\beta_\tau\), since \(P_\psi=h u+dN_{\rm sphere}\). Thus
\[
 F_x=R_xe_r+Z_xe_z,\quad
 F_\psi=(\dot P_r+R_\beta\beta_\psi)e_r+
        (\dot P_\phi+R\tau_\psi)e_\phi+
        (\dot P_z+Z_\beta\beta_\psi)e_z .
\]
At any fixed \(x\), the norms \(|F_\psi|\) and \(|F_x\times F_\psi|\), expressed as functions of physical longitude, depend only on the local \(\beta,\beta_\tau\) and the common constants. Multiplying them by \(d\psi/d\tau=\ell/\lambda\) preserves that property. Each integral over a turn is a background contribution plus three translated single-packet increments per half turn. Consequently
\[
 \int_{S^1}|F_\psi|\,d\psi,\qquad \int_{S^1}|F_x\times F_\psi|\,d\psi
\]
are independent of phase for **each** \(x\). In particular every complete material strip bounded by two \(x\)-circles has exactly its original surface area.

The first invariant supplies an exactly periodic auxiliary reparametrization for each \(x,\alpha\). Define \(I_\alpha(x,\psi)=\int_0^\psi |F_{\alpha,\psi}(x,v)|\,dv\) on the angular cover and solve \(I_\alpha(x,\Phi)=I_0(x,\eta)\). Strict positivity yields a unique increasing lift fixing zero. Equal total lengths give \(\Phi(\eta+2\pi)=\Phi(\eta)+2\pi\). The auxiliary field \(\widehat F(x,\eta)=F_\alpha(x,\Phi)\) has exactly its target angular Gram entry. Writing \(E,F_c,G\) for the original Gram entries evaluated at \((x,\Phi)\), its other entries are
\[
 \widehat g_{xx}=E+2F_c\Phi_x+G\Phi_x^2,\qquad
 \widehat g_{x\eta}=(F_c+G\Phi_x)\Phi_\eta .
\]
This explicitly records the cost of adopting that additional material change. On the exact cores the map is the identity. At the two sides of a rim, \(F_{\psi},F_{x\psi}\) match; the derivative \(F_{xx\psi}\) there is the tangential derivative of the common rim value \(F_{xx}\), zero in the material coordinates of this construction. The one-sided first and second \(x\)-derivatives of the speed integrals therefore agree with those on the core. In particular the auxiliary angular map has the matching two-jet there. The two exact entries obtained using different parametrizations are not claimed at once.

## 4. Genuine three-dimensional correction with exact chord and transverse row

There is also an open set of nonplanar corrections of (1) with both true rim poses fixed. Work in actual physical lip arclength \(v\in[0,L_*]\) before applying the common clock. Write \(T=C_v\). It is unit and its actual complete integral is the fixed world displacement \(-H e_z\). Choose a fixed nonnegative \(C^\infty\) weight \(a(v)\), zero near each endpoint, positive elsewhere except in those small end neighborhoods. Take end neighborhoods shorter than the first straight reserve. For each parameter, the tangent directions on the two turns include noncollinear directions in the interior of \(\{a>0\}\). This uses the positive turn radii, the total direction change of \(\pi\), and the smoothing angle bound. Consequently
\[
 M=\int a(v)(I-TT^\top)\,dv
\]
is positive definite: a vector in its kernel would have to be parallel to all these directions. The closure of the phase/angle parameter domain is compact and the tangents depend continuously upon it, so \(\mu=\inf\lambda_{\min}(M)>0\). The definition is a concrete one-dimensional matrix integral of the actual field; it does not assume an unmeasured inverse at a singular endpoint.

For any \(C^2\) or smoother ambient word \(U(v,\psi,\alpha)\) supported away from the ends, project it to \(T^\perp\) pointwise. Set \(\Pi=I-TT^\top\) and
\[
 T_{U,c}={T+\Pi U+a(v)\Pi c\over |T+\Pi U+a(v)\Pi c|},\qquad
 {\cal R}(U,c)=\int_0^{L_*}T_{U,c}\,dv+H e_z.
\]
The numerator has length at least one. At \((0,0)\), \({\cal R}=0\) and \(\partial_c{\cal R}=M\). For a quantified uniform domain one may choose \(r>0\) and \(\varepsilon>0\) so that
\[
 4L_*\|a\|_\infty(\varepsilon+\|a\|_\infty r)\le\mu/2,\qquad
             L_*\varepsilon\le \mu r/2 .
\]
Indeed the derivative of \(x/|x|\) changes by at most four times the size of a perturbation along these tangent affine lines, where \(|x|\ge1\). The map \(c\mapsto c-M^{-1}{\cal R}(U,c)\) then sends the closed \(r\)-ball into itself and contracts by at most \(1/2\). This gives a unique small \(c(\psi,\alpha)\) for every \(\|U\|_\infty\le\varepsilon\), consistently and periodically, with the regularity of the data by differentiation of the nonsingular root. Integrating \(T_{U,c}\) from the actual upper boundary now gives an actual spatially three-dimensional lip, precise unit-speed metric and the exact lower endpoint. Since the tangent is unchanged near both ends and the total displacement agrees, the entire two end neighborhoods agree with the baseline field. Fourth-order seam conditions, fixed grip and rigid rim markers are therefore preserved. Sufficiently small \(C^1\) perturbations of this compact embedded family remain embeddings; the explicit whole-image Hausdorff and diameter estimates can instead be charged directly by the supremum of displacement. This establishes finite, independently variable out-of-meridian directions with actual endpoint closure rather than a formal zero angular average.

## 5. R811 applied to the actual finite lip and its independent exit

The two-Gram elimination is the same radial-gauge mechanism as the earlier R811. Here it has a different concrete input: one fixed Cartesian reference lip of exact common physical arclength, with a known nonzero true solution at initial phase and both independently specified moving rims. Start from the same true upper boundary of one lip, using normalized physical arclength \(v\). Let \(f(v,\psi)=\langle F_{0,v},F_{0,\psi}\rangle\) be the desired mixed row of a single fixed initial material, with the actual upper rim return. Set
\[
 F_v=T,\quad W=F_\psi-(F_\psi\cdot T)T,\quad
 B=W/|W|,\quad N=T\times B,\qquad T_v={f_v\over |W|}B+kN .             \tag{2}
\]
Here \(k\) is genuine real angular normal-curvature control. In an actual periodic differentiable solution with \(|W|>0\), entering with unit \(T\) preserves unit length, equivalently by integration on the unit sphere. In that gauge
\[
 \partial_v(F_\psi\cdot T)=T_\psi\cdot T+F_\psi\cdot T_v=f_v.
\]
The true upper data have the prescribed initial mixed value: \(\langle e u,P_\psi+a u_\psi\rangle=e h\). Thus the transverse and mixed Gram entries in (2) both agree everywhere, on the same parametrization. The remaining pointwise Gram residual is \(|F_\psi|^2-|F_{0,\psi}|^2\); the real lower position, tangent and two-jet, and the whole-body geometry, must also be attained by the same control. Conversely every such immersion with those first two entries satisfies (2) for its actual \(k=F_{vv}\cdot N\). At \(\alpha=0\) the known finite lip is a solution with that control. Its \(|W|\) has a uniform positive lower bound by the preceding closed-embedding proof and compactness. For either orientation the lower moment target is exactly \(-.40 e_z\), the exit tangent is \(-e u\), and the exit has vanishing second derivative in physical arclength. For other phases (2) is a genuine angular PDE, and continuation through the bounded lip into its independent real lower trace is not furnished by the scalar determinant of \(M\) in the first representation. The proofs here refer to the continuous convolution, spherical arclength inverse and primitive themselves. As in Run77, a discretized Hermite primitive or inverse together with sampled continuous-formula jets is an evaluation of that one underlying model; finite nodal coordinates are not thereby a separate exact two-jet field. No all-three-Gram closed certificate follows here.
