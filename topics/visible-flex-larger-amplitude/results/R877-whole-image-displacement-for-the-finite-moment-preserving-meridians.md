# R877. Whole-image displacement for the finite moment-preserving meridians

The actual R872 slope correction in a complete central meridian accumulates no position error across completed cells. On the one cell containing a point, its partial integral is uniformly small for every positive nodal density, even one concentrated in a single cell. This gives a bound on the **whole image of the finite representation**, including its interior between sampled meridians, angles and phases.

Use the complete R866 extended cores and their true four material sleeves. On each remaining central meridian use exactly the R872 position with H=.47, central length \(L_c=.881\), spherical turning radius \(r=.17\), and \(.02\le\theta\le .12\). The yaw and the positive nodal densities may depend on angle and phase. The radial partition includes both arc junctions .38 and .62, as in the original scientific quadrature. Assume the genuine scalar mass and three closing moments specified below. For this map,
\[
 D_0<4.731334,\qquad
 \operatorname {dist}(q_*,F_1(M))>.958033,\qquad
 {\delta_{\rm hold}\over D_0}>.2024,\qquad
 {\operatorname{diam}H_{\rm grip}\over D_0}>.2113.                    \tag{1}
\]
Here \(q_*\) is the same actual upper-core crest at phase zero for both maps in the proof. In particular (1) allows the final point nearest to \(q_*\) to belong to any of the four pieces.

## 1. A positive reference with exactly the same four moments

