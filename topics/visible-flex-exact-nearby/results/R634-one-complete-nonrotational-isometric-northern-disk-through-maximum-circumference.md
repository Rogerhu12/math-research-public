# A complete regular nonrotational isometric northern disk through the maximum circumference on the true closed assembly

For the actual R607 metric let $r_m$ be the unique northern maximum of the circumferential radius, measured outward from the pole. For some **strictly positive $a$** one smooth closed marked embedded sphere retains the entire true R634 body and its two complete positive collars, a genuinely nonrotational regular northern isometric disk on **$0\le r\le r_m+a$**, and a nonrotational southern isometric disk on $0\le r\le .435$. The given curvature area is exact everywhere. The northern disk in particular includes the entire original northern polar profile of meridian length $>1.56$. The one northern disk crosses the maximum with its original regular center and with its complete first fundamental form at every point. Its equatorial curve has nonconstant axial height.

One may instead retain both actual R607 small pole disks and their outward continuations, with the independent isometric annuli $[.0203,.435]$ and $[.0108,r_m+a]$. This version has short additional inner shoulders. In either version, an outer positive shoulder still intervenes before each true collar. The northern polar placement is chosen by this construction. The resulting $a$ is positive but the proof does not price its size.

## A full nonlinear polar chart across a vertical tangent

Write $u=w_r,\ \rho=\sqrt{1-u^2}$ in northern outward arclength and use the rotating isometry $X_0=w e(\theta)+z(r)p$ with $z'=-\rho$. Here $p$ is the common northward spatial axis. By the [actual polar profile and rim inequalities](R634-a-southern-isometric-disk-of-radius-435-and-northern-disks-before-maximum-circumference.md), $u(r_m)=0,\ u_r=-K_g w<0$; choose any fixed $R_*>r_m$ sufficiently close to the maximum and still strictly inside the northern positive wing.

Let $O$ be on the axis, just below the plane of the last reference circle. Then $Z=(X_0-O)\cdot p>0$ on the whole compact disk and $h=(X_0-O)\cdot n_0>0$ for its outward normal. To check the second strict inequality first put $O$ in that last plane. Horizontal sections bound a strictly convex body closed by the flat disk in the plane: $w$ as a function of $z$ has second derivative $-K_g w/\rho^4<0$ off the pole. The center of the flat disk is strictly inside every curved tangent plane, including at its edge since $w(R_*)\rho(R_*)>0$. Compactness preserves the inequality under a small downward shift.

Use the actual scalar $v=\frac12|X-O|^2$. Its equation in the fixed intrinsic metric is
$$
 E(v)=\det_g(g-\nabla^2v)-K_g(2v-|\nabla v|^2_g)=0.
$$
At $v_0=\frac12|X_0-O|^2$, $g-\nabla^2v_0=h\,\mathrm{II}_0>0$ and $2v_0-|\nabla v_0|^2=h^2>0$. The linearization $L$ is uniformly elliptic up to sign, even on and beyond the maximum circle. Axial translation of the rotating immersion gives $LZ=0$. Since $Z>0$ on the closed disk, conjugating by $Z$ removes the zeroth-order term. The maximum principle and Dirichlet Schauder theory give an isomorphism for the homogeneous Dirichlet linearization. The implicit function theorem therefore realizes every sufficiently small smooth Dirichlet perturbation on the fixed larger circle by a true nearby solution. This includes the nonconstant threefold-reflection invariant perturbations used below.

For completeness put $h_v=\sqrt{2v-|\nabla v|^2}$, $\mathrm{II}_v=(g-\nabla^2v)/h_v$. The scalar equation gives Gauss, and $\partial_i h_v=(\mathrm{II}_v)_{ij}\nabla^j v$. Commutation of the two Hessian derivatives and the two-dimensional Gauss identity give Codazzi for $\mathrm{II}_v$. Develop the forms on the simply connected disk. In the outward-normal convention $X-O=\nabla v+h_v n$, interpreted in the developed frame, has differential equal to the spatial tangent coframe and squared norm $2v$. This fixes the spatial solution with the chosen pole frame. It varies smoothly with the data with any fixed finite number of derivatives by first using sufficiently high Schauder order and then integrating the frame. All nearby immersions on this fixed larger disk are embedded and strictly self-supporting: near the diagonal use positive curvature in local graph charts, and off the diagonal use the strict support of the compact rotating cap against itself. The pole and its marked mirror fix the dihedral registration.

## Independent relative normal tilts on the full maximum circle

For an allowed frequency $n=3j\ge3$ write a first variation with horizontal polar frame $e,e_\theta$ as
$$
 V=A(r)\cos(n\theta)e-\frac{A(r)}n\sin(n\theta)e_\theta+C(r)\cos(n\theta)p .
