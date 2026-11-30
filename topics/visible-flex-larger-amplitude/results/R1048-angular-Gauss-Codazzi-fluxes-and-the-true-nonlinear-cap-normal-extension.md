# R1048. Angular Gauss–Codazzi fluxes and a true normal extension of the relocated cap across each elliptic shoulder lip

Consider the analytic R1035 signed section and radial extension with the R1042 placement \(w=4.70,\ell_b=.05\). Keep both longitudinal copies and both axial sides. The material angular arcs are the one descending S on one arm and the two descending S intervals on the other, in the sign convention for positive angular curvature below. For every phase from \(\tau=0\) through \(\tau=1\), every point of these twelve open components admits a *single explicit Cartesian field* through the complete flat lip and the last .060 of the adjoining curved shoulder. Its relative first-form error against the original metric is less than \(1.6\,10^{-8}\) in operator norm and both absolute principal curvatures are less than .989. The field uses the actual nonconstant cap normal at each two-dimensional material point. It equals the prescribed cap on the flat lip and has its actual first and second derivatives there. At phase zero it equals the prescribed original field at every point of the construction.

There is also an exact local isometry for the same analytic, nonconstant cap Cauchy data near each interior analytic boundary point at each positive phase. Its guaranteed width can depend on phase and point. We derive two identities which identify exactly what angular variation a full-width exact continuation would have to pay. An explicit full-width exact comparison is available when the angular boundary data are invariant under translations in arclength on a constant-curvature angular component. The actual proposed caps need the angular terms. No floating-point field, globally embedded shoulder or global normal tube is certified by these local constructions.

## Complete boundary points and the material metric

On each indicated component use unit angular arclength \(s\) of the original plane curve \(q(s)\), its tangent \(t\), its unit inward normal \(j\), and signed \(\kappa\) chosen so \(j_s=-\kappa t\). The coordinates of the cap material are planar, denoted \((X,Z)\). The developed point of the original shoulder is
\[
 W(s,u)=q(s)+d(u)j(s),\qquad W_s=Ht,\quad W_u=\sin\alpha\,j,\quad H=1-\kappa(s)d(u).
\]
Here \(d'=\sin\alpha,\ p'=\cos\alpha\). The physical reference on side \(\sigma\) uses height \(\sigma(B+p(u))\). Its metric is exactly \(H^2ds^2+du^2\). Let \(u_f=L-.001\). On \(u_f\le u\le L\) one has \(\alpha=\pi/2,\ p=p_L\). For \(x=u_f-u\) with \(0\le x\le .060\), the final Turn has radius 1.012, its endpoint rate is zero, and the rate on the entire sector is between zero and \(1/1.012\). Thus
\[
 0\le\pi/2-\alpha(u)\le x/1.012,\qquad
 0\le Y=p_L-p(u)\le x^2/(2\cdot1.012)<.0018.
\]
The last bound is also valid with equality \(Y=0\) on the flat lip. Throughout these arcs \(0\le\kappa\le1/1.18,\ d_L<1.135,\ |\theta|<.271\) with the appropriate signs under reflection. Hence \(H_f>.038\). The support of the later angular shortening clock does not meet any of these arcs. These are the true original material coordinates, including the short angular rate transitions at either end.

The exact prescribed upper or lower cap maps its material plane by \(P_\tau(W)\). Denote by \(n_\tau(W)\) its unit normal agreeing with \(-\sigma e_Y\) at phase zero. Take this cap map and normal on the indicated extended material regions using the same foot equation and frame as on the cap itself. R1042 gives the true positive-half foot intervals on the full flat lip across the three components,
\[
 (5.31,5.54),\quad(3.89,4.11),\quad(5.05,5.27).
\]
The negative-half statement follows by the actual paired reflection. The two axial sides have the same foot equation at the same planar material marks.

