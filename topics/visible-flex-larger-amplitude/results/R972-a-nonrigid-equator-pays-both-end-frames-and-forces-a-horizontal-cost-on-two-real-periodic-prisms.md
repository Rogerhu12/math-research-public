# R972. A nonrigid low-side equator with both full end frames, two actual periodic prisms, and a forced horizontal displacement

Use the same R966 shell, the same fixed positive parameter \(\varepsilon\) in the high-side saddle, and the same initial metric \(g=R_1^*e\). We construct on a small initial interval of the prescribed macroscopic stroke a full-length framed *nonplanar* low-side equator joining the two actual end prisms. Its prescribed longitudinal speed and geodesic curvature, Gauss equation at the curvature zero, both complete end orientations and both end heights are exact. Its left position is prescribed. Its two right horizontal coordinates are obtained from the actual shot. A new six-component radial shot absorbs those coordinates in the right prism while leaving the entire required lower-face trace there. Both real straight prisms are isometric in two dimensions, including their whole periodic sections wherever the material section is a product. At both transitions into the bending interval real two-dimensional neighborhoods also have exactly \(g\) across the transverse curvature-sign boundary, with the same line and jets. On the open upper curved transverse arcs of both prisms the second form differs from every rigid original placement. There is no prescribed rigid R968 crown here.

The two right horizontal coordinates cannot in general be silently prescribed as those of a third rigid placement. For the natural square-root parameter every twice differentiable framed branch satisfying the other endpoint conditions has a strictly positive second-order excess along a specified horizontal direction if one compares with the entire rigid-end target. We calculate that excess for every first-order torsion, not only for the constructed shot. The rest of the curved two-dimensional block, the rounded end corners and the original entire stroke are still open.

## Actual material zero and signed equations

At low \(z\), \(q=0\), the product surface has position \((\gamma_1(x)+y(v)n_1(x),z(v))\), with \(v\) transverse arclength increasing from the lower side to the top along the low flank. The true material equator is its minimum \(z\). It has \(z_e=-.344,\ y_e=Y=.123,\ y'_e=1,\ z'_e=0\). Its curvature \(k_e=z''(v_e)>7.00\): the core end radius is \(3(.005)^2/.002=.0375\) by expansion of \(-.18-.002(1-(y_0/.005)^2)^{1/6}\); the ellipse adds \(.018^2/.062\) and the circle .10. The true range \(.10\le x\le.90\) at that flank follows from the active low support and its zero \(x\)-offset in R970. Put
\[
 \beta=-\arcsin p,\quad B=\arcsin(.80),\quad \kappa_1=-\beta_x,\quad
 H=1-\kappa_1 y(v),\qquad d\sigma=H(x,v_e)dx=dx+Y\,d\beta .
\]
In the bend \(.26<x<.40\) the lifted angle \(\beta\) increases from zero to \(B\), with the actual clock of R966. On the two outer intervals it stays constant. The metric is \(H^2dx^2+dv^2\), with \(K=-H_{vv}/H=0\) on this equator. Use \(U=F_x/H,\ T=F_v,\ N=U\times T\); initially \(U_0=(\cos\beta,-\sin\beta,0),T_0=(\sin\beta,\cos\beta,0),N_0=e_Z\). With \(d_0=H_v/H=-\kappa_1/H\), write \(k=II(T,T)>0,\ \tau=II(U,T)\). Along \(\sigma\) the equations required by the *actual* connection and Gauss are
\[
 P'=U,\quad U'=-d_0T+(\tau^2/k)N,\quad T'=d_0U+\tau N,\quad
 N'=-(\tau^2/k)U-\tau T.                                             \tag{1}
\]
There is no adjustable speed or binormal component of geodesic curvature in (1). Along the initial line \(k=k_e,\tau=0\). A constraint keeping \(T_z=0\) throughout the bend is too restrictive. Indeed writing \(U=\sqrt{1-u^2}(\cos\vartheta,\sin\vartheta,0)+u e_Z\), \(T=(-\sin\vartheta,\cos\vartheta,0)\), (1) gives \(\vartheta_x=\kappa_1/\sqrt{1-u^2}\) and \(u_x=\kappa_1^2 u^2/(H z_{vv})\) where \(z_{vv}=k\sqrt{1-u^2}\). It would increase the magnitude of horizontal turning through the bend. We allow the actual radial tangent to leave the horizontal plane.

