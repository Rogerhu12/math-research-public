# R1135. A thick closed return between two nonrigid Frenet bands, with real circumferential reserve on both curved walls

The nonrigid exit in R1133 is now joined to a second complete, differently developed annulus on one closed embedded torus. The two connecting annuli include positive and negative Gaussian curvature. Their angular curves have actual excess length in their flat developments wherever the normal offset changes. All three entries of the fixed first form hold on both full flat annuli; the complete angular entry holds elsewhere. Large held displacement, a fixed connected open grip, shape change and both signed normal balls are paid on this same closed comparison. The remaining two wall entries lead to a concrete periodic first-order system, including its two different boundary traces. They have not been solved.

## 1. One smooth nonplanar angular family and its two complete periods

Use the planar convex ovals from R1129 §3, including its smooth convolution. In its notation the original support is the smoothed maximum of \(1,.25+2.75\cos(\theta-t),.30+\cos(\theta-3.82)\) for \(0\le t\le\pi/2\). Add the constant .40 to the support: these are **outer** parallel curves. Parametrize each temporarily by its outward normal angle \(\theta\). The resulting planar curve \(P_t(\theta)=h_t e_\theta+h_t'Je_\theta\) has radius of curvature at least .65 everywhere. The two additions supported near the moving and fixed disk directions are disjoint throughout the interval. They are rigid rotations of fixed local planar arcs joined smoothly to the intervening radius-1.40 circle. The angular arc \(2.90\le\theta\le4.94\) is stationary. Its endpoints lie on the circle and are more than 2.38 apart. The two actual planar diameters satisfy \(D_{\rm plane}(0)>4.932,\ D_{\rm plane}(\pi/2)<4.820\), with \(D_{\rm plane}(0)<4.946\). Indeed the two diameters before adding .40 are the larger of 4 and \(.55+|2.75e_t-e_{3.82}|\), up to a smoothing error \(5.5\,10^{-6}\), and adding the disk adds .80 to every width. The initial-to-final loss in support in direction \(e_0\) exceeds 1.99999.

For a new single smooth three-dimensional input add the height
\[
             z_t(\theta)=\epsilon\,[j(\theta-t)+j(\theta-3.82)] .
\]
Here \(j\) is an even smooth bump, supported at circular distance less than .015, nonzero at zero, for example the rescaled standard exponential bump. Both supports and neighboring open planar subarcs are strictly inside the corresponding pure-disk regions. Choose \(\epsilon>0\) sufficiently small as specified in §4, then keep it fixed throughout the whole comparison. The packets are physically nonplanar even at that fixed positive size: a neighborhood containing a nontrivial planar circular subarc and a point of nonzero height cannot be contained in a plane. In particular the moving packet, as well as the stationary one, contains actual variation of its Frenet binormal. Use the common positively oriented arclength coordinate \(s\) of period \(L\), with the origin at the fixed material mark of angle 2.90. The length is independent of \(t\). Indeed the smooth density in normal-angle labels is the constant circle density plus two modifications supported on disjoint packets, each a rigid translate as an angular function. Its integral is independent of their locations. This argument applies also to the integral of every Euclidean-motion-invariant local scalar of the curve against arclength. These facts do not assert that curvature is fixed at each arclength mark.

Call the true curve \(C_t(s)\), and use the Frenet frame \(T,N,B\), curvature \(\kappa\), signed torsion \(\tau\), and \(\eta=\tau/\kappa\). Curvature stays positive on the compact parameter set by closeness to the true regular positively curved planar ovals. Put
\[
  K_t(\xi)=\int_0^\xi\kappa_t(v)\,dv,\qquad
  J_t(\xi)=\int_0^\xi\tau_t(v)\,dv,\qquad
  \bar k=L^{-1}\int_0^L\kappa_t(v)\,dv .
\]
The last quantity is time independent by the packet argument. Also \(\int_0^L\tau_t=0\) *exactly*. Outside the two bumps torsion vanishes. Each raised packet at its own center is symmetric under reflection in the vertical plane containing that center's radius; signed torsion changes sign under this spatial reflection, and is unchanged by reversing the curve parameter. Thus the contributions cancel separately. It follows that \(K_t(\xi+L)=K_t(\xi)+L\bar k,\ J_t(\xi+L)=J_t(\xi)\). On the fixed arc all these functions coincide in the same arclength labels with their phase-zero values. All maps and their needed derivatives are continuous through the entire compact phase range. As \(\epsilon\to0\), they converge smoothly to the planar ones in fixed normal-angle or equivalently rescaled arclength charts; positive speed and the inverse function formula justify the latter comparison even when the common perimeter itself changes between different design choices of \(\epsilon\).

## 2. The complete normal and rectifying coordinates

Use \(\nu=T\times B=-N\) and \(D=B+\eta T\); thus \(D'=\eta'T,\ \nu'=\kappa T-\tau B\). In a neighborhood of the center curve define the actual space point
\[
               P=C_t(\xi)+rD(\xi)+q\nu(\xi).                          \tag{1}
\]
For \(q=0\), this is the nonrigid flat band of R1133 under its developed coordinates. For an arbitrary constant \(q\) it is again exactly developable. The two true developed coordinates at that level are
\[
           S=\xi+r\eta(\xi)+qK_t(\xi),\qquad
           V=r-qJ_t(\xi).
\]
Indeed the complete differential of the actual world position is
\[
 dP=T\{dS-K_t(\xi)\,dq\}+B\{dV+J_t(\xi)\,dq\}+\nu\,dq .             \tag{2}
\]
It follows directly from differentiating (1); the derivatives in (2) are derivatives of the single Cartesian position (1), not a separate choice of a metric or of formal frame jets. Given \((S,V,q)\) recover \(\xi\) from
\[
 S=\xi+[V+qJ_t(\xi)]\eta(\xi)+qK_t(\xi),\qquad r=V+qJ_t(\xi).
\]
At fixed \(V,q\) its derivative is
\[
              H=1+r\eta'+q\kappa(1+\eta^2).                           \tag{3}
\]
At the planar reference below \(q\ge-.344,\ \kappa\le1/.65\); hence \(H>.47\). The same positive lower bound with a small fixed decrease applies uniformly for sufficiently small physical perturbations on an open neighborhood of the compact set of values used below. More explicitly \(J_t,\eta,\eta'\) tend uniformly to zero with \(\epsilon\); \(r=V+qJ_t\) stays uniformly bounded, independent of the lift of \(\xi\), since \(J_t\) is periodic. The scalar function of \(\xi\) is strictly increasing and changes by \(L(1+q\bar k)\) over a period, proving existence, uniqueness and smooth parameter dependence for every point used here. The deck in \((S,V)\) at that level is precisely \((L(1+q\bar k),0)\), not the original \(L\) on every face.

Here is the entire fixed physical transverse section \((p(l),q(l))\), parametrized by its Euclidean arclength \(l\bmod L_p\). Build a tiny smooth convex seed with horizontal top segment \(-.015\le p\le.015,\ q=0\). At the right end turn clockwise through \(\pi\) in arclength .004 by the tangent angle \(-\pi S(v)\), \(0\le v\le1\), where \(S(v)\) is the normalized integral of the smooth positive bump on \((0,1)\) symmetric about \(1/2\). The mean horizontal displacement of this turn is zero, the vertical drop is strictly between 0 and .004, and the largest positive horizontal excursion beyond .015 is at most .002. Follow the horizontal bottom segment in reverse and the reflected other turn to close. This is a smooth convex oval with two genuine straight sides: the clockwise turning angle is monotone, reaches exactly \(2\pi\) in absolute value, and the two arcs close by symmetry. Take its outer parallel at distance .170, and translate it in \(q\) so that its top side is again \(q=0\). Then
\[
     -.344<q\le0,\qquad |p|<.188,\qquad p'^2+q'^2=1 .
\]
Its bottom side has the constant \(q=-d\), \(.340<d<.344\). On each of the two open rounded connecting parts \(q'\ne0\). Its full two-sided planar normal map stays regular and one-to-one up to either sign .157: the signed level is an outer parallel of the original convex seed at a positive distance between .013 and .327, giving both regularity and uniqueness of the seed projection. This construction fixes a true physical section, not a separate rounded line at each phase.

With \(n=2\) and some fixed sufficiently small \(\delta>0\), prescribe the *actual* level curves for the new shell by
\[
 \begin{split}
   q&=q(l),\qquad a(l)=1+q(l)\bar k,\\
   S&=a(l)\,\theta,\qquad
   V=p(l)+w(l)\cos(2\pi n\theta/L),\qquad w(l)=\delta\,q'(l)^4 ,
                      \quad \theta\bmod L .                           \tag{4}
 \end{split}
\]
Here \(\theta\) is a material arclength-periodic variable of period \(L\), not the plane normal angle used to describe the donor. Use (3) and (1) in precisely that order to get the world field \(F_t(\theta,l)\). Changing \(\theta\) by \(L\) is exactly the level's correct planar deck, and \(l\mapsto l+L_p\) returns each input with all its jets. Thus this is a genuinely closed torus in the actual positions and derivatives. All three joint coordinates in (4) are fixed for subsequent phases. The wave is a displacement *in developed space*, not a shift of the material clock on a straight line. On each rounded open segment its curve has length
\[
        \int_0^L \sqrt{a(l)^2+
                 (2\pi n w(l)/L)^2\sin^2(2\pi n\theta/L)}\,d\theta
                         > L a(l).
\]
The right side is the distance between its lifted endpoints. On a constant-\(q\) flat face \(w=0\), where equality is intended. There is no positive lower bound for this excess up to the two flat seams, and it is not used as a uniform inverse estimate.


## 3. The two whole flat bands and the actual curved rims

Let \(c=(S,V)\) be the two-vector in (4) and \(v_t=(-K_t(\xi),J_t(\xi))\). The three true material entries on the entire closed field are
\[
         g_{\theta\theta}=|c_\theta|^2,\qquad
         g_{\theta l}=c_\theta\cdot(c_l+q'v_t),\qquad
         g_{ll}=|c_l+q'v_t|^2+q'^2.                                  \tag{5}
\]
Although \(S_l\) and \(K_t\) can both change under an angular deck, their combinations in (5) are single-valued; the change in \(S_l\) cancels the change in \(q'K_t\). The complete angular entry is independent of phase, including on the two genuinely wavy return annuli. On both full straight sides \(q'=w=w'=0\), and (5) gives the exact common metric \(a^2d\theta^2+dp^2\). At \(q=0\) its inverse is precisely \(\xi+p\eta(\xi)=\theta\), \(r=p\): this is the same physical rectifying ribbon and its two outgoing jets as (6) of R1133, for the new explicit center curve. The second flat band has \(q=-d\), a different angular deck and a different physical position. At that level \(\xi+[p-dJ_t(\xi)]\eta(\xi)-dK_t(\xi)=(1-d\bar k)\theta\). Its physical second jets come from (1)–(3). In the constant-\(q\) flat developed coordinates, for example,
\[
 P_S=T,\quad P_V=B,\qquad
 P_{SS}=\kappa N/H,\quad P_{SV}=-\tau N/H,\quad
 P_{VV}=\eta\tau N/H .
\]
Here \(\xi_S=H^{-1},\,\xi_V=-\eta H^{-1}\); the formulas use the actual level's \(\xi,r,q\). They apply also at both face boundaries by continuity. The joins involve no interpolation: the same smooth world map extends across all four physical transition circles. Both complete sets of nonrigid output data, including the material position rather than just a choice of frame, are present in this closed comparison.

These two annuli are joined by *curved* material, not a pair of flat enlargements. Before the two small positive perturbations, the return surface in the raw angular label is a normal tube about the planar oval, with intrinsic metric \(dl^2+(1+\kappa_t(s)q(l))^2 ds^2\). Its Gaussian curvature on the rounded segments is
\[
                    -\frac{\kappa_t(s)q''(l)}{1+\kappa_t(s)q(l)} .
\]
On each such segment \(q'\) starts and ends at zero and is nonzero in between, so it has both strictly positive and strictly negative second derivative on open subsets. More precisely a smooth function \(q'\) with those endpoint and interior values has derivative \(q''\) of each sign somewhere, hence on neighborhoods there. Thus there are open patches of each sign on each real return. Strict signs at selected interior points persist for sufficiently small positive \(\epsilon,\delta\) by the true \(C^2\) perturbation of the position field. We do not infer uniqueness, global continuation or a right inverse across the parabolic set from these signs.

## 4. The diameter, the fixed open grip, the entire images and both sides of the normal tube

At \(\epsilon=\delta=0\) we have \(D=B=e_z,\ \nu\) the outward plane normal, \(\eta=J=0\), and (1) describes exactly the set
\[
             C_t(\xi)+p(l)e_z+q(l)\nu_t(\xi).
\]
The use of (4) rather than the raw \(\xi\) only changes the angular parametrization at each \(l\); its positive derivative follows from (3). The planar projection lies in the original closed convex oval since \(-.344<q\le0\) and its planar rolling radius is at least .65. The full original oval itself occurs in the slice \(p=0,q=0\). Consequently the initial three-dimensional diameter lies between \(D_{\rm plane}(0)\) and \(\sqrt{4.946^2+.376^2}<4.962\). The final diameter is at most \(\sqrt{4.820^2+.376^2}<4.835\). The original discrepancy in maximum \(e_0\)-support is unchanged by these inward offsets and axial slabs. The central curve on the lower flat face has horizontal diameter \(D_{\rm plane}(t)-2d\): it is another inward parallel with still-positive curvature radius. Thus the upper and lower marked face center curves are each genuinely noncongruent between the endpoint phases. These inequalities are strict and persist for the small positive perturbations.

There is a global two-sided signed normal product, not merely the curvatures from §3. At the planar base the normal at \((\xi,l)\) is the planar meridian unit normal, transferred into the orthogonal plane spanned by \(e_z,\nu_t(\xi)\). At a signed distance \(|h|\le.157\), its two coordinates \((p_h,q_h)\) are just the signed parallels of the *same* transverse curve. They satisfy \(q_h>-.501\). In the horizontal plane \(C_t(\xi)+q_h\nu_t(\xi)\) then recovers \((\xi,q_h)\) uniquely. For these actual support functions \(h_t+q_h\) the curvature radius is at least \(.65-.501>0\). They are strictly nested parallel boundaries of planar convex sets: their supports differ by the positive constant difference in level, and the lower one plus the corresponding disk has the higher one as support. Each is embedded with its unique normal angle. The recovered world axial height is \(p_h\), so the injective planar normal product of the transverse curve in §2 recovers \(l,h\). The angular Jacobian and the planar offset Jacobian are both nonsingular at these signed distances, including the flat faces. This proves an injective immersion for the full signed product, including adjacent pieces, opposite faces and both angular cycles, uniformly on the compact phase interval.

The actual maps (1)–(4), in a fixed pair of normalized material circles, converge uniformly in \(C^2\) to this family as \(\epsilon,\delta\to0\). The inverse bound in (3), the smooth packets with positive speed, and two implicit differentiations give this directly. The signed normal maps therefore converge in \(C^1\). On the smaller compact interval \(|h|\le.155\) the full signed product stays an injective immersion for all sufficiently small fixed positive \(\epsilon,\delta\). For precision, choose finitely many uniform coordinate boxes for local injectivity from the uniformly invertible reference derivatives; use a fixed center derivative and a convex subbox in each. For pairs outside those local boxes use their strictly positive reference separation on compact material pairs and phases. The reference .157 interval extends beyond the new two boundaries, so the local argument also covers them. Hence the closed perturbed surface is embedded and \(\mathrm{reach}\ge.155\): every point closer than that has a nearest foot by compactness, and any such foot must be normal, so there cannot be two. Choose the same small positive perturbations to preserve \(D_0<4.98\), endpoint diameter drop \(>.085\) and support drop \(>1.99\) for this true whole closed family. In particular
\[
 \mathrm{reach}/D_0>.031,\qquad
 \delta_{\rm hold}/D_0>1.99/4.98,\qquad
 \delta_E>.0425
\]
for the endpoint comparison. The last follows from the reflection-invariant diameter difference divided by two.

There is a fixed connected open material grip. On \(q=0\) with \(|p|\) small, and \(\theta\) in a slightly shortened interior portion of the stationary angular arclength interval, \(\xi+p\eta(\xi)=\theta\) uses only the stationary curve and all its actual derivatives. The source data and physical map there coincide exactly at every phase. At \(p=0\) one can take two such fixed interior marks more than 2.33 apart by the planar 2.38 margin and the small perturbation. A common connected open rectangle of these labels contains both. Thus its diameter is \(>.2D_0\). No best rigid registration was used in either the grip or the held estimate. All perturbation choices in this proof are made once; reducing them with resolution is not proposed.

## 5. The remaining wall system and why the developed positions must really move

The explicit comparison (4) does not already solve the full metric on the curved returns. There is a sharp check even when both the moving packet and the fixed grip packet are genuinely nonplanar. At an interior level with \(q'\ne0\), assume (5) were independent of phase for every angular point throughout the phase interval. The vector \(z_t=c_l+q'v_t\) would have fixed scalar product with \(c_\theta\ne0\) and fixed length, so would lie in the intersection of a fixed line and a fixed circle in two dimensions. A continuous phase path in a set of at most two points is constant. Thus both \(K_t(\xi_t)\) and \(J_t(\xi_t)\) would match their initial values at every angular label. As \(\theta\) goes through a full circle, \(\xi_t\) runs monotonically through a full period: at the chosen small sizes \(S_\theta-\eta V_\theta=a-\eta V_\theta>0\), and divide by (3). Since \(K_t\) is strictly increasing, the resulting graph \(J_t(K_t^{-1}(z))\), extended through its period on the relevant lifts, must then be identical for all phases. Differentiating it gives \(\eta_t(\xi_t)=\eta_0(\xi_0)\) at the same label. The lifts have no hidden constant shift: they are the continuous inverses in (3) of the prescribed \(S,V\), normalized by the fixed material origin in the defining primitives. Equality of \(K,J,\eta\) at that label gives equality of \(r=V+qJ\), and \(S=\xi+r\eta+qK\) then gives equality of \(\xi\). Hence both curvature and torsion as functions of original arclength would agree everywhere, and the Frenet equations with one rigid alignment would make the center curves congruent. Their actual diameters differ by a strict amount. Thus simply retaining the same developed \(c\) throughout the motion leaves a real error, even with the nonzero circumference reserve.

Here is the full free-wall equation for a next physical adjustment. On each rounded annulus keep the true scalar coordinate \(q(l)\), the two full face data of §§2–3 and **one** target metric \(g_*=F_0^*e\), but release both components \(c_t=(S_t,V_t)\) throughout the intervening two-dimensional wall. Reconstruct \(\xi,r\) and the physical position by (3), (1), in their stated regular domain. Put
\[
 h=\sqrt{g_{*,\theta\theta}},\qquad A=g_{*,\theta l}/h,\qquad
                   D^2=g_{*,ll}-q'^2-A^2.
\]
All these use the whole fixed initial Cartesian surface. At every point \(D^2\ge0\), as follows from (5) at zero. The two possible signs may coincide; the signed \(D\) for any proposed solution must be continuous at zero and consistent with its actual traces. Write \(e=(\cos\alpha,\sin\alpha)\) and \(J_{\rm pl}e=(-\sin\alpha,\cos\alpha)\). All three target Gram entries hold if and only if one has, locally in the lifted angle,
\[
        c_\theta=h e,\qquad
        c_l=Ae+D J_{\rm pl}e-q'v_t(\xi),\qquad
                            v_t(\xi)=(-K_t(\xi),J_t(\xi)).             \tag{6}
\]
Necessity is the orthogonal decomposition of \(c_l+q'v_t\) in (5); sufficiency is by substitution in the full Cartesian differential (2). This retains actual spatial freedom. In particular the strict extra angular length in (4) permits nonstraight developed curves with this prescribed speed on each interior level; no existence follows from that length inequality alone.

Commuting the two derivatives gives at every regular signed branch
\[
 \begin{split}
 h_l&= A_\theta-D\alpha_\theta-q'\,v_{t,\theta}\cdot e,\\
 h\alpha_l&=D_\theta+A\alpha_\theta-q'\,v_{t,\theta}\cdot J_{\rm pl}e,\\
 v_{t,\theta}&=(-\kappa_t(\xi),\tau_t(\xi))\,
                     \frac{h(e_1-\eta_t(\xi)e_2)}{H}.
 \end{split}                                                          \tag{7}
\]
These are actual angular and transverse compatibility equations, including the derivative of the true curved inverse. The first equation is left undivided by \(D\); zeroes of the signed component in the real turning wall cannot be dropped. The vector equations (6) remain meaningful there. At every \(l\) the full angular period must give
\[
               \int_0^L h e\,d\theta=(L(1+q\bar k),0).
\]
In addition the marked \(c\) and its two Cartesian orders of incoming and outgoing data must meet the faces, at both transitions of each return, with the true deck used on each. Keeping (4) on adjoining open face strips is one precise way to prescribe those data. Equations (6)–(7) without these two boundary traces and the angular period would not solve the closed problem.

The input here has an actual positive thickness at the same finite amplitude as its two exact nonrigid face bands. What remains is to find the two developed wall functions (or a more general physical variation also releasing \(q\)) satisfying this full fixed metric, the true boundary returns and continuous geometry. Neither the straight-band equalities nor the positive deck-length reserve imply that this remaining boundary problem has a solution.
