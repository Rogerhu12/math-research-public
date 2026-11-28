# R799. Exact continuation of the R796 spindle cap into the softened roll

Let \(g\) be the first fundamental form of the entire initial R796 surface. The cap in this result is the left cap. There is a single positive width of the adjoining **turning** roll on which its entire circular Cauchy datum extends isometrically for all the R796 stretches and phases. An explicit conservative common material width for isometric continuation is \(10^{-19}\). At every nontrivial stretch an exact continuation must change the world \(Z\) on every such width. We locate the first necessary transverse change on the last softened piece. We also compute the metric defect of the original reference on the whole left end.

## Material coordinates and exact cap data

Work in the rigid frame of the left head, retaining its actual outward axial coordinate. Its placement in world space preserves the \(Z\) component. Write \(e\in\mathbb R/(2\pi R\mathbb Z)\), \(\theta=e/R\), \(R=.43\), \(A=10\), \(a=.105\), \(m=.001\) and \(l=a\pi/2+m\). On \(0\le b\le l\) let
\[
 p'=\cos\beta,\qquad d'=\sin\beta,\qquad p(0)=d(0)=0,
 \quad r=R-d,\quad (x,z)=r(\cos\theta,\sin\theta).
\]
Here \(\beta\) is the actual R791 softened quarter turn. The added R796 collar continues to \(b=l+.006\) with \(p=p_*=p(l)\) and \(d=d(l)+b-l\). It joins the filled cap at \(r=R-d(l)-.006\). The outer radius of the cap together with this collar is \(r_*=R-d(l)>.263\), since \(d(l)\le l<.167\). The initial graph on the roll in the local frame is
\[
 (x,p(b)+h(r),z),\qquad h(r)=\sqrt{A^2-r^2}-\sqrt{A^2-R^2}.
\]

Fix \(1\le\Lambda\le12\) and let \(\lambda=1+(\Lambda-1)\sin^2 t\). Put \(C=A-\sqrt{A^2-R^2}\), \(\sigma=(1-z^2/A^2)^{1/2}\), and \(v=\arcsin(x/(A\sigma))\). The three functions used by the exact continuum formula are
\[
 X=A\lambda\sigma\sin(v/\lambda),\quad
 Y=C-A\lambda(1-\sigma\cos(v/\lambda)),\quad
 W(z)=\int_0^z\sqrt{\frac{1-\lambda^2s^2/A^2}{1-s^2/A^2}}\,ds .
\]
The denominator and numerator are strictly positive for the full parameter range on the disk \(r\le R\). The first R796 interpolation factor equals one on the left end because \(p\ge0\). Also \(\cos(v/\lambda)\ge\cos v\), so \(Y\ge C-\lambda(A-\sqrt{A^2-r^2})\ge-11C>-.103\). This implies \(p+Y>-.15\) and the second interpolation factor also equals one. Thus the bare end is exactly \((X,p+Y,W)\). At \(\lambda=1\), \(X=x,\ Y=h,\ W=z\).

Set \(u=\arcsin(z/A)\). The image \((X,Y,W)\) is a surface of revolution of radius \(A\lambda\cos u\), azimuth \(v/\lambda\), meridional arclength coordinate \(Au\), and axial derivative \(dW/du=A\sqrt{1-\lambda^2\sin^2u}\). Its metric is \(A^2(du^2+\cos^2u\,dv^2)\), exactly the metric of \((x,h,z)\). This proves isometry on the whole disk and the full .006 collar at every phase. For a common normal sign the absolute principal curvatures there are
\[
 \frac{\sqrt{1-\lambda^2\sin^2u}}{A\lambda\cos u},
 \qquad
 \frac{\lambda\cos u}{A\sqrt{1-\lambda^2\sin^2u}} .
\]
They have the same sign. The square root exceeds .856 because \(12R/A=.516\). Both principal magnitudes exceed .0071. In particular, on the circle \(r=r_*\), \(g_{ee}=(r_*/R)^2>.37\) and \(|\mathrm{II}_{ee}|>.0026\), uniformly in \(e,\lambda\).

