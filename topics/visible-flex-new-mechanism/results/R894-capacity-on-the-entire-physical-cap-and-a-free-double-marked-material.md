# R894. Capacity of the entire physical cap and a free material with its two hard registrations

## 1. The real annulus and the measurable scalar

Take the whole upper R891 or R892 cap between the two actual hard circles, including the narrow thermal entrance when present. Let \(Y(v,\theta)\) be a positive immersion, \(h=dY^\top dY\), with orientation \(dv\wedge d\theta\). Use the actual entrance arclength mark and the true polar angle of the stationary disk at the other end. Their positive boundary speeds are \(R_i\) times the speed of the respective named angle. In charts \((u,\phi)\) on the two genuine collars assume the prescribed hard world jets through order two, with normal meridian speed \(m_i>0\), zero radial-angular scalar product and angle-independent metric and its first derivatives on each rim. These are the cylinder and planar disk jets of R891. For the classical chart use a uniform positive metric \(h\in C^{1,\gamma}\), \(0<\gamma<1\). The R891 finite supports, the R892 cutoff and the true top graph, in the regular rim coordinate, are smooth on their finitely many closed pieces and share the required two world jets. A positive finite chart with shared radial knot jets is interpreted through those common endpoint functions. A rounded evaluation with a separate floor is measured on its own terms.

Solve a single periodic Dirichlet problem with both boundary values constant:
\[
 A=\sqrt{\det h}\,h^{-1},\quad {\rm div}(A\nabla X)=0,\quad
 X(0,\theta)=0,\quad X(1,\theta)=1,\quad
 P=\int\nabla X^\top A\nabla X,\quad B=2\pi/P.
\]
Here and below the integrals with \(A\) use \(dv\,d\theta\). With one real inner anchor take
\[
 x=BX,\quad d y=B[-(A\nabla X)_\theta\,dv+(A\nabla X)_v\,d\theta],\qquad
 V=dX^\top h^{-1}dX .
\]
The outward flux on the outer boundary is \(P>0\) by integration by parts with \(X\). Increasing material angle gives the same period \(2\pi\) for \(dy\) on both circles. The divergence equation gives closedness. In local oriented isothermal coordinates \(X\) is harmonic. An interior zero of its gradient has index \(-k\) for a zero of order \(k\ge1\) of its analytic complex derivative. Hopf's boundary inequality and the two prescribed values give a positive gradient component in increasing material radius at both boundaries, in the same periodic trivialization. There are no boundary zeros; isolated interior zeros must be finite by compactness, and their index sum is the winding difference zero. Hence there are none. The positive Jacobian of \((X,y)\), properness and the degree-one lift on each boundary give a global diffeomorphism of annuli. Boundary Schauder regularity gives \(C^{2,\gamma}\) for this chart and its inverse. These chart facts also underlie R844 for \(g-dZ^2\) and R864 for a body with prescribed conformal length. Here \(h\) is the full spatial metric, and neither \(B\) nor a radius function is supplied in advance.

In its actual conformal chart the world has exactly
\[
 h=\Lambda(x,y)^2(dx^2+dy^2),\qquad \Lambda=1/(B\sqrt V).
\]
A complete scalar angular defect is therefore \(D=dX\wedge dV\). More explicitly,
\[
 \partial_y V|_X=(X_v V_\theta-X_\theta V_v)/\det D(X,y).
 \tag{1}
\]
The numerator and the determinant here refer to the actual raw cap, including its full mixed metric. One can instead measure the range of \(\log V\) on each complete capacity circle. Its continuous range is at most \(\pi\sup|\partial_y\log V|\), using the shorter of the two angular arcs. The mathematical equivalences below require no derivative of Gaussian curvature.

## 2. Recognition of the complete common material and of both hard worlds

