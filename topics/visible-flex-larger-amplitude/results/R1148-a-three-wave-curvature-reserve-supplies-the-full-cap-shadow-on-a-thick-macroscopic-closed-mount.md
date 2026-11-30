# R1148. Three full directional curvature reserves on a new closed mounted sphere, with an explicit macroscopic family, a signed tube and a free-rim Cartesian evaluator

R1146 ruled out arbitrarily accurate fixed-reach realization of the R1140 macroscopic endcaps on its specified very weakly curved original wall. We now change the reference sphere. The entire central angular circle has three positive and three negative full-thickness radial wave cycles in its normal-angle map (the multiplicities and signs are counted below). The fixed input supplies both the actual directions and the positive sign required by the cap-support test, including all horizontal azimuths. It is also equipped with an explicit family of *closed surface positions*. Its diameter, fixed grip, held distance, reflected Euclidean quotient, all cross-cap material path budgets and *whole* signed normal-product radius are controlled on this one family. Two metric entries are exact on the entire wall, and the true third one is given explicitly; both complete caps are exactly isometric in the comparison. The remaining error on the wall is macroscopic. For subsequent positional corrections only the original open grip and zero state are fixed. No prespecified full terminal cap, whole proximal circle or entire wall is an extra constraint on that free field.

The companion scientific source is **scripts/resume_20261130/r1148_curvature_reserve_capped_mount.py**. Its full Git blob is `b0ec76f7122cfa030d22d1f1cc09ca4436a99fcc`. It supplies an entire fixed atlas, its target, and the true Cartesian two-jet for each spatial choice described in §7. No numerical run is claimed.

## 1. The material sphere and its fixed initial metric

