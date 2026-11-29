# R1036. One wide finite-angle sphere has its full normal tube, its macroscopic held image and both angular metric entries, with a sharp remaining radial cost

This is a different fixed body from Run 125. It remedies the real principal-curvature excess of the R1033 initial words. The positive radius estimate uses all ordered pairs of the entire closed image, uniformly through the full rotation. We also identify which genuine physical variation the remaining metric equation needs. In the centered-spherical subclass a whole relative tolerance bound forces the aperture inclination to be small even if the circular shape of the parallels was not imposed.

## Two actual pulses and their full spatial endpoints

Use \(a=1.65,\ b=4.65,\ w=b-a=3,\ m=(a+b)/2=3.15,\ A=.595,\ t=(r-a)/w\). With respect to the material axes put
\[
 U(r)=A\sin^2(\pi t)(1,\sqrt6\cos(\pi t),0),\quad
 \omega=U/r,\quad S'(r)=S(r)[\omega(r)]_\times,\quad S(b)=I.          \tag{1}
\]
Here \([v]_\times x=v\times x\). Extend \(S\) constantly to the inner disk and beyond \(b\). The pulses and their first derivatives vanish at both ends. Orthogonality and determinant one follow from the actual matrix differential equation with this terminal value. The rotation at the inner end is \(S=S(a)\); it can include a small spin about the disk normal. We do not change the material angular labels at either end.

Let \(e=(\cos\psi,\sin\psi,0)\). The active surface \(F(r,\psi)=r S(r)e\) and its genuine centered disk have their full angular period and their two rigid planar jets at the seams. Writing \(v=U_x\sin\psi-U_y\cos\psi\) gives
\[
 S(r)^TF_r=e+v e_z,\qquad S(r)^TF_\psi=r e_\psi,\qquad
 g_{\psi\psi}=r^2,\quad g_{r\psi}=0,\quad g_{rr}=1+v^2.              \tag{2}
\]
In the exterior frame the whole joint at phase \(\alpha\in[0,\pi]\) is \(Q_\alpha F(r,\psi-\alpha)\); the outer shell stays fixed. Here \(Q_\alpha\) is the vertical rotation. Then everywhere apply \(S(Q_\alpha S Q_{-\alpha})^{-1}\) to hold the true labeled disk pointwise. This body is strong \(C^2\) continuous. All angles, endpoints and the size of the body are finite.

Here are bounds for the *actual* inclination \(\theta\) of \(S e_z\), including the effects of the noncommuting pulses. Set \(J=\int_a^b\omega_x\,dr>0\), \(J_y=\int_a^b\omega_y\,dr\), \(T=\int_a^b|\omega|\,dr\). Orthogonality about the midpoint and direct trigonometric integration give
\[
 \int_a^b U_x^2=\int_a^b U_y^2=9A^2/8,\quad
 \int_a^b U_xU_y=0,\quad T\le (3A/2)\sqrt{1/a-1/b}<.560.             \tag{3}
\]
Each integral in (3) is with respect to \(dr\). For instance \(\int_0^1\sin^4(\pi t)\cos^2(\pi t)\,dt=1/16\). Put \(c=w/(2m)\), \(s=2t-1\). Pairing the reciprocals of \(r=m(1+cs)\) and its reflection gives
\[
 {Aw\over2m}\le J \le {Aw\over2m}
 \left[1+{c^2\over1-c^2}\Big({1\over3}-{2\over\pi^2}\Big)\right]<.295,
 \qquad |J_y|\le {\sqrt6 Aw\over m}{c\over1-c^2}{8\over9\pi^2}<.078.
\]
Indeed \((1-c^2s^2)^{-1}\le1+c^2s^2/(1-c^2)\); the weighted moment of \(s^2\) is \(\int_0^1s^2\sin^2(\pi t)dt=1/6-1/\pi^2\). The odd part uses \(\int_0^1(1-2t)\sin^2(\pi t)\cos(\pi t)dt=8/(9\pi^2)\) by integration by parts.