$$
The angular metric variation vanishes identically. The mixed and radial equations are respectively
$$
 C=\frac{w A'+u(n^2-1)A}{\rho n^2},\qquad C'=u A'/\rho .
$$
Equivalently $(A'/\rho)'=(n^2-1)K_g A/\rho^3$. Set $A=w G$; then
$$
 \left(\frac{w^2}{\rho}G'\right)'=\frac{n^2K_g w^2}{\rho^3}G .
$$
There is a regular solution $G\sim c r^n,\ c>0$, extended to $R_*$; it stays positive and strictly increasing by this last integral identity. For existence at the center one can use the regular analytic polar profile and its positive indicial branch $r^n$. Equivalently the full angular equation $G_{rr}+(2u/w-\rho'/\rho)G_r+(K_g/\rho^2)G_{\theta\theta}=0$ is a smooth uniformly elliptic rotational equation across the pole: $w=r+O(r^3),\ \rho=\kappa_0 r+O(r^3),\ K_g=\kappa_0^2+O(r^2)$ with even smooth residual coefficients. Standard Dirichlet data in this one angular mode give the same regular solution after normalization. The resulting spatial variation is smooth at the pole, where its first jet vanishes. At the maximum $A'_m=w_mG'_m>0$, with $w_m=w(r_m)$.

Every finite sum of these infinitesimal bendings is the derivative of true isometric disks on the fixed larger radius $R_*$. Prescribe the boundary perturbation of $v$ to first order as $(X_0-O)\cdot V$. This function also solves the linearized interior equation: apply the scalar identity to $X_0+tV$ with its induced metric, whose variation vanishes. The Dirichlet linearization is invertible, so the true scalar variation coincides with it throughout the disk. Their second-form variations then agree by the scalar reconstruction identity. The initial pole position and frame can be fixed to first order since $V$ has zero first jet there. The linearized frame and position equations give exactly $V$ throughout.

At the intrinsic maximum $X_{\theta\theta}$ points along the inward spatial normal, since the speed is the constant $w_m$ and the geodesic curvature is zero. Its reference length is $w_m$. Hence the vertical component of the outward normal has first variation
$$
    \delta(n\cdot p)= n^2 C(r_m)\cos(n\theta)/w_m=A'_m\cos(n\theta).
$$
The positive multiplier allows every finite mean-free even threefold angular polynomial as an exact first variation of this scalar on the complete circle. All these linearized tilts come from actual full regular isometric solutions.

## A finite correction matched to the measured true rim

The horizontal projection of the actual northern turn is a smooth strictly convex oval, with support $h_C(\theta)$ in horizontal normal direction $e(\theta)$. Its perimeter $L_C$ satisfies
$$
  \frac{L_C}{2\pi}=\overline{h_C}\le w_{\rm turn}<w_m,\qquad
  p\cdot n_{\rm turn}<-.185 .
$$
The first inequality uses the projected true velocities at all angles. The last uses the [physical real-height receiver](R634-both-real-height-traces-on-embedded-round-metric-disks.md) with its northern testing axis $-p$. The true projection surrounds the origin. [Actual projected convexity and normal domains](R634-a-southern-isometric-disk-of-radius-435-and-northern-disks-before-maximum-circumference.md)

Put $\delta=w_m-\overline{h_C}>0$. Choose a nonzero finite mean-free even threefold polynomial $\gamma$ within $\delta/4$ uniformly of $h_C-\overline{h_C}$ in these marked angles. By the preceding calculation choose a true disk family $X_\epsilon$, smoothly registered before translation, with
$$
 n_\epsilon(r_m,\theta)\cdot p=\epsilon\gamma(\theta)+O(\epsilon^2)
$$
uniformly in angle. Raise this whole true disk by $\epsilon^{-1}p$, for small positive $\epsilon$. For any actual rim point $Y$, the separation in the support plane of any point of its maximum circle is
$$
 n_\epsilon(r_m,\theta)\cdot[X_\epsilon(r_m,\theta)+\epsilon^{-1}p-Y]
   =w_m-e(\theta)\cdot Y_h+\gamma(\theta)+O(\epsilon)>3\delta/4+O(\epsilon).
$$
The estimate is uniform in both angles and includes the actual varying height of $Y$. In particular it applies when the entire true rim would fail a supporting horizontal circular cylinder test.

On a fixed meridian neighborhood of $r_m$, $\partial_r(n_\epsilon\cdot p)\le-c<0$, by $u'=-K_gw<0$ for the seed and $C^2$ closeness. The derivative of the last separation is therefore bounded above by $-c/\epsilon+C$, uniformly in $Y,\theta$. It increases as one moves inward from $r_m$. Farther in, the seed has $u>0$ uniformly and all these separations are positive by the large translation. In the opposite direction all true rim normals have component below $-.185$, so their planes strictly contain the full translated cap for small $\epsilon$. The same estimates hold with $Y=0$ for positive cap support, since $h_C>0$. Fix one sufficiently small positive $\epsilon$. Compactness and the strict inequalities at the maximum then give some $0<a<R_*-r_m$ for which all the two-way supports remain strict through $r_m+a$. The donor normal region there has $n\cdot p>-.1$ after reducing $a,\epsilon$, hence is strictly nested inside the prescribed true normal circle. The new disk is genuinely nonrotational since its maximum-circle normal has a nonzero angular tilt mode; its height there also has a nonzero mode $C_m=w_m A'_m/n^2$. This choice of the polar placement is finite.

Use [the convex extension and relative marking](R634-two-embedded-convex-crowns-with-the-actual-collars-and-the-original-curvature-form.md) with this exposed disk, the true outer collars, and the southern .435 disk. The correct enclosed mass at its last circle follows from Gauss--Bonnet on this single genuine disk. Relative Moser gives the original marked curvature area over each remaining positive shoulder. The retained open positive collars and the closed negative body keep their original spatial parametrization. For the optional genuine R607 pole patches apply [the nested-disk support comparison](R634-two-original-isometric-pole-disks-and-larger-independent-isometric-annuli.md) at the small circles. The strict inner-to-annulus gaps extend to the maximum by the monotone rotating supports in the larger-disk proof, and persist a short distance beyond by compactness. The whole unshifted new donor is $C^2$-close to the rotating disk, so these strict gaps survive the perturbation. Place each true small patch in its donor's pole frame and translate them together. Its normal points strictly poleward, hence the outer true-rim comparisons on the northern wing also survive the common lift. Use separate relative curvature markings on each of the resulting annular gaps.

## The available collar beyond the maximum at large pole heights

The strict radial extension can be priced in the actual data. Set $\kappa=K_g(r_m)w_m>0$. For every fixed $0<s<\delta/\kappa$ the construction can retain the complete genuine northern isometric disk through
$$
                        r_m+s/H \qquad (H\ \hbox{sufficiently large}).
$$
It can simultaneously keep a positive subcollar of the true outer solution whose arclength width does not shrink with $H$. Choose the fixed trigonometric approximation $\gamma$ above with error smaller than $(\delta-\kappa s)/4$. Put $\epsilon=H^{-1}$. Uniformly for $0\le x\le s$ and all angles,
$$
 H\,n_\epsilon(r_m+x/H,\theta)\cdot p
   =\gamma(\theta)-\kappa x+o(1).
$$
Indeed the value at the equator has the already proved first variation and the radial derivative there tends uniformly to $u_r(r_m)=-\kappa$; the same derivative converges in a shrinking neighborhood. The unshifted horizontal and vertical positions remain bounded and the horizontal outward normal tends to $e(\theta)$. The margin against all true rim points consequently has lower limit at least $\delta-\kappa s-\|\gamma-(h_C-\overline{h_C})\|_\infty>0$, uniformly across this whole additional annulus. The earlier inward derivative argument gives a uniform margin back into the disk. Moving a true rim point by arclength $b$ changes this directed support separation by at most $b$. The true full positive solution is already defined on an open rim collar; fix a smaller uniform width below half this margin and small enough to retain $p\cdot n<-.1$ there. The reverse directed inequalities still gain at least $.1H$. This proves the simultaneous spatial attachment to a fixed actual positive subcollar.

The coefficient $\delta/\kappa$ is sharp in this large-height regime. Consider any exact family of complete disks, before translation $H p$ within $O(H^{-1})$ in $C^2$ of the rotating cap on a fixed neighborhood of $r_m$. Suppose its support planes on an endpoint at $r_m+s_H/H$ contain the true rim, with $s_H$ bounded and nonnegative. The normals on its maximum circle have an orientation-preserving horizontal azimuth $\psi_H=\theta+O(H^{-1})$ in $C^1$ and a vertical component $O(H^{-1})$. Their enclosed normal area is exactly $2\pi$ by Gauss--Bonnet, since the latitude is geodesic. Thus $\int(n_H\cdot p)\,d\psi_H=0$, and $H\overline{n_H(r_m,\cdot)\cdot p}=o(1)$ in the material angle. For each $\theta$ take the true point attaining $h_C(\theta)$. Integrate the corresponding nonnegative endpoint supports in $\theta$; the bounded unshifted terms give $w_m-\overline{h_C}+o(1)$, and the radial tilt change contributes $-\kappa s_H+o(1)$. Hence $\limsup s_H\le\delta/\kappa$. This bound refers to the indicated asymptotic family of placements.

The axial placement matters for a further isometric attachment. Any full isometric northern wing has $|P_{\rm pole}-Y(\theta)|\le l_N\le2.74$ at each physical rim angle, by the length of its original marked meridian. The [actual length enclosure](R634-common-spatial-poles-for-all-reflection-meridians-of-the-two-true-fillings.md) is independent of the immersion. A placement violating this necessary bound would have to move the retained polar piece to complete the original isometry. The support construction here allows the stated axial placement freedom.

For a quantitative finite-placement test at the last retained circle $D(\theta)$ of radius $r$, write $Y(\theta)$ for the true turn in the same fixed angular marking and $L=l_N-r$ for the remaining original meridian arclength. Before applying a trial axial shift $H$, any exact remaining shoulder must satisfy at every angle
$$
 |Y_h-D_h|\le L,\qquad
 Y_p-D_p-\sqrt{L^2-|Y_h-D_h|^2}\ \le H\le\
 Y_p-D_p+\sqrt{L^2-|Y_h-D_h|^2}.
$$
This follows from the Euclidean chord bound on that very material meridian. All the real intervals must overlap, with the same axis registration used for the support and curvature-area tests.