Let \(n=(\cos\varphi,\sin\varphi)\), \(T=(-\sin\varphi,\cos\varphi)\). Define
\[
 h_1=\sqrt{\cos^2\varphi+.001^2\sin^2\varphi},\qquad
 h_2=\sqrt{.0005^2\cos^2\varphi+.020^2\sin^2\varphi},\qquad h=h_1+h_2.
\]
These are the supports of two genuine ellipses. Write \(c=h n+h' T\). For support \(h_i=\sqrt{a_i^2\cos^2\varphi+b_i^2\sin^2\varphi}\), \(h_i+h_i''=a_i^2b_i^2/h_i^3>0\). Thus \(c+\rho n\) has unit tangent \(T\) and positive angular speed \(h+h''+\rho\) at any of our positive offsets. It has both Cartesian reflection symmetries and encloses the rectangle \([-1,1]\times[-.020,.020]\) for \(\rho\ge0\), since each ellipse contains its longer axis segment and their convex Minkowski sum contains the sum of those segments. The horizontal core has padding .026. On the straight part of the exterior parallel it is convenient to set \(C=c+.266n\). Then \(|C_y|\le .001+.020+.266=.287\), \(|C_x|\le1+.0005+.266<1.267\), and \(C\cdot n=h+.266\ge.286\) (indeed \(h\ge .020\), e.g. \(h_1\ge|\cos\varphi|,\ h_2\ge.020|\sin\varphi|\)). The angular curvature is \(<1/.266\).

Set \(Z=3.06,\ Z_b=3.13,\ L=.010,\ R_b=.24,\ P(s)=10s^3-15s^4+6s^5\) on \([0,1]\). The raw convex core side is \(c+.026n\) for \(-Z_b\le z\le Z_b\). At its upper lip \(0\le v\le L\), put
\[
 h_v=P(v/L),\quad d_v=L\int_0^{v/L}P(s)ds,\quad q_v=v-d_v,\quad
                 X_{\rm core}=c+(.026-d_v)n,\quad z_{\rm core}=Z_b+q_v .
\]
Use the mirror lip below, and close by the horizontal disks at the two ends. Here \(d_L=q_L=L/2\). In the meridian plane the tangent from rim toward disk is \((-h_v,1-h_v)\) in outward-horizontal and upward components; the outward unit normal has the components
\[
      (c_v,s_v)=(1-h_v,h_v)/\sqrt{(1-h_v)^2+h_v^2}.
\]
The two components are smooth and well-defined at both ends, with zero first and second derivatives there. The horizontal support of the core at a fixed normal decreases with derivative \(-h_v/(1-h_v)\) in increasing height, so is concave. The reflected lower half gives the corresponding concavity there. Thus the bounded enclosed core is convex, either by intersecting supporting half-spaces at all heights or by convexity of the horizontal sections and concavity of each directional support. The true profile radius \(h+h''+.026-d_v\) is positive. The arcs and disks join as a \(C^2\) embedded core with one continuous unit normal. Take its exterior parallel of radius \(R_b=.24\). The two exterior caps have the exact positions
\[
    F^{\pm}_{\rm lip}=(c+(.026-d_v+.24c_v)n,\ 
                         \pm(Z_b+q_v+.24s_v)).
                                                                    \tag{1}
\]
Their end disks have horizontal domain bounded by \(c+(.026-.005)n\), at heights \(\pm (Z_b+.005+.24)\). These are full disks, with regular Cartesian face charts through their centers.

For the central wall from \(-Z_b\) to \(Z_b\) change the exterior profile by
\[
 \nu=\pi/2.04,\quad e(z)=.166\sin^4(\nu(z+Z))\quad(|z|\le Z),\qquad
                         e=0\quad(|z|>Z).                             \tag{2}
\]
This is \(C^3\) through its two ends. There are three complete bumps. The true initial position on the wall is \((C+en,z)\). In the material normal-angle coordinate its metric is
\[
 \qquad g_0=H^2d\varphi^2+(1+p^2)dz^2,\quad
 H=h+h''+.266+e,\qquad p=e'(z).                                     \tag{3}
\]
On both caps \(g_0\) is the full pullback of (1) or its face. All phases use exactly these same material charts, including their original two-jets. For later estimates directly from (2),
\[
 |p|\le p_*=\tfrac{3\sqrt3}{4}(.166)\nu,\quad .331<p_*<.333,\quad
 |p'|<1.576,\quad p^2\le1.576e .                                    \tag{4}
\]
For example \(p=4(.166)\nu\sin^3\theta\cos\theta\), its maximum magnitude occurs at \(\sin^2\theta=3/4\), and \(p^2/e=16(.166)\nu^2\sin^2\theta\cos^2\theta\le4(.166)\nu^2\). The second derivative is \(4(.166)\nu^2\sin^2\theta(3-4\sin^2\theta)\); the magnitude of the last factor including \(\sin^2\theta\) is at most one.

## 2. One polynomial axis and the whole finite family

For \(-Z\le z\le0\) let \(b=P(1+z/Z)\). For \(0\le z\le Z\) let \(b=P(1-z/Z)\). Outside set \(b=0\). It is \(C^2\), including at its peak. Let \(I_j(z)=\int_{-\infty}^z b(v)^j\,dv,\ j=1,2\). These are explicit polynomials on each piece with constant extensions. Over both halves
\[
                   I_1(\infty)=Z,\qquad I_2(\infty)=2Z(181/462).
\]
Indeed the integrals of \(P,P^2\) on \([0,1]\) are \(1/2,181/462\). For \(0\le t\le1\) fix \(d=t^2\). In the physical \(yz\)-plane take
\[
 \Gamma(z)=(0,\ .57dI_1,\ z-.073dI_1-.18d^2 I_2),\qquad
 V=\Gamma'=(0,.57h_t,1-.073h_t-.18h_t^2),\quad h_t=db.
\]
Set \(m=|V|,\ U=V/m=(0,\sin\phi,\cos\phi),\ E=(0,\cos\phi,-\sin\phi)\). These vectors are obtained from the very same polynomial position. There are no numerical quadratures, independently interpolated axes, or differenced normals in this field.

Write \(C+en=(X,Y)\). Our actual position over the entire central wall is
\[
                 F_t(\varphi,z)=\Gamma(z)+X e_x+Y E(z).              \tag{5}
\]
The lower cap (1) and its disk stay in their original world frame. Translate the upper cap (1) and its disk by \(T_ce_y-B_ce_z\), where
\[
 T_c=.57Zd=1.7442d,\qquad
 B_c=.073Zd+.18(2Z)(181/462)d^2,\qquad .223d+.431d^2<B_c<.656d .
                                                                    \tag{6}
\]
Both end products have a straight open collar since the clock and the waves end at \(|z|=3.06\). Formula (5) represents the actual upper and lower positions on both sides of those joins. Smooth matching of the core lip, its exterior parallel, wall and disks gives a single \(C^2\) image across the face and side mouth; the full face chart and the lip chart have their respective true radial derivatives. The phase dependence is strong in spatial \(C^2\). Phase zero is exactly (1)–(3).

The following uniform bounds include the rapidly changing meridians in (2). Write \(k=\phi'\). The polynomial \(M(h)=m^2=1-.146h-.029771h^2+.02628h^3+.0324h^4\), \(0\le h\le1\), has degree-four Bernstein coefficients
\[
 1,\ .9635,\ 1-.073-.029771/6,\ 1-.1095-.029771/2+.02628/4,\
 .882909.
\]
They all exceed .88217 and are at most one. Four times their successive differences give \(|M_h|<.166\). The quintic has \(|b'|<.613,\ |b''|<.617\) (the corresponding bounds before scaling are \(1.875\) and \(10\sqrt3/3\)). Differentiating the argument of \(V\) gives
\[
 k=A_1(h)h',\qquad A_1(h)=.57(1+.18h^2)/M(h).
\]
Thus \(m>.939,\ m\le1,\ |m'|<.055,\ |A_1|<.763,\ |A_{1,h}|<.377,\ |k|<.468,\ |k'|<.614\). Also \(\cos\phi>0\), \(|\phi|<.66\). With \(|Y|\le.453\), put \(A=m-kY\); throughout \(A>.726\) (the displayed strict bounds in fact give \(>.72699\)). We use the conservative denominator .726 below.

## 3. The real supplied Gauss directions and their required sizes

A deficit of at least .0001 in absolute Gaussian area on a protected region was necessary for the R1146 cap test to have any chance of filling its box of projected area .0002 when both normal signs were allowed. The former protected region had \(<3.85\,10^{-7}\). In this new fixed reference the *actual outward* normal to the central wall is
\[
                       N_0=(n_x,n_y,-p)/\sqrt{1+p^2}.                 \tag{7}
\]
In particular every horizontal azimuth, with every vertical-to-horizontal slope of magnitude below \(p_*\), occurs. At each azimuth and each nonzero such slope, in each of the three bumps there is a preimage with \(p'<0\) and another with \(p'>0\). At zero slope use a genuine bump maximum for the positive sign. For nonzero slope, these signs give positive and negative Gaussian curvature respectively, by \(K_0=-p'/[H(1+p^2)^2]\), where \(H\) is now the angular length in (3). This is a pointwise statement about the actually supplied orientations, not just a large unsigned integral. For (3), multiplying \(|K_0|\) by \(dA_0=H\sqrt{1+p^2}\,d\varphi dz\) cancels \(H\). The *positive* integral on the complete central wall is \(2\pi\cdot3\cdot 2p_*/\sqrt{1+p_*^2}\), greater than 11.8; the absolute integral is twice this. Each positive branch traverses the corresponding belt with the correct angular azimuth, since \(p/\sqrt{1+p^2}\) is increasing in \(p\).

There is a direct comparison for the entire rigid cap family (6). For a unit direction with horizontal component \(a n\), \(a>0\), and \(v_z<0\), the bare upper cap cannot have larger height than its upper proximal rim support, because every horizontal lip/face section is an inward parallel contained in the rim disk and its physical height is at least \(Z_b-B_c\). The lower cap includes its own proximal rim support at height \(-Z_b\). Thus if the maximum on the upper cap strictly exceeds the maximum on the lower one, then
\[
                        (2Z_b-B_c)|v_z|<a T_c n_y .
\]
The reversed sign/cap case uses \(-n_y\) at \(v_z>0\). In particular all directions for which the cap shift can demand a supporting direction missing from the favored cap's outward hemisphere have
\[
       |v_z|/a\le T_c/(2Z_b-B_c)
             \le 1.7442/(6.26-.656)<.312 <p_* .                       \tag{8}
\]
This includes the R1146 box and its counterpart, at every azimuth where such a demand is made. Both the full absolute budget on the region (the entire middle remains present even if its left flanks alone are appended) and the available signs and directions are different here. By contrast the R1146 metric has slopes smaller than \(10^{-8}\). We have verified the actual supply in a single fixed initial embedding, without claiming that an arbitrary portion of this supply can be transported to any prescribed terminal mark by an isometry. Possible Cauchy, period, or stronger localized obstructions are separate questions. In particular the complete rigid caps and exact circumferential input of (5) are a comparison choice; they will not be mandatory end data for §7.

## 4. Actual metric rows, cap endpoints and the macroscopic tests

At any current section let \(n_h=n_xe_x+n_yE,\ T_h=-n_y e_x+n_xE\). In the real material coordinates one gets from (5)
\[
                    F_\varphi=H T_h,\qquad F_z=p n_h+A U .
\]
Thus the entire angular and mixed rows are pointwise the original \(H^2,0\), including all signs and clocks. The radial relative error is
\[
                         \frac{A^2-1}{1+p^2}.                          \tag{9}
\]
On the two complete rigid caps all three entries agree. Formula (9) is a finite actual cost; bounds above give its magnitude \(<.48\) everywhere, since \(A>.726,\ A<1+.468(.453)<1.213\). For a witnessed residual take \(t=1,\ z=-Z/2,\ n=e_y\). Here \(b=.5,\ b'=1.875/Z,\ h_t=.5,\ e=.166/4\) since \(\nu(z+Z)=3\pi/4\); \(Y=.287+.166/4=.3285\). Then \(m=\sqrt{(.285)^2+.9185^2}<.963,\ k=.57(1+.18/4)(1.875/Z)/m^2>.392\). It follows that \(A<.835\) and, even using the full \(|p|<.333\), (9) has magnitude \(>(1-.835^2)/(1+.333^2)>.27\). This is a real station of the new fixed metric. The comparison is not a three-row solution.

Both same-cap chord sets are preserved exactly. For opposite caps the change in squared chord for any two marks is at most
\[
 T_c^2+1.148 T_c-12.52 B_c+B_c^2
 \le[1.148(1.7442)-12.52(.223)]d+
          [(1.7442)^2+.656^2-12.52(.431)]d^2<0
\]
for \(d>0\). Here both original horizontal \(y\)-coordinates have magnitude at most .287, and the original vertical separation of any such points is at least \(2Z_b=6.26\). These are true Euclidean chord bounds, and consequently no pair on the two complete prescribed comparison caps violates an upper length bound coming from *any* original material path. No single-row repair or after-the-fact alignment of cap positions has been used.

The original diameter is \(D_0<7.12\). The unmodified convex core lies in the centered ball of radius \(\sqrt{(3.13+.010)^2+(1+.020+.026)^2}\), because the large major segments and all the ellipsoid supports obey the stated triangle bounds. Moving to its .24 outer parallel adds at most .24 to that radius. On the wave part \(|z|\le3.06\) independently use horizontal norm \(\le1+.020+.266+.166=1.452\), giving norm \(<3.39\). Both upper bounds are \(<3.56\). The lower face includes the open grip \(-.98<x<.56,\ |y|<.012\). It is fixed pointwise and has diameter \(>1.54>.20D_0\). At the upper cap rim the material \(+y\) support has terminal \(y=.287+1.7442\). The entire initial sphere has \(y\le .453\). Its distance from that terminal point is therefore at least \(1.5782>.20D_0\), a whole-image held-distance bound.

At fixed material \(z\) let \(\Omega(z)\) be the filled horizontal parallel section of the original central wall. The spatial map of that section is \(\Gamma+X e_x+YE\). Its three-dimensional Jacobian in \((X,Y,z)\) is \(m-kY>0\), and the whole containing chart is injective by the monotone vertical-height argument in §5. The average of \(Y\) on each centered \(\Omega(z)\) vanishes. Hence the change of volume on the central part is \(\int (m-1)|\Omega(z)|dz\). The ends only receive rigid translations. For \(d>0\), \(m<1\) wherever \(b>0\), by the Bernstein bounds of §2 (at \(h>0\) some Bernstein weight multiplies a coefficient less than one). Thus terminal enclosed volume strictly decreases. Nonempty compact congruent boundaries of embedded spheres have equal enclosed volume even after reflection. The set of translated orthogonal copies is closed in Hausdorff distance when both compact sets are fixed, since a sequence approaching zero distance has bounded translations and convergent subsequences of both translation and orthogonal parts. This proves positive whole Euclidean quotient for the comparison.

## 5. Whole signed normal radius, including the angular-radial terms

It remains to show that the larger slope in (2) really fits in the radius budget for every phase; local principal curvature alone would be insufficient. Extend the central wall formulas with their straight clocks and identical terminal sections to both infinite ends. Put \(B=\sqrt{A^2+p^2}\). The true outward unit normal is
\[
                         N=(A n_h-p U)/B .                            \tag{10}
\]
The two tangent directions \(T_h,F_z/B\) form an orthonormal pair. Direct differentiation gives the actual coefficients of \(II\) in this frame,
\[
 b_{11}=-A/(HB),\qquad b_{12}=kp\,T_y/B^2,\qquad
 b_{22}=\{Ap'+(A^2+2p^2)k n_y-p(m'-k'Y)\}/B^3.                     \tag{11}
\]
For instance \(F_{zz}=p'n_h+A k E+(m'-k'Y-2kp n_y)U\); \(H_z=p\), \(T_{h,z}=-kT_yU\). The quantity \(H\) already contains the complete ellipse angular curvature radius. By (4) and §2, \(|b_{11}|<3.76,\ |b_{12}|<.297,\ |b_{22}|<4.02\). For the last bound take \(1.576/.726^2+1.1(.468)/.726+.333(.055+.614(.453))/.726^3\); here \((1+2u^2)/(1+u^2)^{3/2}<1.1\) on \(0\le u\le .333/.726\), by differentiating the displayed function. Thus both absolute principal curvatures are \(<4.32\). In particular all signed parallels \(|\ell|\le.223\) are regular immersions. The \(e''\) price in (11) uses the true non-small new wave.

We prove the global separation of those signed parallels. For \(P_\ell=F(\varphi,z)+\ell N(\varphi,z)\), solve for a nearby moving section parameter \(z'\) by
\[
                     (P_\ell-\Gamma(z'))\cdot U(z')=0 .               \tag{12}
\]
At \(z\) the left side has absolute value \(|\ell p|/B\le .223|p|/.726\). On \(|z'-z|\le .18\), the \(E(z')\) component of \(P_\ell-\Gamma(z')\) has magnitude \(<.684\). Indeed the section's \(y,z\)-plane component has length at most \(.453+.223\) apart from the axis displacement; the \(E(z')\) projection of that displacement is bounded by \(\sup m\,\sup|k|\,|z'-z|^2/2\), because \(U(z')\cdot E(z')=0\). The \(X e_x\) term has no such component. The derivative of (12)'s left side is \(-m(z')+k(z')(P_\ell-\Gamma(z'))\cdot E(z')<-.939+.468(.684)<-.618\). There is a unique nearby zero \(\bar z\), with
\[
                          |\bar z-z|<.498|p|\le .166<.18
\]
when \(p\ne0\), and \(\bar z=z\) if \(p=0\). The moving axial chart
\(\Gamma(v)+X'e_x+Y'E(v)\) is globally one-to-one on \(|Y'|<.69\): at fixed \(Y'\) physical vertical height has derivative \((m-kY')\cos\phi>0\) and covers the full line; at fixed vertical height physical \(y\) has derivative \(1/\cos\phi>0\) with respect to \(Y'\). This also proves that the locally selected zeros use one consistent world chart.

At \(\bar z\), the radial vector \(R_\ell=P_\ell-\Gamma(\bar z)\) is transverse to the axis, with \(|R_\ell\cdot E(\bar z)|<.684\). Its dot product with the actual normal satisfies
\[
     R_\ell\cdot N\ \ge (.285+e)A/B-.223-.746p^2.                    \tag{13}
\]
To verify (13), on the original section \(N\cdot(Xe_x+YE)=(C\cdot n+e)A/B\). The integrated axial displacement costs at most
\((|p|/B)|\bar z-z|+.234|\bar z-z|^2\), using (10), \(|U'|<.468\) and \(m\le1\), which is \(<.746p^2\). The signed displacement contributes \(\ell\ge-.223\). For \(e\le.065\), use \(A/B\ge1-p^2/(2A^2)\), \(p^2\le1.576 e\), and \(.285+e\le.453\); the lower bound exceeds
\[
              .062+e-[.453/(2(.726)^2)+.746](1.576)e>0.
\]
For \(e\ge.060\) one can instead use the lower bound
\(.345/\sqrt{1+(.333/.726)^2}-.223-.746(.333)^2>0\).
These ranges overlap and include the straight infinities. In particular all the offsets have a nonzero radial vector and a positive outward-normal radial component. The angular-radial correlation in (4) is used for the smallest-radius side; separate per-collar tube estimates would not imply (13).

For fixed \(\ell\), map each offset surface point to the pair consisting of \(\bar z\) and the ordinary polar direction of \(R_\ell\) in \(\operatorname{span}(e_x,E(\bar z))\). This is a local diffeomorphism of cylinders: in the true axial chart radial position is the omitted coordinate, and (13) prevents the radial vector from being tangent to the regular offset. The map is proper because \(|\bar z-z|<.166\); a proper local diffeomorphism onto the connected cylinder is a finite-sheeted covering (the image is open and closed, and evenly covered neighborhoods follow by compactness of each fiber). At sufficiently large \(|\bar z|\) it is the ordinary polar direction map of the boundary \(C+\ell n\) enclosing the origin, where \(h+.266+\ell>0\) and the angular speed is positive. There is exactly one preimage there. Thus every such signed offset is a single radial graph on the *whole* cylinder. For fixed \(\bar z\) and polar angle its graph radius is strictly increasing in \(\ell\). Differentiating its position with respect to \(\ell\) while allowing material coordinates to change gives normal component one; the displacement in the fixed world radial ray is therefore \(1/(N\cdot\widehat R_\ell)>0\). This proves joint injectivity for any two side points and any two signed radii, not only injectivity at a shared \(\ell\).

Lastly cut the actual body in the two unchanged straight products at \(z=\pm3.10\), expressed in their true terminal rigid frames. In this straight segment \(k=p=0,\ \bar z=z\); by the preceding injective axial chart and monotonicity of world vertical height at fixed \(X',Y'\), the covered side half-products end at those actual horizontal planes. Beyond each cut the product agrees with that of the real convex core parallel, with the corresponding rigid cap translation. Its offset \(R_b+\ell>0\) has the same unique nearest point on the closed convex core and its unique normal. The upper core lip normals have nonnegative upward vertical component, the lower ones the mirrored sign, so their full products stay beyond the respective cut planes. Through the common straight open collars the two products agree identically. This proves whole signed injectivity through .222, and hence reach at least .222, at all phases; nearest points at smaller distance must meet a regular closed surface normally. Since \(.222>.03(7.12)\), the true global thickness criterion holds with room on this complete field.

## 6. What the curvature reserve changes

In the previous R1146 example the actual directions forced at protected interior maxima occupied a fixed positive two-dimensional box, while the entire available intrinsic area of the normal map there was below \(4\cdot10^{-7}\). Replacing a material registration or changing a test function could not supply it. Here (2) changes the *physical zero-phase shape and its one fixed metric*. All of (3)–(13), including the macroscopic terminal and the real comparison fields used for the signed tube, belong to this new input. The fact that both cap chord sets meet their length budgets is independent of (7)–(8); both have been checked.

There are clear remaining issues if one were to insist on the entire rigid end circles of the comparison. Some \(K>0\) components of (3) are complete annuli. A rigid cap Cauchy patch can in other inputs force an isometry into an adjacent signed-curvature component; R944, R948 and R958 discuss precise versions with their own actual traces and degeneracies. A Gaussian area surplus by itself neither proves that a physical realization of (3) can propagate nonrigid Cauchy data along all these annuli nor proves it can return to both *fixed* caps. The computation field below releases those traces from the outset; a successful unknown would still have to preserve the grip, reach and held/shape inequalities. Conversely the R1146 upper negative-slope support box cannot give its former contradiction for this initial metric, even if the comparison cap displacement is retained: all those actual signed directions and their corresponding marked positive-curvature preimages already occur on the middle region. This last assertion is about that specified obstruction only.

## 7. Complete field available for free Cartesian corrections

The companion Python module uses NumPy for evaluating the elementary formulas. Its entry is \(\texttt{evaluate(chart,a,u,t,terms=())}\). The wall coordinates are \((a,u)=(\varphi,z)\); the lip coordinates are \((\varphi,v)\), \(0\le v\le .010\); and on a regular face use physical in-plane coordinates \((x,y)\) inside its actual convex boundary in (1). The optional polar disk chart uses \((\varphi,q)\), where \(q\in[0,1]\) is the fraction of the actual boundary radius vector \(c+(.026-.005)n\). That convex boundary is star-shaped about zero; its polar *direction* is determined by that vector and need not equal the normal angle \(\varphi\). For derivatives at the center use the supplied Cartesian face chart. The names are \(\texttt{wall}\), \(\texttt{upper_lip}\), \(\texttt{lower_lip}\), \(\texttt{upper_face}\), \(\texttt{lower_face}\), \(\texttt{upper_polar}\), \(\texttt{lower_polar}\). Outputs \(\texttt{p,a,u,aa,au,uu}\) are a three-dimensional position, its two first and three second material derivatives. The separate \(\texttt{target}\) returns the actual zero-phase position jet and all three original Gram entries in precisely the requested chart.

The functions for \(I_1,I_2\) are the exact piecewise polynomial primitives of the same \(b,b^2\) used for the velocity. Norms, support derivatives, lip normals and unit axial directions are differentiated by the same second-order arithmetic as the positions, including true second derivatives rather than factorial-divided storage. No table of normals or independent finite-difference accelerations is used. Floating-point evaluation is an evaluation of these formulas; no machine-precision certificate is asserted for a hypothetical optimized field.

For clarity, a coefficient row is \((j,k_x,k_y,k_z,n,\text{mode},w)\), with a real coefficient \(w\), Cartesian output \(j=0,1,2\), integer spatial frequencies, nonnegative temporal degree \(n\), and sine or cosine mode. The resulting complete position is
\[
 F=F_{\rm comp}+d\,M(F_0)\sum w\,t^n
  \begin{cases}\cos\\ \sin\end{cases}
  \big(\pi[k_x F_{0,x}/2+k_y F_{0,y}+k_z F_{0,z}/4]\big)\,e_j .
\]
Here \(M\) is one minus the product of three fixed quintic plateau factors on the original physical grip box, with transitions explicitly in the source. It vanishes on the true open grip. Its zero box in \(x,y\) lies in the interior of the lower face, since that face contains the whole original rectangle with additional positive padding. Thus this does not silently freeze any additional lip or whole rim. The factor \(d=t^2\) keeps phase zero exact, while the endpoint \(t=1\) remains free. The restrictions of these ambient periodic basis functions to the embedded material sphere are single-valued with common ambient two-jets. Therefore the physical corrections match at all chart joins after the true changes of material coordinates; they do not prescribe independent seams. All three components, both trigonometric phases, and the constant cosine mode can be varied. Enlarging the chosen frequency and temporal sets leaves \(F_0,g_0\) unchanged. In particular the rigid comparison poses in (1),(6) can really move under the corrections on both caps, including nonrigid changes to their lips. Every nonzero choice must be tested on its own physical metric, two-jets, normal pairs, full image and grip/terminal observables. We have issued no scientific run or success receipt here.

For the zero correction this gives the proved finite macro comparison and its witnessed radial error \(>.27\). No reduction from that value to \(10^{-6}\), exact realization of the two-dimensional radial function, or uniform continuing family of physical inverses is claimed for the corrected sphere.
