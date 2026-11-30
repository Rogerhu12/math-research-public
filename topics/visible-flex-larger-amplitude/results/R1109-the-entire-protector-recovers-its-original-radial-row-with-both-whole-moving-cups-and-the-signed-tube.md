# R1109. The entire two-dimensional protector acquires its exact material radial row while the two nonrigid whole cups, the wall and the physical normal tube are retained

Use the R1107 marked sphere, its fixed radial convexification of both complete cups and its nonlinear radial Dirichlet branch. On the whole two-dimensional remaining protector we construct \(|F_a|^2=(g_*)_{aa}\) at every material angle, depth and phase; \(a\) is a specified initial meridian coordinate. All three rows remain exact on the wall and the two whole disks including their entire rounded lips. The original large change of the wall acts for every \(t>0\). At the terminal phase the old cap translations are attained as well. We first produce uniformly short true marked meridians without bounding a mixed derivative of a smoothed polygon support by its curvature peak. Each is then given precisely its required length, and the exact arclength reparametrization joins in both Cartesian jets. The length correction only relabels a fixed physical image at each phase. Its tube and principal curvature are thus not purchased with oscillations of the surface. The two other rows on the protector have not been solved.

## 1. True horizontal sections of the physical exterior parallel

Use \(s\bmod L\), the original wall arclength label from the rightmost point, and retain the centered polygon supports, symmetry, \(b=.25,\ b_c=.022,\ r=.228,\ w=.38,\ U=2.75\) of R1096. Use R1105's fixed two-peak normalized profile \(f\) with \(\sup f<.0282,\ |f'|\le.225,\ f''\le.90\), and the R1107 marked convexification and small actual wall and cap perturbations. The bound on \(|f'|\) follows by integrating \(f''\le.90\) from either trough and using the antisymmetry of the slope around the peak. The cutoff in the convexification is fixed at phase zero. The nonzero parameters of this construction, chosen sufficiently small once, thereafter define one and the same initial sphere and metric. The angular interpolation clock \(q\) can be chosen with \(|q''|<4.1\) instead of 4.2 by the mollification and rescaling of the piecewise quadratic clock in R1096. It remains constant in fixed neighborhoods of its endpoints. Its choice does not affect the initial \(g_*\) because the two interpolated supports then coincide.

For the upper core protector, let \(Z\) be the physical axial gap, \(1.52\le Z\le U\), and \(v=(\zeta-w)/Z\). Its centered support at core height \(\zeta\) is
\[
 h(\zeta,\phi)=k_t(\phi)+q(v)\Delta(\phi)+b_c+f(v),\qquad
                 \Delta=k_0-k_t ,
\]
where \(k_j\) are the centered convolved raw supports. On this section omit the common horizontal center in notation. The actual exterior parallel's horizontal section at world height \(z\) has support
\[
 H(z,\phi)=h(\zeta,\phi)+\sqrt{r^2-(z-\zeta)^2},\qquad
 z=\zeta-\frac{r h_\zeta}{\sqrt{1+h_\zeta^2}} .                  \tag{1}
\]
Indeed for fixed \(\phi\) we maximize \(h(v',\phi)+\sqrt{r^2-(z-v')^2}\) over admissible core heights. The support is semiconcave with upper second derivative less than 2.20 over the whole joined core, whereas the circular term has upper second derivative \(-1/r<-2.20\). Thus the maximizer is unique, and its critical equation in the protector is as displayed. Its height map has derivative \(1-rh_{\zeta\zeta}/(1+h_\zeta^2)^{3/2}>0\), reaching \(w,w+Z\) at the two actual edge circles. Every maximizing point belongs to the true outer parallel with this outward direction. Conversely each point there comes from its unique core foot; its normal determines the horizontal section direction. The section is a strictly convex closed curve: the envelope's angular radius \(H+H_{\phi\phi}\) equals the core angular radius plus the positive circular height in (1) and the nonnegative Schur correction from maximizing in \(\zeta\). This also identifies the true smooth curve, without confusing the support of a convex hull with a different material parallel. The formula gives
\[
              H_z=h_\zeta,\quad |\zeta-z|\le r .
\]

