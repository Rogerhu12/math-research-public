# R976. A two-sided equatorial strip across the entire bend, with both physical end frames and all three metric coefficients through any prescribed finite order

We use the single initial embedding and metric of R966. For every integer \(m\ge2\) there is a material strip of positive width about the low-side equator, including its two longitudinal end marks \(x=.10,.90\), and a strong spatial \(C^2\) family on that strip. Its three metric coefficients agree with the original through order \(m\) in \(\rho=\sqrt{1-a}\), uniformly in the entire strip. The left position and both complete orthonormal end frames are exactly the prescribed ones for small \(\rho\); the right point has the prescribed height and two returned horizontal coordinates. Its displacement from the fully rigid right end has a strictly positive second-order component. The first-order deformation is a nonrigid solution of the *two-dimensional* linearized isometry equations on the entire strip. The two sides of the true curvature zero, the exterior straight portions on both sides of the bend, and the changes of regularity in the original longitudinal clock all belong to the same solution.

The positive strip width and the interval of parameter existence can depend on \(m\). The construction gives no convergent infinite-order family and no estimate at the end of the macroscopic stroke. We do not prescribe a new metric at either end or impose independent prism Cauchy traces obtained from R972. Here the end poses are read on this particular strip; restrictions of the remainder of the shell would have to match its actual edge data.

## The physical graph and the linear strain equation

