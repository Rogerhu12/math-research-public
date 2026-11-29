# R891. End-chord shooting and a whole-class obstruction for vertically ruled caps

Keep the original R885 material sphere, fixed metric and complete prescribed periodic middle. A new single-frequency shooting word pays the actual two core endpoints, the four true long-end lip chords, the R887 whole-disk support bounds, and the two-disk radius-.22 tests, simultaneously at every phase from the real initial sphere. The two straight guards furnish four *other* marked endpoints. At the terminal phase their necessary shoulder lengths contradict every cap with constant spatial image of the original material \(z\)-direction, regardless of shape, frame, directrix, curvature or translation. This excludes that entire cap class, including at the relative metric tolerance \(10^{-6}\). The rectifying branches of computation 101 have a free ruling slope and are not covered by this class conclusion.

## Same two disks, coupled true endpoint projection and height

Use the notation of R885 and R889. The core has length \(E=4.9\), upper and lower centers \(b_t+I_t(v)\pm Ze_z\), \(Z=.95,\ B=.75\), endpoint chord \(Q_t=I_t(E)\) and horizontal midpoint \(M_t=Q_0-Q_t/2\). The true planar domain \(\Omega_L\) includes the entire real lip, \(L=.4\pi/2+10^{-6}\). Write \(d=d(L),\ p=p(L)\), so \(.399997<d,p<.400003\); define \(h=Z-d\). In its original Cartesian plane use \((X,Z')=(x,z)-M_0\). Let \(D=Q_{0,x}/2\), \(q_z=Q_{0,z}\), \(\theta_t=\arg Q_t\). The material \(z\)-axis is fixed. Choose
\[
 \delta_t=\theta_t-\arcsin(q_z/|Q_t|),\qquad
 b=(-\sin\delta_t,0,\cos\delta_t),\qquad e=(\cos\delta_t,0,\sin\delta_t).
\]
Thus \(Q_t\cdot b=q_z\); its projection onto \(e\) is \(\sqrt{|Q_t|^2-q_z^2}\). In expressions with planar vectors only their horizontal components are used.

Set \(\nu=4\pi/6\) and use the unique \(a\ge0\) solving
\[
 A_a(D):=\int_0^D \cos(a\sin(\nu x))\,dx
           =\tfrac12\sqrt{|Q_t|^2-q_z^2}.                              \tag{1}
\]
Let \(J_a(x)=\int_0^x\sin(a\sin(\nu v))\,dv\), \(J_e=J_a(D)\). Choose the actual vertical separation from the true central mouth at the four long-end points as
\[
 h_e=(p-J_e)\sqrt{1-\frac{1-\cos\delta_t}{1-\cos(.67)}},\qquad H=J_e+h_e .
\]
The signed full lip-plus-disk is
\[
 C_\sigma(x,z)=M_t+A_a(X)e+Z'b+\sigma[B+H-J_a(X)]e_y .                 \tag{2}
\]
The two Cartesian columns have lengths 1 and scalar product zero; \(C_{XX}= -a\nu\cos(\nu X)[e\sin(a\sin(\nu X))+\sigma e_y\cos(a\sin(\nu X))]\), and the other two second derivatives vanish. Its signed curvature word is \(-\sigma a\nu\cos(\nu X)\), with zero rectifying slope. The reconstructed finite solver differentiates its own Cartesian position representation as in 94. The fourth cosine is retained as an unknown on all three 101 levels, along with all the preexisting cap and shoulder unknowns.

Here are uniform bounds establishing that the shooting is real. For the R885 central amplitude \(A\in[.12,1]\), the squared core chord is the double integral of \(\cos(A(P(u)-P(v)))\), with \(0\le P\le1\). It decreases with \(A\). Its direction increases with \(A\), because \(|Q|\theta'_A=\int P\cos(AP-\arg Q)>0\). Comparing the two actual terminal ramps to their linear profiles gives \(3.352<Q_{1,x}<3.374,\ 2.973<Q_{1,z}<2.995,\ 4.48<|Q_1|<4.515\), where subscript 1 denotes terminal amplitude. Each angle error is at most \(.02/[2(1-.02)]<.01021\) on the two ramps of total length 1; the exact linear-ramp contributions in \(x,z\) are \(\sin1,1-\cos1\). Likewise \(.417<q_z<.421\) by the contributions \(3\sin(.12)+(1-\cos(.12))/.12\) with error \(<.001226\). Thus \(0\le\delta_t<.646\) since \(Q_{t,z}\ge q_z\), and \(\theta_1<.730,\ \arcsin(q_z/|Q_t|)>.084\). One has \(2.43<D\le2.45\). The right side of (1) divided by \(D\) is at most 1 and exceeds \(\sqrt{4.48^2-.421^2}/4.9>.910\). Over \(0\le a\le.62\) the left side is continuous and strictly decreasing away from zero. The mean of \(\sin^2(\nu x)\) on \([0,D]\) is \(1/2-\sin(2\nu D)/(4\nu D)\ge1/2\). The inequality \(1-\cos v\ge(v^2/2)(1-v^2/12)\) then gives \(A_{.62}(D)/D<.908\). These bounds give uniqueness, \(0\le a<.62\), and continuity at the zero phase even though the derivative of this scalar inverse need not be bounded when expressed in the central amplitude. At zero \(a=\delta=0,\ H=p\); (2) is precisely the original full material disk at \(\sigma(B+p)\). The map of phase into spatial \(C^2\) is continuous.

The true center of each pair of upper/lower rim points at the long joins has cap displacement between the two longitudinal ends exactly \(Q_t\) in the horizontal plane, by both equations defining \(b,A_a\). Their midpoint is \(M_t\). At a fixed end, the upper and lower rim points are at offsets \(\pm h b\) and height \(\sigma(B+h_e)\); their own assigned central mouth offsets are \(\pm Z e_z\) and height \(\sigma B\). The four actual chord lengths squared are consequently identical, and bounded by
\[
 d^2+2Zh(1-\cos\delta)+h_e^2
 \le \max\{d^2+p^2,\ d^2+2Zh(1-\cos .67)\}<.387<L^2 .                \tag{3}
\]
Indeed the upper expression with \(p^2[1-(1-\cos\delta)/(1-\cos .67)]\) in place of \(h_e^2\) is affine in \(1-\cos\delta\). This improves the four marked long joins that failed R889. It does not test the rest of either shoulder circle.

## Every-direction support and normal balls for these same two caps

For \(5.08<\nu D<5.14\), \(.35<\cos(\nu D)<.42\). The function \(J_a\) is even and nonnegative, returning to zero every full period. Reflection about the end of its full period gives \(J_e\le (a/\nu)(1-\cos\nu D)<.193\). If \(J_{\max}\) is its maximum, the complementary integral gives \(J_{\max}-J_e\le(a/\nu)(1+\cos\nu D)<.421\). The square-root height factor exceeds .23 because \(\delta<.646\). Hence \(h_e>(.399997-.193)(.23)>.047\), \(H\le p\), and \(-.374<H-J_a(X)<.401\) on the whole disk.

The original full \(\Omega_L\) lies within .703 of its source core endpoint segment and has \(|X|<2.61,\ |Z'|<1.20\), as proved from both genuine long and end arcs in R889. R889 also places the horizontal radius-.54 neighborhood of the **entire actual current endpoint chord** in \(\operatorname{conv}\Gamma_t\). Orient first along the ideal rotation \(\theta_t-\theta_0\). The half-length loss between the source and current segments is less than \((4.9-4.48)/2=.21\). The inward contraction in \(X\) has magnitude less than \(2.61(1-\cos .62)<.49\); its contribution transverse to the original chord is less than \(.49\sin .12<.059\). It cannot increase the positive longitudinal excess beyond the shortened segment. Indeed if the original longitudinal projection has magnitude at most \(|Q_t|/2-.49\), the altered one remains in the interval. Otherwise its magnitude exceeds 1.7, so the sign agrees with \(X\), since \(|Z'\sin\theta_0|<.144\); contraction moves it toward zero without crossing zero. The actual rotation \(\delta\) differs from the ideal by \(|\arcsin(q_z/|Q_t|)-\arcsin(q_z/|Q_0|)|<.010\), by the above bounds and the mean value theorem on \([0,.421/4.48]\). The material radius \(<2.88\) bounds the resulting horizontal difference by .029. Altogether every cap point has horizontal distance at most \(.703+.210+.059+.029-.540=.461\) from \(\operatorname{conv}\Gamma_t\), and thus distance at most \(\sqrt{.461^2+.401^2}<.612<L\) from \(\operatorname{conv}(\Gamma_t+\sigma B e_y)\).

On either complete generating cylinder the normal curvature magnitude is at most \(.62\nu<1.30\) and the projected speed is at least \(\cos(.62)\). The proof in R889 for its complete graph therefore applies to every signed offset up to .22: longitudinal derivative of the offset is \((1-h'k)\cos\phi>0\) at signed depth \(|h'|\le.22\), and offsets are strictly ordered at fixed longitudinal coordinate. This certifies the tangent and opposite radius-.22 balls on either full disk. Across the two different caps their vertical separation exceeds \(2(.75-.374)=.752>2(.22)\), enough for all point-to-tangent-ball tests. For an opposite signed pair of ball centers the two outward normals have vertical magnitudes between \(\cos .62\) and 1, with opposite signs. The difference of the vertical shifts for the two opposite signed offsets consequently has magnitude at most \(.22(1-\cos .62)\). Their vertical separation remains greater than \(.752-.22(1-\cos .62)>.71>2(.22)\). These are subset conclusions; the macro bound and grip on the central cylinder are those of R885.

## Four different rim labels obstruct the entire vertical-generator class

More generally suppose one actual signed cap admits \(C(X,Z')=c(X)+Z'b\), where \(b\) is a fixed spatial unit vector and \(c(X)\cdot b\) is constant. No directrix formula, small cap bend, reflection, prescribed endpoint pose or common choice between the two caps is required. For an exact isometry whose original material \(z\)-direction has constant spatial image \(b\), the representation follows by integrating \(C_z=b\) on the relevant vertical intervals; \(C_x\cdot b=0\) makes \(C(P)\cdot b-P_z\) globally constant on the connected disk. It therefore also covers an arbitrary exact field under this gradient hypothesis without making a connected-slice assumption. We use the chord projection identity on a real curve inside the disk. The persistent core \(I_0(v)\) is inside \(\Omega_L\), for example by the R885 material cap chart with its transverse coordinate zero.

At terminal phase take *both* genuine upper and lower mouths at the inner ends of both straight guards, \(v=.45,\ E-.45\). The curve tangent in the initial and final center at each guard endpoint is exactly \(e_x\); this also holds at the soft onset of the ramp. The material rim pairs are precisely \(M_i^0\pm h e_z\), while their own central upper and lower points are \(M_i^1\pm Z e_z+\sigma B e_y\). Here \(M_2^0-M_1^0=Q_0-.90e_x\) and \(M_2^1-M_1^1=Q_1-.90e_x\). The two material vertical intervals belong to the full true flat lip-plus-disk. In the initial graph the upper and lower inward parallels are strictly monotone in horizontal abscissa; at each selected abscissa these are the two real boundary points, so the entire joining open vertical segment is inside. Let \(H_i\) be the cap midpoint of the two spatial endpoints minus \(M_i^1+\sigma B e_y\). The two endpoint errors at this station are \(H_i\pm(hb-Ze_z)\). If all four physical shoulder endpoints could be connected with length at most \(L'\), parallelogram averaging gives
\[
       |H_i|^2\le (L')^2-|hb-Ze_z|^2,\qquad
       |(Q_1-.90 e_x)\cdot b-q_z|
        \le 2\sqrt{(L')^2-Z^2-h^2+2Zh b_z}.                          \tag{4}
\]
The last inequality uses the signed difference of the two cap midpoint projections onto \(b\), which equals exactly the old material vertical increment \(q_z\). These four own-label necessary constraints involve actual shoulders, whatever their unknown interior fields.

First let \(L'=L\). The radicand condition excludes \(b_z\le0\) because \(L^2<Z^2+h^2\). Set \(z=b_z\in[0,1]\) and allow every spatial orientation, including \(b_y\ne0\): the only replacement of its horizontal component is the favorable lower bound \(b_x\ge-\sqrt{1-z^2}\). The longitudinal coefficient \(Q_{1,x}-.90\) lies between 0 and 2.475. Using \(.549997<h<.550003\), (4) would imply
\[
 2.973z-2.475\sqrt{1-z^2}-.421
     \ \le\ 2\sqrt{-.8101+1.0451z}.                                  \tag{5}
\]
A negative enlarged radicand already contradicts (4). Otherwise use the supporting-line inequalities \(\sqrt{1-z^2}\le(5-4z)/3\) and \(2\sqrt{u}\le6u+1/6\). The first follows from the tangent to the unit semicircle at \(z=.8\), the second from \((\sqrt{6u}-1/\sqrt6)^2\ge0\). The left side minus the right side of (5) is at least
\[
 [2.973+4(2.475)/3-6(1.0451)]z
        -5(2.475)/3-.421+6(.8101)-1/6 > .147 .
\]
This is an actual contradiction for every unit \(b\). Allowing \(L'=.635\) adds only \(6(.635^2-L^2)<.051\) to the last upper bound, leaving a strict gap greater than .096. Thus one of these four marked distances exceeds .635 in the entire stated class, sufficient to violate \(\sqrt{1+10^{-6}}\,L\) even if the unknown shoulders have the allowed small metric error. For the near-isometry statement the cap endpoint positions and their cylindrical projection identity are as specified; arbitrary noncylindrical near-isometric disks are not excluded.

## A quantitative cost for genuinely changing the transverse derivative

Let a general exact \(C^2\) isometric cap and all four own-label shoulders now satisfy their length tests \(L'\le L\). For each spatial unit \(b\) write \(\epsilon=\sup_{\Omega_L}|C_z-b|\). We show \(\epsilon>.016\) for every \(b\). Otherwise \(|C_x\cdot b|\le\epsilon\) by orthonormality, and \(0\le1-C_z\cdot b\le\epsilon^2/2\). At each station the physical half-difference \(D_i\) between upper and lower cap endpoints has \(|D_i-hb|\le h\epsilon\) by integrating the true vertical interval. The cap endpoint average differs in its \(b\)-projection from \(C(M_i^0)\) by at most \(h\epsilon^2/2\): subtract the exact comparison \(\pm t b\) from the two half-interval integrals. Along the original actual core from one station to the other the horizontal component is nonnegative with total \(Q_{0,x}-.90\le4\), and the vertical one is nonnegative with total \(q_z<.421\). Thus the projection identity in (4) acquires an error at most \(4\epsilon+(.211+h)\epsilon^2\) for the two midpoint averages.

Put \(V=hb-Ze_z\). Averaging the original two squared endpoint errors still gives \(|D_i-Ze_z|\le L\) and hence \(|V|\le L+h\epsilon<.638\). Consequently \(|D_i-Ze_z|^2\ge |V|^2-2(.638)h\epsilon\ge |V|^2-.703\epsilon\). The enlarged radicand of (5) now has the extra \(+.703\epsilon\). It still excludes \(b_z\le0\). The same two tangent inequalities would force \(.147<4\epsilon+.762\epsilon^2+6(.703)\epsilon\). At \(\epsilon=.016\) the right side is less than .132. This proves the claimed strict lower bound. In particular a solution in the true rectifying coordinates with \(C_z=B(\xi)\) and \(B'=-\eta\kappa N\) must have
\[
                      \int_{\xi_{\min}}^{\xi_{\max}}|\eta\kappa|\,d\xi >.032 .
\]
Indeed choosing \(b\) at a half-total-variation station gives \(\sup|B-b|\le\frac12\int|\eta\kappa|\); connectedness of the disk makes the projected \(\xi\)-range an interval. This is a necessary integrated twist in this representation, with no assumed sign or lower bound on the separate factors.

The complete computation-101 source and controls were prepared with nine scientific inputs, four workers, three levels, sixty full reports and eighty-four whole meshes specified. The code measures the shot and fitted rims separately, in both signs and on both spatial grids at every phase, including each actual length, endpoint direction, the complete shoulder equations, all thirteen charts and the fixed-metric Darboux periods. The package was never launched and has no run, job, worker PID, returned report or mesh. The vertical-generator obstruction above by itself permits the examination of free rectifying slopes and proves their stated necessary variation. The later R893 through-disk material path excludes every completion of this very prescribed R885 terminal middle even with arbitrary nonparallel caps at the required metric tolerance. The independently constructed exact disk fields, their support and ball inequalities, and the conditional twist lower bound retain the domains established here.