Denote by \(\phi_0(s)\) the normal angle of \(C_0(s)\), chosen continuously on each lifted quarter from the rightmost origin. Let \(\bar e(z)=(\int_0^{2\pi}H(z,\phi)d\phi-L)/(2\pi)\). It is nonnegative: the choice \(v'=z\) in the maximization gives \(H\ge h(z,\cdot)+r\), whose integral is \(L+2\pi f((z-w)/Z)\) by equal raw perimeters. Parametrize the physical horizontal section by the true cumulative arclength assigned to mark \(s\),
\[
   S(s,z)=s+\bar e(z)\phi_0(s)
         =\int_0^{\phi}(H+H_{\theta\theta})(z,\theta)d\theta .     \tag{2}
\]
Both sides have the same full period. Their angular derivatives define an orientation-preserving degree-one map, since \(S_s=1+\bar e\kappa_0>0\). The quarter symmetries match. At the two edges \(\bar e=0\), so the labels are the genuine arclengths of the moving wall contour and of the original far contour, respectively. At phase zero each horizontal contour is an exact original planar parallel and (2) holds precisely with \(\phi=\phi_0(s)\) at every height. This last fact is necessary to recover the actual initially prescribed meridians.

Let the physical horizontal position be \(C=Hn+H_\phi e_\phi\), with \(e_\phi\) the angular unit tangent. Differentiate the expression for \(S\) in (2), using \(H_\phi(z,0)=0\) by reflection symmetry. At fixed mark one obtains the actual Cartesian velocity
\[
       C_z=H_z n+
          \left[\phi_0(s)\frac{1}{2\pi}\int_0^{2\pi}H_z
                         -\int_0^\phi H_z(z,\theta)d\theta\right]e_\phi .
                                                                    \tag{3}
\]
In particular a term \(H_{z\phi}\), potentially large at a polygon transition, has canceled exactly. This is an identity for the same Cartesian position, not an independently specified first jet.

## 2. Uniform real short meridians near the compressed placement

We first work at every phase with \(1.52\le Z\le1.58\). The centered raw supports move by at most \(\sqrt{.96}<.98\); their convolved difference obeys the same bound. In each quadrant \(\int \Delta_+,\int \Delta_-<.481\). In fact the raw originals have equal perimeters, equal quadrant means and fourfold reflection symmetry, and their first-quadrant positive difference is bounded by
\(\min(.8\cos\phi,(1-\sin\phi)\cos\phi)\) as proved in R1102. Its integral is below .481. Convolution with an even angular probability kernel does not increase the integral of a positive part over the full circle; quadrant symmetry divides the result equally. The two signed parts have equal integral.

Write \(a_z=(z-w)/Z\). On the window \(|v-a_z|\le.15\) from (1), \(q'(v)\ge0\) is bounded by
\[
       B(a_z)=4.1\min(a_z+.15,1-a_z+.15,1/2),
       \qquad \|B\|_{L^2(0,1)}<1.63 .
\]
Here \(.228/1.52=.15\); integrate \(2(4.1)^2[(.5^3-.15^3)/3+.15(.5)^2]\) for the squared bound. The true \(Z H_z=q'(v)\Delta+f'(v)\) is evaluated at a generally angle-dependent \(v\). Its absolute value is \(\le .98 B+.225\). From (3) the absolute tangential component times \(Z\) is \(\le .481 B+.225(\pi/2)\). To see this on a quarter, write its coefficient as \(p\int_0^{\pi/2}H_z-\int_0^\phi H_z\), \(p=2\phi_0(s)/\pi\in[0,1]\); its absolute value is bounded by the larger positive or negative mass there. The other quarters give the same bound after subtracting their completed quarter integrals. This reasoning does not replace the angle-dependent maximizing height by a common one.

By the triangle inequality in \(L^2\), the full horizontal velocity in the \(a_z\) coordinate has \(L^2\) norm at most
\[
    1.63\sqrt{.98^2+.481^2}+.225\sqrt{1+(\pi/2)^2}<2.202 .
\]
Thus every such real meridian on the entire preliminary parallel has length
\[
                  \le\sqrt{1.58^2+2.202^2}<2.711 .                \tag{4}
\]
In contrast the original true meridians before the small convexification and other perturbations have length at least \(U=2.75\). The offset changes their total arclength by zero times \(r\) between the two vertical ends, and the core length is \(\int_0^1\sqrt{U^2+f'^2}\). These estimates give a uniform strict margin.

We describe the coordinate and physical small changes used with (4). In a sufficiently thin fixed lower interval \(0\le a_z<\gamma\) all the selected core height feet satisfy \(q=0\); when \(a_z\to0\) they converge uniformly to the lower edge, by the strict derivative bound in (1). Here \(H(z,\phi)=k_t(\phi)+b+e_Z(z)\), an exact horizontal parallel of \(C_t\). In this strip \(\bar e=e_Z=O(a_z^4)\) and \(Z\partial_z e_Z=O(a_z^3)\) by the fourth-order start of \(f\), uniformly in the chosen phases and heights. Modify \(\phi_0(s)\) in the left side of (2) there to \(\phi_0+\chi(a_z)(\phi_t-\phi_0)\), with \(\chi=1\) on the first half of this interval and zero beyond it, and with derivatives obtained by scaling a fixed smooth cutoff. Here \(\phi_t(s)\) is the true planar angular lift of \(C_t(s)\). The two lifts are chosen with the same right origin and degree one. The new \(S_s\) stays positive as it uses a convex combination of the two positive normal-angle derivatives. This change makes the material section *exactly* \(C_t(s)+e_Z(z)n_t(s)\) where \(\chi=1\). Its radial and angular velocities are orthogonal there, its squared radial speed is independent of \(s\), and its angular speed is strictly positive. The extra velocity from \(\chi'\) is \(O(\gamma^3)\) on an interval \(O(\gamma)\); all other differences in (3) there are \(O(\gamma^3)\) using the same bounds. Thus (4) changes by less than .002 by fixing \(\gamma>0\) sufficiently small. At zero the two lifts coincide everywhere, so this gauge does not change any initially marked material point.

Choose a nonempty closed subinterval in the interior of \(0<a_z<\gamma/2\), separated from zero. End the very small nonplanar wall graft strictly before that subinterval. This is possible since its width for extending the genuine rectifying cylinder can be chosen after fixing \(\gamma\); then take the fixed nonplanarity sufficiently small for the required \(C^2\) bounds. Consequently the orthogonal physical strip just described really occurs on the joined comparison, between the nonplanar wall collar and the full central part of the protector. It requires no flat interval in \(f\) and no new initial metric.

For precise end jets use the original material \(a\in[0,1]\) equal to normalized original baseline *physical* height \(a=(z_{\rm original}-w)/U\). This is an invertible coordinate relative to core height by (1). Before convexification the true original meridians are \(s=\mathrm{const}\) there. At compressed phases use a monotone smooth height \(z=w+Z_\sharp(a)\), with \(Z_\sharp(0)=0,\ Z_\sharp(1)=Z\), derivatives \(U\) at both ends and second derivatives zero there, equal to \(Ua\) at \(Z=U\). For instance let \(Z_\sharp(a)=Ua+(Z-U)j_0(a)\) with a smooth increasing \(j_0\) from 0 to 1 constant near the ends and \(\sup j_0'<1.3\); then \(Z_\sharp'>2.75-1.23(1.3)>1\). This only reparametrizes each curve and does not change its total length. Choose the supports of the lower collars consistently in either \(a\) or \(a_z\): since these are uniformly increasing with comparable smooth derivatives, one can select a common positive \(a\)-interval strictly inside \(\chi=1\) away from every wall graft, over the full compact height range. The unperturbed radial and angular Cartesian jets at the two edges now agree with the original ones followed by the wall or cap placements; the fourth-order vanishing of \(f\) and constancy of \(q\) give zero extraneous horizontal radial jets.

Apply the actual lower wall change, the true translated R1107 convexification with its fixed upper cutoff, and the full nonlinear cap shape extended into a short upper collar as in R1107. They preserve the indicated orthogonal strip. At both ends the protector has a true \(C^2\) spatial join to an exact two-dimensional wall or cap. In particular its speed and the radial derivative of its squared speed at each end coincide with those of the original metric. These alterations can change the total lengths in (4) by less than .005 and keep the actual initial meridian lengths \(L_*(s)=\int_0^1|(F_*)_a|\,da>2.745\). Use the R1107 family with sufficiently small fixed nonzero parameters as allowed there; the convexified metric is retained once \(F_*\) is chosen. All the later length corrections are the identity on the whole initial field.

## 3. Select a continuous axial placement with the true wall moving throughout

The axial pose of the cap is a legitimate free common translation in R1107; its original terminal position and all its boundary labels are retained. Let \(\bar Z(t)\) be R1096's original schedule
\[
 \bar Z=\sqrt{U^2-2(3.11)d_++d_+^2}-.003t,\qquad
 d_+=\sup_s |(C_t-c_t)-(C_0-c_0)|+.004t .
\]
Then \(\bar Z(0)=U,\ 1.52<\bar Z(t)\le U,\ \bar Z(1)<1.58\); the middle lower bound follows already from \(d_+<1.004\). Write \(l(s,t,Z)\) for the true physical lengths just constructed at each candidate placement, before any added material shear. They are continuous in \(t,Z\) and regular in \(s\) with their required derivatives. On all \(Z\in[1.52,1.58]\), section 2 gives \(l<2.718<L_*(s)-.02\).

For the behavior near zero, with wall and phase-dependent cap bend at their zero phase but any chosen \(Z\), the original planar profile length before the fixed upper convexification is \(\int_0^1\sqrt{Z^2+f'^2}\,dv\). Its \(Z\)-derivative is greater than .98 on \([1.52,U]\). Taking \(\delta\) sufficiently small preserves the lower derivative bound .9 for \(l(s,0,Z)\) everywhere; the smooth fixed cap cutoff, genuine height flow and its true arclength labels depend smoothly on \(Z\), on a compact set. Hence
\[
         l(s,0,Z)\le L_*(s)-.9(U-Z).
\]
The \(C^2_s\) change in \(l\) when the shape is moved from zero to \(t\) at fixed \(Z\) is \(O(t)\) uniformly. To verify this even at the emergent polygon vertices, the raw centered support difference is \(O(t)\) uniformly (all corresponding vertices move by \(O(t)\)). Angular convolution with the **fixed** smooth kernel bounds the differences of every fixed finite angular derivative by \(C_\sigma t\). The positive angular radii, implicit height equation in (1), arclength inverses and real norm of the radial velocity are bounded away from zero at their relevant denominators on compact ranges. Composition therefore gives this \(O(t)\) bound in the required derivative orders. The small actual wall perturbation is \(O(t)\) by its arclength correction and the cap Dirichlet perturbation \(h_*+\varepsilon t q_{\rm disk}\) is \(O(t)\) too. With these fixed parameters the same estimates hold for their collar grafts. In particular \(U-\bar Z(t)=O(t)\).

Here is an explicit continuous choice that gives strict slack at every phase without first holding the whole moving wall stationary. Put
\[
 A(t,z')=\max_{s,\ 1.52\le z''\le z'}[l(s,t,z'')-L_*(s)] .
\]
This function is continuous, nondecreasing in \(z'\), and \(A(t,1.52)<-.02\). Fix \(c=.003\) and any continuous nondecreasing cutoff \(\sigma_1(x)\) with values in \([0,1]\), zero for \(x\le1\) and one for \(x\ge2\). For \(t>0\) use
\[
 Z(t)=1.52+\int_{1.52}^{\bar Z(t)}\sigma_1(-A(t,z')/(ct))\,dz',
                    \qquad Z(0)=U .                               \tag{5}
\]
For each phase the contributing interval is contained in the initial interval where \(A<-ct\). Its integral is bounded by the length of that interval, so \(A(t,Z(t))\le-ct\). At the terminal the entire interval of integration satisfies the stronger .02 margin, hence \(Z(1)=\bar Z(1)\). At small phases the preceding estimates imply \(A(t,z')\le-.9(U-z')+C t\). The integrand is consequently already one when \(z'\le U-C' t\), and \(\bar Z(t)\ge U-C''t\). Thus \(U-Z(t)=O(t)\) and (5) is continuous through zero. No temporal differentiability of this max-based clock is needed for continuity into spatial \(C^2\).

Write \(\Delta_s(t)=L_*(s)-l(s,t,Z(t))\), where the subscript denotes the material label, not differentiation. Then
\[
 \Delta_s(t)\ge ct\quad(t>0),\qquad
              \|\Delta_{\bullet}(t)\|_{C_s^2}=O(t)\quad(t\downarrow0). \tag{6}
\]
The upper estimate uses the smooth \(Z\) dependence and the just established \(U-Z(t)=O(t)\). This controls the true spatial derivatives of the square-root amount of added length at the starting phase. Throughout the clock the original nonrigid wall and free nonlinear disk shapes follow the same original \(t\); (5) changes neither reference shape nor either endpoint of the cap-pose history.

## 4. An exact length root in one shared real material collar

In the compact substrip selected in section 2 the actual image has coordinates \(Y(s,a)=C_t(s)+e_Z(a)n_t(s)+(w+Z_\sharp(a))e_z\) with the center already included. Its metric is \(E(s,a)ds^2+J(a)da^2\), \(E=(1+\kappa_t(s)e_Z)^2>0,\ J= (e_Z')^2+(Z_\sharp')^2>0\). The functions and their required finite spatial derivatives, and the positive lower bounds, are uniform over the compact phases and allowed \(Z\). Choose a fixed smooth nonzero compact bump \(\chi_2(a)\) in that strip and
\[
                         b_N(a)=N^{-1}\chi_2(a)\sin(Na).
\]
For each \(s,t\) shear the mark on its radial path from \(s\) to \(s+B b_N(a)\), with \(B\ge0\) constant along that particular path. The change is zero on open collars of both physical ends. The extra length on exactly the same physical geometry is
\[
 {\cal L}(s,t,B)=\int\left[\sqrt{J+E(s+B b_N,a)B^2(b_N')^2}
                                          -\sqrt J\right]\,da .     \tag{7}
\]
This formula relies on \(J\) independent of \(s\) and true orthogonality in the actual selected strip. We choose \(N\) once, not along a sequence of purported metric improvements.

We give the uniform root and invertibility details. As \(N\) increases the integral of \((b_N')^2\) over the fixed strip is bounded below by a fixed positive number; expand its leading \(\chi_2^2\cos^2(Na)\) term and integrate the oscillatory term by parts. Since \(|b_N'|\) has a uniform upper bound this gives a positive lower bound on \(\int|b_N'|\) too. Thus the square root in (7) is at least \(\sqrt{\inf E}\,B|b_N'|\). First fix \(B_{\max}\) so \({\cal L}(s,t,B_{\max})>\sup\Delta_s(t)\) uniformly for all sufficiently large \(N\). Next take \(N\) large enough that \(B_{\max}\|b_N\|_\infty\|E_s\|_\infty<\inf E\). The derivative of the squared expression in (7) is \(2B(b_N')^2[E+\tfrac12 B b_N E_s]\). It follows that \(\partial_B{\cal L}>0\) for \(B>0\), with a uniform lower bound \(c_1B\) on \(0<B\le B_{\max}\) by the lower integral bound and a uniform upper bound on the square root. Hence there is a unique \(B(s,t)\) in this interval giving \({\cal L}=\Delta_s(t)\). At zero set \(B=0\).

The same integral can be rationalized as \({\cal L}=B^2 J_1(s,t,B)\), with \(J_1\) uniformly positive and bounded with its finite \(s,B\) derivatives on the compact ranges, independently of large \(N\). They use \(b_N,b_N'\), not \(b_N''\). The previous derivative bound implies the inverse of \(B\mapsto B\sqrt{J_1}\) has bounded first derivative through zero; its second derivative and the mixed derivatives for the inverse are bounded as well. Equation (6) gives \(\|\sqrt{\Delta_\bullet(t)}\|_{C^2_s}=O(\sqrt t)\) by explicit differentiation and the lower bound \(ct\). Thus \(B\to0\) in \(C^2_s\) at phase zero, and it is \(C^2_s\)-continuous at positive phases by the implicit function theorem with continuous parameters. Away from zero the compact positive margin and the same derivative estimates bound \(\sup |B_s|\). These bounds are uniform in all sufficiently large \(N\). Finally fix one \(N\) sufficiently large also for \(\sup|B_s|\,\|b_N\|_\infty<1/2\). The map \((s,a)\mapsto(s+B(s,t)b_N(a),a)\) is then a smooth-enough degree-one angular diffeomorphism on every material circle. Its high but fixed derivatives in \(a\) do not affect the limit \(B\to0\) or its \(C^2\) continuity. No two radial lines cross after this shear.

Let \(\widehat Y_t\) denote this sheared full physical protector with the corrections already made at the wall and cap. Its radial curves now have length exactly \(L_*(s)\). Set
\[
      \int_0^{\lambda(s,a,t)}|\partial_v\widehat Y_t(s,v)|\,dv
                      =\int_0^a|\partial_v F_*(s,v)|\,dv .        \tag{8}
\]
All speeds are positive. In particular the physical angular shear does not annul radial velocity since the underlying spatial map was an immersion and the radial coordinate advances. The implicit solution is increasing in \(a\), reaches 0 and 1 at the true respective boundaries, and is regular in \(s,a\) and continuous in the phase in spatial \(C^2\). In checking two angular derivatives of these integrals, the raw charts are smooth in \(s\) through the finite radial joins and possess the indicated mixed derivatives; inside the isolated shear strip (7) only two angular derivatives of \(B\) are needed. Positivity gives a uniform inverse on compact sets for this fixed \(N\). At zero \(\widehat Y_0=F_*\) and \(\lambda=a\). Convergence in \(C^2\) follows by differentiating the positive implicit integrals and the established \(C_s^2\) convergence of \(B\). The full material map is the composition of a radial diffeomorphism and the angular diffeomorphism. Consequently
\[
 F_t(s,a)=\widehat Y_t(s,\lambda(s,a,t)),\qquad
                 (F_t^*I)_{aa}=(g_*)_{aa} \quad\text{everywhere}. \tag{9}
\]
No azimuth is omitted.

At both seams the base \(\widehat Y_t\) agrees through both jets with an exact wall or disk in the original marked domain. In particular its endpoint speed and its first radial derivative equal the original ones; its first angular speed derivative agrees there also. Because \(\lambda(s,0,t)=0,\ \lambda(s,1,t)=1\), its angular and angular-angular derivatives vanish at the seams. Differentiating (8) gives \(\lambda_a=1,\ \lambda_{aa}=0,\ \lambda_{sa}=0\) on both as well. This proves that composing with \(\lambda\) preserves the full Cartesian jets just matched. The lower half is obtained by the single true marked inversion, not an independent reassignment of rim material. Thus the actual maps (9) join to the original exact wall and the two whole R1107 Dirichlet disks on the whole sphere.

## 5. Whole geometry and remaining equations

The smaller permitted clock range \(1.52\le Z(t)\le U\) still obeys the global semiconcavity estimate in R1105: \(h_{\zeta\zeta}\le(4.1\sqrt{.96}+.90)/1.52^2<2.20\). The same all-pairs exterior supporting-ball argument covers the full joined core including convex caps; its level at \(r=.228\) has its two-sided normal product beyond .2265. The actual small wall and R1107 cap changes and their finite collars preserve reach at least .223 by compact \(C^2\) stability uniformly in \(t,Z\). The final two diffeomorphisms leave each complete spatial image unchanged. In particular high derivatives of the fixed **material** shear are not principal curvatures of a different spatial surface. The actual initial and terminal placements have the R1107 diameter and stroke estimates: \(D_*<7.382\), whole held displacement \(>1.480>.20D_*\), the pointwise fixed open wall grip has diameter \(>1.54\), and the quotient including reflections has Hausdorff gap \(>.393\). These use the unchanged terminal \(Z(1)\), genuine witness on the unchanged wall, and the whole cap/shoulder image. The entire family has \(\operatorname{reach}\ge.223>.03 D_*\). In particular (9) repairs the earlier actual radial speed gap on that same initial sphere without artificially narrowing the comparison to the protector interior or assigning the tube of a different surface.

For general \(s\) the new angular tangent is \(\widehat Y_s+\widehat Y_a\lambda_s\), and the mixed term is its dot product with \(\widehat Y_a\lambda_a\). Neither (7) nor (8) equates these two other rows to \(g_*\). Changing only the parametrization cannot change an image's area or pull an arbitrary physical image into intrinsic isometry. The independently reconstructed cap gives the actual common position and both jets at this trial rim, not a vanishing Gauss residual on the trial protector. For exact completion on the same metric the two remaining tensors must agree pointwise over the full protector, or equivalently the compatible frame/position solution of R1107 must obey its genuine full-circle radial Dirichlet-to-Neumann boundary equation. No arbitrary iteration in \(N\), fixed-input all-row convergence, or \(10^{-6}\) claim is part of this result. No scientific job was required for (1)–(9).