The material equation for positive foot \(S\) is \(X=S+(Z-2)\eta(S)\). On these shallow-clock pieces \(|\eta|<.201,\ |\eta'|<8\,2^{-16}\) as in R1042. On the extended strip \(|Z-2|<4.6\): before the three angular turns the original center ordinate changes by at most \(5(.020001)\) from 3.05, and through all three turns by at most \(1.181\sin .271\). The inward offset magnitude is at least \((1.13-.061)\cos .271\) on the extended strip. The planar coordinate remains on the same axial side of the material centerline and its magnitude is below 2.45. Consequently \(D=1+(Z-2)\eta'>.999\). On varying \(d\) at fixed \(s\),
\[
 |S_d|=|j_X-\eta j_Z|/D\le(\sin .271+.201)/.999<.470 .
\]
Each magnitude moves less than .0282 on the additional radial width. Starting on the real lip, the positive local label \(q_c=|S|-2.35\) stays in \((1.511,3.219)\). The shallow rise occupies \(b_c+.12<1.448\) through \(b_c+1.90>3.226\), where \(1.326<b_c<1.328\). A first-exit argument proves the derivative estimate throughout, without assuming the foot remains in its original piece in order to conclude that fact. The material inverse is therefore single-valued on the same physical cap extension, with strict slack on all three widths. Signed reflections transport all the estimates to their paired components.

## Two angular fluxes for an exact continuation

For any exact isometric immersion put \(e_1=H^{-1}\partial_s,e_2=\partial_u\) and \(a=II(e_1,e_1), b=II(e_1,e_2), c=II(e_2,e_2)\). The Gaussian curvature from the independent metric is \(K=-H_{uu}/H\). In these coordinates \(\nabla_{e_1}e_1=-(H_u/H)e_2,\ \nabla_{e_1}e_2=(H_u/H)e_1,\ \nabla_{e_2}e_i=0\), even for \(s\)-dependent \(\kappa\). The full equations read
\[
 ac-b^2=K,\qquad a_u=b_s/H+(H_u/H)(c-a),\qquad b_u=c_s/H-2(H_u/H)b.
\]
No principal-direction assumption enters. Define
\[
 J=H^2b,\qquad E=H^2a^2+H_u^2+J^2/H^2 .
\]
Then
\[
 J_u=Hc_s,\qquad E_u=2H(a b_s+b c_s).
\]
Indeed \((H^2a^2)_u=2Ha b_s+2HH_u(K+b^2)\). The two terms involving \(K,b^2\) cancel with the derivatives of \(H_u^2,J^2/H^2\) using Gauss and the first flux. These identities are local on every smooth material cell and integrate across any smooth shared radial boundary by continuity. For example \(J(s,u)=J(s,u_f)+\int_{u_f}^u Hc_s\,dv\), and \(E\) has its respective full integral with the same limits. A construction with independently frozen one-dimensional material traces that omits these fluxes generally fails the two-dimensional equations; the formulas specify the missed quantities.

On the open constant-speed interior of any of the three descending angular arcs, \(\kappa>0\) is constant and \(H\) depends only on \(u\). Given actual admissible boundary values \(a_f>0,\ b_f,\ c_f=b_f^2/a_f\) *constant along that angular interval*, the conserved \(J=H_f^2b_f\) and \(E=H_f^2a_f^2+\kappa^2+J^2/H_f^2\) give explicitly
\[
 b=J/H^2,\qquad
 a=\frac{\sqrt{H_f^2a_f^2+\kappa^2\cos^2\alpha+J^2(H_f^{-2}-H^{-2})}}{H},
 \qquad c=(K+b^2)/a .
\]
Along the entire shoulder \(d(u)\le d(u_f)\) for \(u\le u_f\) in the R1035 radial clock, hence \(H\ge H_f\) and the radical is positive. At the boundary these forms coincide with all the given entries. Direct differentiation gives Codazzi, and the last expression gives Gauss. Integrating the Gauss–Weingarten system on a simply connected rectangle realizes these forms by a regular immersion up to the prescribed initial rigid frame. This gives a full radial interval, not global embeddedness or the other mouth condition. It is a useful exact full-width comparison for a fixed station's values; the true varying boundary cannot all be matched by this invariant ansatz.