## Periodic Cauchy continuation on a common positive width

Use \(y=l-b\) toward the real roll. The last piece at \(0\le y<m\) extends analytically across zero by its own polynomial clock. Its analytic extension supplies the coefficients on this side. With \(S_5(s)=10s^3-15s^4+6s^5\), the terminal angle obeys
\[
 \pi/2-\beta(l-y)=a^{-1}\int_0^y S_5(w/m)\,dw
 =\frac{y^4}{a}\left(\frac{5}{2m^3}-\frac{3y}{m^4}+\frac{y^2}{m^5}\right).
\]
In particular \(p'=0,d'=1,p''=d''=0\) at the join, and \(p'(l-y)>0\) for sufficiently small \(y>0\). The original graph and its collar have equal position, first and second derivatives there. Their induced metric and its first derivatives agree at the join. The limiting Gauss curvature from the roll equals the cap curvature \(1/A^2\) by the Gauss equation for the initial immersion, whose second jets agree. Computing \(K\) on the interior uses the actual analytic roll metric \(g\).

Orient the cap by the continuous unit normal of its \((e,y)\) frame. Let \(L,M,N\) denote the signed second form in that coordinate order, and use index \(1=e,\ 2=y\). On the circle prescribe the cap's signed \(L\) and \(M\), its full position, and both actual first derivatives. The equal boundary metrics identify these first derivatives with an adapted initial frame. The noncharacteristic bound permits the analytic system
\[
 N=\frac{M^2+K\det g}{L},\quad
 L_y=M_e+\Gamma^p_{12}h_{p1}-\Gamma^p_{11}h_{p2},\quad
 M_y=N_e+\Gamma^p_{22}h_{1p}-\Gamma^p_{12}h_{p2},
 \qquad (h_{11},h_{12},h_{22})=(L,M,N).
\]
Repeated \(p\) is summed over \(1,2\). Cauchy–Kowalevski gives the analytic local solution. In the second evolution equation differentiate the displayed algebraic formula for \(N\) in \(e\), which leaves an analytic right-hand side in the unknowns and their first \(e\)-derivatives. The same normal makes the resulting \(N\) on the join equal to the cap's \(N\) because the boundary \(K,\det g\) agree. Reversing the normal changes the signs of all three second-form coefficients together.

For uniformity, all the analytic functions on the last roll piece and all the cap data admit local complex extensions near each real pair \((e,\lambda)\). The square-root arguments, metric determinant and \(L\) stay away from zero on smaller neighborhoods. Apply the analytic theorem with \(\lambda\) as an additional tangential parameter with no parameter derivative on the right. Shrink the tangential neighborhoods so that each carries an interval of \(y\) of positive uniform width. Compactness of the real boundary circle times \([1,12]\) supplies a finite subcover. Uniqueness of analytic germs on overlaps glues the solutions, after shrinking the common width if needed. Translation by \(2\pi R\) preserves these data and coefficients, hence the solution on the lifted strip is periodic. The phase and maximum stretch occur through \(\lambda\) and the already prescribed head motion.

For the immersion itself, integrate the Gauss–Weingarten equations on the simply connected lifted strip, starting from one actual cap point and its frame. Gauss and Codazzi give compatibility. The restriction to \(y=0\) satisfies the same linear frame equations and position equations as the entire given cap rim. Uniqueness along this line gives precisely its cap frame and position all the way around. After one period the frame, orientation and point are exactly the original ones. Thus the rigid motion relating the integrated immersion to its translate fixes the frame and point, and is the identity. This proves descent to the annulus, including translational closure. Equivalently one may integrate in \(y\) from each prescribed periodic frame and use compatibility in \(e\). At the join the tangential parts of all second derivatives are the common Christoffel symbols times the matching first derivatives. Their normal parts are the common \(L,M,N\). All six position jets match, so adjoining the cap and collar gives a \(C^2\) immersion with this exact fixed \(g\). At \(\lambda=1\) analytic uniqueness recovers the original roll after its prescribed rigid placement. This argument gives an annular extension and analytic uniqueness for these Cauchy data within the analytic class.

The cap and the added exact annulus are embedded after a further common reduction of width. On the original cap and its collar the map to the \(XZ\)-plane is injective, since \(W'(z)>0\) and \(X_x=\cos(v/\lambda)/\cos v>0\). Its Jacobian determinant has a positive uniform lower bound on the compact disk and parameter interval. The projection of the continuation is locally injective at every join point by the inverse function theorem with parameter. If there were collisions for a sequence of widths decreasing to zero, a subsequence of the two preimages and parameter values would converge on the original closed disk. The two limits have the same \(XZ\) image and consequently agree. A common inverse-function neighborhood at that limit contradicts the distinct preimages. This applies also when one preimage lies in the original disk interior.

There is a closed \(C^2\) candidate with this exact subregion. Denote the continued and bare end maps by \(F_c,F_b\) in the same left-head frame. For \(0<d\) below the uniform width, use \(F_b+\chi(y/d)(F_c-F_b)\) on \(0\le y\le d\), with a smooth cutoff equal to one up to \(1/3\) and zero from \(2/3\) onward. Use the given cap for \(y\le0\) and the actual R796 field elsewhere. Both end maps have the same two jets at \(y=0\). One-sided analyticity and compactness give bounds \(O(d^{3-j})\) for spatial derivatives of their difference of order \(j\le2\) on the strip. The cutoff's derivatives then give an \(O(d)\) uniform \(C^2\) perturbation. The closed candidate realizes \(g\) on the disk and on \(0\le y\le d/3\) for all phases; the intervening cutoff strip carries its own metric cost. Its other pieces and the phase-zero surface are the given ones. Any passage of a quantitative global inequality to this modification requires a strict uniform margin for the original closed reference and stability of that inequality in the topology used.

## A common explicit width from a power-series majorant

The following direct estimate uses the polynomial final clock and the exact disk data. It gives the real material length \(0\le y\le10^{-19}\) for the periodic isometric immersion. It gives no practical quadrature accuracy at that scale.

Use \((\theta,y)\) with \(\theta\) of period \(2\pi\), and in this section use \(L=\mathrm{II}_{\theta\theta},M=\mathrm{II}_{\theta y},N=\mathrm{II}_{yy}\). Put \(H=p+h(r)\), \(E=r_y^2+H_y^2\). The target metric is \(r^2d\theta^2+E\,dy^2\). Directly from the real initial surface of revolution and then analytic extension,
\[
 Q=K\det g=\frac{r H_y(r_yH_{yy}-H_y r_{yy})}{E}.
\]
The evolution reduces to
\[
 N=(M^2+Q)/L,\quad
 L_y=M_\theta+(r_y/r)L+(rr_y/E)N,\qquad
 M_y=-(N/L)L_\theta+(2M/L)M_\theta+
       (E_y/(2E)-r_y/r)M .
\]
In particular \(Q_\theta=0\).

All bounds in the next two paragraphs are absolute values on complex disks or strips. For \(|y|\le10^{-5}\), the displayed terminal polynomial gives \(|\pi/2-\beta|<10^{-8}\), \(|\partial_y(\pi/2-\beta)|<.00011\) by \(|y/m|\le.01\). Since \(r_y=\cos(\pi/2-\beta)\) and \(p_y=-\sin(\pi/2-\beta)\),
\[
 |r-r_*|<.00002,\quad |r_y-1|<10^{-15},\quad
 |r_{yy}|<2\cdot10^{-12},\quad |p_y|<2\cdot10^{-8},\quad
 |p_{yy}|<.0002 .
\]
Here \(|r|>.262\), \(|r|<.431\), and \(|\sqrt{A^2-r^2}|>9.98\). Differentiating \(h\) gives \(|h'|<.044,\ |h''|<.102\). Hence \(|H_y|<.045,\ |H_{yy}|<.105,\ |E-1|<.003,\ |E_y|<.011,\ |Q|<1\). These bounds also give \(|r_y/r|<4,\ |rr_y/E|<.5,\ |E_y/(2E)|<.01\).

For the rim data \(L_0,M_0\), let \(|\operatorname{Im}\theta|\le .1\) and keep \(\lambda\) real in its full compact interval. At \(r=r_*\), \(|x|,|z|<.435,\ .998<|\sigma|<1.002\), and \(.85<|\sqrt{1-\lambda^2z^2/A^2}|<1.14\). The analytic determinations are those of the real slice. The absolute principal factors \(k_m=\lambda\sigma/(A\sqrt{1-\lambda^2 z^2/A^2})\), \(k_p=\sqrt{1-\lambda^2z^2/A^2}/(A\lambda\sigma)\) are bounded in modulus by \(1.5,.12\). For \(B_*=\sqrt{A^2-r_*^2}\),
\[
 u_\theta=x/(A\sigma),\quad v_\theta=-B_*z/(A^2-z^2),\quad
 u_y=\sin\theta/(A\sigma),\quad v_y=\cos\theta/(B_*\sigma^2)
\]
at \(y=0\), since \(r_y=1\). The first two derivatives have modulus less than .045, and the next two less than .103. The second form is, up to one common sign, \(k_m A^2du^2+k_p A^2\sigma^2dv^2\). Thus \(|L_0|,|M_0|<2\) on this strip. Cauchy's estimate on disks of radius .04 bounds both angular derivatives by 50 when \(|\operatorname{Im}\theta|<.05\). On the real rim, \(|L_0|>.0071(.263)^2>.00049\).

Center at any real \(\theta_0\), set \(\rho=10^{-6}\), \(\epsilon=10^{-4}\), and write \(x_1=(\theta-\theta_0)/\rho,\ z_1=y/\rho,\ (L,M)=(L_0,M_0)+\epsilon(v_1,v_2)\). On the unit polydisk in these four variables,
\[
 |L|>.00049-50\rho-\epsilon>.00033,\qquad |L|,|M|<2.001 .
\]
The unscaled two-by-two coefficient matrix in front of \(\partial_\theta(L,M)\) has entries bounded by \(5\cdot10^7\), because \(|M^2+Q|<5.01\). The two unscaled lower-order terms have modulus less than \(10^4\). In the scaled system the derivative matrix is unchanged. The new lower-order terms include \(\rho/\epsilon\) times the old matrix applied to \((L'_0,M'_0)\) and the old lower-order vector. Every analytic coefficient in the scaled equations is consequently bounded by \(M_b=10^{10}\).

Each of their Taylor series at zero is coefficientwise majorized in absolute value by \(M_b/(1-x_1-z_1-v_1-v_2)\) by the polydisk Cauchy estimate and the multinomial expansion. The two zero-initial unknown series are in turn majorized by the nonnegative scalar series \(v\) satisfying
\[
 v_{z_1}=\frac{M_b(1+2v_{x_1})}{1-x_1-z_1-2v},
 \qquad v(x_1,0)=0 .
\]
This follows by recursion in \(z_1\), with the two first angular derivatives accounted for on the right. Its analytic solution is given implicitly by
\[
 v=-M_b\log\left(1-\frac{z_1}{1-x_1-2v}\right).
\]
In fact \(x_1+2v\) is constant along characteristics; one can also differentiate the implicit equation to verify the power series. On \(|x_1|\le1/4,\ |z_1|\le1/(100M_b),\ |v|\le1/8\), the logarithm has its convergent branch at one. The right-hand side has modulus less than .021 and derivative in \(v\) of modulus less than .083, by \(|1-x_1-2v|\ge1/2\). Iteration from zero gives an analytic limit with nonnegative Taylor coefficients. The majorization thus gives a common \(y\) radius at least \(\rho/(100M_b)=10^{-18}\) at every real center. The closed interval through \(10^{-19}\) is strictly inside. The cap data and the scaled coefficients are holomorphic in \(\lambda\) near every real value in \([1,12]\). For the parameter-dependent assertion take the closures of the angular and scaled increment disks used for their bounds. All square-root denominators and \(L\) have strict lower bounds there. The unscaled derivative entries are below \(5\cdot10^7\) and the scaled lower-order entries are below \((\rho/\epsilon)(2\cdot 5\cdot10^7\cdot50+10^4)<6\cdot10^7\). By continuity a small complex neighborhood of each real parameter therefore retains the same common \(M_b=10^{10}\), all real angular centers being compact modulo one period. A finite parameter subcover suffices. The recursion coefficients are holomorphic in this parameter and converge normally by the same nonnegative majorant on the strict interior, including the stated closed real width. Thus the periodic second forms and the reconstructed frames and positions depend analytically on \(\lambda\) there and in particular strongly continuously in spatial \(C^2\) through the given phases. Uniqueness, periodic reconstruction of the actual cap frame and two-jet gluing work as above. Additional reductions in the qualitative embedded-subpatch and closed-cutoff conclusions can be made independently.

## A prescribed Cartesian height cannot continue through the turning roll

In a neighborhood on the roll, \(r\) is a regular material coordinate because \(d'(l)=1\). Use coordinates \((x,z)\) and put \(H(r)=p(b(r))+h(r)\). For the fixed graph metric \(g=I+dH\otimes dH\), let \(D=1+H_x^2+H_z^2=\det g\). Then \(\Gamma^k_{ij}=H_{ij}H_k/D\) and \(K=\det(H_{ij})/D^2\).

For any \(C^2\) isometric immersion with world height \(f\), its second covariant derivative is \(\nabla^2_g f=(\nu\cdot e_Z)\mathrm{II}\). Consequently
\[
 {\cal D}_g(f)=\det(\nabla_g^2f)-K\det g\,(1-|\nabla_g f|^2)=0 .
\]
This identity does not impose any ansatz on the other two spatial components. For \(f=W(z)\), write \(w=W'\). In the \((x,z)\) chart a direct two-by-two expansion gives
\[
 D{\cal D}_g(W)=(w^2-1)\det(H_{ij})-ww'H_zH_{xx}.
\]
For \(\lambda>1\), \(z\ne0\),
\[
 \frac{w^2-1}{ww'z}=1-\frac{z^2}{A^2},\qquad
 k=H'(r)/r,\quad H_z=kz,\quad
 H_{xx}=k+(r^2-z^2)k'/r,\quad \det(H_{ij})=k(k+rk').
\]
Substitution yields the exact factorization
\[
 D{\cal D}_g(W)=\frac{ww'z^3k}{A^2r}\big[(A^2-r^2)k'-rk\big].
\]
At the join \(k=-1/\sqrt{A^2-r_*^2}\ne0\), hence it stays nonzero on an annular neighborhood. At any small positive width on which the world height equaled \(W\), the identity for angles with \(z\ne0\) would force \((A^2-r^2)k'=rk\). All solutions have \(H=C_0+C_1\sqrt{A^2-r^2}\), and the collar value and first derivative force \(H=p_*+h\). But \(p(l-y)<p_*\) for \(y>0\) small. This contradiction excludes every full positive turning width, even allowing arbitrary other Cartesian components. It also excludes any single function \(f=V(z)\) chosen anew: the entire boundary circle already fixes \(V=W\) for \(|z|\le r_*\), and in every sufficiently close circle there are open arcs with \(0<|z|<r_*\).

## The first forced change of the analytic height

Here the fifth order depends on the last actual clock. Set \(s=r-r_*\) and \(\gamma=5/(2am^3)>0\). The angle formula above gives \(s=y+O(y^9)\) and
\[
 p=p_*-\gamma s^5/5+O(s^6),\qquad
 k=-1/\sqrt{A^2-r^2}-(\gamma/r_*)s^4+O(s^5).
\]
These are one-sided analytic expansions. Thus the square bracket in the preceding factorization is
\[
 -4\gamma(A^2-r_*^2)s^3/r_*+O(s^4).
\]
Fix a rim angle with \(z_*=r_*\sin\theta\ne0\) and \(\lambda>1\). At that angle \(w w' z_*^3 k_*\ne0\). Write \({\cal D}_{r,\theta}\) for the same determinant expression in polar material coordinates. It equals \(r^2{\cal D}_{x,z}\). The coefficient \(B(\theta)\) of \(s^3\) in \({\cal D}_{r,\theta}(W)\) is therefore nonzero, explicitly the product of
\[
 \frac{r_*^2 w_* w'_* z_*^3 k_*}{D_* A^2r_*}
 \quad\hbox{and}\quad -\frac{4\gamma(A^2-r_*^2)}{r_*}.
\]
At the rim \(T=(\nabla_g^2 W)_{\theta\theta}\ne0\). Indeed it equals \((\nu\cdot e_Z)\mathrm{II}_{\theta\theta}\); the latter signed normal-curvature factor is uniformly definite and the surface-of-revolution normal has axial component of absolute value \(\lambda|\sin u|=\lambda|z_*|/A\).

Let \(f\) be the analytic height on the continued strip and expand \(f-W\) in \(s\). Its constant and linear coefficients vanish by Cauchy matching. On any arc with \(z_*\ne0\), if the coefficients of orders below \(n\) vanish, the term \(a_n(\theta)s^n\), \(n\ge2\), changes \({\cal D}_{r,\theta}\) at order \(s^{n-2}\) by \(n(n-1)T a_n\). In fact the radial-radial Hessian is the only second derivative reaching this order; first derivatives and derivatives involving \(\theta\) have at least one additional power. Products between two perturbation terms in the determinant are higher order as well. The coefficients at \(n=2,3,4\) vanish successively. At \(n=5\), \(a_5=-B/(20T)\ne0\). Thus at every such angle the exact height agrees with \(W\) through fourth transverse order and has a compulsory, nonzero fifth-order departure. The factorization remains valid on the equatorial generators \(z=0\); this particular nonvanishing conclusion uses \(z_*\ne0\).

## A computable full-circle vector correction and higher transverse coefficients

Let \(S_\lambda(r,\theta)=(X,p_*+Y,W)\) be the analytic continuation of the spindle disk formula in the material radius without the axial advance. Let \(S_0=(x,p_*+h,z)\) denote the unsheared sphere in this paragraph. The exact end to be reconstructed has fixed metric induced by \(S_0+(p-p_*)E_Y\), where \(E_Y\) is the constant local axial unit vector. Write \(\nu_\lambda,\nu_0\) for oriented normals of \(S_\lambda,S_0\) and \(C_\lambda,C_0\) for their respective signed \(\theta\theta\) second-form entries at \(r_*\). The ratio used below has a nonzero denominator around the whole latitude. Define there the vector
\[
 U_\lambda(\theta)=
 \frac{h'(r_*)}{1+h'(r_*)^2}\,\partial_r S_\lambda+
 (E_Y\cdot\nu_0)\frac{C_0}{C_\lambda}\,\nu_\lambda .
\]
In this combination flipping either of the normal conventions has no effect. The vector formula holds on the equatorial generators as well. In the common head frame the exact continuation satisfies
\[
 F_c(r,\theta)=S_\lambda(r,\theta)
                    +(p(b(r))-p_*)U_\lambda(\theta)+O(s^6).
\]
The remainder here is analytic on the turning side and uniform on the compact parameter set on a sufficiently small common neighborhood.

To verify this without a scalar height division, consider adding \(s^n V(\theta)\), \(n\ge2\), to an expansion whose lower coefficients have already been fixed. The \(rr,r\theta\) coefficients of its induced metric change at order \(s^{n-1}\) by \(2n\langle V,S_{\lambda,r}\rangle,\ n\langle V,S_{\lambda,\theta}\rangle\). Its extrinsic Gauss curvature changes at order \(s^{n-2}\) by
\[
 \frac{n(n-1)C_\lambda}{\det g_*}\langle V,\nu_\lambda\rangle .
\]
Indeed only the \(rr\) second derivative changes at that lowest order. The changes of unit normal, first form and mixed derivative start at order \(s^{n-1}\) or later. These statements include \(n=2\), for which the determinant of the second form is linear in its \(rr\) entry with the remaining seam data held fixed. Thus the two metric coefficients and Gauss curvature determine all three components of the coefficient. For \(n=2,3,4\) the differences relative to \(S_\lambda\) are zero since the fixed initial graph differs from its sphere by \(O(s^5)\). At \(n=5\) its coefficient is that of \(-\gamma E_Y s^5/5\). Equating the three displayed changes between the fixed initial graph and the sought continuation gives \(\langle U_\lambda,S_{\lambda,r}\rangle=h'(r_*)\), \(\langle U_\lambda,S_{\lambda,\theta}\rangle=0\), and \(C_\lambda\langle U_\lambda,\nu_\lambda\rangle=C_0(E_Y\cdot\nu_0)\). Here the common sphere metric in \((r,\theta)\) is diagonal with entries \(1+h'^2,r^2\), proving the formula. At unit stretch \(U_\lambda=E_Y\).

More generally these same three scalar operations recover each next transverse Taylor vector from the previously recovered vectors, their angular derivatives and the actual prescribed metric and Gauss curvature. At each finite order form the defects of the truncated immersion and impose their \(rr,r\theta\) coefficients at order \(n-1\) and curvature coefficient at order \(n-2\). The two nonparallel tangent vectors and the nonzero \(C_\lambda\) give an invertible three-by-three local reconstruction everywhere on the rim. Its consistency with the other metric and Codazzi coefficients follows from existence of the analytic periodic solution proved above. This recurrence alone gives no numerical radius for the convergent chart.

In particular there is an explicit first corrected trial independent of the unknown width: add \((p-p_*)\chi(U_\lambda-E_Y)\) to the bare reference on the turning side, with \(\chi=1\) near \(r_*\) and a two-jet-flat cutoff inside the last real roll piece, and leave the cap untouched. Its position matches the exact continuation to \(O(s^6)\), and its \(rr,r\theta,\theta\theta\) metric defects near the rim are respectively \(O(s^5),O(s^5),O(s^6)\). The differentiated remainder estimates follow from the one-sided analytic expansion on the region where the cutoff equals one. All coefficients here refer to the continuum target. The finite trial itself continues to carry nonzero higher-order and transition-strip costs.

## No continuous ambient rigid symmetry of the adjoining exact annulus

The metric itself distinguishes the real latitude on the turning side. For the initial radial graph its Gauss curvature is
\[
 K(r)=\frac{H'H''}{r(1+H'^2)^2}
 =\frac1{A^2}
   -\frac{4\gamma h'(r_*)}{r_*(1+h'(r_*)^2)^2}s^3+O(s^4).
\]
Since \(h'(r_*)<0\), one-sided analyticity gives \(K'(r)>0\) on some full annulus \(0<s<d\). Suppose an ambient Euclidean Killing field were tangent throughout such a periodic isometric annulus continued from this cap at \(\lambda>1\). Its restriction is an intrinsic Killing field. Preservation of \(K\) forces its radial component to vanish, so it is \(q(r,\theta)\partial_\theta\). In the material metric \((1+H'^2)dr^2+r^2d\theta^2\), the \(\theta\theta\) and \(r\theta\) Killing equations force \(q_\theta=q_r=0\). If \(q=0\), the ambient field vanishes on an immersed two-dimensional patch and is identically zero. Otherwise its orbits traverse each complete latitude in a period \(2\pi/|q|\). A Euclidean translation and a screw motion with nonzero pitch cannot have a nonconstant periodic orbit. A pure rotation has each orbit in a plane orthogonal to its fixed axis. By continuity the same generator traverses the prescribed rim as one such orbit.

Four points of that rim exclude this possibility. In the rigid head frame their coordinates are
\[
 (\pm X_*,p_*+Y_1,0),\qquad (0,p_*+Y_2,\pm W_*),
 \qquad X_*=A\lambda\sin(u_*/\lambda),\quad W_*=W(r_*),
\]
where \(u_*=\arcsin(r_*/A)\) and \(\Delta=Y_1-Y_2=A\lambda[\cos(u_*/\lambda)-\cos u_*]>0\). The pair differences span the \(X\) and \(Z\) directions, while their midpoints have different heights. Thus these four points are affinely independent. This excludes every nonzero continuous ambient rigid symmetry tangent on the full annulus, independently of the chosen spatial components or axis.

There is a quantitative statement at \(\lambda=12\). If an affine plane with unit normal \(n\) is within distance \(\eta\) of each of the four points, their pair differences and pair means give
\[
 |n_X|\le\eta/X_*,\qquad |n_Z|\le\eta/W_*,\qquad
 |n_Y|\le2\eta/\Delta .
\]
Concavity of sine gives \(X_*\ge r_*>.263\), while \(W_*>.856r_*>.225\). Here \(u_*>.0263,\ u_*<.044\); the elementary sine bound used below gives \(\Delta\ge120(.9996)(143/144)(.0263)^2/2>.041\). Thus every affine plane has supremum distance from the true rim greater than
\[
 (1/.263^2+1/.225^2+4/.041^2)^{-1/2}>.020 .
\]
This is a separation from planarity for the prescribed rim and therefore also for the boundary of every exact solution with its given Cauchy data.

## Whole-end defect of the bare reference

The exact disk identity for \((X,Y,W)\) holds for all \(r\le R\) independently of \(p\). Adding the axial translation \(p(b)\) to the deformed disk coordinates and the original disk coordinates gives on the entire left end
\[
 g_{\rm bare}-g=dp\otimes d(Y-h)+d(Y-h)\otimes dp .
\]
In particular \(g_{ee}\) is exact everywhere, the mixed error is \(p'\partial_eY\), and the \(bb\) error is \(2p'\partial_b(Y-h)\). These are material Gram entries. At the circle endpoints \((x,z)=(r,0),(0,r)\) of the first quadrant, \(Y\) differs by \(A\lambda[\cos(u_r/\lambda)-\cos u_r]\) with \(u_r=\arcsin(r/A)\). Therefore at each such station with \(p'>0\), some true material angle has absolute mixed error at least
\[
 \frac{2p'A\lambda}{\pi R}\,[\cos(u_r/\lambda)-\cos u_r].
\]
At \(b=0\), \(r=R,\ p'=1,\ d'=0\), so the two initial material tangents in \(e,b\) are orthonormal and both diagonal errors vanish. For \(\lambda=12\), \(.043\le u_R<.044\). The cosine difference is \(2\sin(13u_R/24)\sin(11u_R/24)\), at least \(.9996(143/144)(.043)^2/2\) by \(\sin v\ge v(1-v^2/6)\). Multiplying by \(120/(\pi R/2)\) gives more than .16. At the angle supplied by the mean-value theorem the operator norm of the whitened Gram error thus exceeds .16. This lower bound concerns the initial end of the roll at stretch twelve in the bare reference. It supplies no bound against optimization over other physical fields.

R799 concerns an exact continuum continuation. A useful macroscopic continuation width, a numerical enclosure for the new height, the rest of the closed surface, and its all-pairs reach and rigid-quotient bounds remain open charges. The R796 source uses finite quadrature for the height primitive and roll values, and exposes analytic derivatives. The continuum statements do not assert exact floating-point equality. Run 59 retains its own fixed inputs, stage budgets and finite outputs.

Material sources are `scripts/resume_20261126/r796_spindle_cap_complete_lever.py` (Git blob `4e99c05604c5e4ea24d87ee1732f00318abb0ab0`), `scripts/resume_20261126/r791_prebent_lever_waist_two_jets.py` (Git blob `c2bd713970b9fd4aee9c37f6ce39b3a67019d10a`), and `scripts/resume_20261126/r767_negative_track_profile.py` (Git blob `b907e29524214c2ff6e952691225905b8de034b0`).