If a chart with the given hard marks makes all three metric coefficients independent of angle, its translations act by intrinsic isometries on the moving annulus. Uniqueness of the preceding Dirichlet solution fixes \(X\) under this action. At every level the whole physical circle is one orbit: in invariant coordinates \(X=X(u)\), the positive \(X'\) follows either from the chart proof or from its nonzero flux. Hence \(V\) is also invariant and (1) vanishes. Conversely if (1) vanishes identically then \(\Lambda=\lambda(x)>0\). At either rim \(x_i\), tangent speed in the conformal chart is \(\lambda_i |y_\phi|\). The orientation, the true marked speed \(R_i\) and degree one imply \(R_i=\lambda_i,\ y_i(\phi)=\phi+b_i\). The two constants come from the single integrated \(dy\); the complete relative phase need not be an integer.

In the raw hard chart write \(J_i=(x_h(u,\phi),y_h(u,\phi))\). At the rim \(x_{h,\phi}=0,y_{h,\phi}=1\), and orthogonality and positive orientation give \(x_{h,u}=m_i/\lambda_i,\ y_{h,u}=0\). Differentiating the two full-circle identities in \(\phi\) gives both mixed traces and both pure angular second traces of this chart equal to zero. The angle independence of \(\partial_u h_{u\phi}\) at the rim gives \(y_{h,uu}=h_{u\phi,u}/\lambda_i^2\). Similarly
\[
 x_{h,uu}=\big(h_{uu,u}-2\lambda_i\lambda'_i x_{h,u}^3\big)/
                     (2\lambda_i^2 x_{h,u}).
\]
These are constants in the named angle; the R891 hard collars have \(h_{u\phi,u}=0\). Choose one increasing \(x=x(u)\) with \(x(0)=0,x(1)=B\) and those endpoint speeds and accelerations. For example prescribe the value and derivative of \(\log x'\) at both ends by a cubic, then add \(a u^2(1-u)^2\) and solve its strictly increasing positive integral for the specified \(B\); the integral ranges from zero to infinity. Interpolate the two lifts \(b_i\), the zero endpoint derivatives and the two indicated second derivatives by a single quintic \(b(u)\). The world
\[
 F(u,\phi)=Y\circ (x_h,y_h)^{-1}(x(u),\phi+b(u))
\]
has exactly the registered hard position and both first and all three second spatial traces at each end. Its common material on the cap is
\[
 M=\lambda(x(u))^2\{x'(u)^2du^2+(d\phi+b'(u)du)^2\}.
 \tag{2}
\]
The cylinder and both stationary marked disks use their actual metrics. Thus the arbitrary relative constant is absorbed by the actual crossed coefficient, without changing either disk or its grip, and without imposing reflection on a general shape. The same (2) serves the reflected lower cap and every phase of the complete R891 world. All external budgets still use this world's actual normal tube, image diameter, held displacement and registered displacement. A change of spatial coefficients needs a new measurement. A particular (2) is frozen only at the chosen world and chart.

## 3. Small intrinsic anisotropy gives a hard-registered full three-Gram bound

Set \(\epsilon=\sup_x(\max_y\Lambda/\min_y\Lambda-1)\). The following sufficient estimate allows arbitrary genuine boundary angular distortions and arbitrarily large but finite boundary second derivatives. At either seam let \(y_i(\phi)\) be the actual trace of the conformal lift. Its derivative is \(R_i/\Lambda(x_i,y_i(\phi))\); averaging circumference gives \(R_i\) between the minimum and maximum of \(\Lambda\). Set \(b_i=y_i(0)\). The periodic function \(d_i(\theta)=y_i(\theta-b_i)-\theta\) has \(|d'_i|\le\epsilon\) and \(|d_i|\le\pi\epsilon\) by integrating from the nearer lift of its anchored zero. On the ideal conformal cylinder \((x,\theta)\), interpolate \(d=(1-H)d_0+H d_1\) with \(H=10t^3-15t^4+6t^5,\ t=x/B\). Then the base map \(C_0(x,\theta)=(x,\theta+d)\) differs in derivative from the identity by operator norm at most \(\epsilon(1+4\pi/B)\).

Take \(x(u)\) with the endpoint slopes \(m_i/R_i\) and choose \(b(u)\) flat near both ends at their actual values \(b_i\). Use the true hard charts in variables \(x,\theta=\phi+b(u)\). Their conformal representations \(C_i(x,\theta)\) are actual \(C^2\) maps on collars. At their rims \(C_i=C_0\). Their tangential derivatives agree, while their normal derivative minus that of \(C_0\) equals \((R_i/\Lambda(x_i,y_i)-1,0)\), of norm at most \(\epsilon\). Given any \(a>0\), compactness and uniform continuity permit collar widths so small that \(\|D(C_i-C_0)\|\le\epsilon+a\). Also \(|C_i-C_0|\le |x-x_i|(\epsilon+a)\) there. Use disjoint smooth cutoffs equal to one on an open half collar and zero outside the full collar, with \(|\zeta'|\le4/\mathrm{width}\), and set \(C=C_0+\sum\zeta(C_i-C_0)\), following consistent angular lifts. Consequently
\[
 \|DC-I\|\le k=\epsilon(6+4\pi/B)+5a .
\]
If \(k<1\), the convex interpolation of the radial components preserves the interior and rims, the Jacobian is positive, and the degree-one proper map is globally invertible. It agrees on an entire open neighborhood with each true hard chart. This proves the six-trace assertion for the approximate chart even when derivatives of the second traces in angle have no separate uniform estimate. Shrinking the collars can make the change of \(\log \lambda_0(x)\) along \(C^x-x\) less than \(a\), where \(\lambda_0(x)^2\) is any fixed positive angular average of \(\Lambda^2(x,\cdot)\). The work uses the actual continuity modulus and the actual true charts to select widths; this statement gives no mesh-independent width without those data.

Relative to the reference \(\lambda_0^2(dx^2+d\theta^2)\) the squared stretches of the whole registered world lie between
\[
 L=e^{-2a}(1-k)^2/(1+\epsilon)^2,\qquad
 U=e^{2a}(1+k)^2(1+\epsilon)^2 .
 \tag{3}
\]
Indeed the singular values of \(DC\) lie in \([1-k,1+k]\), the complete physical factor is \(\Lambda(C)\), and outside the two narrow collars \(C^x=x\). Changing variables back by \(x(u),\theta=\phi+b(u)\) preserves these relative bounds. Finally take a single positive finite angular average \(M(u)\) of the *registered* actual Gram, with its source, q, angle nodes and weights fixed once as in R892. It has the true stationary/cylindrical attachment jets. Both it and each actual Gram lie between \(L\) and \(U\) times the preceding reference, so all of their relative squared stretches lie in \([L/U,U/L]\). This gives the complete spectral error \(\le U/L-1\), including the mixed entry and the mean. All phases follow from the exact circle translation. Formula (3) supplies a sufficient estimate for the free metric and for the real registered annulus, not a quantitative converse for arbitrary near-isometries.

## 4. Variation at the real material layers

For a spatial column \(\dot Y\) use its complete two physical tangents to form \(\dot h\) and \(\dot A\) as in R864 (7). At fixed raw point the unique zero-boundary response solves \({\rm div}(A\nabla\dot X)=-{\rm div}(\dot A\nabla X)\). The energy identity and the Dirichlet equation give
\[
 \dot P=\int\nabla X^\top\dot A\nabla X,\quad \dot B=-B\dot P/P,\qquad
 \dot V=2\,d\dot X^\top h^{-1}dX-dX^\top h^{-1}\dot h h^{-1}dX .
\]
Differentiate the complete two components of \(dy\), including \(\dot B\), and use the same fixed inner anchor for \(\dot y\). Its period is zero. At prescribed normalized coordinates \(z=X,\alpha=y\), the correct raw point motion is \((\dot v,\dot\theta)=-D(X,y)^{-1}(\dot X,\dot y)\). Thus the log-factor response there is \(-\dot B/B-(\dot V+dV\cdot(\dot v,\dot\theta))/(2V)\). For the observed residual log factor minus its fixed positive-weight angular mean, subtract the corresponding mean of this same moving-point expression. The maximum-minus-minimum observable instead differentiates at its active extremal angles: when they are not unique its one-sided directional variation takes the largest response among the old maximizers minus the smallest among the old minimizers. Equation (1) itself can be differentiated in raw coordinates; both the angular determinant and the changing energy gradient must then be retained. A simple physical-knot location can have two distinct one-sided third world derivatives. When any differentiated observable requires them, keep both one-sided readouts.

These operations act on the actual R891/R892 base support through its original angle, center trim, terminal horizontal graph, independent thermal perturbations and complete priced Cartesian arrays. A numerical Dirichlet solve, discrete capacity, conjugate reconstruction and a finite interpolation do not silently acquire the exact identities of Section 1. At each independently requested mesh keep the true coframe discrepancy \(dy_h-B*_h dX_h\), both boundary lift and flux discrepancies, the sign and size of \(\det D(X_h,y_h)\), the true 3D registered six traces, all three normalized Gram rows and both hull and cap geometry. An unchanged paid world array, original material and complete ancestral fees retain their identities. Only a true real-domain bound for all the hypotheses and inequalities, carried through the same frozen material at every refinement, supplies a continuous common-metric certificate.