Set \(\rho=\sqrt{1-a}\) on the prescribed R966 phase law \(a=1-.60S_5(t)\). All assertions of local existence below hold on a single interval \(0\le\rho\le\rho_0\) with \(\rho_0>0\); in particular they give a strong continuous start in the user's time. Keep \(k\) close to \(k_e\). The two end charts will have \(k=(1+\rho^2)k_e,\ \tau=0\) over their straight axial intervals. The true incoming two-dimensional collars in the bend will add \(O(\rho^2)\) smooth-in-parameter discrepancies to these two controls; they are constructed below and included *before* the shot. Choose two fixed shorter collars and smooth cutoffs to interpolate their true controls to \((1+\rho^2)k_e,0\) in the bend interior. These cutoffs stay away from the remaining controls. All four entrance data agree at \(\rho=0\).

## First differential, signed area, and the whole position through second order

Let first-order torsion be \(\rho f(\sigma)\). The angular velocity in the moving frame in (1) is \(\tau U-(\tau^2/k)T-d_0N\). In spatial coordinates relative to the accumulated reference rotation, its linearized axis field is \(fU_0\). Set
\[
 r(\sigma)=\int_{\sigma_L}^\sigma f U_0\,d\sigma,\qquad h=r\cdot T_0 .
\]
The first-order change in \(U\) is \(r\times U_0=-h e_Z\). The two first-order horizontal components of terminal rotation are \(r_R\), and the first-order terminal height is \(-\int h\,d\sigma\). The derivative onto these three quantities is surjective already for smooth controls inside any strictly bent interior subarc. The columns for a narrow pulse are the two components of \(U_0\) and the scalar \([U_0\times(P_{0,R}-P_0)]_Z\), up to a fixed convention for signs. If one linear relation holds along the arc, it says either that every tangent is parallel to a fixed line or that every tangent line goes through a fixed point. Both force a straight arc. Thus three fixed normalized smooth bumps give an invertible three-row derivative.

