# R951. A closed torus with a full enlarged return, opposite arm bends, a uniform normal tube and an incompatible cap-side continuation

There is a single strong spatial \(C^2\) family of embedded material tori for which the entire enlarged plane section of R947 closes, the axial and frame periods close, and the reach exceeds \(0.03D_0\) throughout. The held-image displacement exceeds \(7.22\), the fixed open grip has diameter greater than \(13.59\), and \(D_0<35.20\). Initial and final diameters differ by more than \(1.40\), which distinguishes their images even after arbitrary isometries including reflections. The family preserves the transverse and mixed Gram entries everywhere. It preserves all three entries on a full material annular cap, through both of its boundaries on an upper arm, and through a complete adjacent semicircle on that arm. The genuine lower arm has a different boundary condition. We quantify an actual longitudinal error there and prove that prescribing this entire moving cap prevents even pointwise convergence of exact extensions to the given initial field. This last conclusion applies to the specified cap motion. A fixed positive metric tolerance is outside the uniqueness argument.

## One curve of material frames with both angular ends sewn

Write \(S_5(w)=10w^3-15w^4+6w^5\) on \([0,1]\), clamped to its endpoint values beyond that interval. A softened monotone turn of magnitude \(b\), radius \(R\), and excess \(e\) has length \(Rb+e\). Use speed \(S_5(v/e)/R\) on its first interval of length \(e\), constant \(1/R\) in the middle, and the time reversal of the first interval on its last \(e\). Its angle measure in arclength is the constant measure \(R\,d|\theta|\) plus a nonnegative measure of total mass \(e\), by integrating \(1-R|\theta'|\). We use actual integrals for all positions. Every error from the constant circular arc on any subinterval is bounded by \(e\) times the supremum of the integrated component.

Put \(R_a=3.68,\ b=1.37,\ e_a=.01,\ L_p=1.45\). On an increasing-horizontal arm, let \(\Theta(v)\) go from zero to \(b\) by a softened turn, stay there for length \(L_p\), and return to zero by its time reversal. Both original arms have the same tangent \((\cos\theta_0,0,\sin\theta_0)\) in increasing-horizontal arclength \(v\), where \(\theta_0=\Theta/32\). They are vertical translates of each other. Join their right endpoints by a clockwise plane semicircle with radius \(R_e=6.8\), excess \(e_e=.001\). Its full displacement is vertical of length \(h_e\in[13.6,13.601]\), since the two halves are reflected. Join their left endpoints by its translated opposite. The two left endpoints can have different heights from the corresponding right ones. Read the resulting closed curve in arclength \(s\), along the upper arm to the right and the lower arm to the left. Use \(N_0=e_y,\ T_0\times U_0=N_0,\ T'_0=-kU_0\), so \(U_0\) points inward on each return. In particular \(k\le0\) on these returns; on each arm \(|k|\le1/(32R_a)\).

Use the single phase law
\[
 \chi(t)=\arccos(1/32)\,S_5(t),\quad m=\tan\chi,\quad A=\sec\chi,\quad 0\le t\le1 .
\]
Set \(\lambda=mk\) on the upper arm, \(\lambda=-mk\) on the lower and zero on both ends. Define the actual world frame and curve by
\[
 T'=-kU-\lambda N,\qquad U'=kT,\qquad N'=\lambda T,\qquad \gamma'=T.       \tag{1}
\]
Keep the right return fixed. For each arm, \(N-(\lambda/k)U\) is constant there with the ratio given by its specified sign, including straight portions. The rotation of the other two frame directions has angle \(A\theta_0\) and is zero at both ends. In increasing \(v\) the world tangent on *both* arms is
\[
       (\cos(A\theta_0),-m\sin(A\theta_0)/A,\sin(A\theta_0)/A).
\]
Indeed at a horizontal tangent the inward direction is \(-e_z\) on top, \(+e_z\) on the bottom, and traversal reverses on the bottom. The opposite sign of \(\lambda/k\) cancels that reversal in the axial component. Both arms require the same translation of the left return; no rotation remains there. Equations (1) consequently close all three position and all three frame directions. Write
\[
        X_t=\int\cos(A\theta_0)\,dv,\qquad H_t=\int\sin(A\theta_0)\,dv .
\]
The actual horizontal and vertical end increments at \(t=0\) satisfy \(11.50<X_0<11.554,\ 0<H_0<.29\). More precisely \(X_0\le 2(3.68\cdot1.37+.01)+1.45=11.5532\). The lower bound is supplied by \(2R_a32\sin(b/32)+L_p\cos(b/32)\). For the height use \(2R_a32(1-\cos(b/32))+(.02+L_p)\sin(b/32)\). At the final phase
\[
 X_1\le2R_a\sin b+.02+L_p\cos b<7.53,\quad
 H_1\le2R_a(1-\cos b)+(.02+L_p)\sin b<7.40,\quad
 {mH_1\over A}\ge\sqrt{1-32^{-2}}\,[2R_a(1-\cos b)+L_p\sin b]>7.28. \tag{2}
\]

## The complete enlarged radial material circle

In the normal plane use coordinates \(r,q\) in the directions \(U,N\). Specify the original unit tangent \((\cos\beta,\sin\beta)\) on its first itinerary \(0\le u\le K\). The first stub has length .30 and \(\beta=0\) except on \((.05,.10)\) and \((.20,.25)\), where \(\beta=-10^{-4}64z^3(1-z)^3\) in the local affine coordinate \(0<z<1\). Then turn clockwise through \(\pi\) by a softened arc with \(R=1.06,\ e=.001\), length \(\ell=R\pi+e\). The exit stub is the reflected tangent lift \(\beta(K-u)=-\pi-\beta(u)\), with \(K=.60+\ell\), \(3.93<K<3.932\). The same relation holds across the complete itinerary. Place its material cap midpoint \(u=.15\) at \((0,0)\) at every phase.

At a positive phase prescribe the unit tangent angle on this entire itinerary by
\[
 \varphi=\chi-\arccos(\cos\beta/A),\qquad
 \theta=\pi/2-\chi=\arcsin(1/A).
\]
Initially use \(\varphi=\beta\). Let \(c_t=(r_t,q_t)\) be the integral of \((\cos\varphi,\sin\varphi)\) from the cap midpoint. It obeys
\[
 r_t+mq_t=r_0,\qquad
 \varphi'=-{\sin\beta\,\beta'\over\sqrt{m^2+\sin^2\beta}},\qquad
 \varphi(K-u)=-2\theta-\varphi(u).                                    \tag{3}
\]
In particular \(c_t=(u-.15,0)\) throughout the actual cap \([.10,.20]\). The endpoint chord goes in direction \(-\theta\), with length
\[
 d=\int_0^K\sqrt{1-\cos^2\beta/A^2}\,du,\quad
 2.12\le d(1)\le 2.122,\quad d(1)\le d\le K,\quad d\ge K\cos\theta. \tag{4}
\]
Here \(d(1)\) denotes the value at \(A=1\). The .30 stubs contribute at most \(.60\cdot10^{-4}\) to \(d(1)\); the central turn contributes between \(2R\) and \(2R+e\). At the initial endpoint \(E=c_t(0)\), \(-.150\le r_E<-.149,\ |q_E|<.000016\).

Add a remaining actual arclength \(S=10.85\). In axes directed along the outgoing chord and its left normal, proceed from the other endpoint with heading \(-\theta\). Gently turn to \(-\theta+\epsilon\) by the angle clock \(\epsilon S_5(w)\) over length \(B\), with \(\epsilon=.015<\theta\). Turn clockwise to \(-\pi\) by the softened \(R,e\) clock, then go straight backwards for length \(J\). Attach the reflected reverse of the first two pieces across the perpendicular chord bisector. Put
\[
 C=\int_0^1\cos(\theta-\epsilon S_5(w))\,dw,\quad
 I=\int_{\text{clockwise arc}}\cos(\text{heading})\,du,\quad
 G=2[R(\pi-\theta+\epsilon)+e].
\]
The genuine lengths
\[
       B={S-d-G-2I\over2(1+C)},\qquad J=d+2BC+2I                       \tag{5}
\]
give the return displacement exactly \(-d\) along the chord with zero perpendicular component. The full return length is \(2B+G+J=S\). This constructs a single material circle of period \(P=K+S<14.782\) independent of phase.

Indeed \(|I+R\sin(\theta-\epsilon)|\le e,\ G<6.70,\ B>(10.85-3.932-6.70-.002)/4>.054\). Conversely \(B<3.75\) follows from \(d\ge2.12,\ G>3.36,\ -2I\le2.122\) (retaining \(G\ge2[R(\pi/2+.015)+.001]\)). For \(\theta\le1.50\), \(d+2I\ge2.12(1-\sin1.50)-.002>.003\). For \(\theta>1.50\), \(G<3.52,\ B>.84,\ C\ge\int_0^1\sin(.015 S_5(w))dw>.00749\), hence \(J>0\) there also. Thus all joins have genuine positions on the same arclength circle. Differentiate (3) away from the zeros of \(\sin\beta\). Near those zeros \(\sup|\beta'|\) on shrinking neighborhoods tends to zero and \(|\varphi'|\le|\beta'|\). This proves uniform second-jet continuity through the initial phase. At the moving joins curvature on both sides vanishes; the speeds and endpoint tangents agree. All profiles are strongly spatial \(C^2\).

The curvature is bounded by \(1/R\) on the known path and clockwise turns; the counterturns have bound \(1.875\epsilon/B<.522\). Their whole plane reach is at least \(R\). Specifically, in chord axes the right half descends from the midpoint of the known arc to the midpoint of the backward straight segment. On the interior before that flat bottom its heading is in \((-\pi,0)\). On the terminal stub of the known itinerary it lies between \(-\theta\) and \(-\theta+.0001\), still strictly negative. On this half horizontal motion first increases, then decreases, with its change of sign at the vertical tangent of the main clockwise turn; any earlier vertical contact at \(A=1\) has no sign change. All signed offsets at \(|h|<R\) preserve these signs because their speed factor is positive. Each right half stays on its own side of the bisector, its initial and terminal half-extrema being on that bisector. The opposite half is its actual reflection. On a nonhorizontal side the offset horizontal coordinate at fixed height has signed derivative of magnitude \(1/|\sin(\text{heading})|\) in \(h\), with a constant sign. The top extremum and bottom segment have the corresponding ordered limiting heights. The range of side heights as \(h\) varies is nested between these two ordered extrema. Thus the entire signed offset curves are pairwise disjoint, as well as simple; this gives the stated plane reach. The cap midpoint on each curve also gives \(|c_t|\le P/2<7.391\).

## Bounds in the actual, non-rotated \(r,q\) coordinates

The following bounds keep the section's different radial and axial costs separate:
\[
 \begin{array}{c|c}
 \text{all phases}&r<5.22,\quad -.150-B-1.078<r,\quad q<.058\\
 A=1&-4.98<r,\quad \min r<-4.80,\quad -2.181<q\\
 A\ge4&B<.37,\quad |q|<2.124+4.68/A.
 \end{array}                                                           \tag{6}
\]
Here and below a minimum refers to the entire fixed-material section. We give details because a round tube of radius \(P/2\) would fail the actual angular test.

Reflection across the perpendicular chord bisector pairs the two halves. The right half has the larger original horizontal coordinate \(r\), and the smaller original vertical coordinate \(q\), since the forward chord direction is \((\cos\theta,-\sin\theta)\). On the known path \(r\le K-.149\). On the right return, its start is at \(r_E+d\cos\theta\). The counterturn adds at most \(B[\cos(2\theta-\epsilon)]_+\). Its next actual clockwise arc can add at most \(R[1-\sin(2\theta-\epsilon)]+.001\) if its initial heading \(-2\theta+\epsilon>-\pi/2\), and zero otherwise. This integrates the positive original horizontal tangent to its vertical turning point. The remaining arc goes no farther than heading \(-\pi-\theta\), and the straight piece moves backwards along the original chord. The following outward upper bounds, together with \(r_E<-.149\), suffice. In the last two rows bounds on the product \(B[\cos(2\theta-\epsilon)]_+\) are retained.
\[
 \begin{array}{c|c|c|c}
 A&d\cos\theta\ \text{at most}&\text{counterturn gain at most}&
 \text{clockwise gain at most}\\ \hline
 [1,1.5]&2.94&3.75(.130)&1.061\\
 [1.5,2]&3.41&1.21(.515)&.154\\
 [2,4]&3.82&.80(.89)&.566\\
 [4,32]&3.932&.37&1.061
 \end{array}
\]
For the indicated \(B\) bounds in rows 2–4, let \(a\) be the lower \(A\) endpoint of the row, \(\theta_a=\arcsin(1/a)\). A single upper bound from (4)–(5) is
\[
 {10.85-3.93\cos\theta_a-2[R(\pi-\theta_a+\epsilon)+.001]
          +2R\sin(\theta_a-\epsilon)+.002\over 2(1+\cos\theta_a)} .
\]
It is less than \(1.21,.80,.37\) at \(a=1.5,2,4\) respectively. The angular cosine factor in row 1 can instead be set to zero whenever its sign is negative. The table bounds the global \(r_{\max}\) by \(5.22\).

Trace the left half of the free return backwards from \(E\). The first tail loses at most \(B\) in \(r\); the following clockwise arc, now traversed backwards, loses at most \(R(1+\sin\epsilon)+.001<1.078\) more, up to its vertical tangent. It then gains in \(r\) until the middle straight. The known path has a nonnegative horizontal component initially and at most one change of horizontal sign on its central monotone turn. Taking the .30 stubs at either end separately gives its \(r\ge r_E-.30\). At \(A=1\), formula (5) gives \(B>3.70\) using \(d(1)\le2.122,\ G<3.365,\ C\le.0075,\ 2I\le-2R\cos(.015)+.002\). The reversed tail actually loses at least \(B\cos\epsilon\) and its subsequent arc at least \(R(1+\sin\epsilon)\) to the vertical tangent. This yields the strict \(\min r<-4.80\).

For \(q\), the left tail read backwards can rise at most \(B\epsilon\); the adjoining arc can gain at most \(R(1-\cos\epsilon)+.001\) before its original heading passes \(-2\pi\). It then descends to the backward straight midpoint. The known path has \(q'\le0\). These bounds give \(q<.058\). On the right at \(A=1\), start at \(q_E-d(1)\), lose at most \(B\epsilon+R(1-\cos\epsilon)+.001\), and rise thereafter. For \(A\ge4\), start at \(q_E-d/A\), lose at most \(2B/A\) on the counterturn since \(2\theta<.506\), and at most \(2R+.001\) on the next actual arc before its heading passes \(-\pi\). The backward straight then rises. This proves (6).

## A global open normal tube of radius 1.057

The actual map on the product of the two fixed material circles is
\[
    F_t(s,u)=\gamma_t(s)+r_t(u)U(s)+q_t(u)N(s).
\]
Its columns are \(W_t T,\ r'_tU+q'_tN\) with \(W_t=1+k r_t+\lambda q_t\). The signed surface offsets therefore have the same expression with plane coordinates
\[
        r_h=r_t-hq'_t,\qquad q_h=q_t+hr'_t .
\]
For both signs and all \(|h|<h_*:=1.057\), the arm multiplier \(1+k(r_h\pm m q_h)\) is positive. For \(A\ge4\),
\[
 |r_h\pm m q_h|\le 7.391+2.124 A+4.68+A h_*,\qquad
 (7.391+4.68+32(2.124+1.057))/32<3.56<R_a.
\]
For \(A\le4\), use \(A(7.391+h_*)<34\). In both cases multiply by \(|k|\le1/(32R_a)\). On the end turns use \(k\le0,\ |k|\le1/R_e,\ r_h<5.22+1.057=6.277<R_e\). Taking \(h=0\) gives \(W_t>0\) and a coherent normal before any global injectivity is invoked.

Within each arm its curve lies in the plane spanned by \(e_x\) and \(V=(e_z-me_y)/A\), and its increasing-horizontal tangent makes angle \(A\theta_0\) there. Split a normal displacement into its constant perpendicular-to-plane component and its signed in-plane normal component \(b_h=(r_h\pm m q_h)/A\), with the inward convention on each side. For any constant such \(b_h\) the respective signed arm parallel stays a graph with increasing abscissa since its speed multiplier is the preceding positive one and \(\cos(A\theta_0)>0\). Every intermediate offset between zero and \(b_h\) has the same property. Each such graph begins and ends in the same two end planes. At fixed \(x\) the ordinate derivative in \(b_h\) is \(-\sec(A\theta_0)\) on the upper arm in the \(V\)-direction and \(+\sec(A\theta_0)\) on the lower arm. Indeed for a planar unit graph tangent \((\cos v,\sin v)\) the derivative of the ordinate of its parallel \((\sin v,-\cos v)\), at fixed abscissa, is \(-\cos v-\sin v\tan v\). It follows that any two coincident world points associated to the same arm have identical in-plane offsets, identical center label and identical out-of-plane coordinate.

For completeness, the *inward vertical displacement* from the base graph at the **same physical \(x\)** is bounded on each arm by
\[
      r_h+{(r_h\pm m q_h)_+\over A^2}\,[\sec(A b/32)-1].               \tag{7}
\]
At a horizontal tangent the vertical component of the inward displacement is exactly \(r_h\). At fixed \(x\) the in-plane ordinate gains the signed integral of \(\sec(A\theta_0)-1\) relative to that horizontal-tangent evaluation. The vertical component of \(V\) is \(1/A\), and the integration range is \(0\) to \((r_h\pm m q_h)/A\). This proves (7), retaining its sign when the in-plane offset is outward. The upper and lower original differential conventions account for their opposite inward normal directions.

For \(A\le4\) the additional term in (7) is less than .04, since \((\sec z-1)/z^2\) increases for \(0\le z<\pi/2\) (its Taylor coefficients are positive), and
\[
  [6.277+4(7.391+1.057)]\,(\sec(.17125)-1)/16<.04 .
\]
For \(A\ge4\) it is less than .45 using (6) and
\[
 [6.277+4.68+32(2.124+1.057)](\sec1.37-1)/1024<.45.
\]
The two base world graphs are vertical translates by \(h_e\) at each \(x\); at most \(6.277+.45<6.8\) is lost on either side. Thus the two whole arm regions are separated even when their world ordinates in the inclined planes or their material abscissas differ.

On each end a constant inward plane offset \(r_h<6.277\) has a positive speed multiplier. Its entire interior is in the exterior half-space of its true end plane, by monotone turning through the two quadrants and symmetry. Each such parallel is a graph over its interior vertical coordinate; at fixed height its horizontal derivative in signed inward offset has constant nonzero sign (magnitude \(1/|\sin v|\)). The two end heights are respectively shifted inward by \(r_h\) and are strictly nested as this parameter increases. These signed end parallels are disjoint. Adding the common direction \(e_y\) identifies \(q_h\) as well. The two ends are in disjoint exterior half-spaces. At the shared endpoint planes an arm and return have exactly the common endpoint frame/label, and the upper and lower loci are already separated by the strict bound (7).

Consequently if any two signed surface normals meet for \(|h|<1.057\), they have the same center label \(s\), then the same pair \((r_h,q_h)\). Plane reach at least 1.06 gives the same \(u,h\). This proves complete normal-map injectivity, including \(h=0\), and embeddedness of the compact \(C^2\) torus. A point of distance less than \(1.057\) has a minimizing normal segment; its uniqueness follows from the same result. The whole surface has reach at least \(1.057\) throughout. No round disk centered on the directrix was used to contain this enlarged section.

## Initial diameter, whole-image displacement and free alignment

At the initial phase use the midpoint of the two end centers in the \(xz\)-plane. Their half-distance is \(\sqrt{X_0^2+H_0^2}/2<5.779\). In either end the actual planar semicircle position at a specified angle differs by at most .001 from the circle of radius 6.8 with the same initial endpoint and tangent; the end midpoint differs from its nominal circle center by at most .0005. Therefore the planar norm about this end's own center, including the real offset \(r\), is at most \(6.8+4.98+.002\). On each arm the centerline has distances in the two axes from the common midpoint bounded by \(X_0/2\) and \(h_e/2+H_0/2\); its additional planar norm is at most \(4.98\) by (6) and the first row of the table. This is smaller than the preceding end bound with the half-distance added. The actual initial axial coordinate is \(q\), with total width less than \(2.24\). Hence
\[
  D_0\le\sqrt{[2(5.779+6.8+4.98+.002)]^2+2.24^2}<35.20,\qquad
  .03 D_0<1.056<1.057 .                                                \tag{8}
\]
Conversely use the actual horizontal outermost points on each end parallel belonging to a section label minimizing \(r_0\). The two outward excursions of their centerlines are at least \(R_e\) by the softened-turn comparison on the first quadrant. Their horizontal separations therefore give \(D_0\ge X_0+2(6.8-\min r_0)>34.70\).

The complete right end subannulus with interior cap material \(.10<u<.20\) remains fixed pointwise. Its open angular semicircle has material points approaching its two endpoints at \(u=.15\), whose world distance is \(h_e\ge13.60\). In the final phase the cap marker on the translated left end at the same radial material coordinate has world axial coordinate \(mH_1/A>7.28\) by (2), the fixed right end being at \(y=0\). Every point of the entire initial image has \(y<.058\), by (6). Its distance to that final point is greater than \(7.22\). In particular the symmetric Hausdorff distance in the held frame exceeds \(7.22>.205D_0\), and the fixed open grip diameter exceeds \(.386D_0\).

For the final diameter, translate the midpoint of the two final end centers by \(-1.1e_y\). Each correspondingly shifted end center is within \(\sqrt{X_1^2+H_1^2}/2<5.29\) of this common center. On its end patch the physical width in the sectional \(q\)-direction is between \(-2.124-4.68/32\) and .058; its distance from \(-1.1\) is less than \(1.3\). The horizontal-plane distance about that end center in the \(xz\) view is less than \(6.8+1.60+.002\), since \(r>-.150-.37-1.078>-1.60\). Thus each end is in a ball of radius \(5.29+\sqrt{(6.8+1.60+.002)^2+1.3^2}<13.81\) about the common shifted midpoint. On each arm the centerline's absolute Cartesian components relative to this midpoint satisfy \(|x|<3.77,\ |y|<4.8,\ |z|<6.918\): the monotone transverse rise is \(H_1\) in its tilted plane, and the original upper/lower separation is \(h_e\). Its norm is less than \(9.24\); adding \(|c_1|<7.391\) bounds the entire terminal diameter by \(33.3\). Since the diameter functional is 2-Lipschitz for Hausdorff distance and invariant under all of \(E(3)\),
\[
    \inf_{Q\in E(3)}d_H(F_0(M),QF_1(M))
             \ge (D_0-D_1)/2>.70 .                                     \tag{9}
\]
The position, grip, reach and diameter estimates thus all refer to the same complete closed surfaces.

## Metric identity and a compulsory change of the lower boundary branch

For the actual material fields the two Gram matrices have the same transverse entry 1 and the same mixed entry 0. Their remaining entries are \(W_t^2\) and \(W_0^2=(1+k r_0)^2\). On the entire cap the third entry agrees, including both true rims. On each upper arm (3) pays it on every point from \(u=0\) through \(K\), around the real softened semicircle and both incident shoulders. On the lower arm the same equation gives
\[
                  W_t-W_0=-2k m q_t\qquad(0\le u\le K).              \tag{10}
\]
For example on a constant-rate lower ramp \(|k|=1/(32\cdot3.68)\), at the far end \(K\) of the known itinerary, \(q_1(K)=q_E-d(32)/32\). Since \(d(32)\ge K\sqrt{1-32^{-2}}>3.928\), (10) gives \(|W_1-W_0|>.066\). Here \(0<W_0<1.05\). Writing \(W_1/W_0=1+x\), we have \(1+x>0\) and \(|x|>.066/1.05\). On either sign the actual relative longitudinal Gram discrepancy exceeds .12. The two exact global columns and the fixed positive-thickness tube therefore coexist with a large discrepancy in the actual third component.

This particular **prescription on the entire evolving cap** also prevents an exact family based at the chosen original embedding, even allowing general nonplanar extensions. Pick a fixed lower-arm interval where \(k=1/(32R_a)>0\). It has nonzero length between the reserve easings. At the outer edge of the cap \(u_c=.20\) use the first half of its genuine negative pulse: \(\beta<0,\ \beta'<0\) on \(u_c<u<u_c+.025\). In this open strip the original material metric and curvature are
\[
       g=du^2+H(u)^2ds^2,\quad H=1+kr_0,\quad
       K_g=-H''/H=k\sin\beta\,\beta'/H>0 .
\]
At \(u_c+\rho\), \(\beta=-a\rho^3+O(\rho^4)\) with \(a>0\). Thus \(K_g=\rho^5 k_1(\rho)\) with \(k_1(0)>0\) smooth from the advancing side. The boundary has \(H'=k\), so the curved-trace version of the comparison is needed.

For each fixed \(m>0\) take the actual lower cap frame of (1), where \(\lambda=-mk\), and the opposite plane comparison
\[
 \widetilde\varphi=-\chi+\arccos(\cos\beta/A),\qquad
 (\widetilde r',\widetilde q')=(\cos\widetilde\varphi,\sin\widetilde\varphi),
 \qquad \widetilde X=\gamma_t+\widetilde r\,U+\widetilde q\,N .
\]
Integrate from the real cap midpoint with zero integration constants. Then \(\widetilde r-m\widetilde q=r_0\), making this an exact comparison on the strip. It agrees on the entire cap and with all its seam two-jets. Its angular second fundamental form on the seam, for the normal \(N\), is \(H k m\ne0\). For a general competing spatial \(C^2\) isometry prescribing that cap the seam jets also coincide, by continuity from the open cap interior.

Apply the one-sided elliptic comparison of R944 with the positive order-five coefficient; the arbitrary integer order version is explicit in R948. Its hypotheses just verified include the actual warped coefficient \(H\), the nonzero angular second form and the common curved seam jets. In the partial Legendre variables the tangential second coefficient has order \(t^5\), its normal derivative has positive leading order \(t^4\), and the tangential drift is \(O(t^4)\); these are the coercive orders of that boundary estimate. The initial common open subset may shrink with \(m\). On the connected fixed positive-curvature strip equality extends throughout its interior: at a limit of local equality points, common jets give the same definite height-Hessian branch for a nearby choice of normal direction and a regular partial Legendre chart. The difference is a uniformly elliptic equation with locally Lipschitz leading coefficients and bounded lower coefficients, as in the interior step of R944. Unique continuation in that chart gives open equality again, using three independent height directions. This open-and-closed argument concerns each individual positive \(m\); it requires no estimate uniform as \(m\downarrow0\).

Now choose once and for all an interior angular label and \(u_*=u_c+.0125\). At that fixed material point every such exact competitor is \(\widetilde X\). As \(m\downarrow0\), its actual lower frame tends to the original one, but the comparison angle tends to \(-\beta\) on the negative pulse. Dominated convergence along the indicated path from \(u_c\) gives a radial \(r\)-coordinate tending to the original one and the limit difference in the \(N_0\)-coordinate
\[
     -2\int_{u_c}^{u_*}\sin\beta(u)\,du>0 .
\]
The entire initial cap interval contributes zero to this difference. Consequently no sequence of exact spatial \(C^2\) extensions of these cap poses at positive phases tending to zero can converge even pointwise there to this particular \(F_0\). This uses a finite physical pulse and its actual degenerate-to-positive transition. It does not assume a differentiable clock or a planar competitor. It is a boundary obstruction for this fixed initial pulse and these cap poses, independent of the new return length and of the positive tolerance problem. The closed comparison above realizes its stated two exact global Gram entries, quantitative hold, full-image distinction and reach throughout. A new exact construction must change the conflicting cap-side data or the fixed initial material, as well as close its remaining global metric equation.
