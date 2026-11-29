# R873. A uniformly positive spherical-curvature macro core, exact nonzero skew closure and a nonruled periodic isometric collar

There is a new macroscopic moving director whose geodesic curvature remains strictly positive over its entire angular circle and all phases. A single moving packet suffices; a closed nonzero skew primitive is obtained without adding an opposite packet. The resulting closed positive-density lip candidates have the required complete-image displacement and grip, with an exact transverse curvature budget. The two complete incident cores themselves exceed the required reach. Unlike the R871 core, these true data also admit a genuinely nonruled exact isometric continuation of positive common width on **all** angular labels and macroscopic phases. Its width does not yet reach the opposite rim.

## 1. A positive spherical-curvature packet with one moving support

Let \(f=\tan\beta,\ u=(\cos\beta\,e_r(\tau),\sin\beta)\), with \(\tau\) the actual spherical longitude. Use the circular support function
\[
 m(x)=\max\{.10,.90\cos x\},\quad K(x)={315\over256(.25)}
           (1-(x/.25)^2)_+^4\quad (|x|\le .25),
\]
and set \(K=0\) outside this interval (then use its periodization). Its integral is one. Take
\[
 f_\alpha(\tau)=.04+(K*m)(\tau-c_\alpha)+b_1(\tau)+b_2(\tau),\quad
 c_\alpha=1.98+2.57\alpha,\quad 0\le\alpha\le1 .
\]
The tiny fixed markers are \(b_i=A_i[1-((\tau-c_i)/w_i)^2]_+^4\) on their circular supports centered at \(.055,.18\), with widths \(.025,.06\) and amplitudes \(10^{-6},2\,10^{-6}\). Write \(w_b=\arccos(1/9)\); the broad support relative to background .14 has half-width \(w_b+.25<1.711\). Thus its full sweep stays after both fixed markers and before \(2\pi\). A material open interval about longitude .009 stays fixed throughout.

