# R953. Two floating full disks and a whole middle annulus on one cylindrical development, with equal-length full shoulders and macroscopic axial closure

There is a one-parameter family of closed embedded two-spheres with a single fixed initial metric, two genuine bending disks and an entire bending middle annulus on the same spatial development. The three registered levels have exact first forms for every phase. Every chord joining any two of their material points is no longer than the **initial spatial** chord. Every full, fixed-angle material meridian of both intervening shoulders has its initial pointwise speed after a three-dimensional adjustment. The family has a fixed open grip of diameter greater than 12, initial diameter below 32, all-phase reach greater than 1.07, held displacement greater than 8.9 and positive Euclidean quotient distance. Those estimates concern the full closed surface. The two remaining angular Gram entries on the true shoulders have not been solved. No computation or fixed-tolerance isometry is claimed.

The contraction here is a decrease of the actual separation of the three physical levels. Curving their one common planar development uses a small fixed, positive parameter. The macroscopic displacement has a lower bound independent of that small parameter. The construction does not prescribe incompatible rotations of two remote end bodies and infer a joining sheet from their poses. Both cap frames, their actual material marks and the middle frame are given by the same spatial function. We derive below the periodic Cauchy data this choice really imposes.

## The closed initial material surface and a full-amplitude unit-speed profile

