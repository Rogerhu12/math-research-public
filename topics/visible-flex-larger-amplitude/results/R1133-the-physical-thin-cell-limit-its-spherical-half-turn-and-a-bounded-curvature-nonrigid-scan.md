# R1133. The physical thin-cell limit, its spherical half-turn, and a bounded-curvature nonrigid scan

R1129 closes whole marked characteristic cells but loses normalized reach for fixed \(b\) as their number grows. Here we keep the physical size of the resulting ring finite by taking \(b=b_0/N\), resolve the singular scaling in its shooting map, and identify two independent costs. One cost holds even if the forcing is active right up to the spherical seam and all subsequent cross sections are left free. We then change the actual entrance direction and give a nonlinear full-angular-period propagation for finite \(b\) with uniformly bounded curvature and a genuine nonrigid output. The new entrance is a different material prescription.

Throughout \(s\) is true arclength on a physical closed curve \(C(s)\) of length \(T=2\pi\); write \(T_C=C'\). The two characteristic coordinates have simultaneous period \((T,T)\). The unscaled cut is \(0\le y-x\le T\) and the physical scaled material coordinates are
\[
                 s=x,\qquad u=b(y-x).
\]
Subscripts \(x,y\) in the characteristic system below always refer to the unscaled coordinates.

## 1. A uniformly controlled nonlinear return in the scaled variables

First retain the *fixed* noncircular spherical entrance from R1129, \(C=2n,\ |n|=1,\ n\perp T_C\). Write \(X=F_x,\ Z=F_y/b,\ A_b=T_C-bn\). The exact nonlinear system and its two incoming traces are
\[
        X_y=b\sigma X\times Z,\qquad Z_x=\sigma X\times Z,\qquad
                   X(s,s)=A_b(s),\quad Z(s,s)=n(s).                  \tag{1}
\]
It is regular as an integral equation at \(b=0\). Both lengths are preserved, \(|X|=\sqrt{1+b^2}\), \(|Z|=1\). To extend the shooting operator of R1129 to \(b=0\), use the actual outputs
\[
   U_b=(X_{\rm out}-A_b)/b,\qquad V_b=Z_{\rm out}-n,\qquad
   D_b=[F(0,T)-C(0)-b d_0]/b,\quad d_0=\int_0^T n .
\]
The first and last quotients have removable singularities, by integrating (1) and \(F_y=bZ\). In particular \(U_b=\int \sigma X\times Z\,dy,\ D_b=\int_0^T(Z(0,y)-n(y))\,dy\). For finite \(b\) and through its limit, the actual target constraints are
\[
    2A_b\cdot U_b+b|U_b|^2=0,\quad 2n\cdot V_b+|V_b|^2=0,\quad
                              \int (U_b+V_b)=0.                        \tag{2}
\]
They define a smooth parameter-dependent Banach submanifold near zero. For the first two use orthogonal projections along the pointwise true base directions, solving the scalar equations for the small normal components; neither equation needs division by \(b\). For the integral use the three-component submersion on compatible tangent variations as in R1129, still surjective at zero since \(T_C(s)\) changes direction. The section and its derivatives in (1) depend smoothly on the small function control and on \(b\) through the integral equation in \(C^1\).

For clarity, the rescaled derivative at zero forcing, including \(b=0\), is (3)–(5) of R1129 with \(A=A_b,\ B=n\) and marked moment obtained from the ordered triangle with integrand \(f A_b\times n\). At \(b=0\) the two necessary covariance matrices are invertible. The fixed spherical link contains an analytic arc whose gnomonic image is a circle with nonzero center and positive radius. Indeed before the small tags there is an open pure moving-disk region away from its maximum and cutoff; convolution only multiplies its first harmonic by a nonzero constant. No open subarc of the lifted circle lies in an affine plane in three-space. If \(v=c+re_\theta\) on such an arc and \(a+d\cdot v=k\sqrt{1+|v|^2}\), squaring shows the second harmonics of \((d\cdot e_\theta)^2\) vanish, hence \(d=0\). The right side would then have constant square despite the nonzero first harmonic from \(c\ne0\), unless \(k=a=0\). This proves the claim by analyticity on the circle. Consequently the genuine \(T_C\)'s on *every such subarc* span \(\mathbb R^3\); otherwise \(C\) would lie in an affine plane there. The \(n\)'s on the same subarc also span \(\mathbb R^3\). This supplies four ordered subarcs for the three marked-displacement corrections, even at \(b=0\), where the tangents on a centered small circle by themselves would span just a plane.

The remaining six symmetric moments are onto even using the old centered subarc. A quadratic form that vanishes on the circle of directions \(n\) there is proportional to \(|v_\perp|^2-\tan^2\!\beta\,v_{\rm ax}^2\). Any transverse unit \(T_C\) on that subarc has strictly positive value in that form. Thus there is no simultaneous annihilator. These checks prove the bounded full derivative inverse of R1129 at \(b=0\), including the open-cutoff correction (6), which works unchanged with normalized \(Z\). Use a single complement and the parameter-dependent inverse function theorem at \(b=0\). In fixed local charts for (2) the return section is uniformly bounded and continuously differentiable on a common neighborhood for all sufficiently small \(b\ge0\). The zero control is its value at the zero target. This conclusion concerns the *rescaled* variables, with the constraints (2), and not a uniformly well-conditioned unscaled three-by-three covariance of \(bn\).

For \(b=b_0/N>0\) the backbone of R1129 has fixed radius of scaling \(R=b_0 |d_0|/L\), where \(L\) is its planar oval perimeter. For the same true relative pose \(g_i=(Q_i,v_i)\), the rescaled first target \((Q_i-I)A_b/b\) is \(O(1/b_0)\), the second is \(O(1/N)\), and the marked target is \([(Q_i-I)C(0)+v_i-bd_0]/b=O(1/b_0)+O(1/N)\). The constants here come from one fixed shape of the backbone: \(v_i-bd_0=O(b/N)\) and \(Q_i-I=O(1/N)\). Choose \(b_0\) large but fixed, then \(N\) large. The true nonlinear section therefore achieves all returns and both material periods. It gives \(\|\sigma_i\|_{C^1}\le C(1/b_0+1/N)\), angles bounded away from collinearity by the nonparallel \(T_C(x),n(y)\) property of R1126, and in the physically rescaled coordinates two speeds which do not collapse. This scaled return alone gives no lower bound on physical normal radius.

In particular the *relative* Gram on this shrinking cell must be whitened. For positive fixed diagonal entries \(E,G\), initial mixed value \(m_0\), and mixed change \(d_m\), the exact relative two-by-two operator norm is
\[
                        |d_m|/(\sqrt{EG}-|m_0|).
\]
This follows by rescaling both axes to unit length and diagonalizing the two commuting matrices. In (1), \(E=1+b^2,G=b^2,m_0=bX_0\cdot Z_0\); a uniform sine separation implies that the denominator is at least a fixed positive multiple of \(b\). Uniform control of the position-system solution in \((X,Z)\) thus gives an upper bound \(C(1/b_0+1/N)\), not \(O(1/N)\) with a constant independent of \(b_0/N\).

## 2. Two physical lower bounds on the original scanned ring

Because the actual R1129 section uses zero control on two open collars, its genuine physical \(uu\) normal curvature at a point of one collar is
\[
             b^{-1}\frac{n'(y)\cdot(A_b(x)\times n(y))}
                                 {|A_b(x)\times n(y)|}.
\]
Take \(y=x+v_0\) with a small fixed \(0<v_0<\delta\) and both arguments inside the protected centered small-circle subarc. At \(b=0\) the numerator, up to sign, is \((\cos\beta/2)\sin(\theta(y)-\theta(x))\ne0\), where \(n=(\cos\beta,\sin\beta e_\theta)\) and \(n'=T_C/2\). Hence the physical reach, if the ring is embedded, is at most \(C b\). This estimate does not shrink the allowed control neighborhood and concerns the *actual unchanged collar*. In the scaled ring, stations are still a definite physical distance apart on the scale of the entire backbone even though neighbors now have spacing \(O(b)\): the diameter stays bounded below for sufficiently large fixed \(b_0\), since the station centers span \(R\Gamma_0\), the local cells have bounded size, and \(R\) is proportional to \(b_0\). The normalized reach upper bound is \(C/N\) there.

There is an independent true mixed-metric floor when these particular rigid station poses are retained. It does not require convergence of the curvature or second derivatives. In \((s,u)\) the transverse period is \(b_0 T\). Write \(z=Lu/(b_0T)\), let \(Q_t(z)\) be the actual periodic planar frame of R1129, and put
\[
                  P_t(s,u)=R\Gamma_t(z)+Q_t(z)C(s).
\]
The full cell positions converge uniformly to \(P_t\) as \(N\to\infty\): on each boundary they equal this field exactly at its station, while \(|F_u|=1\) gives a physical oscillation of at most \(bT\) to that station and the displayed smooth field has a uniform derivative bound. Also \(F_s=X+bZ\) has norm \(1+O(b)\) uniformly. On the fixed parameter torus of \((s,u)\), its distributional limit \(P_{t,s}=Q_tT_C\) has unit norm. Weak convergence and convergence of the squared \(L^2\) norms give strong \(L^2\) convergence of \(F_s\). By contrast \(F_u\) need only converge weakly in \(L^2\). The products \(F_s\cdot F_u\) still converge against bounded smooth tests to \(P_{t,s}\cdot P_{t,u}\) by strong–weak convergence.

Let \(e_B\) be the fixed body vector sent by \(Q_t\) to the oriented binormal of the planar oval, choosing the signs to agree with positive planar curvature. Then
\[
 P_{t,s}\cdot P_{t,u}
  =(|d_0|/T)T_C(s)\cdot\widehat d_0+
       \frac{L}{b_0T}\kappa_t(z)\,e_B\cdot(C(s)\times T_C(s)).
\]
Here \(\kappa_t\) is curvature of the *unscaled* unit-speed oval at the actual material \(z\); the second term is the true frame derivative, including its angular clock. If \(\epsilon_N(t)\) bounds the relative whole Gram difference to that ring's own phase zero, then the magnitude of the difference of the two off-diagonal entries in \((s,u)\) is at most \(\epsilon_N(t)\,|F_{0,s}|\,|F_{0,u}|\le(1+O(b))\epsilon_N(t)\). Passing to distributions and using the continuous limiting functions yields
\[
 \liminf_N\epsilon_N(t)\ \ge\
 \frac{L}{b_0T}\|\kappa_t-\kappa_0\|_\infty
                   \|e_B\cdot(C\times T_C)\|_\infty .                \tag{3}
\]
The factors are truly nonzero at \(t=\pi/2\). Pointwise equal curvature in the same arclength would make the two planar closed ovals congruent, contrary to the actual diameter difference in R1129. If the second factor vanished, the projection of \(C\) to \(e_B^\perp\) would have locally constant polar angle wherever nonzero. On an open subarc of the noncentered analytic disk packet this would put \(C\) in a plane through \(e_B\), which was just excluded. The floor (3) uses complete material surfaces and does not depend on the particular inverse-function-theorem section, or on smallness of a chosen forcing, as long as the same actual station poses and two characteristic lengths hold. It does not apply to general nonrigid intermediate sections.


For completeness the scaled R1129 rings really can be embedded and still fail thickness. Take \(b_0\) sufficiently large and fixed. The limiting rigid sweep \(P_t\) is an embedding. To see this, parametrize the scaled backbone by its arclength. Its osculating frame changes by \(O(1/R)\) on any fixed-length window. After unposing, the sweep is \(C^2\)-close on that window to \(C(s)+v\widehat d_0\), with \(v\) true backbone arclength. The latter is a proper embedding: the angular chords and their tangent limits are not parallel to \(\widehat d_0\), which is inside the spherical cone, by R1126 §5. For distant stations the uniform lower chord-to-arclength ratio of the unit-scale ovals, minus twice \(\max|C|\), gives separation. A fixed long window handles the remaining pairs by local inverse boxes and compact separation, as in R1129. This proof uses the physical curvature of the *scaled* backbone.

Along \(P_t\) the oblique vector \(\mathcal N=Q_t(T_C\times n)\) is transverse. Indeed the determinant for \(P_{t,s}\), the tangent with respect to *backbone arclength*, and \(\mathcal N\) equals \(\widehat d_0\cdot n(s)+O(1/R)>0\); here the common sign uses the order \(T_C,\widehat d_0,T_C\times n\). The actual spherical link has angular diameter less than 1.409, and \(\widehat d_0\) is the normalized positive integral of its directions. Compactness therefore gives a genuine oblique tubular chart about \(P_t\), with projection along \(\mathcal N\), uniformly at this fixed \(b_0\) for all phases. For large \(N\) the whole scaled solution lies in this chart by uniform position convergence. Its actual tangent vectors in the same unposed frame are \(T_C(s)+O(b+1/N)\) and \(n(y-jT)+O(1/b_0+1/N)\); the first bound also uses \(X_y=b\sigma X\times Z\). Their determinant with the oblique direction at the true foot is positive because
\[
      (T_C(s)\times n(y-jT))\cdot (T_C(s)\times n(s))
                         = n(y-jT)\cdot n(s)\ge \cos(1.409)>0 .
\]
The foot tends uniformly to the correct material point of \(P_t\), using its tubular chart and uniform convergence. Taking \(b_0\) large and then \(N\) large absorbs the small tangent errors. Hence the oblique projection of the scaled field gives a local diffeomorphism on the entire material torus, uniformly close to its identity in \(P_t\) coordinates. Its degree is 1 by this closeness (use a short intrinsic geodesic homotopy on the compact base). A degree-one local diffeomorphism between the two closed connected oriented tori is bijective. This proves global embedding of the scaled fields. They also have the actual large fixed arc, held distance and change of diameter by the backbone estimates of R1129, since \(R\) is a sufficiently large *fixed* number and the cells have uniformly bounded size. In particular the preceding thickness contradiction concerns actual embedded closed surfaces.

## 3. Spherical incidence produces a half-turn even with no zero-forcing collar or rigid exit

Assume merely that (1) gives a regular \(C^2\) immersed cut, with those incoming spherical vectors, and both principal curvatures of magnitude at most \(K\). The curve and initial frame are periodic in \(s\); no outgoing Cauchy data, compactness of controls, or uniform angle condition is imposed. Write \(\nu=(X\times Z)/|X\times Z|\) with this actual sign and \(\nu_0(x)=T_C(x)\times n(x)\). For \(0<b\le1\) and \(0\le y-x\le T\),
\[
  |\nu(x,y)-\nu_0(x)|\le bKT,\qquad
  |Z_x|\le K\sqrt{1+b^2},\qquad Z_x\parallel\nu(x,y),\qquad
  |X-T_C(x)|\le b(1+K T\sqrt{1+b^2}).                              \tag{4}
\]
The first estimate is the shape-operator bound on the actual transverse path of length at most \(bT\). The next two use the crucial fact that the actual \(F_{xy}\) is normal by (1), and \(|II(X,bZ)|\le K|X|b\), without dividing by a possibly small angle. The last follows because \(X_y=bZ_x\).

Hold \(y\) fixed and put \(a=Z(x,y)\cdot T_C(x),\ c=Z(x,y)\cdot n(x)\). The radius-two sphere identities are \(n'=T_C/2,\ T_C'=-n/2+\lambda(x)\nu_0\), with \(\lambda\) bounded by a constant \(L_C\) fixed by the link. Since \(Z\perp\nu\), (4) gives
\[
       a_x=-c/2+e_1,\qquad c_x=a/2+e_2,\qquad
       |e_1|+|e_2|\le bT(2\sqrt2 K^2+L_C K).
\]
The bound accounts for the two tangential projections of \(Z_x\) and for \(\lambda Z\cdot\nu_0\). The diagonal initial data are \((a,c)=(0,1)\) at \(x=y\). Over the whole angular scan \(x=y-T\), the unperturbed rotation has angle \(-\pi\), so \(c\le-1+bT^2(2\sqrt2 K^2+L_C K)\) by the norm-one variation-of-constants formula. But at that same point the orientation of the actual immersion gives
\[
 c=(T_C\times Z)\cdot\nu_0
     \ \ge -|X-T_C|-|X|\,|\nu_0-\nu|
     \ \ge -b(1+2\sqrt2 KT).
\]
Consequently
\[
     1\le b\{1+2\sqrt2 KT+T^2(2\sqrt2 K^2+L_C K)\}.                 \tag{5}
\]
Even with a free terminal trace and forcing allowed right up to the two cuts, the bounded-curvature complete scan becomes impossible as \(b\to0\). In particular \(K\gtrsim_C b^{-1/2}\) at sufficiently small \(b\). The sharper \(b^{-1}\) calculation applied to the open unforced collar is not used in (5). This is an obstruction to this physical characteristic incidence, not to an arbitrary embedded torus with two diagonal Gram entries fixed.

## 4. A genuinely nonrigid outgoing scan with a uniform physical width and all three Gram entries exact

Change the real entering vectors, not just the name of the transverse variable. For this construction use a smooth family of unit-speed closed space curves \(C_t(s)\) with positive curvature and a common period \(T\), smoothly depending on a compact phase interval. One concrete choice is R1126's spherical link family \(2n_t\) *before* its optional finite-regularity tags, with the same positive convolution. Select its radius once by the same perimeter argument without the tags. The packets remain disjoint, so its spherical perimeter remains \(\pi\) in every phase. The radius-two spherical normal acceleration gives \(\kappa\ge1/2\). This is a fixed smooth change of input for this construction, not a phasewise choice of smoothing or a limit of sharp-edged polygons. The small-circle arc and noncentered analytic disk arc remain; the latter is nonplanar by §1. It also follows directly that the planar outward support points used for the core move a finite distance while the small-circle arc stays stationary. We do not assign this bare ribbon the closed torus's normalized diameter or shape quotient.

Use the actual Frenet frame \(T_C,N_C,B_C\), curvature \(\kappa\), torsion \(\tau\), with \(T_C'=\kappa N_C,\ B_C'=-\tau N_C=\tau T_C\times B_C\). Give the new characteristic cut \(A=T_C-bB_C,\ Z|_{y=x}=B_C\). Its two incident speeds are still exactly \(\sqrt{1+b^2}\) and \(b\). In the normalized system at \(b=0\), the explicit coefficient \(\sigma(x,y)=\tau(x)\) gives \(X=T_C(x),\ Z=B_C(x)\) on the full angular period. In particular the leading \(Z_y\) vanishes. Unlike spherical radial incidence, no forced half-turn occurs. The actual *finite* correction below gives all three exact metric entries, not just this leading cancellation.

Use the classical rectifying developable, as already used on earlier disk patches including R931. What is needed here is the specific forcing on the whole angular scan, the material coordinates of its true outgoing trace and its uniform physical estimates. Let \(\eta=\tau/\kappa\). Fix \(W>0\) with \(W\sup_{t,s}|\eta'|\le1/2\); if this derivative is zero use any fixed small \(W\). On \(|u|\le W\), define the single-valued periodic inverse lift \(\xi+u\eta(\xi)=s\), and set
\[
  F_t(s,u)=C_t(\xi)+u\,[B_C(\xi)+\eta(\xi)T_C(\xi)],\qquad
                     s=x,\quad u=b(y-x).                              \tag{6}
\]
All geometric quantities on the right are from the same physical curve at that phase. The inverse exists globally since its derivative in \(\xi\) is at least \(1/2\), and it shifts by \(T\) upon \(s\mapsto s+T\). The derivative of the vector in brackets is exactly \(\eta'T_C\), not \(\eta'T_C-\tau N_C\). Differentiation at *fixed material* \((s,u)\) gives \(F_s=T_C(\xi),F_u=B_C(\xi)\). Thus the full metric \(ds^2+du^2\) is independent of phase and all three entries in \((x,y)\) are exactly
\[
              E=1+b^2,\qquad G=b^2,\qquad M=-b^2 .
\]
In these true characteristic coordinates one may put directly in (1)
\[
                  \sigma(x,y)=
             \frac{\tau(\xi)(1+b\eta(\xi))}{1+u\eta'(\xi)} .          \tag{7}
\]
Indeed \(F_{su}=-\eta\kappa N_C/(1+u\eta')\), \(F_{uu}=\eta^2\kappa N_C/(1+u\eta')\) and \(X\times Z=T_C\times B_C=-N_C\). Hence \(F_{xy}=bF_{su}-b^2F_{uu}=b\sigma X\times Z\). The real principal curvature bound is \(\sup \kappa(1+\eta^2)/(1-W\sup|\eta'|)\), uniformly in phase and \(b\). This is the rank-one second form with the exact Euclidean first form in \((s,u)\). Taking \(bT<W\) gives the requested complete scan. In fact any number of scans fitting inside \(|u|\le W\) are given by the *same* true field (6) and the same exact flat metric; no ad hoc resetting of the torus deck or its angular phase occurs.

For sufficiently small fixed \(W\) the ribbon is embedded simultaneously at all phases. The angular curves form a smooth compact family of embedded closed links. For \(|u|\) small, \(F=C+uB_C+O_{C^2_s}(u^2)\), with \(T_C,B_C,N_C\) constituting a nonsingular true frame. Directly the map \((s,u,v)\mapsto F(s,u)+v\,\nu(s,u)\), with \(\nu=T_C(\xi)\times B_C(\xi)\), has an invertible derivative at \((s,0,0)\); a finite set of uniform inverse boxes and separation of the remaining angular pairs supply injectivity for all \(|u|\le W,|v|\le r_0\), some \(W,r_0>0\) independent of \(t,b\). This pays the two signed normal offsets on the real ribbon. It is not a closed-surface certificate across hypothetical attachments.

At \(u=bT\) the actual exit is (6) and has expansion \(C_t(s)+bT B_C(s)+O_{C^2_s}(b^2)\). The two tangent fields are \(T_C(\xi)-b B_C(\xi)\) and \(bB_C(\xi)\), with the same true inverse \(\xi\); the displayed second derivatives and \(F_{ss}=\kappa N_C/(1+u\eta')\) give the complete six-jet trace. For the indicated noncentered disk arc, \(B_C\) really varies: constancy of the binormal on an open arc would put the curve in a plane, which was excluded. More strongly this leading velocity on the full link is not the restriction of any single infinitesimal rigid motion. On a centered small-circle subarc \(B_C\) is a constant vector. If \(v+\omega\times C=B_C\) there, differentiation gives \(\omega\times T_C=0\) throughout a nonstraight arc, forcing \(\omega=0\); a constant \(v\) cannot then agree on the nonplanar packet. It follows also that the exact small-\(u\) exits are not rigidly congruent to the entrance *with the given material marking* for all sufficiently small positive \(u\). Otherwise a sequence of such poses would converge to the identity (three noncollinear entrance points), and their three-point formulas bound the normalized translations and rotation differences by \(O(1)\) after division by \(u\). A subsequence would give exactly that forbidden infinitesimal rigid velocity. Thus the change of entrance actually releases the intermediate marked sections rather than effectively reimposing the R1129 rigid poses.

Formula (6) is an exact physical band, not a closed flat torus. Attaching all its ends to themselves or closing by arbitrary rigid poses is not part of this result; a compact regular flat surface cannot supply a whole embedded torus in Euclidean three-space. A full construction from this boundary must choose genuinely additional curved material and solve its two incident nonrigid traces and second period with one common metric. The quantified obstructions (3), (5) apply to the earlier fixed incidences and station placements, and do not exclude such a new return.