On the low side \(q=0\) of R966, throughout \(l=.10\le x\le r=.90\), the true graph can be written
\[
 X(x,y)=(\gamma_1(x)+yT_0(x),\zeta(y)),\quad
 U_0=(\cos\beta,-\sin\beta),\quad T_0=(\sin\beta,\cos\beta),
 \quad\gamma'_1=U_0.
\]
Here \(y\) is the original world normal offset of the planar base directrix, not a separately chosen material arclength. It is a valid coordinate through the equator because \(y_v=1\) there in the original transverse arclength \(v\). The minimal \(z\) occurs at \(Y=.123,\ z_e=\zeta(Y)=-.344,\ \zeta'(Y)=0,\ \zeta''(Y)=k_e=[.0375+.018^2/.062+.10]^{-1}>7\). The core at this support has low boundary \(-.18-.002(1-(y_0/.005)^2)^{1/6}\), and the two analytic strictly curved transverse offset profiles add their radii at the normal. This yields a real analytic \(\zeta\) with \(\zeta''>0\) on one fixed neighborhood of \(Y\). The straight portion of the lowest support has zero \(x\) displacement under the offsets. The oblique end supports have strictly positive gap from this low support, also when \(x=.10,.90\), as in R970; the adjacent axial wall is inactive on the indicated closed interval and can have equality only at the respective endpoint. Thus the same transverse neighborhood works for the full interval including its endpoints, with one-sided material derivatives there.

Put \(b=\beta_x,\ H=1+by,\ B=\arcsin(.8)\). In the original longitudinal clock \(b\ge0\), positive exactly on \((.26,.40)\), and \(\beta\) rises from \(0\) to \(B\). The piecewise analytic \(b\) and its first two derivatives agree across the finitely many joins; in particular all estimates below allow the actual flat intervals \(b=0\). The planar base chart \(Z=\gamma_1+yT_0\) has columns \(H U_0,T_0\). It is one-to-one on a sufficiently small uniform strip: on \(y=Y\) the planar curve is regular and its horizontal first coordinate strictly increasing since \(H\cos\beta>0\). The inverse function theorem (or a local extension with \(b=0\) at the two ends), compactness, and separation of parameter pairs outside those local rectangles give the claim on a uniform strip. The full fixed material metric is
\[
 g=H^2dx^2+(1+\zeta'^2)dy^2 .
\]
The calculations in the plane below use *Cartesian* derivatives of the function \(\zeta(y(Z))\). Along \(U_0,T_0\) its Hessian has eigenvalues \(b\zeta'/H,\zeta''\), so both actual signs of Gaussian curvature occur where \(b>0\).

For any prescribed strain tensor \(D\), the coefficient of first variation of \(X^*e\) for the displacement \((V,w)\) must equal \(D\). This says
\[
 \operatorname{sym}\nabla V=E=D/2-\operatorname{sym}(d\zeta\otimes dw).
\]
All tensors in this equation are in the Cartesian plane chart. With
\(\operatorname{SV}E=E_{22,11}+E_{11,22}-2E_{12,12}\), the compatibility equation is
\[
 [\zeta,w]=-\operatorname{SV}(D/2),\qquad
 [f,h]=f_{11}h_{22}+f_{22}h_{11}-2f_{12}h_{12}.
\]
Indeed \(\operatorname{SV}(\operatorname{sym}(df\otimes dh))=-[f,h]\), including in distributions for \(C^2\) functions by smoothing. The Cartesian cofactor of a Hessian has zero divergence. In the true planar chart of area \(H\,dx\,dy\), the resulting equation becomes
\[
 {\cal L}w=\partial_x(Aw_x)+b\partial_y(\zeta' w_y)=F,\qquad
 A=\zeta''/H,\qquad F=-H\operatorname{SV}(D/2).                         \tag{1}
\]
In particular no division by either \(b\) or \(\zeta'\) occurs.

Conversely, on this entire simply connected chart (1) implies the existence of \(V\). More explicitly integrate the closed one-form with components
\(\omega_{,1}=E_{12,1}-E_{11,2}\), \(\omega_{,2}=E_{22,1}-E_{12,2}\). Then integrate the two closed rows of
\[
 \begin{pmatrix}E_{11}&E_{12}-\omega\\E_{12}+\omega&E_{22}\end{pmatrix}.
\]
The distributional compatibility suffices: continuous closed one-forms have path-independent integrals, by local mollification and exhaustion of rectangles, then simple connectivity. The resulting \(V\) is \(C^2\) if \(E\) is \(C^1\), unique up to a planar infinitesimal rigid motion. All integrations preserve uniform analyticity in \(y\) on any smaller strip when the coefficients and their needed \(x\)-derivatives have that property: take the path first along the real equator to the given \(x\), then along its transverse segment. This construction also fixes the planar displacement and the skew derivative at the left equator as desired.

## An inverse that includes both genuine flat prisms

Write \(s=y-Y\). On \(s\ge0\) lift \(s=|\xi|^2/4\) to two auxiliary real variables. Radial functions satisfy
\[
 {\cal P}w=\partial_x(Aw_x)+b\,\operatorname{div}_\xi(J\nabla_\xi w)=F,\qquad
 J=\zeta'(Y+s)/s,\quad J(0)=k_e .                                          \tag{2}
\]
The identity follows directly from \(r_\xi^{-1}\partial_{r_\xi}(r_\xi J w_{r_\xi})=\partial_s(sJw_s)\). Choose a cylinder \(Q=(l,r)\times B_d(0)\) so \(A,J\) are positive, bounded above and below, real analytic in \(\xi\) with one complex radius uniform in \(x\), and \(A\) is \(C^2\) in \(x\). We can shrink \(d\) in subsequent inversions. Dirichlet conditions at both \(x\) ends and on the outer lateral cylinder are imposed by a lift of the boundary values followed by closure of compactly supported smooth functions in the norm
\[
 \|v_x\|_2+\|\sqrt b\,\nabla_\xi v\|_2 .
\]
The longitudinal Poincaré inequality on each radial fiber, integrated in \(\xi\), controls \(\|v\|_2\) from \(\|v_x\|_2\). Thus the positive quadratic form gives a unique energy solution, including for \(F\in L^2\). Independent radial lateral controls will be smooth and compactly supported in \(b>0\), where the usual trace exists. Polynomial transverse end data may be lifted by affine interpolation in \(x\); their lateral trace is simply part of that lift. There is no need to enforce lateral traces on the interiors of the flat prisms, where that trace is not controlled by the energy. Rotational averaging or uniqueness yields a radial solution for radial data.

Here are regularity details for (2). They are needed because lower bounds on \(b\) cannot hold throughout either end prism. First replace the transverse factor by \(b+\nu,\ 0<\nu\le1\). The corresponding ordinary Dirichlet solutions have uniform energy bounds and converge weakly along a subsequence to the above energy solution. Indeed the weighted gradients and \(x\)-derivatives are bounded, the extra term in a fixed test tends to zero by Cauchy–Schwarz with \(\sqrt\nu\), and the weighted energy closure contains the weak limit after subtracting the lift. Consider zero \(x\)-end data; remove a lift first otherwise. Write
\[
 E_j(c)=\max_{|\alpha|=j}\big(\|\partial^\alpha_\xi w_x\|_{L^2(Q_c)}
       +\|\sqrt{b+\nu}\,\nabla_\xi\partial^\alpha_\xi w\|_{L^2(Q_c)}\big),
 \qquad Q_c=(l,r)\times B_c .
\]
For \(j\ge1,\ 0<c<c'<d\), differentiation only transversely and testing with \(\chi^2\partial^\alpha_\xi w\), \(\chi=1\) on \(B_c\), \(|\nabla\chi|\le C/(c'-c)\), gives
\[
 E_j(c)\le C\left\{\frac{E_{j-1}(c')}{c'-c}+
 \max_{|\alpha|=j}\|\partial^\alpha_\xi F\|_{L^2(Q_{c'})}
 +\sum_{i=1}^j {j\choose i} C_0^{i+1}i! E_{j-i}(c')\right\}.             \tag{3}
\]
In detail the cutoff term contains \(\sqrt{b+\nu}\,\partial^\alpha w\) and hence costs at most \(E_{j-1}\); no unweighted inverse transverse derivative appears. In the coefficient commutators one gradient of order \(j-i\) is paired with \(\chi\nabla\partial^\alpha w\) or \(\partial^\alpha w\nabla\chi\) with the *same* weight. Absorption of the former and the elementary inequality \(2uv\le u^2+v^2\) for the latter give (3). The unweighted source pairing uses longitudinal Poincaré on \(\chi\partial^\alpha w\). The test can be justified first by transverse difference quotients on smaller balls, since their traces at both planar ends vanish. Inducting in these quotients gives (3) for the regularized solutions. The constants are independent of \(\nu\). A lift needed here may be chosen analytic transversely on an interior cylinder and smoothly extended to the outer boundary. In estimates confined to that interior cylinder it contributes an analytic source and finite zeroth energy.

If \(\|\partial^\alpha F\|_2\le M_0 C_1^{|\alpha|}|\alpha|!\), (3) implies
\(E_j(c)\le M C_*^j j!/(d-c)^j\) after taking \(d\) within the region of validity and \(C_*\) sufficiently large. To see the loss, take \(c'=c+(d-c)/j\) for \(j\ge2\). The shrinking-radius factor \((1-1/j)^{-j}\le4\), the first term costs \(O(1/C_*)\), and commutators cost \(O(\sum_{i\ge1}(C_0d/C_*)^i)\) relative to the desired bound. Increase \(C_*,M\) for \(j=0,1\) and the source. With finitely differentiable transverse data the same induction gives the corresponding finite estimates. They pass to the limit. Two extra transverse derivatives in Sobolev embedding on a smaller radial ball and the one-dimensional \(x\)-Sobolev inequality bound \(w\) and its transverse derivatives uniformly by factorial bounds. Next (2) gives \((Aw_x)_x=F-b\,\operatorname{div}(J\nabla w)\) with the same bounds on a smaller ball. Together with the estimates on \(w_x\) this gives the uniform transverse analytic bounds for \(Aw_x\) and a continuous representative in \(x\); if \(F\) is continuous in \(x\) with these radial bounds, the equation gives continuous \(w_{xx}\) and the same analyticity. These statements include both endpoints in \(x\). Only the stipulated finite \(x\)-regularity of the clock has been used.

At \(\xi=0\) the transverse Taylor series is invariant under all rotations. Each homogeneous polynomial is a multiple of \((\xi_1^2+\xi_2^2)^n\) or zero, hence it is a series in \(s\) with positive radius uniform in \(x\), also for the first two \(x\)-derivatives. For \(-\delta<s<0\) use this *same* series. The two sides have all their transverse traces in common, and (1) continues by the real analytic identity theorem in \(s\). Its coefficients and the given forcing have the same continuation. This produces a genuine \(C^2\) solution throughout an entire smaller strip, including the formerly hyperbolic side. On an open flat prism (1) is just \(\zeta'' w_{xx}=F\); for homogeneous data the transverse analytic function is affine in \(x\) there. This argument selects an analytic-in-the-transverse-variable solution. It makes no analyticity or uniqueness assertion for arbitrary strong \(C^2\) deformations of the full shell.

## Endpoint Poincaré conditions and a nonzero homogeneous field

At each true end mark \((l,Y),(r,Y)\) impose the three height jets \(w,w_y,w_x\). The first two at each end can be independently prescribed by affine Dirichlet data in \(s\). The other two can be prescribed independently using only smooth radial lateral values supported over the positive bend. We prove the latter assertion, since a positive solution alone gives neither independence of the two end slopes nor a moment-free internal wave.

Use \(G=(-{\cal P})^{-1}\) with homogeneous boundary conditions on \(Q\), and define the inward derivatives
\(\ell_l v=v_x(l,0)\), \(\ell_r v=-v_x(r,0)\). For smooth sources the finite-order version of (3) makes these values well-defined. The negative-part energy test gives \(GF\ge0\) for \(F\ge0\); equivalently one may pass the ordinary regularized comparison principle to the limit using the established continuity. The zero end trace now gives \(\ell_i GF\ge0\) for both. Comparing with \(\|F\|_\infty G1\) yields \(|\ell_i GF|\le\|F\|_\infty\ell_i G1\). Hence each defines a positive finite measure on \(\overline Q\) by continuous extension from smooth sources. This representation also applies to piecewise \(x\)-smooth continuous sources with arbitrarily many continuous radial derivatives, by smooth approximation of each of the finitely many transverse seminorms needed for end evaluation in (3).

Suppose \(\ell=c_l\ell_l+c_r\ell_r\) annihilates all homogeneous solutions driven by the allowed radial lateral values. It then annihilates all such possibly nonradial data by rotational averaging: the operator, domain and both central evaluations are invariant. Let \(\mu(F)=\ell GF\). For every smooth test \(\psi\) supported away from the \(x\)-ends and either interior or meeting the lateral face only in the positive bend,
\(\psi-G(-{\cal P}\psi)\) is the homogeneous solution with the trace of \(\psi\). Since \(\ell\psi=0\), it follows that
\[
                     \int_{\overline Q}(-{\cal P}\psi)\,d\mu=0 .            \tag{4}
\]
In the second case (4) means that \(\mu\), extended by zero across that face, is a distributional harmonic measure for the same differential operator defined in the extended chart. There are no a priori boundary densities or flux traces in this argument.

On each open positive-\(b\) interval of analyticity of the longitudinal clock the extended equation is locally uniformly elliptic with real analytic coefficients, including across any chosen small lateral patch. A distributional solution is smooth by interior elliptic regularity and is analytic by the interior elliptic analyticity theorem. The zero extension vanishes on the exterior open set. The identity theorem on the connected component therefore gives zero on this entire open longitudinal piece times \(B_d\). We may take an exterior patch over *each* piece because the controls allow all smooth lateral values supported inside \(b>0\). No uniqueness across a merely piecewise-analytic clock join is used. The interior elliptic analyticity result used here is C. B. Morrey and L. Nirenberg, “On the analyticity of the solutions of linear elliptic systems of partial differential equations”, Comm. Pure Appl. Math. 10 (1957), 271–290, https://doi.org/10.1002/cpa.3160100204.

Here are the remaining interior interfaces in (4). On each flat interval, away from its ends and inside \(B_d\), the distributional equation is \(\partial_{xx}(A\mu)=0\) with \(A=\zeta''(Y+s)>0\) independent of \(x\). Thus \(\mu\) is affine in \(x\) with radial distribution coefficients. This follows by testing against two separated compact axial weights of independent zeroth and first moments; all test functions with those two moments zero are second derivatives of compactly supported tests. On bounded subballs the two coefficients are measures by the same two projections. At an isolated seam between already zero open positive pieces the only possible remaining measure is \(\delta_{x_0}\nu(\xi)\). At a seam from a flat interval the adjacent affine piece has finite one-sided trace and slope. In either case the only \(\delta_{x_0}''\) in the homogeneous divergence equation has coefficient \(A(x_0,\xi)\nu\). Thus \(\nu=0\). At a flat-to-positive seam the \(\delta'\) and \(\delta\) equations next give zero trace and zero longitudinal flux for the affine piece. Indeed \(A,\partial_x A\) are continuous there, the positive-side density is zero and the transverse term does not differentiate in \(x\). The affine piece vanishes identically. Consequently \(\mu\) vanishes throughout the *open* cylinder, including both flat sections and the axis.

Finally take \(\psi=(x-l)\chi(\xi)\) close to \(l\) with \(\chi\) supported in \(B_{d/2}\), \(\chi(0)=1\), and cut it off strictly inside the left flat prism. It vanishes on all Dirichlet faces. Its source \(-{\cal P}\psi\) is supported strictly inside that prism, since \(b=0,\ A_x=0\) there. Hence \(c_l=\ell\psi=\mu(-{\cal P}\psi)=0\); use \(r-x\) in the right prism for \(c_r=0\). Possible mass on exogenous boundary faces has no role in these tests. The annihilator of the two-slope response is zero. Its range in \(\mathbb R^2\) is all of \(\mathbb R^2\); in particular two fixed real smooth radial loads realize an invertible two-by-two matrix on *this* chosen cylinder.

Choose at least three independent radial lateral loads of the allowed kind and take a nonzero linear combination canceling both end slopes, with zero end Dirichlet data. The resulting homogeneous \(w_1\) has all six marked height jets zero. Its equator function \(w_1(x,Y)\) is not identically zero. Otherwise expand \(w_1=\sum_{j\ge0}a_j(x)s^j\). In any strictly positive smooth clock interval, the coefficient of the new \(a_{j+1}\) in the \(s^j\) equation (1) equals \(b k_e(j+1)^2\). If \(a_0,\ldots,a_j=0\) identically on that interval, this forces \(a_{j+1}=0\). Analyticity up to the axis makes \(w_1\) vanish on an open subset, and interior elliptic analyticity on that connected clock piece makes it vanish throughout the piece up to its true Dirichlet trace. This holds on every piece, contradicting the nonzero smooth lateral data. In each flat end prism \(w_1\) is affine in \(x\); its slope at \(Y\) vanishes by the marked conditions. Thus the equator height derivative is nonzero somewhere in the **bend**. It cannot be a rigid vertical displacement of the initial tangent plane, since such a displacement is affine on that plane and its height and both gradient components vanish already at the left mark.

The bounded domain for (4) has end faces; no circular \(x\)-identification is made. Equally, its two transverse boundary curves belong to two different parts of the original closed material section. They have not been identified or given a fictitious common frame. The other Poincaré condition, integration of the horizontal strain on this actual simply connected strip, was enforced by the two closed-row integrations following (1).

## The nonlinear metric through each preassigned finite order

Fix \(m\ge2\) and write \(X_\lambda=X+\sum_{j=1}^m\lambda^j Z_j\), where \(Z_j=(V_j,w_j)\) are actual Cartesian fields. Start with the nonzero \(w_1\) above and recover \(V_1\) with \(D_1=0\). Inductively set
\[
 D_j=-\sum_{i=1}^{j-1}(d Z_i)^{\mathsf T}d Z_{j-i},\qquad
 dX^{\mathsf T}d Z_j+(d Z_j)^{\mathsf T}dX=D_j .                           \tag{5}
\]
The ordered sum is symmetric. Forcing in (1) is continuous in \(x\) and analytic in \(s\) on one uniform neighborhood after restricting the previous solutions. In fact the double curl of each paired product in the symmetric sum is a polarized sum of Cartesian Hessian determinants of the components of \(Z_i,Z_{j-i}\). This is the same explicit identity used in (1), so there is no hidden third spatial derivative. Passing between the plane and material chart uses \(H>0\) and at most two derivatives of the chart. For horizontal reconstruction \(E\) and its first derivatives retain transverse analyticity, including the \(x\)-derivatives required in \(V_{xx}\), since all second derivatives of all previous fields have those bounds. Thus the induction retains continuous second spatial derivatives on the closed longitudinal interval. For (5) take the lifted cylinder small enough to lie in the preceding analytic domain, zero end Dirichlet data and a linear combination of the two controls from (4) on *this cylinder* to cancel both slopes of the forced solution. Each \(w_j\) has all six marked height jets zero. Recover \(V_j\) by the global horizontal integrations. Only finitely many restrictions in \(s\) were made, and each had positive width uniform in \(x\).

On a closed smaller material strip \({\cal B}_m\) the coefficient identities (5) give
\[
 \big\|g^{-1/2}(X_\lambda^*e-g)g^{-1/2}\big\|_{C^0({\cal B}_m)}
     \le C_m|\lambda|^{m+1}.                                               \tag{6}
\]
The tensor components before multiplication by \(g^{-1/2}\) also have a uniform \(C^1\) remainder: (5) holds as an identity of functions, and every position field is \(C^2\). This estimate follows by finite polynomial multiplication. We do not claim bounds on \(C_m\) as \(m\to\infty\). The strip field is embedded for small \(\lambda\): the horizontal projection at \(\lambda=0\) is a \(C^1\) embedding of the compact rectangle with uniformly nonsingular derivative, and the same local inverse and separated-pair argument used for the initial base chart applies to the \(C^1\)-close positions. This argument concerns the strip as a surface with boundary. It does not assign a whole-shell reach.

## The two physical frames, one actual sign of yaw, and the horizontal cost

On the equator use \(\sigma\) with \(d\sigma=H(x,Y)dx=dx+Y\,d\beta\). Measure the proper orthonormal frame of \(X_\lambda\) by normalizing its actual \(x\) derivative, Gram–Schmidt orthogonalizing its actual \(y\) derivative against the former and normalizing, then taking the cross product. At both real end marks the tangent plane is horizontal for every \(\lambda\) and the physical height is exactly \(z_e\), since all six vertical jets of every coefficient are zero. Apply one planar rigid motion, smoothly in \(\lambda\), to fix the left marked point and its whole frame exactly. This postcomposition preserves every strain and height and leaves the right tangent plane horizontal. We now find the right *actual* yaw about \(e_Z\).

Here are the kinematics through order two; they also explain why the two-dimensional inverse does not inadvertently pick a zero shooting direction. On the initial equator \(U=U_0,\ T=T_0,\ N=e_Z\), with \(U_{0,\sigma}=-d_0T_0,\ T_{0,\sigma}=d_0U_0,\ d_0=b/H\). Lift these planar vectors to three-space. For the first variation the explicit axis value of homogeneous (1) gives
\[
 (w_{1,x}/H)_x=-b\,w_{1,y}.
\]
Indeed \(A(x,Y)=k_e/H\) and \((\zeta'w_{1,y})_y=k_e w_{1,y}\) there. The first vertical components of the unit tangents are \(\delta U_z=w_{1,x}/H,\ \delta T_z=w_{1,y}\). Thus \((\delta U_z)_{,\sigma}=-d_0\delta T_z\). The first variation of the normal curvature in the equatorial direction is zero. Furthermore the intrinsic spin of this frame about \(N\), measured per original \(d\sigma\), is the original \(-d_0\) through order two. In detail, the tangential components of \(F_{ij}\) are contractions of the Christoffel symbols of the *actual* metric with \(F_i\); applying Gram–Schmidt only uses the metric, its first derivatives and the fixed parametrization of the path. These quantities agree through order two by (5), including their spatial first derivatives. This argument needs no twice spatially differentiated metric of the new fields. The length of the actual \(x\)-tangent per \(d\sigma\) is \(1+O(\lambda^{m+1})\).

For completeness write the orthonormal triad as \(S E_0\), \(E_0=(U_0,T_0,N_0)\), \(S(\sigma_L)=1\). Subtracting the reference spin gives the spatial relative equation
\[
 S'=S[\lambda f(\sigma)U_0+\lambda^2 v_2(\sigma)+O(\lambda^3)]_\times,
 \qquad v_2\cdot e_Z=0 .
\]
The first normal acceleration just computed eliminates the first term along \(T_0\); \(f\) is the first normal component of the derivative of the second tangent after subtracting its original connection. All coefficients are continuous in material position and smooth in \(\lambda\). The horizontal second-order vector \(v_2\) includes the unknown order-two normal curvatures. Neither component contributes to the vertical second-order part of the ordered rotation. Put \(r_1=\int fU_0\,d\sigma\), \(h=r_1\cdot T_0=-w_{1,x}/H\). At the right and left ends the first frame tends through horizontal frames, so the two vertical tangent variations vanish; the possible first-order rotation vector \(r_1\), being horizontal, vanishes at both ends. Also \(\int h\,d\sigma=0\) by the two physical height conditions. On the two straight portions \(h=0\). On the open bend \(h_\beta=r_1\cdot U_0\) is bounded up to its endpoints; this follows from \(dr_1\parallel U_0\) directly, including if \(b\) vanishes to high order on approach to an endpoint. In particular \(h\in H^1_0(0,B)\), and \(h\not\equiv0\) by the homogeneous-field argument above.

For the quadratic logarithmic rotation the vertical term is \(\frac12\int(r_1\times dr_1)_Z\). Using \(r_1=h_\beta U_0+hT_0\), \(dr_1=(h_{\beta\beta}+h)U_0\,d\beta\), it is
\[
 -\tfrac12h h_\beta+A(\beta),\qquad
 A(\beta)=\tfrac12\int_0^\beta(h_\theta^2-h^2)\,d\theta .
\]
The integrations by parts are valid first on the strict bend and then by limits, since \(h,h_\beta\) are bounded at its ends and \(dr_1\) has finite variation. On the straight segments \(h=0\) and the yaw stays constant. At the right end \(c=A(B)>0\) by \(B<\pi\), the Dirichlet Poincaré inequality and nonzero \(h\). Expanding the first tangent also contributes \(r_1\times(r_1\times U_0)/2\) at order two, giving the full horizontal order-two displacement
\[
              \int_{\sigma_L}^{\sigma_R}(A T_0-\tfrac12 h^2 U_0)\,d\sigma . \tag{7}
\]
Thus the right proper yaw relative to its original frame is a smooth scalar \(\Theta(\lambda)=c\lambda^2+O(\lambda^3)\), as measured on a continuous angle branch.

The true R966 target at the right has yaw \(B-\arcsin(.8(1-\rho^2))=\frac43\rho^2+O(\rho^4)\). Set \(\lambda=\rho d(\rho)\) and divide the yaw difference by \(\rho^2\), using its Taylor integral at zero. The resulting smooth function at zero is \(cd^2-4/3\), with nonzero derivative at its positive root. The real implicit function theorem gives a smooth \(d\) on a positive interval, and the right normalized frame is exactly the requested *complete* frame there because the plane is horizontal. With the left planar gauge this gives both proper frames, both heights and the entire left position. It also preserves (6) with \(\rho\) in place of \(\lambda\). The unnormalized material tangent lengths and their dot products have the accuracy in (6). The path composed with the prescribed \(\rho=\sqrt{.60S_5(t)}\) starts strongly continuously in the spatial \(C^2\) topology.

For clarity about the remaining two horizontal coordinates, (7) after scaling has precisely the hypotheses of R972 equations (3)–(4). The calculation is included here. Normalize \(h\) by the factor \(d(0)\) so \(A(B)=4/3\); let \(q_0=\tan\beta,\ U_*=(\cos(B/2),-\sin(B/2),0)\) and \(I(\beta)=\int_{x(\beta)}^{.40}T_0\,dx\) on the monotone bend. Relative to the entire right rigid-block position, the difference coefficient following from (7) is
\[
 \Delta=\int_0^B(A'-q_0')I\,d\beta+
     Y\int_0^B A' U_0\,d\beta-\tfrac12\int h^2U_0\,d\sigma .
\]
Indeed the lower directrix has horizontal coefficient \(\int q_0T_0\,dx\) and its right equator offset has coefficient \(-Yq_0(B)U_R\). Integrate \((q_0U_0)'=q_0'U_0-q_0T_0\), and use \(d\sigma=dx+Yd\beta\). Poincaré gives \(\int h^2<.255,\ \int(A')_-<.1275\) and \(\|h\|_\infty^2\le(B/4)\int h_\beta^2<.679\). For the last estimate use the kernel \({\bf1}_{[0,\beta]}-\beta/B\) for recovering \(h\) from its derivative. The original R966 clock has \(\operatorname{osc}(I\cdot U_*)<.036\): \(T_0\cdot U_*=\sin(\beta-B/2)\) changes sign once, its absolute value is \(<.448\), and either portion of the .14-wide clock cut at \(B/2\) has length \(<.080\) from its linear-middle length and its total .0014 easing width. Substitution yields
\[
 \Delta\cdot U_*\ge .123[(4/3)\sqrt{.8}-.1275(1-\sqrt{.8})]
             -.036(4/3+.1275)-\tfrac12[.123(.255)+.14(.679)]>.028 .
\]
Any second Taylor coefficient of \(d(\rho)\) multiplies only first-order horizontal displacement, which is zero. Therefore the exact shot still leaves a marked horizontal correction \( (\Delta\cdot U_*)\rho^2+O(\rho^3)\). Its sign persists at small positive parameter.

This construction supplies all three finite metric jets on the whole indicated two-dimensional domain with one fixed \(g\); the true relative error can in particular be made smaller than any fixed positive tolerance on that *domain* by shortening the parameter interval. It neither equates the two returned coordinates to a rigid right cap nor fits the open longitudinal edge curves to the rest of the R966 surface. The entire closed material, full-stroke metric error, grip, reach and macroscopic displacement in a common solution remain to be established.