For \(p=\cos\beta,z=\sin\beta\), the spherical speed in \(\tau\) is \(v=p\sqrt{1+p^2 f'^2}\), and
\[
 \kappa={f+f''\over(1+f'^2/(1+f^2))^{3/2}}.                      \tag{1}
\]
Distributionally \(m+m''\) is .10 on the constant pieces, zero on the cosine piece, and has positive atoms of mass \(.90\sin w_b\) at the two junctions. Only one of their convolutions is active at any given longitude. The two tiny markers have \(|b_i''|\le8A_i/w_i^2\le.0128\) on disjoint supports; this follows by differentiating the displayed polynomial. Also \(|(m,m')|\le.90\) away from its corners, so the triangle inequality for convolution yields \(|(f,f')|<.942\), including the small markers. Therefore
\[
 .027<f+f''<.14+.90{315\over256(.25)}+.013<4.59,\qquad
                 .010<\kappa<4.59.                                 \tag{2}
\]
Here \(p>.728,\ v<1.375\). Parametrize by \(\psi=\lambda^{-1}\int_0^\tau v(x)\,dx\) of period \(2\pi\). The integrated spherical length is invariant under the moving disjoint translate, giving a single \(\lambda\in(.728,1.375)\) and \(|u_\psi|=\lambda\) on all phases. The initial crest has \(\tan\beta\ge .04+.90\cos(.25)>.911\), \(\beta>.73\), and all latitudes are below .756. The moving normal-curvature zero used in R871 is absent.

## 2. A closed, strictly skew primitive despite the single packet

The plain version \(P=0\) already gives the exact cone metric \(dr^2+r^2\lambda^2d\psi^2\). For a uniformly strictly hyperbolic continuation use \(P_\psi=h(\psi)u+dN\) with one fixed \(d>0,\ t=u_\psi/\lambda,\ N=u\times t\). We construct \(h\), fixed as a function of material angle, so that all three real periods vanish at every phase.

In unnormalized spherical arclength, the single symmetric packet changes the horizontal integrals of \(u\) and \(N\) by \(M_u e_r(c_\alpha)\) and \(M_N e_r(c_\alpha)\), respectively. This follows by reflection of the even packet: \(u v\) has radial horizontal factor \(p v\), while \(Nv=p w-\beta' e_\phi\), \(w=-z e_r+p e_z\); the centered azimuthal integral is zero in both cases. All vertical perturbations are independent of \(c_\alpha\), and so are all background and fixed-marker terms.

The first coefficient cannot vanish. It is the cosine-weighted integral of \(pv-p_b^2\) over this packet, where \(p_b^2=1/(1+.14^2)\). On \(|x|\le\pi/2\), using the packet alone, \(f\ge .90\cos(.25)\cos x=:m_0\cos x\), \(|(f,f')|\le.94\), and \(p v=\sqrt{1+f^2+f'^2}/(1+f^2)^{3/2}\). Thus its cosine-weighted integral there is at most
\[
 \sqrt{1+.94^2}\int_{-\pi/2}^{\pi/2}{\cos x\,dx\over(1+m_0^2\cos^2 x)^{3/2}}
 ={2\sqrt{1+.94^2}\over1+m_0^2}<1.57
\]
against the old \(2p_b^2>1.96\). The two short back wings can add at most \(2(1-\sin(1.711))<.021\) to the difference. Consequently \(M_u<-.36\).

First put \(h_*/d=-M_N/M_u\). The full integral \(\int((h_*/d)u+N)\,d\psi=:C\) is now a constant world vector. Cancel it inside the unchanged first marker. Choose three disjoint nonnegative smooth unit-mass windows \(g_i(\psi)\) compactly contained in its interior such that \(V_i=\int g_i u\,d\psi\) are independent. Such windows exist: \(\det(u,u_\psi,u_{\psi\psi})=\lambda^3\kappa>0\), so three nearby distinct point values are independent, and sufficiently tight averages preserve the determinant. All those material data are phase independent. For a definite recipe choose rational centers and widths by enumeration in ordered increasing total denominator, stopping at the first triple of disjoint supported windows with nonzero determinant; use the normalized bump \(\exp[-1/(1-x^2)]\) for \(|x|<1\). Rational interval arithmetic refining the actual integrals can detect a strict nonzero determinant; dovetail precision to avoid waiting for a degenerate triple. Equivalently any one verified triple can be fixed in a source. Set \(v=-[V_1,V_2,V_3]^{-1}C\) and
\[
 H_*(\psi)=h_*/d+\sum_i v_i g_i(\psi),\qquad h=dH_*,\qquad
 d={10^{-10}\over 1+\|H_*\|_{C^2}+10(1+\lambda)(1+4.59)} .
\]
A larger explicit upper bound for the denominator can be substituted once, before defining the field. This fixes a positive \(d\) and gives \(P(0)=0,\ P(2\pi)=0\), \(|P_\psi|<10^{-8}, |P_{\psi\psi}|<10^{-7}\). The periods close exactly for this fixed choice, without taking a small-defect limit.

For \(1\le r\le2\) put \(F=P+ru+b e_z\) and use its lower copy displaced by \(-H e_z,\ H=.50\). Write \(S(r)^2=(r\lambda)^2+d^2\). The actual metric on each core is exactly
\[
 dr^2+2h(\psi)\,dr\,d\psi+[h(\psi)^2+S(r)^2]d\psi^2 .
\]
Its Gaussian curvature is \(K=-\lambda^2d^2/S^4<0\). At a parallel the normal angular coefficient with \(B=(r\lambda N-dt)/S\) is
\[
 C_\alpha=B\cdot F_{\psi\psi}=\lambda(S^2\kappa_\alpha-dh)/S>0 .
 \tag{3}
\]
The \(h' u\) term has zero normal component. The lower bound is uniform in actual angle, phase and either radius by (2). This separates strict negative **surface** curvature from positive normal curvature of the complete incident rim.

## 3. True core reach including boundaries and the rival core

The two signed spherical offsets \(\cos b\,u+\sin b\,N\), \(|b|\le.20\), have derivative \((\cos b-\kappa\sin b)u_\psi\), a positive multiple by (2). They avoid the axis, since the horizontal radial component exceeds \(p\cos(.20)-\sin(.20)>.51\). Their longitude derivative has the sign of \(p^2\cos b/v-z\sin b>0\), using \(p>.728,v<1.375\). Each is a degree-one longitude graph, continuously deformed from \(u\). At fixed longitude the latitude is strictly increasing with \(b\): the \(b\)-tangent is the unit spherical normal to the offset, and the positive longitude tangent has that normal with positive northward component. Thus all signed offsets are disjoint and the spherical normal tube has radius at least .20. If a point lies within Euclidean distance \(\sin(.20)\) of the truncated unskewed cone, its direction differs from a closest ruling by less than .20. Optimizing the radius on \([1,2]\) reduces to maximizing that spherical dot product, whose nearest direction in this tube is unique. This gives the full unskewed Euclidean reach including both boundaries.

For clarity the small skew perturbation can use R834's actual normal-cone comparison. In its notation the lower chord constant may now be taken .24 in coordinates \((r,\psi)\): \( |ru-r'u'|^2=(r-r')^2+rr'|u-u'|^2\), and the longitude projection bound \(2(.728)/\pi\), divided by the maximal arclength-map ratio \(1.375/.728\), is greater than .24. The unskewed Hessian bound is \(<21\) since \(\lambda<1.375\) and \(|u_{\psi\psi}|=\lambda^2\sqrt{1+\kappa^2}<9\). The skew comparison has \(\zeta<10^{-8}/.24\), normal perturbation \(\omega=(|d|+\|h\|_\infty)/\lambda<3\,10^{-8}\), and \(H_P<10^{-7}\). The actual variable \(h'\) is already included in \(H_P\); the pointwise first-derivative identity in R834 uses only \(h,d\). Its resulting inverse normal-ball bound is
\[
 (1-\zeta)^{-2}\left[(\sin .20)^{-1}
             +{21\omega+H_P\over .24^2}\right]<5.04 .
\]
Hence each complete closed core annulus has reach \(>.198\).

The unskewed cone is the graph \(Z=R f(\tau)\) over its whole horizontal plane, with \(f+f''>0\) and Lipschitz norm \(\sup|(f,f')|<.942\); the graph extends across the origin by homogeneity. The two shifted graphs have separation at least \(.50/\sqrt{1+.942^2}\). The real \(P\) costs at most \(2\pi10^{-8}\) between two points, using periodicity and \(|P|\le\pi10^{-8}\). Thus the two actual cores are separated by \(>.363\), giving reach \(>.1815\) for their union. These are full continuous normal-ball bounds, not only principal curvature estimates.

## 4. A concrete closed candidate family with the actual macro bounds

One convenient full two-lip candidate uses \(H=.50,L=.96,r_0=.17,\ .02\le\theta\le.04\). Here \(r_0\) is the curvature reservation, distinct from the ruling radius. Use the R855 three true spherical arcs in \((e u,-w,e_\phi)\), arbitrary smooth strictly positive residual density and its exactly solved three physical vector moments. The residual mass is \(.96-.17(\pi+2\theta)\); the second component of the chord after the entire reservation is \(Hp-2r_0(\cos\theta+\sin\theta)>.010\). Its outward face margin is
\[
 L-(\pi-2)r_0-H(z+p)+2r_0(\tan\theta-\theta)-Hp(\sec\theta-1)>.057 .
\]
The other two faces have positive margins by the positive second component, zero lateral target and \(\theta>0\). Thus the positive realized density, actual two endpoints and their two-jets, unit arclength and true \(|F_{ll}|\le1/.17\) are all obtained as in R855, with this new director. These are actual closed \(C^2\) torus maps, strongly continuous in phase. They do not have a proven exact central metric or whole reach merely from the moment calculation.

Write \(X,Y,V\) for the integrated tangent components in this frame. On each actual lip \(0\le Y\le Hp\) and \(|V|\le \tan(.04)\min(Y,Hp-Y)\). The positive source horizontal component \(x\ge a p-\sqrt{L^2-H^2}/2>.318\), where \(a=1,2\). Thus \(|V|/x\le .25p\tan(.04)/(a p-.410)<.024\); the final true longitude differs from its source longitude by less than .024 before restoring the actual \(P\). The latitude does not exceed the source latitude, by the same \(Y\ge0\) projection. The R855 radial estimate gives the centered outer coefficient \(2+.96/2-.17(\pi-2)/2<2.384\). The full centered radius is at most \(\sqrt{2.384^2+.25^2}+\pi10^{-8}<2.40\); the inner coefficient is smaller, and both cores satisfy the same enclosing ball. Hence \(D_0<4.80\).

Consider the **entire** final image. From the old radius-2 peak at longitude 1.98, any final positive ray whose world longitude differs by at most .80 has source gap from the final packet center at least \(2.57-.80-.024>1.711\) and avoids both fixed markers. Its latitude is at most \(\arctan .14<.14\); the original peak exceeds .73. Its angular distance therefore exceeds .59. If the world longitude gap is between .80 and \(\pi/2\), the distance of the unit old point to that entire meridian plane is at least \(.728\sin(.80)>.522\). For a gap at least \(\pi/2\) its dot product with a final direction is at most \(\sin^2(.756)<.48\), including negative final latitude. This covers the two actual cores and the two full lips; the lower core's vertical translation only lowers its latitude and does not alter positive horizontal radius. Restoring the two actual primitives costs at most \(2\pi10^{-8}\). Thus
\[
  \delta_{\rm hold}>1.04,\qquad \delta_{\rm hold}/D_0>.2166,\qquad
        \operatorname{diam} F_0(H_{\rm grip})/D_0>1/4.80>.2083.
\]
The open grip is an unchanged longitudinal arc times the full open radial ruling interval.

With quadratic true-end polar clocks, each of the four actual core/lip seams has nonzero normal cubic jump because \(p\cos\theta-|\beta'|\sin\theta>.68\), with the \(d\)-correction negligible. If the other joins are stopped with enough derivatives and the positive words are smooth, no other loss of image \(C^3\) occurs. The four rim curves are therefore recognizable when the full endpoint fields are embedded. At constant \(h\) their space curvature is locally constant exactly when \(\kappa\) is locally constant, as in R834 §4. For the new broad packet the wings are analytic and cannot contain a constant-curvature open interval by continuation to its background end and uniqueness of the spherical frame equation. On the central analytic piece \(f=.04+.90j\cos x,\ j=\int K(v)\cos v\,dv\); (1) is nonconstant there. The fixed analytic polynomial markers similarly cannot be spherical circles on an open interval. The extra flat-ended analytic windows within the first fixed marker introduce no constant space-curvature interval: such constancy on a window would extend up to its boundary, where its whole curvature jet equals the analytic constant-\(h\) curve, contradicting the latter's nonconstant analytic germ. Alternatively this conclusion follows directly for \(d=h=0\). The two short component lengths lie in disjoint ranges (their longitude lengths are .05 and .12 with nearly constant speed there), and the single broad one is longer than 2 in spherical arclength. Along each true rim, arclength off the windows is the constant \(\sqrt{(a\lambda)^2+d^2+h_*^2}\,d\psi\). The phase-invariant speed modifier on the first component is smaller than \(10^{-7}\) relatively. These distinct labels fix orientation and the increasing gap from the second marker to the moving packet; the two possible radii have different full circumferences, and a vertical exchange does not help. Thus the compact whole endpoint images have positive Euclidean quotient distance, allowing reflections, **if** they are embedded. A uniform embedded baseline exists for sufficiently small positive yaw with zero density word by the R851 planar limit: nested outer/inner, strictly ordered \(Y\), positive horizontal radius and \(|P_\psi|<10^{-8}\) give an embedded planar-meridian limit; the scaled third moment again stays nondegenerate. This neighborhood does not select a numerical fitted yaw or pay all its normal pairs.

## 5. The positive rim gives a genuine all-angle exact continuation

Here take the nonzero \(d\) from Section 2. From either initial rim \(a=1,2\), in its outward material arclength \(l\), prescribe a new **single** metric
\[
 dl^2+2e h(\psi)\,dl\,d\psi+
       [h(\psi)^2+D(l)^2]d\psi^2,\quad
 D(l)=\sqrt{\lambda^2(a+e l)^2+d^2}+\gamma l^3,\qquad \gamma>0 .
\]
At \(l=0\) its two-jet agrees with the ruled metric and \(D,D_{ll}>0\) on a positive common interval. The coframe \(dl+e h d\psi,Dd\psi\) gives \(K=-D_{ll}/D\). Write the second fundamental form as \((A,B,C)=(b_{ll},b_{l\psi},b_{\psi\psi})\). With \(\Delta=-K\det g=D D_{ll}>0\), Gauss gives \(A=(B^2-\Delta)/C\). The two Codazzi equations are
\[
 \partial_l B=\partial_\psi A+\text{Christoffel terms},\quad
 \partial_l C=\partial_\psi B+\text{Christoffel terms}.
\]
Their lower terms are smooth functions of the fixed metric, its first derivatives and \(A,B,C\). Substitution yields for \((B,C)\) the principal matrix
\(\left(\begin{smallmatrix}2B/C&-A/C\\1&0\end{smallmatrix}\right)\);
its two real speeds are \((B\pm\sqrt\Delta)/C\). By (3) and the fixed positive \(d\), both \(C\) and their separation are uniformly bounded away from zero at the initial circle for all phases. The spectral projections give a smooth positive symmetrizer on a uniform open neighborhood of this compact data set. This is a strictly hyperbolic nonlinear periodic Cauchy problem. Local existence, uniqueness and continuous dependence give one positive common width for the entire compact phase family. For example, on the circle apply the Sobolev symmetric-hyperbolic theorem at order 2. The angular initial values have uniform \(H^2\) norm: the compact polynomial markers are \(C^3\) with piecewise bounded fourth derivative, the convolved packet is at least as regular, and the correction windows are smooth. Phase translation and the increasing arclength change give a continuous family in \(H^2\). The prescribed metric coefficients are smooth. This argument does not require an analytic angular cutoff. The periodic symmetric-hyperbolic existence result and its symmetrizer construction appear in Michael Taylor, *Pseudodifferential Operators and Nonlinear PDE*, §§5.1–5.2, Theorem 5.1.B for the symmetric system and Proposition 5.2.C (p. 117) for symmetrizability of a strictly hyperbolic first-order system, followed by the local theory through Theorem 5.2.D. Source: https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/NLIN.pdf .

Integrate the resulting flat Gauss–Weingarten connection and the Cartesian displacement starting from the actual periodic rim frame and point field. The angular holonomy and positional period are already exactly trivial on that rim. Flatness transports the full Euclidean holonomy by conjugacy, so they remain trivial over the cylinder. This supplies an actual \(C^2\) immersion of a full periodic collar, with the physical frame and two-jet of the core and continuous dependence in \(C^2\) on phase. It is globally embedded on a possibly smaller uniform collar by compact \(C^1\) openness about the embedded boundary collar. Its initial phase induces exactly the prescribed metric, as do the other phases.

The construction does depart geometrically from the ruled continuation. At the rim \(A=0\) and \(B,C\) are the true core data. The first Codazzi equation makes \(B_l\) identical at the rim to its value for \(\gamma=0\), since all first metric and angular data there agree. Differentiating Gauss shows the change in \(A_l\) is \(-6\gamma D(0)/C_\alpha\ne0\). The \(l\)-lines are geodesics because \(\Gamma^i_{ll}=0\), so this is the nonzero normal cubic departure of the actual spatial curve. Its inverse dependence on the rim normal curvature is now harmless **at every** angular label. By uniform continuity, on a sufficiently small common width both full principal curvatures remain near their true boundary values, which are below 4.60 in absolute value. This local exact existence gives neither travel across the complete .96 connector nor the prescribed opposite endpoint in space. In particular the explicit positive-density closures of Section 4 and the exact hyperbolic collars of this section cannot be silently identified.