Assume those three first-order outputs are zero. On the straight portions \(h=0\): at the left \(r\) is parallel to \(U_L\), at the right it equals the negative remaining integral parallel to \(U_R\). In the open bend use \(\beta\) as variable. Since \(U_{0,\beta}=-T_0,\ T_{0,\beta}=U_0,\ r'\parallel U_0\), one has
\[
       r=h_\beta U_0+hT_0,\qquad dr=(h_{\beta\beta}+h)U_0\,d\beta .
\]
Here \(h,h_\beta\) are bounded at the two ends (the latter equals \(r\cdot U_0\)); \(h\) vanishes there. Even if \(f\ne0\) on the flat pieces, \(h_{\beta\beta}+h\) is integrable in the open bend because \(f\,d\sigma\) is a finite measure there. One may integrate first on interior subintervals and then take limits.

For the coefficient of \(\rho^2\), use the ordered rotation equation. If the reference frame is \(E_0\), the spatial relative frame \(S=EE_0^{-1}\) obeys \(S'=S[\tau U_0-(\tau^2/k)T_0]_\times\). Here \([b]_\times c=b\times c\). Its second-order logarithmic rotation vector is the sum of a horizontal vector (the direct order-two input) and \(\frac12\int r\times dr\). Its vertical component on an interior section is therefore \(-h h_\beta/2+A(\beta)\), where
\[
                 A(\beta)=\tfrac12\int_0^\beta(h_b^2-h^2)\,db .
\]
The first-order change of direction has zero horizontal component. Expanding \(SU_0\) to second order adds the horizontal part of \(r\times(r\times U_0)/2\). Its \(T_0\) component \(+h h_\beta/2\) cancels the boundary term, and its \(U_0\) component is \(-h^2/2\). The formulas over both straight pieces follow from \(h=0\); the yaw is constant there. Thus the terminal yaw and horizontal position coefficients are exactly
\[
          A(B),\qquad \int_{\sigma_L}^{\sigma_R}
                               [A(\beta)T_0-\tfrac12h^2U_0]\,d\sigma. \tag{2}
\]
They do not involve the horizontal second-order rotation terms from \(k,\tau\). In particular the new true two-dimensional collar contributions of order \(\rho^2\) in \(\tau\) do not change (2).

Choose a nonzero smooth \(h_*\) supported strictly inside the middle of the bend and with \(\int h_*\,d\sigma=0\); two ordinary disjoint bumps with adjusted positive ratio and opposite signs suffice. Use \(f_*=(h_{*,\beta\beta}+h_*)\,d\beta/d\sigma\). The first-order three constraints then hold and \(A_*(B)>0\) by the Dirichlet Poincaré inequality on \((0,B)\), since \(B<\pi\). This sign turns the terminal tangent *toward* the required smaller turn.

Use torsion \(\rho b f_*\) plus the three independent bumps with unknown coefficients and the true collar torsions. The left full pose is the actual left rigid equator pose. The target right frame is that of the actual lower right rigid block, with yaw change
\[
             B-\arcsin(.80(1-\rho^2))=\tfrac43\rho^2+O(\rho^4).
\]
Target the right height \(z_e\). The finite-frame ODE and its end outputs are smooth in \(\rho,b\) and the three coefficients. Impose both horizontal components of the logarithm of the relative endpoint rotation and the terminal height first, by the three-variable implicit function theorem. The three coefficients vanish to order two in \(\rho\), uniformly for \(b\) near any fixed positive value, by the zero first-order constraints. The remaining yaw discrepancy is smooth after division by \(\rho^2\) at zero and has value \(b^2A_*(B)-4/3\) there, by (2). Its derivative at the positive root in \(b\) is nonzero. A second implicit solve pays the exact terminal yaw on a fixed small phase interval. This meets both complete end orientations and both heights exactly. The two horizontal coordinates returned by (1) will be used without changing the material length or either frame.

## A uniform sign in the two horizontal positions

For comparison, were the right equator position the point given by the complete known right rigid block, its order-two coefficient in the horizontal displacement from the left would be
\[
             \int qT_0\,d\sigma-Y\int_0^B q' U_0\,d\beta,\qquad
                      q(\beta)=\tan\beta .
\]
Indeed the underlying lower directrix has coefficient \(\int qT_0dx\) and the offset \(Y n_a\) gives \(-Yq(B)U_R\). Integration of \((qU_0)'=q'U_0-qT_0\) gives the displayed expression. Define \(I(b)=\int_{x(b)}^{.40}T_0\,dx\) only in the monotone bend, and \(U_*=(\cos(B/2),-\sin(B/2),0)\). Fubini in (2), using \(A(B)=q(B)\) and \(d\sigma=dx+Y d\beta\), gives for the actual minus rigid coefficient
\[
  \Delta=\int_0^B(A'-q')I\,d\beta
               +Y\int_0^B A' U_0\,d\beta-\tfrac12\int h^2 U_0\,d\sigma .
                                                                         \tag{3}
\]
The identical constant-angle contributions on the outer straight intervals cancel. We bound (3) for *every* first-order control satisfying the already paid frame and vertical equations. Poincaré and \(2A(B)=8/3\) give
\[
 \int h^2\le {(8/3)B^2\over \pi^2-B^2}<.255,\quad
 \int(A')_-\le .1275,\quad
 \|h\|_\infty^2\le(B/4)\int h_\beta^2<.679 .
\]
The last bound follows by evaluating a zero-endpoint function from its derivative with kernel \({\bf1}_{[0,b]}-b/B\), whose squared norm is \(b(1-b/B)\). Since \(T_0\cdot U_*=\sin(\beta-B/2)\) has just one sign change, \(\operatorname{osc}(I\cdot U_*)<.036\). In detail each material \(x\)-half split by \(\beta=B/2\) has length less than .080: the monotone linear central clock gives at most \(.14(.995)\max(\sin(B/2),.80-\sin(B/2))/.80\) plus the total easing width .0014. Also \(\sin(B/2)=\sqrt{.2}<.448\). The signed measure \(A'-q'\) has zero mass and negative mass at most \(4/3+.1275\); \(U_0\cdot U_*\ge\cos(B/2)=\sqrt{.8}\). Therefore
\[
  \Delta\cdot U_* \ \ge\
 .123[(4/3)\sqrt{.8}-.1275(1-\sqrt{.8})]
 -.036(4/3+.1275)-\tfrac12[.123(.255)+.14(.679)]>.028 .              \tag{4}
\]
This proves for the actual shot a right endpoint shift \(>.028\,\rho^2+o(\rho^2)\) in the indicated coefficient sense. More generally it excludes paying both rigid horizontal coordinates by any uniformly twice differentiable expansion in this \(\rho\) with the same initial equator, same fixed left pose, and the stated right orientation and height. It does not impose differentiability of a permissible time change on arbitrary competitors. The subsequent prism uses the returned horizontal coordinates; inequality (4) is a cost for pursuing this material datum.

## The two actual flat prisms pay the endpoint positions in their own material

On either straight portion let \(x_b=.26\) or .40, and \(p_b=0\) or \(-.80\). The physical reference section is a generalized cylinder at every portion of the material side that is a product. Indeed \((R_1)_x=U_b^1\) is a constant unit vector and \(U_b^1\cdot[R_1(x,y,z)-xU_b^1]=p_bQ(z)+\text{constant}\), since \(U_b^1\cdot N_1=0\). Thus the true Euclidean cylinder coordinates are
\[
       X=x-x_b+p_bQ(z),\qquad v_b=\text{arclength around the original
                          section projected to }(U_b^1)^\perp .
\]
The metric is \(dX^2+dv_b^2\), including the high side. At the low equator \(Q=q=0,\ v_b\) agrees up to origin and orientation with \(v\). The same projection identity holds for the moving lower face with the target \(U_b^a=(\sqrt{1-a^2p_b^2},a p_b,0)\); its projected curve has speed \(\sqrt{1-p_b^2q^2}\) with respect to its material \(z\), exactly as at \(a=1\). Hence it supplies a true same-\(v_b\) lower-face trace and frame. The whole original transverse section is a product at least for \(.182\le x\le .26\) and \(.40\le x\le .697\). On the low wing the same extrusion extends as far as .10 or .90 by the support calculation in R970. We restrict a cylinder to the actual physical product wherever the rest of a full section has already met an oblique end.

Use the periodic rectifying coordinates and frame reconstruction of R962. For clarity, a closed unit-speed transverse curve \(b(\xi)\) with smooth frame \(t,n,B_f\), signed \(t'=k_b n,\ B_f'=-\eta k_b n\), has the immersion
\[
 {\cal F}(X,v_b)=b(\xi)+X(B_f+\eta t)(\xi),\qquad v_b=\xi+X\eta(\xi).
\]
Since \((B_f+\eta t)'=\eta't\), its two columns at fixed Euclidean labels are \(B_f,t\). It is exact through any zeros of \(k_b\) when \(\eta\) is specified there. If \(\sup|X\eta'|<1\) and the closed data agree in frame and position, the circle reparametrization is degree one and invertible throughout the selected axial interval.

At the low equator set \(b\) equal to the actual shot position at \(x_b\), \(B_f=U_b^a,\ t=T_b^a,\ n=N_b^a\), using orientation \((t,n,B_f)\) positive; by (1) the equator is a straight line of direction \(U_b^a\) throughout the adjacent prism. Prescribe on an open neighborhood of the equator and over the whole upper arc signed transverse curvature
\((1+\rho^2)k_b^0(v_b)\) and \(\eta=0\), with \(k_b^0\) the actual signed original curvatures in this cylinder. Integrate the plane frame from the equator, including a small lower arc on either side of the required upper arc. Along the upper low positively bent side this differs on *every open curved subarc* from a rigid original, and \(k_b^0(v_e)=k_e\). The high-side original profile includes the small \(q\) modifications with its true projected arclength. Signed curvatures and a constant binormal make the equations valid also on the top flat intervals. Extend both ends of this prescription a short distance into the two lower curved flanks, if needed. At the opposite lower mouths use the actual moving bottom data including their full placement. Near each bottom mouth continue the original rounded plane curve after registering its initial face frame and position. The transverse original has the same vanishing corner curvature at both mouths (there \(q=0\) or constant); the continuation has \(\eta=0\) and agrees with the actual flat bottom through its two-jet. The part of the bottom with nonconstant \(q\) is prescribed directly as its actual unit curve, with \(B_f=U_b^a,\eta=0\).

The two remaining finite open bent flank intervals can match these end data exactly. Interpolate the curvature controls near their ends to the assigned profiles, then put three compact curvature bumps and three compact \(\eta\) bumps in a fixed strictly curved subarc of each intervening interval. At \(\rho=0\) the whole target is the original closed section. The endpoint Jacobian of the six controls consists, up to signs and nonzero normalizations, of three spatial rotations about the binormal through their support points and three about the true tangent there (the \(\eta\) columns have factor \(k_b^0\ne0\)). This is the actual six-rank criterion of R962/R968: respectively three noncollinear points, and three independent tangent-line coordinates in the plane, since an open curved arc has neither parallel nor concurrent tangent lines. Smooth compact pulses sufficiently concentrated at those points preserve the rank. Small changes of the incoming pose/curvature and outgoing full pose are shot by the finite inverse theorem, independently on both gaps of each prism. The prescribed data differ from the original by \(O(\rho^2)\): the intermediate equator has \(O(\rho)\) out-of-plane bending, but both terminal frames and heights are exactly prescribed and its returned horizontal positions differ by \(O(\rho^2)\). The correction controls are therefore \(O(\rho^2)\) in each fixed differentiability norm on these compact supports. In particular \(\sup|X\eta'|<1/2\) over *all* these prism lengths at small \(\rho\). Whole curve, frame, period and all overlap jets match by the unchanged end collars. Along the low equator \(\eta=0\) on an open interval and the new surface is a genuine circular-direction cylinder there, with the exact returned position, \(k=(1+\rho^2)k_e,\tau=0\) in (1). These two surfaces pay their own Cartesian first forms and actual axial displacements. Each has an entire periodic section wherever the real shell does. The original face values there have not been shifted along with the equator.

## Strong initial continuity across the real \(K=0\) entrances

We give the promised two-dimensional entrance fields for the shot. Near the low equator \(g=H^2dx^2+dv^2\) on both sides of either \(x_b\), with \(y(v),z(v)\) analytic even through the transverse curvature-sign change: on the core the analytic graph used to obtain \(k_e\) is valid near its low extremum, and its two support offsets and arclength chart are analytic and regular. On this neighborhood choose \(k>0\), \(T=F_v,\ n=T_v/k,\ U=T\times n\). The exact curves at fixed \(x\) are material geodesics, and the coordinate velocity is \(F_x=HU\). Comparing derivatives of the Frenet frame gives
\[
 \begin{split}
 k_x&=2H_v\tau+H\tau_v,\\
 \tau_x&=-\partial_v[(H_{vv}-H\tau^2)/k]-k H_v .
 \end{split}                                                          \tag{5}
\]
Here \(\tau=II(U,T)\), the negative of the usual signed Frenet torsion for \((T,n,U)\). Indeed \(T_x=H_v U+H\tau n,\ n_x=-H\tau T+\omega U,\ U_x=-H_v T-\omega n\), with \(\omega=(H_{vv}-H\tau^2)/k\). These identities commute with \(T_v=kn,\ n_v=-kT-\tau U,\ U_v=\tau n\) exactly when (5) holds. They integrate, together with \(F_v=T,F_x=HU\), to the Cartesian field with \(g\) and with \(II(U,U)=-\omega/H=(K+\tau^2)/k\). Thus the planar assumption on individual fibers has been removed.

Initialize (5) on the two actual prism cuts by \((1+\rho^2)k_\Gamma(v),0\), with the just prescribed plane-frame data at the equator; the calculation of \(k,\tau\) is independent of the absolute rigid pose. Locally in \(x\) it has an analytic-in-\(v\) solution with uniform \(x,v\) widths over a small fixed \(\rho\) interval. The clock \(\kappa_1(x)\) is sufficiently smooth but need not be analytic in \(x\) at a straight/bend join. One direct proof uses the Taylor coefficient norm in a complex \(v\)-disk about \(v_e\). Choose a disk \(r_0>0\) with all reference coefficients and \(1/k_\Gamma\) bounded in that product norm. On a small fixed ball for \(k-k_\Gamma,\tau\), the geometric inverse series bounds \(1/k\). The right side of (5), expanded as affine in \(k_v,\tau_v\), has uniformly bounded analytic-norm principal matrices and lower terms for all small \(\rho\), including complex \(\rho\) in a small fixed disk. Project the two unknown Taylor series and the full right side to orders at most \(m\) in the disk variable; evolve the resulting ordinary equations in the real \(x\) variable in either direction. On \(r=r_0-L|x-x_b|\) the absolute coefficient norm has upper derivative bounded by a fixed constant plus \((C-L)\partial_r\) of the sum norm, since \(\|f_v\|_r=\partial_r\|f\|_r\), projections are contractions and products have norm at most the product. Apply this to \(k-k_\Gamma,\tau\), taking \(L>C\); after shortening the \(x\) interval, all truncations stay in the small ball and \(r>r_0/2\). Finite exceptional initial \(m\) may be discarded. Normal convergence along a subsequence on smaller \(v,\rho\) disks follows from these uniform bounds and the ODE bounds for \(\partial_x\) there. Products, inverse and derivatives converge and the projection tails vanish uniformly on smaller disks. Uniqueness follows by the same shrinking-disk difference estimate: on another slightly smaller disk the derivatives of one solution are bounded and the differences of the principal matrices are Lipschitz in the difference norm. Gronwall with zero initial difference gives equality. This also gives the same solution when initialized from the prism side, and holomorphic dependence on \(\rho\). At \(\rho=0\) the unique solution is \(k_\Gamma,0\); the input is even in \(\rho\), so the discrepancies on smaller real rectangles are \(O(\rho^2)\). The spatial frame reconstructed from (5) depends strongly in \(C^2\) on the same parameters.

Take the \(k,\tau\) of these real fields on the equator over fixed small entrance intervals and use their smooth cutoffs farther inside the bend as specified before (2), leaving open collars of exact equality. No angular eigenvalue or factor \(K\) was divided out. For either initial end frame the actual equator of its collar integrates exactly (1). At the right one can compute (5) in a normalized end pose first; the complete end frame/position returned by the central shot are then imposed by a single rigid registration of that particular collar. Its data coincide with the true periodic right prism along their common cut and with the shot along its equator. Thus neither these collars nor the prism curves are attached to independently chosen, inconsistent equator data. In particular this gives full two-dimensional isometry on true neighborhoods meeting both sides of the zero-\(K\) curve at the two ends of the bend, uniformly through the initial phase.

On the remaining equator (1) gives all the material two-jets: \(F_x=HU,\ F_v=T,\ F_{xv}=H_vU+H\tau N,\ F_{vv}=kN,\ F_{xx}=H_xU+H U_x\), with \(U_x\) from (1). These jets satisfy pointwise Gauss and the moving-frame identities along that entire material line. They alone do not integrate the neighboring interior wings. For example one can extend them to actual Cartesian comparison positions there by using their indicated second Taylor polynomial in \(v-v_e\) and adding the original field minus its own second Taylor polynomial; this construction fixes the initial surface but does not prove either Gram on its open complement. The two-dimensional sets certified here are the real periodic prisms, the moving lower face, and the entrance rectangles of (5). A later global solution must solve (5) or an equivalent pair of equations across the remaining full upper and lower sectors, determine the true corner caps, control whole-surface reach and held displacement, and pay the macroscopic interval beyond this initial branch. No positive-tolerance or all-phase macro certificate is inferred from the endpoint expansion.