Use coordinates \((X,Y,Z)\) and write the planar radial coordinate as \(r\), with \(X=r\cos s,\ Z=r\sin s,\ s\bmod 2\pi\). First make a comparison surface of revolution. Its generating meridian runs from the bottom pole to the top pole. Its material arclength is \(u\) and its tangent is
\[
                   (r',p')=(\sin\theta,\cos\theta).
\]
The vertical coordinate \(p\) is normalized to be zero on the top disk. The following easing fixes all the profiles, including the orders of contact at their edges. Put \(S_5(v)=10v^3-15v^4+6v^5\) on \([0,1]\), extended constantly off that interval. Set \(\delta=1/200,\ e(v)=S_5(v/\delta)S_5((1-v)/\delta)\) on \([0,1]\), \(E(v)=\int_0^v e/\int_0^1e\), extended by its endpoint values. Then \(E\in C^3,\ E(1-v)=1-E(v)\), its rise starts at order four with positive coefficient, \(0\le E'\le1/.99,\ |E(v)-v|<.011\) on \([0,1]\). On a turn of length \(l\) from \(\theta_1\) to \(\theta_2\), use \(\theta_1+(\theta_2-\theta_1)E(u/l)\) in local arclength. A quarter turn has length \(Q=1.24\pi/2\). Its radial and vertical displacements in absolute value are the same number \(b\) for the quarters below. Indeed symmetry gives equal sine and cosine integrals. Comparison with the linear turn, using the Lipschitz constants of sine and cosine, gives
\[
 |b-1.24|\le Q(\pi/2)(.011)<.034,\qquad 1.20<b<1.28 .
\]

A pulse of sign \(\sigma\) has an eased turn from \(0\) to \(\sigma q\) of length 1.6, a constant segment of length 2.1, and the reversed turn of length 1.6. Set \(q_0=.20,\ q_1=1.32,\ q=q_0+(q_1-q_0)S_5(t),\ 0\le t\le1\). A pair of pulses has signs minus, plus in that order. It restores the exact initial radius. Its radial excursion below that radius is
\[
 B(q)=3.2\int_0^1\sin(qE(v))\,dv+2.1\sin q<3.94 .
\]
For the bound use monotonicity up to \(1.32\), \(\int\sin(1.32v)\,dv=(1-\cos1.32)/1.32\) and the error \(1.32(.011)\). Each single pulse has height
\[
 J(q)=3.2\int_0^1\cos(qE(v))\,dv+2.1\cos q .
\]
It decreases strictly with \(q\). At the initial end \(J(.20)\ge5.3\cos(.20)>5.19\). At the final end \(J(1.32)\le3.2(\sin(1.32)/1.32+1.32(.011))+2.1\cos(1.32)<2.93\).

Take \(A=5.6\). The whole meridian in order is as follows.

1. Follow the flat bottom disk from \(r=0\) to \(r=A-b\) with \(\theta=\pi/2\). Turn to zero on a quarter, reaching radius \(A\).
2. Traverse an inward and outward pair of pulses starting and ending at \(A\). Turn from zero to \(\pi/2\) on a quarter. Traverse the horizontal annulus of radial width .5, from \(A+b\) to \(A+b+.5\).
3. Turn from \(\pi/2\) to zero on a quarter. Traverse the second pair of pulses from radius \(A+2b+.5\) back to that radius. Turn from zero to \(-\pi/2\) on a quarter. Traverse the top flat disk from radius \(A+b+.5\) to the pole.

The two disks are complete, and the full angular middle annulus has two boundary circles. The heights of these three sets, from the top down, are \(0,-\ell(q),-2\ell(q)\), where \(\ell(q)=2b+2J(q)\). Write \(d(q)=\ell(q_0)-\ell(q)\). Thus \(d(q_1)>4.52,\ 0\le d\le10.6\), and \(\ell(q)>5\) for all phases. The two actual one-way drops in end separation are both \(d\). All turns have the indicated zero derivatives at their joins. There are no polar singularities because neighborhoods of the poles are actual planar disks. The whole generating curve, including its material derivatives through order two, is continuous in the phase.

## Full physical normal radius for this closed family

Every nonhorizontal part of the meridian has \(p'>0\). On the pulsed parts \(r\ge5.6-3.94>1.66\), and on the quarters \(r\ge5.6-b>4.32\). The curvature of the meridian throughout is bounded by
\[
 \max\{1/(1.24\cdot .99),\,1.32/(1.6\cdot .99)\}<.835 .
\]
Use the outward profile normal \((p',-r')\). For each signed offset \(|a|\le1.16\), the tangent of the offset curve is a positive multiple of the original tangent, because \(|a\theta'|<1\). Its vertical component is nonnegative. The only constant vertical levels on true intervals are the disks and the horizontal middle shelf, and on each the radius is strictly monotone, up to its pole. Each other point has positive offset radius: on the nonhorizontal pieces it is at least \(1.66-1.16\); on shelves and disks the axial displacement does not change the radius. The different shelves are separated in height, even allowing signed offsets of size 1.16. The rotated offset is consequently an embedded sphere for each such \(a\). This argument treats both opposite sides, the entire angle, and the disks at the rotation axis.

These statements imply reach at least 1.16. A point at distance \(0<l<1.16\) having two nearest marks lies at normal distance \(l\) from both. Both signs are the same, because the open nearest-point segments lie entirely in the component of the complement containing the point; the base surface separates the two components. This would contradict injectivity of the single signed offset. There is no focal point in this tube, by the profile factor just bounded and the positive offset radius on every nonaxial circle. The original diameter is at most
\[
 \sqrt{(4b+4\cdot5.3)^2+4(A+2b+.5)^2}<31.7.
\]
The proof uses the whole physical surface throughout. It does not infer a thickness for adjacent charts from their individual radii.

## One common development and every marked pair on all three levels

Let \(w(X)=S_5((|X|-.04)/10)\), with the previously specified extensions. It is identically zero on a neighborhood of \(X=0\) and is \(C^2\) globally. For the later curvature expansions away from the splice \(X=\pm .04\) it is polynomial. Fix a small number \(\epsilon>0\) once for the entire family, put \(\alpha_q=\epsilon(1+d(q))\) and define
\[
 \lambda_q(X)=\alpha_q w(X),\quad
 f_q(X)=\int_0^X\cos\lambda_q(h)\,dh,\quad
 G_q(X)=\int_0^X\sin\lambda_q(h)\,dh,\quad
 \Phi_q(X,Y,Z)=(f_q(X),Y+G_q(X),Z).
\]
For sufficiently small \(\epsilon\), \(f_q'>0\) globally and the map is a spatial diffeomorphism. On any horizontal planar set \(\Phi_q\) restricts to the genuine isometric cylindrical development \(C_q(X,Z)=(f_q(X),G_q(X),Z)\) followed by a vertical translation. In particular the physical disk and annulus placements are
\[
                   C_q(X,Z)-j\ell(q)e_Y,\quad j=0,1,2 .
\]
Their entire domains and all their interior material labels are fixed. The initial embeddings already use \(\Phi_{q_0}\), including its nonzero curvature on the appropriate cap subregions. The closed rectangle \(H=\{|X|\le .03,\ |Z|\le 6.1\}\) is contained in the top disk, is fixed pointwise, has interior and has diameter greater than 12. Both caps and the middle annulus have genuinely changing second form where \(w'\ne0\). Their axial tangent and normal are generated by the very same \(\lambda_q\).

Let two marks have planar coordinates \((X_i,Z_i)\) and levels \(j_i\). For equal levels, the squared \(XY\) displacement, for \(X_1<X_2\), is exactly
\[
 \int_{X_1}^{X_2}\int_{X_1}^{X_2}
   \cos\{\alpha_q(w(x)-w(x'))\}\,dx\,dx'.
\]
It decreases with \(\alpha_q\) while \(\alpha_q<\pi\), and the \(Z\)-displacement is fixed. This pays any two marks on the same level, including across the hole of the middle annulus. For distinct levels put \(j=|j_1-j_2|\), \(l_q=j\ell(q)\), \(\Delta G_q=G_q(X_2)-G_q(X_1)\). Both signs of this latter difference must be allowed. Here \(|X_2-X_1|<18,\ |\Delta G_{q_0}|\le18\epsilon,\ |\Delta G_q-\Delta G_{q_0}|\le18\epsilon d\), and \(l_0-l_q=jd\), where \(l_0=j\ell(q_0)\). The change in the squared spatial distance is at most
\[
 -jd(l_0+l_q)+2l_q\,18\epsilon d+2jd\,18\epsilon .
\]
The \(Z\)-terms cancel and the common-cylinder squared chord change was nonpositive. Since \(j\ge1,\ l_0\ge l_q>5\), the displayed bound is negative for \(d>0\), for example for \(\epsilon<10^{-3}\). Thus every pair from the union of the three entire marked surfaces passes the initial spatial chord bound, and hence the length bound for **every** path on the initial material sphere with those endpoints. This includes both signs, different polar angles, both circles of the annulus, the grips and cross-shoulder diagonals through the other components. A pointwise distance contraction on these prescribed sets is a necessary boundary property. It does not produce a full isometric immersion.

## A single Cartesian surface and Euclidean arclength shooting on both true shoulders

It is necessary to recompute the meridian speeds after applying the development. Use a separate scalar \(\zeta=\zeta_j(s,q)\) on each shoulder. On its pair of pulses replace \(r\) by
\[
                       R=R_b+(1+\zeta)(r-R_b),
\]
where \(R_b=A\) or \(A+2b+.5\) is the actual base radius of the pair. Keep \(p\) fixed; on all other pieces set \(R=r\). The negative pulse followed by its reverse flow returns \(r\) to \(R_b\) with vanishing first and second derivatives, and the joined curve has the indicated regularity at both ends of the pair. In fact \(r-R_b=O(v^5)\) at either endpoint in an inward local arclength \(v\). Form the actual physical point
\[
 B_j(s,u,q,\zeta)=
 \Phi_q(R\cos s,p,R\sin s).
\]
For a fixed leg and fixed \(s\) its physical speed in the old parameter is the positive square root of
\[
 v^2=R_u^2+p'^2+2\sin(\alpha_qw(R\cos s))\,R_u p'\cos s .
\]
Let \(L_j(s,q,\zeta,\epsilon)\) be the integral of this speed from the disk rim to the adjacent annulus rim in the increasing material orientation, meaning the lower disk to the lower annulus rim or the upper annulus rim to the upper disk. Include both quarters and the complete pair. The target is the true initial \(L_j(s,q_0,0,\epsilon)\), with the same fixed nonzero \(\epsilon\). At \(\epsilon=0,\zeta=0\) the target is attained for all \(s,q\). At this root the derivative in \(\zeta\) equals
\[
             \int_{\mathrm{pair}}\sin^2\theta\,du
                    \ \ge\ 4.2\sin^2(.20)>.16 .
\]
The formula follows by differentiating the actual Euclidean length; the quarters do not depend on \(\zeta\). The positive derivative is uniform in both closed variables. On one uniform neighborhood of zero it stays positive by continuity, the shooting residual at \(\zeta=0\) tends uniformly to zero with \(\epsilon\), and the intermediate value theorem gives a unique root in that neighborhood. The parameter implicit function theorem, or differentiation of the single monotone integral, gives a \(C^2\) root in \(s,q,\epsilon\), periodic at both angular ends. In particular \(\zeta_j(s,q_0)=0\) and \(\zeta_j\to0\) in \(C^2(s,q)\) as \(\epsilon\to0\). To justify the last assertion using just \(w\in C^2\), the first two differentiated implicit equations have continuous derivatives of the integral of the required orders on the whole compact parameter set, and their right sides at zero coincide with the derivatives of the constant root. The angle splice in \(u\) is fixed throughout.

Finally write \(A_j(s,u,q)\) for the actual integrated speed of this shot curve starting at the lower \(u\)-boundary of its shoulder. Use on each shoulder the actual increasing reparametrization
\[
 \widehat u=A_j(s,\cdot,q)^{-1}\big(A_j(s,u,q_0)\big),\qquad
 F_q(s,u)=B_j(s,\widehat u,q,\zeta_j(s,q)).
\]
The total length equation gives both endpoints exactly. In the reverse orientation the identical construction follows by subtracting from those total lengths. The positive speed is bounded below uniformly. At a horizontal disk or shelf boundary \(v=1,\ v_u=0\), while \(v_s=0\), at both phases: \(p'=p''=R_{uu}=0,\ |R_u|=1\) there. At the same boundary \(\widehat u=u,\ \widehat u_u=1,\ \widehat u_{uu}=\widehat u_s=\widehat u_{ss}=\widehat u_{su}=0\) except for the stated unit first radial derivative. For instance \(\widehat u_{su}=0\) follows by differentiating the identity \(\widehat u_u(s,u_{\rm end})=1\). Thus the full Cartesian two-jets agree on the caps and both sides of the annulus. Using a small interval of horizontal collar on either side of the nominal boundary, when desired, only relocates the chart change inside the same planar set. At the original joins inside a shoulder the same speed primitive is used from both directions. The maps are globally \(C^2\), jointly continuous in the strong material \(C^2\) topology, and have no cut in the \(s\)-period. They satisfy
\[
            |\partial_uF_q(s,u)|^2=|\partial_uF_{q_0}(s,u)|^2
\]
on the full fixed shoulders, in addition to all three Gram entries on the entire marked levels. Both controls are solved in the real three-dimensional Cartesian map; a speed normalization performed before \(\Phi_q\) would give a different result.

For clarity the fixed metric \(g\) is \(F_{q_0}^*g_{\rm E}\), not the rotational comparator. At \(q=q_0\) there is no parameter shift and no shot perturbation. In the nonpolar chart put \(X=r_0\cos s,\ X_s=-r_0\sin s,\ X_u=r_0'\cos s\). Its entries are
\[
 g_{ss}=r_0^2,\quad
 g_{su}=\sin(\lambda_{q_0}(X))X_s p_0',\quad
 g_{uu}=1+2\sin(\lambda_{q_0}(X))X_u p_0'.
\]
Polar Cartesian charts on the two disks have their ordinary Euclidean metric. The final \(F_s,F_u\) and Hessians are derivatives of the same reparametrized Cartesian position. The two angular entries on the two complementary shoulders require solving for further shape functions. Rotational symmetry of the comparator does not make the true mixed entry vanish.

## Whole-image estimates after both physical operations

All the physical parameterizations tend in material \(C^2\), uniformly in all phases, to the original unit-speed comparison family as \(\epsilon\downarrow0\). This follows from the compact implicit estimates, positive-speed inverse and the above joint derivatives at each seam. The normal tubes of this entire compact comparison family have a strict margin: for \(|a|\le1.10<1.16\) each bounded closed tube parameterization is injective with derivative of full rank. The reach result above identifies the nearest foot and signed distance throughout this smaller tube (the local normal projection continues until a focal point or another first nearest foot). For an explicit uniform openness argument, local inverse neighborhoods can be chosen uniformly over the compact parameter domain including phase; outside a fixed neighborhood of the diagonal the difference of the two normal-tube positions has a positive lower bound uniformly in phase. A sufficiently small \(C^1\) change of these tube maps therefore preserves injectivity and rank on \(|a|\le1.08\), including its boundary by using the extra .02. Since a \(C^2\) change of the surface is a \(C^1\) change of the true unit normal, the complete physical surface has reach greater than 1.07 for each phase and is embedded. Its initial diameter is below 32. There is a single positive \(\epsilon_*\) for all the preceding conclusions; every fixed \(0<\epsilon<\epsilon_*\) gives one fixed input. No specific floating-point value is certified by this compactness argument.

The start contains the point at \(X=Z=0\) on the true lower disk, of height \(-2\ell(q_0)\). At the last phase the vertical coordinate of every point of the closed sphere is at least \(-2\ell(q_1)-18\sup|\sin\lambda_{q_1}|\) for sufficiently small \(\epsilon\); the radial pulse scaling affects \(X\) continuously and can be kept below 9 in absolute value. The variable \(p\) itself stays between the true disk heights and the arclength reparametrization does not remove or add any points. Shrinking \(\epsilon_*\) once gives an old point at distance greater than 8.9 from the *whole* new image. Thus the held distance exceeds \(.2D\). The held distance here is the Hausdorff distance of the two full images in their registered grip coordinates.

At \(\epsilon=0\) the terminal enclosed volume is strictly smaller than the initial one. Indeed it is \(\pi\int r^2p'\,du\). On either pulse pair each material radius never increases with \(q\): on the first lobe use its direct integral of \(-\sin(qh)\), and on the second use its remaining integral of \(-\sin(qh)\) to its fixed terminal radius. Also \(p'=\cos(qh)\) decreases strictly on the plateaus and never increases elsewhere. The other parts have unchanged radii and vertical speeds. Thus the two volumes have a strictly positive difference. It persists for the actual shots at sufficiently small fixed \(\epsilon\), by \(C^1\) continuity of the signed volume integral, with the same outward orientation. The terminal image cannot be congruent to the initial one under any Euclidean isometry. The Hausdorff quotient distance is positive: a sequence of rigid motions whose images converge to the initial compact image has bounded translations and a convergent orthogonal subsequence. This proves the noncongruence and whole-image thickness/visible estimates on one field.

## The actual whole-circle radial Cauchy equations

There is no angular side on either free shoulder. The preceding three-level contractions do not provide characteristic inputs. The radial boundary data are the Cartesian points \(C_q-j\ell(q)e_Y\) and their true two-jets. To see what happens to radial Cauchy evolution, at the initial rotational precursor use the outward normal \(n=p_0'e_r-r_0'e_Y\). Let \(J=D\Phi_{q_0}\), \(W=|J^{-T}n|\). The unnormalized second fundamental form of \(F_{q_0}\) in the chart is exactly
\[
 W\,II=\begin{pmatrix}-r_0 p_0'&0\\0&\theta_0'\end{pmatrix}
       +c\,dX\otimes dX,\qquad
 c=-\lambda_{q_0}'(X)[p_0'\cos s\tan\lambda_{q_0}+r_0'\sec\lambda_{q_0}].
\]
In fact \(\Phi_{XX}=\lambda'(-\sin\lambda,\cos\lambda,0)\), and multiplication by \(J^{-1}\) gives \(\lambda'(-\tan\lambda,\sec\lambda,0)\). The other Cartesian second derivatives of \(\Phi\) vanish. Thus on any horizontal rim
\[
          (W II)_{ss}=c r^2\sin^2s,\quad
          (W II)_{su}=cX_sX_u,\quad (W II)_{uu}=cX_u^2.
\]
The same formula with current cylindrical curvature gives the imposed cap or annulus jet. All entries vanish on the open rim arcs \(|r\cos s|<.04\); even where \(c\ne0\) there are two genuine tangent-to-ruling labels \(s=0,\pi\) with vanishing angular normal curvature. Off these arcs and labels the angular normal curvature need not be small relative to the first nonzero curvature of the adjoining collar.

Here are the degeneracy orders for the actual fixed intrinsic Gaussian curvature on the nonflat side. Use inward distance \(v\) from the horizontal endpoint of a quarter. There \(p_0'\) has a nonzero term of order four, \(\theta_0'\) one of order three, \(|r_0'|\to1\). The determinant of \(WII\) is
\[
   -r_0p_0'\theta_0'
   +c[\theta_0' r_0^2\sin^2s-r_0p_0'(r_0'\cos s)^2].
\]
The smooth positive factors \(W^2\det g\) do not affect the orders. Where \(w'(X)\ne0\) and \(\sin s\ne0\) the leading order is three. At \(s=0,\pi\), the actual rim radii are below 10 and above .04, so \(w'(\pm r)\ne0\), and it is four. In the interior of the open zero strips it is seven. At their limiting labels a separate two-variable transition occurs; these are not ordinary noncharacteristic points. In particular a single global radial Cauchy argument requiring angular \(II_{ss}\) bounded away from zero does not apply. The open zero strips alone are not sources of incoming angular data for a full-circle evolution either.

One formulation of the remaining joint problem uses an actually periodic symmetric tensor \(h_{ab}\) on both true shoulders. With the above fixed metric and its true Levi-Civita connection one must solve
\[
    \nabla_s h_{ub}=\nabla_u h_{sb}\ (b=s,u),\qquad
    h_{ss}h_{uu}-h_{su}^2=K_g\det g .
\]
Choose a smooth periodic oriented orthonormal frame on each material annulus, use the metric tangential connection and \(h\) in the Gauss-Weingarten equations, and integrate the two real tangent columns for the position. At each of its two material boundary circles require the actual point, tangent frame and the normal second derivatives of the specified shared development, with the fixed outward normal orientation. Around the angular loop the full spatial frame monodromy must be identity and the translated position period must be zero. Equivalently at an anchored true boundary the frame and position periods follow from the periodic data and flatness of the Euclidean moving-frame connection if one has already solved Gauss and both Codazzi equations. The other complete boundary still requires equality pointwise in mark and frame and the real second form across the join. In the smooth class these conditions suffice to reconstruct the physical isometric immersion: on the simply connected cover the flat frame system is path independent, the tangent-valued position form is closed by the structure equations, and the two period conditions descend both primitives. The remaining embedding and normal radius are then properties of that reconstructed solution. This is a system on the complete circle and on both ends, using the actual \(g_{su}\), including the stated mixed degeneracies.

For a further check, at \(\epsilon=0\) there is no rotationally equivariant exact family with the stated changing level heights. Equivariance in the registered polar angles would give \(F=(\operatorname{Rot}_s V(u),y(u))\) in horizontal-plane rotation notation, with planar \(V(u)\) of radius \(r_0(u)\) by the angular metric. On each shoulder \(r_0>0\); vanishing mixed metric forces its azimuthal offset to be constant and the radial metric forces \(|y'|=p_0'\). At each mark with \(p_0'>0\) the sign is the initial sign throughout any strongly continuous family, and where \(p_0'=0\) the derivative is zero. Integration fixes both heights. Thus even in this rotational limit the missing angular equations carry a macroscopic charge. For the stated nonzero preload the rotational comparison is not the fixed metric, a full rotational action need not be an intrinsic symmetry, and no general exact-isometry obstruction or existence theorem follows from that limiting calculation. The signed full-circle transmission, the two combined spatial end conditions, the two remaining Gram entries of the closed field, and a convergent fixed-input numerical construction remain open.