For the actual boundary \(a_f>0\) at each positive phase. Its value is the true nonzero cap principal curvature times the square of the tangential projection on its non-ruling direction \((1,-\eta)/\sqrt{1+\eta^2}\). That projection has magnitude greater than \((\cos .271-.201\sin .271)/\sqrt{1+.201^2}>.88\). On the rim itself the shallow variable \(v=(q_c-b_c-.12)/1.78\) stays in \((.04,.985)\). Therefore \(30 v^2(1-v)^2>.006\), and the curvature formula below even gives \(a_f>8\,10^{-9}\tau\). Within an open angular analytic clock cell and at fixed \(\tau>0\), substitute \(c=(K+b^2)/a\) in the two Codazzi equations. This is a first-order system solved for \(a_u,b_u\), with an analytic right side in the tangential first derivatives and nonzero denominator on the boundary. The true terminal radial soft clock has a one-sided analytic expression through its stop. The analytic Cauchy theorem gives a solution into that side. Its initial angular frame and boundary position and derivative are the known cap's, and the fundamental equations develop the actual Cartesian immersion. At \(u_f\) the metric connections agree with the flat side, \(K=0\), and the entire second form agrees with the cap's, hence the glued position has matching six-jets. A compact subinterval of one analytic angular cell and \(\tau\) bounded away from zero admit a common local neighborhood by the parameter version and finite covering. This exact argument supplies no uniform radial width across a clock join or down to \(\tau=0\). The explicit collar below deals directly with those cases at the stated positive tolerance.

## Physical shape and its first derivative on the actual shallow cap

Use the material plane coordinates \(X,Z\) here and let \({\cal S}\) be the signed shape operator of the developed cap with respect to \(n_\tau\). Since \(P\) is an isometry of the flat plane, this operator is represented in an ordinary orthonormal Cartesian frame by
\[
 {\cal S}=k_*\,w\otimes w,\quad w=(1,-\eta)/\sqrt{1+\eta^2},\qquad
 k_*={k(1+\eta^2)\over D},\qquad k=-\tau r' T\cdot m.
\]
The material ruling is \((\eta,1)\). The vector \(T\) is the actual transported tangent and \(m=\partial_r n/\tau\) with the continuous value at \(\tau=0\). All estimates below are for the analytical transport, for every \(\tau\in[0,1]\) and for the whole strip previously enclosed. The material derivatives of this operator matter for true second derivatives of the thickened surface.