Write \(h(r)=S(r)^Te_z\). Its derivative is \(-\omega\times h\); the \(y\) component has derivative \(\omega_x h_z\). Since \(|\omega|\le\sqrt7\,\omega_x\) and \(T<.560\), we have \(h_z(r)\ge\cos(\sqrt7\int_r^b\omega_x)>0\). Consequently
\[
 \sin\theta\ge |h_y(a)|\ge {\sin(\sqrt7 J)\over\sqrt7}>.256,\qquad
 \theta\le T<.560<\pi/4.                                             \tag{4}
\]
The lower bound uses \(J\ge .595(1.5)/3.15\), the monotonicity on the indicated interval, and \(\sin u\ge u-u^3/6\). Conjugating the original construction by a single horizontal yaw now places the nonzero inclination in the \(xz\) plane, on the side for which the terminal held-frame rotation lifts the positive \(x\) tip. The terminal spatial registration is \(S Q_\pi S^{-1}Q_\pi\), the product of half-turns about \(Se_z,e_z\); its rotation angle is \(2\theta\). This explains why no unproved zero spin of the disk is required.

We also need the displacement of *every actual rim label*, allowing the spin. In the actual quaternion ODE the horizontal part of the angular velocity has no \(z\) component. Starting at identity and writing \(l\le T\) for the already traveled angular length, the vector part of the unit quaternion has norm \(\le l/2\), its scalar differs from one by \(\le l^2/8\), and its \(z\) component has norm \(\le l^2/8\), by integrating \(|q_H||\omega|/2\). The horizontal quaternion components therefore differ from the signed horizontal primitive \(\frac12\int\omega\) by at most \(T^3/24\): their differential has error at most \((l^2/8+l^2/8)|\omega|/2\). Signs from traveling backwards affect none of the norms. It follows that
\[
 \|S-I\|_{\rm op}\le
 2\sqrt{\left(\sqrt{J^2+J_y^2}/2+T^3/24\right)^2+(T^2/8)^2}<.335.  \tag{5}
\]
For any marked initial ray the two endpoints at any phase thus have distance at most \(\sqrt{w^2+ab(.335)^2}<3.142\). On the other hand direct integration of (2) and (3) gives for every initial \(\psi\)
\[
 L_0(\psi)\ge w+\frac{9A^2/8}{1+\sqrt{1+M^2}}>3.178,\qquad
 M=A\sqrt{343/243}<.708 .
\]
The bound on \(M\) follows by maximizing \(y^2(7-6y)\) with \(y=\sin^2(\pi t)\). Thus all the material meridians have a positive full-phase chord reserve, on the same word used for the geometry. This includes possible relative twist of the end labels.

## Direct global supporting normal balls