Work in the R866 frame \((e u,-w,e_\phi)\) based at the true shifted label \(\eta=\psi+\xi_*\), with its original nonzero primitive \(P_\alpha(\eta)\). The starting source radius \(a_*\) is the true end radius of its own sleeve. Put \(p=\cos\beta,z=\sin\beta\). The spatial displacement to the other true endpoint, in this orthonormal frame, is \((-eHz,Hp,0)\). Write \(T(\sigma)=(\cos\varphi,\sin\varphi\cos\eta_c,\sin\varphi\sin\eta_c)\) for the three stopped spherical arcs, using \(\eta_c\) for their yaw angle. Their fixed mass density and vector density are \(\rho=r|T'|\) and \(\rho T\).

Let \(\sigma_j\) be the finite nodes, \(h_j=\sigma_{j+1}-\sigma_j\), \(p_j>0\) the residual densities and \(T_j=T(\sigma_j)\) the actual node directions. Their trapezoid weights are \(w_0=h_0/2,\ w_j=(h_{j-1}+h_j)/2,\ w_n=h_{n-1}/2\). We require \(\sum w_j p_j=M=L_c-r(\pi+2\theta)\) and \(\sum w_jp_j T_j+\int\rho T=(-eHz,Hp,0)\). For the exponential moment model a true positive solution exists on this *finite* partition. Indeed it contains the four extreme directions \((1,0,0),(-1,0,0),(0,\cos\theta,\pm\sin\theta)\), each with positive weight. The R863 target lies strictly inside their tetrahedron. The finite log-sum-exponential minus its target linear term is coercive in every direction and its Hessian is the covariance of an affinely spanning finite support, hence positive definite. The resulting unique tilt is smooth in the underlying smooth data. The proof below only uses the four moments and positivity.

For a scalar or vector node datum \(Y\), set \(H(t)=3t^2-2t^3,\ t=(\sigma-\sigma_j)/h_j\), and \(I_0Y=(1-H)Y_j+H Y_{j+1}\). Define the reference scalar and vector densities by
\[
 m_0=\rho+I_0p,\qquad V_0=\rho T+I_0(pT).
\]
Their primitives start at the same physical R866 rim. Each complete interval of \(I_0\) has the original trapezoid integral. The scalar primitive ends at \(L_c\), the spatial primitive ends at its prescribed other rim, and \(|V_0|\le m_0\) everywhere. Thus the path length to any point plus its remaining length to the other rim is at most \(L_c\). This holds although its physical speed need not equal one. The reference is used for its image and signs only.

## 2. Exact primitive of the slope correction

Let \(d_j\) be the actual scalar or vector slope used in R872(4)–(5), separately for \(p\) and \(pT\). For \(h=h_j\), both endpoint slopes satisfy
\[
 h|d_i|\le{\mu_i\over8},\qquad
 \mu_i=\left(\sum_{|k-i|\le1}1/p_k\right)^{-1}
 \le {p_j p_{j+1}\over p_j+p_{j+1}}\le {p_j+p_{j+1}\over4},
 \qquad i=j,j+1 .
\]
The sum uses the actual adjacent nodes. No derivative of the word or lower bound uniform over all words is needed. Integrating the two slope coefficients in (4) on \([0,t]\) gives precisely
\[
 B_0(t)={t^2(1-t)^3\over2},\qquad
 B_1(t)={t^3(1-t)^2\over2},\qquad
 0\le B_0+B_1={t^2(1-t)^2\over2}\le {1\over32}.
\]
Direct differentiation recovers the two Hermite-plus-moment coefficients. In particular both primitives vanish at either end. Denote the corrected position by \(X_h\) and the reference by \(X_0\), at the same auxiliary \(\sigma\) and physical angle and phase. The analytic reserve cancels exactly. Every interval preceding \(j\) cancels exactly in all components. In the single current cell,
\[
 X_h-X_0=h^2(B_0 d_j^V+B_1d_{j+1}^V),\qquad
 |X_h-X_0|\le {h(p_j+p_{j+1})\over1024}
 ={M_j\over512}\le {M\over512},                                  \tag{2}
\]
where \(M_j=h(p_j+p_{j+1})/2\). The identical estimate applies to the two scalar primitives, measured at that same \(\sigma\). Uniformly \(M<.341\) because \(\theta\ge.02\) and \(\pi>3.14\). Consequently (2) is smaller than \(\epsilon=.000667\). The unchanged cores and true sleeves have zero comparison error.

The scalar R872 density remains positive, from its explicit \(119/128\) nodal floor plus the nonnegative reservation. Both scalar clocks therefore cover precisely the same physical central interval. Pairing at equal \(\sigma\) already bounds Hausdorff distance between the two whole images in either direction by \(\epsilon\). It does not assert equal-material position error \(\epsilon\). If that stronger comparison is desired, invert the two scalar primitives at the same physical \(l\). The reference has physical speed at most one, so its additional displacement due to the change of clock is at most \(\epsilon\), for a total at most \(2\epsilon\). The sharper image estimate is the one needed in (1).

The actual radial speed of the corrected field is also nonzero for this partition. Within a single one of the two meridional quarter arcs or the intervening arc of length \(2\theta\), all relevant directions lie in a cone of half-angle at most \(\pi/4\), with axis the midpoint on that great-circle subarc. The R872 nodal correction changes each scalar or vector density by at most \(9\min(p_j,p_{j+1})/128\). Projection on the cone axis gives
\[
 { |V_h| \over m_h}
 \ge {\cos(\pi/4)-9/128\over 1+9/128}>.59 .
\]
This statement about speed alone does not bound the angular width or the central second form.

## 3. The reference satisfies the true angular and centered-ball bounds

It remains to establish that this particular reference, whose residual may be genuinely nonunit, meets the R849 envelope. Write \(X,Y,Z\) for its three integrated components in its physical local frame, starting from zero. Its vectors \(\rho T\) and the two vectors in \(I_0(pT)\) have nonnegative second coordinate and
\(|dZ|\le \tan\theta\,dY\). Their total second and third coordinates are \(Hp,0\). Integrate both forward and backward to get
\[
 0\le Y\le Hp,\qquad |Z|\le \tan\theta\,\min(Y,Hp-Y),\qquad
 Y^2+Z^2-HpY\le0 .                                                   \tag{3}
\]
The scalar first coordinate has one change from nonnegative to nonpositive, with a possible zero interval. This uses the genuine nodes at the two stops, so every interpolation stays within the appropriate arc. Its total variation is at most \(2r+M\): the exact turning reserve contributes \(r\int|\cos\varphi|\,|T'|=2r\), and the residual contributes at most its whole positive mass. The first-coordinate total is \(-eHz\). The amount at the outer maximum is thus at most \((2r+M-Hz)/2\). The inner first coordinate is nonnegative, at most \(L_c\), and the extended inner source radius is at least .990499.

In world coordinates the reference has points
\[
 P_\alpha(\eta)+(a_*+eX)u-Yw+Ze_\phi+b e_z .
\]
Around \(O=(b-H/2)e_z\), before adding the true primitive, the squared radius is
\[
 (a_*+eX+Hz/2)^2+(Y^2+Z^2-HpY)+H^2p^2/4 .
\]
The bracket is nonpositive by (3). The outer first term has positive square root at most \(2+.009501+L_c/2-r(\pi-2)/2<2.353\) by R866's true radius range and the single-turn estimate. The inner bound is smaller, and the two complete extended cores and their translates obey the same ball bound directly. With \(|P_\alpha|\le \pi m_P\) from the original skew primitive, \(\sqrt{2.353^2+.235^2}+\pi m_P<2.365\). This proves \(D_{\rm ref}<4.73\) for this entire reference.

For the angular bound, the path-length result of Section 1 confines every intermediate point to the prolate ellipsoid whose foci are the two true vertical rims and whose major-axis length is \(L_c\). Its horizontal semiaxis is \(\sqrt{L_c^2-H^2}/2\). In the horizontal source radial direction \(x=(a_*+eX)p+Yz\) this gives \(x>.43\). Formula (3) gives \(|Z|\le .235\tan(.12)\), hence longitude deviation \(<.067<.15\). Its height relative to the source is \((a_*+eX)z-Yp\le x z/p\), so its latitude is at most the source latitude. These are just the two R849 inequalities at the actual shifted source angle. Extended cores and sleeves satisfy them on the original ruled rays. R849 therefore separates the original upper-core crest \(q_*\) from this *entire final reference image* by more than .9587.

## 4. Transfer to the corrected physical image and scope of a return

The reference and corrected initial images are within \(\epsilon\), so moving the two diameter endpoints to their reference partners gives \(D_0<4.73+2\epsilon=4.731334\). The initial crest \(q_*\), being on the original upper core, is exactly the same in both configurations. Every point of the corrected final image has a final reference partner within \(\epsilon\). Thus only the final point incurs a comparison cost and
\(\operatorname{dist}(q_*,F_1(M))>.9587-\epsilon=.958033\).
The same fixed open upper-core grip still has diameter at least one. These are the ratios in (1). All statements are uniform over the physical phase and word whenever the relevant bound is asserted.

The real finite-node exponential root and the two true R866 incident core geometries define the mathematical finite representation in this theorem. In a floating-point return the actual computed physical moment, mass, material map and dense sleeve ODE have their own errors; a sampled maximum is not a uniform enclosure of them. One can keep a fully explicit margin for the moment alone. For example, suppose the nodal mass is exact and the actual three-vector endpoint residual has norm at most \(e\le10^{-8}\) at every angle and phase. For a mass \(M\) and moment \((x,y,z)\) the four tetrahedral vertex masses are
\[
 (M-y/\cos\theta\pm x)/2,\qquad
 (y/\cos\theta\pm z/\sin\theta)/2 .
\]
All four for the true residual target exceed .0047 by the R863 two margins. Their changes under a moment perturbation \(e\) have magnitude at most \(26e\) since \(\theta\in[.02,.12]\). Keep \(1-\tau\) of the approximate nodal masses, \(\tau=.00006\), and assign the remaining mass at the four actual direction nodes so as to close the target. The four assigned masses have lower bound \(\tau(.0047)-(1-\tau)26e>0\). Thus a closed comparison with the same scalar total exists, and the total variation norm of the change of nodal masses is at most \(2\tau M\). Each coefficient in a zero-slope spatial partial integral of a nodal mass lies between zero and its full quadrature weight when expressed per unit nodal density; the associated directions have unit norm. Consequently the partial spatial change has norm at most \(2\tau M<.000041\). In this explicitly conditional set comparison one may replace \(\epsilon\) by .000708. An endpoint residual still leaves the computed seam closure and derivatives to verify; this comparison does not turn an open seam into a closed computed surface.

More generally, if an implementation has a uniform set error \(\eta_0,\eta_1\) relative to the exact finite representation at the two phases, and its old crest incurs error \(\eta_*\), then add \(2\eta_0\) to the diameter upper bound and subtract \(\eta_*+\eta_1\) from the final crest-distance lower bound. The integral estimates do not bound derivatives of the word in \(\psi\), the true initial Gram defect, full principal curvatures, embedding, signed normal-tube flow, or shape distance after rigid motions. The original Run90 outputs retain their own scope and identities. Their finite six-jet and whole-torus tests continue to refer to their single physically differentiated field.