On the shallow piece \(r=A-\nu+\nu S_5(v)\), \(A=1.25,\ \nu=2^{-18},\ v=(q_c-b_c-.12)/1.78\), with \(\max S'_5=1.875\) and \(|S''_5|\le60\). Thus \(|r'|<4.1\,10^{-6}\), \(|r''|<7.3\,10^{-5}\). In the spherical input write
\[
 \beta=\arctan .20\ \pm 2^{-16} z^3(1-z)^3,\quad z=r/A,\quad
 V=\cos\beta\,e_X-\sin\beta\,e_Z,\quad
 m=\sin(\tau r)e_Y-\cos(\tau r)V-h_\tau(r)\beta_r V_\beta,
 \quad h_\tau(r)=\sin(\tau r)/\tau .
\]
The zero-phase value is \(h_0(r)=r\). On \(0\le z\le1\), the sums of absolute coefficients of the first three differentiated polynomials \(z^3-3z^4+3z^5-z^6\) are respectively 36,132,378. Conservative corresponding bounds on \(|\beta_r|,|\beta_{rr}|,|\beta_{rrr}|\) are .00056,.0021,.0058. Using \(|h_\tau|\le1.25,\ |h_\tau'|,|h_\tau''|\le1\) gives \(|m|<1.001,\ |m_r|<4,\ |m_{rr}|<10\). For instance the first two terms of \(m\) have norm one; for their derivative the contributions with fixed \(V\) have norm at most one and the moving \(V\) adds at most \(|\beta_r|\). A second derivative adds at most \(2|\beta_r|+|\beta_{rr}|+\beta_r^2\) to the fixed-\(V\) bound one. Differentiating the last product uses precisely the three displayed \(\beta\) derivatives. Also \(|m|\ge1\) since \(V_\beta\) is perpendicular to the first two terms.

Parallel transport gives \(T_r=-\tau (T\cdot m)n\), \(D_0=n\times T\), where here \(D_0\) is a tangent frame vector and not the material denominator \(D\) or the initial diameter. Consequently \(|T_r|<1.001,\ |T_{rr}|<6.1,\ |(D_0)_r|<2.002,\ |(D_0)_{rr}|<15\). For instance \(|T_{rr}|\le |T_r||m|+|m_r|+|m|^2<6.01\) and \(|(D_0)_{rr}|\le|n_{rr}|+2|n_r||T_r|+|T_{rr}|<13\). Define \(a_0=T\cdot m,\ d_0=D_0\cdot m\); then \(d_0=-\eta a_0\). Their squared sum equals \(|m|^2\), so \(|a_0|\ge1/\sqrt{1+.201^2}>.980\). It has the original negative sign by continuity from the initial orientation and cannot vanish. These facts also justify the strict positive lower boundary values used in the exact Cauchy construction above. Product differentiation gives
\[
 |(a_0)_r|<5.01,\quad |(d_0)_r|<6.01,\quad
 |(a_0)_{rr}|<24.2,\quad |(d_0)_{rr}|<41.2.
\]
Two derivatives of \(\eta a_0=-d_0\) now give \(|\eta_r|<8,\ |\eta_{rr}|<140\), uniformly in phase. Therefore as a function of the true cap foot \(|\eta_S|<3.3\,10^{-5},\ |\eta_{SS}|<.00059\), and \(|k_S|<7.4\,10^{-5}\). Reflecting the actual cap or reversing the paired parameter preserves these absolute bounds. They concern only the shallow interval on which the preceding foot estimates have placed the entire physical strip.

For derivatives in the original planar material coordinates, \(\nabla S=(1,-\eta)/D\), hence \(|\nabla S|<1.023\) and
\[
 |\nabla D|\le|\eta_S|+4.6|\eta_{SS}|\,|\nabla S|<.00283,\qquad
 |\nabla w|\le|\eta_S|\,|\nabla S|<.000034.
\]
The explicit quotient for \(k_*\) now gives
\[
 |k_*|<4.3\,10^{-6},\quad
 |\nabla k_*|\le
 { (1+\eta^2)|k_S|+2|k\eta\eta_S|\over D}\,|\nabla S|
       + {|k_*|\,|\nabla D|\over D} <.000081 .
\]
As a result \(\|{\cal S}\|<4.3\,10^{-6}\) and
\(\sup_{|v|=1}\|D_v{\cal S}\|<.001\). These are uniform bounds on the true two-dimensional material neighborhood and do not rely on a single directional curvature or a claim that the nonconstant cap direction is fixed.

## A complete all-phase material band

Define on the planar development times its normal-height coordinate the map
\[
  \Phi_\tau(W,Y)=P_\tau(W)+Y n_\tau(W),\qquad
  F_\tau(s,u)=\Phi_\tau(W(s,u),p_L-p(u)).
\]
This is one Cartesian definition for all the indicated arcs, both sides, all points of the .060 wide strip, and the adjoining flat lip. The factors have open neighborhoods in the same shallow cap piece, so the field extends across the ends of each specified angular arc even though the sign of the material Gaussian curvature can change outside it. It is not an angularly invariant field or a collection of independently frozen normal samples. The reflection defining the other cap sends both \(P_\tau\) and its consistently chosen \(n_\tau\) to the corresponding choices.

For \(v\) a Cartesian planar differential and \(z\) a height differential,
\[
 D\Phi(v,z)=DP(I-Y{\cal S})v+z n,\qquad
 |D\Phi(v,z)|^2=|(I-Y{\cal S})v|^2+z^2 .
\]
The graph \((W,p_L-p)\) in this Euclidean three-space has exactly the original metric \(g_*\). it is the original meridian embedding followed by a rigid change of the vertical coordinate. Write \(\epsilon_0=.0018(4.3\,10^{-6})\). On restriction to any of its tangent two-planes,
\[
 \|g_*^{-1/2}(F_\tau^*e-g_*)g_*^{-1/2}\|_{\rm op}
 \le 2\epsilon_0+\epsilon_0^2 <1.6\,10^{-8}.
\]
This controls both pure entries and the mixed entry together. At \(\tau=0\), \(P\) is the specified original plane and \(n=-\sigma e_Y\), giving identically the original Cartesian shoulder \(W+\sigma(B+p)e_Y\). On the flat material lip \(Y,Y_u,Y_{uu}=0\), as \(p'=\cos\alpha=0\) and \(\alpha'=0\) at its boundary. All six spatial two-jet components then agree across the flat front with the actual cap extension in the original material variables; the \(s\) and \(u\) derivatives of \(W\) in this statement are retained. The same cap expression continues to the actual disk. The time-dependent frame, inverse foot and explicit graph are continuous through phase zero including their spatial two-jets.

For the principal-curvature estimate, the Euclidean material plane has zero Cartesian Christoffel symbols under \(P\). Therefore
\[
 D^2P[v,v]=\langle{\cal S}v,v\rangle n,\qquad
 D^2n[v,v]=-DP((D_v{\cal S})v)-|{\cal S}v|^2 n .
\]
The ambient second derivative on any unit \((v,z)\) satisfies
\[
 |D^2\Phi[(v,z),(v,z)]|
 \le 3(4.3\,10^{-6})+.0018\bigl(.001+(4.3\,10^{-6})^2\bigr).
\]
The two respective absolute principal curvatures of the initial graph are \(|\alpha'|\) and \(\kappa\cos\alpha/H\). For the second, since \(\sin\alpha>.998\) on the strip and \(H_f>.038\),
\[
 H\ge .038+.998\kappa x,\qquad
 {\kappa\cos\alpha\over H}\le {\kappa x/1.012\over .038+.998\kappa x}<.58
\]
also if \(\kappa=0\). The first is at most \(1/1.012\). In any original unit direction use an original metric geodesic at the point. The absolute Euclidean acceleration of that graph along the geodesic is bounded by \(1/1.012\). After applying \(\Phi\), the component normal to the new surface, divided by its actual squared speed, is at most
\[
 { (1+\epsilon_0)/1.012+3(4.3\,10^{-6})
        +.0018(.001+(4.3\,10^{-6})^2)\over(1-\epsilon_0)^2}<.989 .
\]
Taking the supremum over tangent directions proves the full operator bound. No replacement of the spatial curvature of a general surface curve by a principal curvature was used.

The exact flux identities and the constructed band serve different purposes. Any proposed exact extension with true boundary data on a larger radial interval must supply the \(s\)-derivative fluxes and match the other end. The graph above directly supplies a nonzero, quantitatively controlled radius into the curved material for the actual cap, including small positive times. The proof pays no curvature bound in a proposed transition farther into the free shoulder, no nonlocal normal pair between the band and the remainder, and no IEEE or cardinal interpolation error. A finite implementation can use the derivative of its own finite cap to define its normal. To obtain second derivatives of \(P+Yn_P\) in this way it must also supply the requisite third derivatives of the very same physical cap, or a separately proved compatible representation. Sampling an analytical normal on an unrelated interpolated cap does not establish the claimed derivative bounds.

Sources: R945 true signed clocks and original radial profile (Git 9ac8a92d281f809d67d2c71c694a4fcf2c096716), R1035 analytical angular and axial reference (Git 836b87eb8efaf72495c6cd0546da15009fea9960), R1042 lip propagation and foot intervals (Git 01b76b5b1960435ba6d0e617fd3f5391ac525688), R1045 whole-image diameter estimate (Git 650692fbcccd64f75f7033782afc12621f2f8bb9). Run129 delivery c889ef3e93bb8108e2b6e451ae90594fdaa6432d retains its original finite cap, full angular data and unfrozen whole-field checks; this proof concerns the stated analytic extension.