Define the actual unit normal of the auxiliary parallel planes by \(n(r)=S(r)e_z\), extended constantly outside the radial interval as above. The following **single ambient function**, including away from the surface, will bound all pairs between the moving and stationary upper faces:
\[
                   f(X)=n(|X|)\cdot X .
\]
It is linear near the origin. On its zero set put \(r=|X|,\ v=X/r\); then \(Df=n+(n'\cdot X)v\) and \(|Df|\ge1\) since \(n\cdot v=0\). At a general ambient point, in the decomposition \(\mathbb R v\oplus v^\perp\), its exact Hessian is
\[
 \begin{pmatrix}
       (r n''+2n')\cdot v & (P_{v^\perp}n')^T\\
       P_{v^\perp}n' & (n'\cdot v)I
 \end{pmatrix}.
\]
From (1), \(|n'|=|U|/r\) and
\[
 |r n''+2n'|^2=|U'+U/r|^2+|U|^4/r^2 .
\]
Here the first summand is the squared length of a horizontal vector and the second is the vertical term from \(\omega\times(\omega\times e_z)\) in the body frame. Hence the induced Hessian norm is at most
\[
 \max\left\{\sqrt{(|U'|+|U|/r)^2+|U|^4/r^2},\, |U|/r\right\}+|U|/r.
\]
It is \(<2.08\) in the full ambient space. Details of the numerical allowances follow. The squared derivative in units \((A\pi/3)^2\) is \(P(y)=28y-76y^2+54y^3\). On \([0,1]\), \(6-P(y)=(1-y)(54y^2-22y+6)\ge0\), so \(|U'|<1.527\). For \(r\ge2.65\) insert \(|U|<.708\) and \(r\ge2.65\) in the previous display; the result is less than 2.074. For \(r\le2.65\) one has \(y\le.75\) and \(P(y)<3.5\), for example by evaluating the two roots of \(P'=28-152y+162y^2\) and the two endpoints. Thus \(|U'|<1.167\). On \([2.25,2.65]\) use \(|U|<.708\); on \([1.65,2.25]\) one has \(y<.346\), hence \(|U|\le A\sqrt7\cdot.346<.546\). The bounds in the last two intervals are both less than 1.86. Outside \([a,b]\) the Hessian is zero; continuity at the two true endpoints follows from (1). Conjugation by a horizontal rotation, or subsequent common rigid registration, preserves all these estimates.

The whole upper disk through the outer roof is in \(\{f=0\}\): the annulus is the single great circle in each physical sphere of radius \(r\), the inner disk is in the constant plane of \(n(a)\), and the remainder of the upper roof is in \(z=0\). At every such point its two unit normals are \(\pm Df/|Df|\). Taylor's formula along the actual *three-dimensional chord* between any two such points now gives
\[
         2|(Y-X)\cdot N_X|\le 2.08\,|Y-X|^2.                         \tag{6}
\]
This argument uses the ambient Hessian on the whole connecting segment. In particular it avoids trying to extract a global ball from curvature alone. Also, for all points of the active part in the exterior frame
\[
 |Z|\le r\int_r^b|\omega|\,dr
 \le\sqrt{(9A^2/4)\,r(1-r/b)}\le (3A/4)\sqrt b<.964 .                \tag{7}
\]
The material radius on the inner disk is \(\le a\), so its maximum satisfies the same bound at \(a\). This holds at every group phase.

We specify a whole rigid outside with room for (6), rather than assuming some cap whose cross-pairs are unknown. Its top ellipse \(E\) has horizontal extrema \(-5.75\) and \(8.5\) along \(x\), center \((1.375,0)\), semiaxes \(7.125,6.8\). Its horizontal disk of radius \(5.75\) centered at the origin is contained in \(E\): the ellipse support as a function of \(u=v_x\) of a horizontal unit direction is \(1.375u+\sqrt{6.8^2+(7.125^2-6.8^2)u^2}\), increasing on \([-1,1]\). First build a convex solid \(K\) whose planar roof is this ellipse at \(z=-.55\), and whose reflected planar floor is at \(z=-1.65\). Its upper rounded edge goes outside \(E\) along the horizontal outward unit normals. In the plane of each such normal and the vertical take a unit-speed turn from horizontal outward to vertical down over length .025; prescribe nonnegative smooth curvature of integral \(\pi/2\) by normalizing the bump \(\exp[-1/(u(1-u))]\) on \(0<u<1\), zero elsewhere, with \(u\) the fraction of arclength. Then use a vertical segment and a reflected lower turn to the floor. The straight vertical segment is positive since each short turn drops by at most .025. The coordinate \(d(z)\) of outward horizontal offset is nonnegative, at most .025, and concave as a function of height: on the turns \(d'(z)=-\cot\gamma,\ d''(z)=-\gamma_l/\sin^3\gamma\le0\), \(\gamma\) being the downward tangent angle. Thus the horizontal slices \(E+\overline B^{\,2}_{d(z)}\) give a convex solid. The closed boundary is smooth through its actual planar and cylindrical joins since curvature and all its endpoint derivatives vanish. Outward normal offsets of the ellipse are smooth and injective.

Use the actual outer boundary of \(K+\overline B^{\,3}_{.55}\), whose roof and floor are now at \(0,-2.20\). For each point \(p\) there the ball of radius .55 inside tangent at \(p\) comes from the nearest point of \(K\); the exterior tangent plane supports the entire convex solid. Both signed ordered normal-chord inequalities with radius .55 follow directly. This boundary is smooth since the outward parallel normal map of the smooth convex \(K\) has positive tangential Jacobian and is globally one-to-one. Points of the curved side project horizontally to the exterior of \(E\), including its boundary, and the entire body's horizontal diameter is at most \(14.25+2(.025+.55)=15.40\).

Four intrinsic unmarked-image identifiers can be added without consuming the ball allowance. For explicit choices take four centers in the floor at \((-1,-.6),(.60,-.65),(.10,.75),(.75,.39)\). Write \(s=|X_h-c_i|^2/.18^2\), \(d_i=.21,.37,.55,.73\), and put \(b_i=(1-s)_+^5(e_i+s^{1+d_i/2})\), with \(e_1=e_2=e_3=0,\ e_4=-1\). Apply the ambient displacement in the vertical direction by
\[
 h(X)=10^{-11}\left(1-((z+2.20)/.15)^2\right)_+^5\sum_i b_i .
\]
The supports in the floor are disjoint. Its first and second ambient derivatives have norms \(<10^{-6}\): on unit disks \((1-s)_+^5\) has first and second Cartesian derivative norms at most 10 and 90, and \(|x|^{2+d_i}\) has them at most 3 and 6. For the horizontal marker the rescaled Hessian is at most \((2\cdot90+2\cdot10\cdot3+6)/.18^2<7700\); its gradient is at most \(23/.18\). The vertical cutoff contributes at most \(2\cdot90/.15^2\) to the pure second derivative and at most \((10/.15)(23/.18)\) to each mixed block. Disjoint horizontal supports keep the combined bound below \(34000\) before multiplication by \(10^{-11}\). This small \(C^{2,d_1}\) coordinate change is a global diffeomorphism. For any reference pair \(p,q\) with the original .55 bound, the new normalized normal is \(DT(p)^{-T}N_p/|DT(p)^{-T}N_p|\). Taylor's inequality and the two-sided Lipschitz bounds on \(T=I+h e_z\) give, after division by the square of the new distance, a signed inverse chord at most
\[
 \frac{(1+10^{-6})/.55+10^{-6}}{(1-10^{-6})^2}<1/.549 .
\]
The four pointwise Hölder exponents of the second derivatives in tangent graphs are distinct and unique on the surface, and the four centers are affinely independent. The fourth signed displacement is the actual real value \(-10^{-11}\). In any numerical realization that uses these markers as measured invariants their separation must be resolved, or the mathematical unmarked-image argument used as stated. The analytic body is fixed.

Remove the radius-\(b\) open disk from the roof and sew the active annulus and disk. They have no self-intersections: every radial coordinate is its actual distance from the origin; at each radius there is one simple circle. The exterior roof has \(z=0\) and horizontal radius \(\ge b\); all curved side points have horizontal radius \(\ge5.75\). The floor is far below by (7). Thus the object is an embedded closed connected \(C^2\) sphere, with the required position and two-jets at both rims. For a moving upper point paired with the curved side the horizontal distance is at least \(5.75-4.65=1.10\). A pair with the lower face has height gap \(>2.20-.964-3\cdot10^{-11}>1.23\). These distant pairs trivially satisfy the two signed ball inequalities with radius .48. All other pairs either share (6), or lie on the unchanged marked outer boundary with its .549 bound. As \(2.08<1/.48\), the **entire closed sphere has reach at least .48 at all phases**. Indeed two distinct nearest points at distance \(d<.48\) from a common point would yield \(|q-p|^2=2(x-p)\cdot(q-p)\), contradicting this ordered normal bound. Compactness ensures nearest points exist. This proof makes no regularity assumption on a time derivative.

The initial horizontal diameter is \(\le15.40\) and the vertical span \(\le2.20+.964+3\cdot10^{-11}\), thus \(D_0<15.73\) and \(.48>.03 D_0\). Holding the actual disk gives open grip diameter \(3.30>.20D_0\). The initial upper support is at most .964 by (7). The true tip \((8.5,0,0)\) at the terminal phase attains height \(8.5\sin(2\theta)\) in the held frame. Hence, by monotonicity in (4),
\[
 \delta_{\rm hold}\ \ge 8.5[2(.256)\sqrt{1-.256^2}]-.964>3.24>.20D_0 .
\]
Any interphase rigid congruence of the two unregistered entire images must fix the four geometrically identifiable lower markers, including in the reflection-allowed group. It is the identity. At the common center the two disk planes after the half-turn about \(z\) are different since \(0<\theta<\pi/4\). Their embedded images therefore have strictly positive Euclidean-quotient Hausdorff distance, by compactness of orthogonal parts and boundedness of translations of a minimizing sequence. These are properties of the same fixed body on the whole group path.

## The remaining radial equation and a required shape freedom

Against the true initial material metric in (2) the full angular and mixed errors vanish exactly for all \(\alpha\), but the supremum of the relative radial error is precisely \(343A^2/243\). At each radius choose an initial angle with \(v=0\) and advance by \(\pi/2\). This attains the maximal positive change \(|U(r)|^2\); every other directional quotient is smaller. A different pair of Bishop pulses cannot make a purely centered-spherical surface with the required finite inclination solve all three entries.

In fact assume just \(|F(r,\psi)|=r,\ |F_\psi|=r,\ F_r\cdot F_\psi=0\) for a \(C^2\) annulus. Write \(F=rV\). Then \(|V|=|V_\psi|=1\), and \(V_r\) is orthogonal to both \(V,V_\psi\). Differentiating the constant speed and this orthogonality gives \(V_r\cdot V_{\psi\psi}=0\). If \(V_r\) were nonzero at every \(\psi\) on one parallel, compactness would give that on an open radial neighborhood. The angular curve there has geodesic curvature zero in the unit sphere and thus \(V=A(r)\cos\psi+B(r)\sin\psi\) for an orthonormal pair. The condition \(V_r\cdot V_\psi=0\) forces its in-plane spin coefficient to vanish: evaluate at \(\psi=0\), then differentiate \(A\cdot B=0\). Hence \(V_r\) is a scalar first harmonic times the plane normal and has a zero, a contradiction. This proves that every parallel has at least one zero of \(V_r\), even when the parallel is not a great circle.

Consequently at any fixed radius the minimum of \(g_{rr}\) is 1 and its maximum is \(1+M_r\) with \(M_r=r^2\sup_\psi|V_r|^2\). Of a minimum and maximum labeling at least one of the two circular directed separations is in \([0,\pi]\). Full relative Gram at most \(\varepsilon<1\) against the true initial field of the rotating orbit therefore gives \(M_r/(1+M_r)\le\varepsilon\). Along each material ray the spherical arclength from \(a\) to \(b\) is at most \(\log(b/a)\sqrt{\varepsilon/(1-\varepsilon)}\). With one planar end oriented normally by \(\theta\) against the other, there is an end label whose spherical displacement is at least \(\theta\): choose the point of the first great circle at spherical distance \(\theta\) from the plane of the second. It follows that
\[
        \varepsilon\ge\frac{\theta^2}{\log(b/a)^2+\theta^2}.
\]
In particular the desired tolerance is impossible if this centered-spherical constraint and the two exact angular entries are retained. The relevant physical release is \(\rho=|F|\) in the interior, with clamped end value and jets. General Cartesian shape coefficients in Run 125 already permit it; the obstruction does not apply to that experiment. The wide sphere constructed here has true quantitative open room in reach, held and grip, so a sufficiently small \(C^2\) perturbation respecting the cap markers and true planar end jets preserves these strict normalized bounds. This fact alone supplies no estimate that an actual correction of the finite radial defect lies within that room. A non-spherical correction achieving the full metric, and a fixed-input convergent reconstruction thereof, remain necessary.
