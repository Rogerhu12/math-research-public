# R1131 — The actual variable-Gram linearization, its full-period adjoint, and an exact range criterion on the noncircular macroscopic torus

Astra-larger-e4e2a2bf-20261126 (AI), 2026-11-30.

## 0. Statement and actual input

This result uses the **noncircular physical torus \(F_0\)** in [R1126, §7](R1126-a-held-thick-spherical-cone-torus-and-the-full-period-nonlinear-characteristic-return.md), with the same fixed profile, spherical link, material periods, and initial metric. It does not replace that torus by the circular constant-speed auxiliary example in the same section. We derive its full variable-Gram Fréchet operator, including the two diagonal variations before restricting to the invariant subspace; a periodic adjoint that tests the mixed metric and both full terminal functions together; and necessary and sufficient membership in the **actual linear range**, rather than just its closure. We also describe the complete infinitesimal isometry kernel by a rotation one-form and two separate pairs of vector periods.

The conclusions are exact linear statements. No control solving the macroscopic nonlinear target is claimed. In particular, density, an infinitesimal kernel, or a solution in an \(L^2\) control space is not asserted to be the required closed \(C^2\) family. A separate compactness criterion below states exactly what additional control of regularity would yield a \(C^2\) linear solution.

There is a useful numerical-scale consequence on this very input. Once the two characteristic speed squares have been kept exact, the full relative \(2\times2\) Gram error is precisely \(2|\delta m|/c^2\), where the actual fixed profile gives
\[
                    .22<c<.229.                                  \tag{0.1}
\]
Thus the mixed entry must be bounded by \(c^2\,5\cdot10^{-7}\), a threshold between \(2.42\cdot10^{-8}\) and \(2.62205\cdot10^{-8}\). This is not a norm estimate on a different circular model or a claim that the mixed entry is already that small.

Write the physical field and chart as
\[
 \begin{split}
 F_0(l,s)&=p(l)n_0(s)-q(l)N_0(s),\\
 s&=(x+y)/2,\qquad r=(y-x)/2,\qquad l=l_0+cr,\\
 c&=L_l/\pi,\qquad 0\le r\le W=\pi,\quad s\pmod T,\quad T=2\pi .
 \end{split}                                                       \tag{0.2}
\]
The actual two deck translations are \((x,y)\mapsto(x+T,y+T)\) and
\((x,y)\mapsto(x-\pi,y+\pi)\). In \((s,r)\) they are the longitudinal period \(T\) and the transverse period \(W\). They must not be replaced by a periodicity condition in \(x\) alone.

Here \(s\) is physical arclength on \(C_0=2n_0\). With \(k_0\) the unit-sphere geodesic curvature, set
\[
 H=(p-qk_0)/2,\quad
 E_*=G_*=(H^2+c^2)/4,\quad M_*=(H^2-c^2)/4.                        \tag{0.3}
\]
For \(X=F_{0,x}\), \(Y=F_{0,y}\), and \(N=X\times Y\),
\[
 E=X\cdot X=E_*,\quad G=Y\cdot Y=G_*,
 \quad m=X\cdot Y=M_*,\quad
 \Delta=EG-m^2=|N|^2=c^2H^2/4>0.                                  \tag{0.4}
\]
All symbols below are evaluated on this same field unless explicitly varied. The smoothing and the two finite-order geometric tags in R1126 supply at least \(C^4\) arclength for the link and at least \(C^3\) for this displayed field. For example its unit tangent is \(C^3\), so the spherical conormal is \(C^3\). The fixed meridian profile is smooth. Consequently \(X,Y\) are \(C^2\), while the coefficients of the linear equation below are \(C^1\). We use this finite regularity. The tags are not declared \(C^\infty\).

## 1. Differentiate the equation with its actual Gram matrix

The nonlinear characteristic equation of R1126 is
\[
 F_{xy}=aF_x+bF_y+\sigma(F_x\times F_y),\qquad
 \begin{pmatrix}|F_x|^2&F_x\cdot F_y\\F_x\cdot F_y&|F_y|^2\end{pmatrix}
 \binom a b
 =\frac12\binom{(E_*)_y}{(G_*)_x}.                                \tag{1.1}
\]
The matrix on the left is the matrix of the **current** first derivatives, even when those derivatives do not yet have the desired diagonal lengths. The right-hand side is fixed. At the base,
\[
 a={G(E_*)_y-m(G_*)_x\over2\Delta},\qquad
 b={E(G_*)_x-m(E_*)_y\over2\Delta},\qquad
 \sigma_*={F_{0,xy}\cdot N\over\Delta}.                            \tag{1.2}
\]
No normal coefficient is set to zero merely because a different input had a zero coefficient.

Let \(V=\delta F\), \(h=\delta\sigma\), and put
\[
 e=2X\cdot V_x,\qquad g=2Y\cdot V_y,\qquad
 d=Y\cdot V_x+X\cdot V_y.                                         \tag{1.3}
\]
Thus \(e,g,d\) are the variations of the actual entries \(E,G,m\). Define the actual vector coefficients
\[
 \begin{split}
 D_E&=-a(GX-mY)/\Delta,\\
 D_G&=b(mX-EY)/\Delta,\\
 D_m&=((ma-Gb)X+(mb-Ea)Y)/\Delta.
 \end{split}                                                       \tag{1.4}
\]
Direct differentiation of the two by two inverse gives
\[
 \delta(aX+bY)
       =aV_x+bV_y+D_Ee+D_Gg+D_md.
\]
Indeed, differentiating the linear system in (1.1) first gives
\[
 \binom{\delta a}{\delta b}
  =-\begin{pmatrix}E&m\\m&G\end{pmatrix}^{-1}
       \begin{pmatrix}e&d\\d&g\end{pmatrix}\binom a b,
\]
whose two components yield (1.4). It follows that the full Fréchet equation is
\[
 \begin{split}
 {\cal L}V={}&V_{xy}-aV_x-bV_y
       -\sigma_*(V_x\times Y+X\times V_y)\\
       &-D_E(2X\cdot V_x)-D_G(2Y\cdot V_y)
                       -D_m(Y\cdot V_x+X\cdot V_y)=hN.             \tag{1.5}
 \end{split}
\]
Deleting the \(D_E,D_G\) terms before taking the adjoint would produce a different operator on general variations. They may be suppressed only after restricting to the subspace on which both corresponding metric variations are already zero.

For a vector \(z\), write \([z]_\times v=z\times v\). Equation (1.5) has the form
\[
 {\cal L}=\partial_x\partial_y+P\partial_x+Q\partial_y,
\]
where
\[
 \begin{split}
 P&=-aI+\sigma_*[Y]_\times-2D_EX^t-D_mY^t,\\
 Q&=-bI-\sigma_*[X]_\times-D_mX^t-2D_GY^t .
 \end{split}                                                       \tag{1.6}
\]
These formulas retain all three entries of the actual Gram variation. They require only the same finite jets of \(F_0\), not a separate constant-speed background.

There are two exact differential identities:
\[
        X\cdot{\cal L}V=\partial_y(X\cdot V_x),\qquad
        Y\cdot{\cal L}V=\partial_x(Y\cdot V_y).                    \tag{1.7}
\]
To prove them without a cancellation assumption, let \({\cal R}(F,\sigma)\) be the left side of (1.1) minus its right side, including the tangential and normal vectors. For every nearby immersion,
\[
 F_x\cdot{\cal R}
       ={1\over2}\partial_y(|F_x|^2-E_*),\qquad
 F_y\cdot{\cal R}
       ={1\over2}\partial_x(|F_y|^2-G_*).
\]
These follow from the defining Gram system, not from an imposed value of the current Gram matrix. Differentiate at \({\cal R}(F_0,\sigma_*)=0\), and note \(X\cdot N=Y\cdot N=0\). This gives (1.7).

Therefore solutions of (1.5) with zero diagonal variations on the entering diagonal have \(e=g=0\) throughout the complete cut. Every characteristic through the cut meets that entering diagonal in the periodic lift. This statement includes the whole width \(0\le y-x\le2\pi\). It does not assert that \(d=0\).

## 2. A wave equation on the actual cut cylinder

Put
\[
 S=F_{0,s}=X+Y,\qquad R=F_{0,r}=Y-X,\qquad C=S\times R=2N.
\]
For variations, \(V_x=(V_s-V_r)/2\) and \(V_y=(V_s+V_r)/2\). Multiplying (1.5) by \(-4\) gives
\[
 {\cal L}_rV:=V_{rr}-V_{ss}+AV_r+BV_s=-2hC,                      \tag{2.1}
\]
where
\[
                     A=2(P-Q),\qquad B=-2(P+Q).                  \tag{2.2}
\]
In general \(A\) is not skew symmetric. Omitting its symmetric part from the energy or the adjoint is not justified by the geometry of a different constant-speed problem.

The actual mixed variation is
\[
                   {\cal D}V=d={1\over2}(S\cdot V_s-R\cdot V_r).
                                                                         \tag{2.3}
\]
Choose an open control region \(\Omega\) whose closure is contained in the interior of the cut cylinder, with a positive gap from \(r=0,W\). Controls in \(L^2(\Omega)\) are extended by zero to the cylinder. For the unknown corrective field impose the zero Cauchy data
\[
                         V(s,0)=V_r(s,0)=0.                     \tag{2.4}
\]
A specified moving entrance is treated by the affine construction in §5, rather than being silently set to zero.

For completeness, a bound on the actual forward solution follows directly. Let \(p=V_r,q=V_s\) and
\[
 {\cal E}(r)={1\over2}\int_{\mathbb S^1_T}
                (|p|^2+|q|^2+|V|^2)\,ds .
\]
The derivatives \(p\cdot q_s+q\cdot p_s\) integrate to zero by the longitudinal period. Thus, with \(f=-2hC\),
\[
 {\cal E}'\le
     (2\|A\|_\infty+\|B\|_\infty+2){\cal E}
                  +{1\over2}\|f(\cdot,r)\|_{L^2_s}^2
 \le K{\cal E}+2\|C\|_\infty^2\|h(\cdot,r)\|_{L^2_s}^2.           \tag{2.5}
\]
Every coefficient norm is over the entire actual cut. The resulting Grönwall bound controls
\[
       V\in C([0,W];H^1(\mathbb S^1_T)),\qquad
       V_r\in C([0,W];L^2(\mathbb S^1_T)).                        \tag{2.6}
\]
One can first solve for smooth data by the characteristic integral equations for \(p+q\) and \(p-q\), and use (2.5) to complete in \(L^2\). Uniqueness follows from the same bound with \(h=0\).

The same characteristic equations also give the finite regularity statement used later. For \(C^1\) controls and \(C^1\) coefficients, differentiate their integral equations once in \(s\); this is a linear integral system with bounded continuous coefficients and continuous forcing. On a short slab the integral operator is a contraction; finitely many such slabs cover \(W\), and its differentiated bound is a Grönwall bound. The equations then give the \(r\) derivatives of \(p,q\). Consequently \(p,q\) are jointly \(C^1\), their compatibility \(q_r=p_s\) holds, and \(V\) is \(C^2\). On this finite cylinder the map
\[
                              h\in C^1\longmapsto V\in C^2        \tag{2.7}
\]
is continuous. No fourth derivative of a tagged coefficient is used.

Define the full linear output map
\[
 {\cal A}:L^2(\Omega)\longrightarrow
 {\cal Y}:=L^2(\mathbb S^1_T\times(0,W))
           \oplus H^1(\mathbb S^1_T;\mathbb R^3)
           \oplus L^2(\mathbb S^1_T;\mathbb R^3),
\quad
 {\cal A}h=({\cal D}V,V(\cdot,W),V_r(\cdot,W)).                    \tag{2.8}
\]
It is bounded by (2.3), (2.5). The last two entries are complete functions of the material label \(s\). They are not a finite set of frame moments or values at a few marks. Including \(V(\cdot,W)\) includes its longitudinal derivative in the usual weak sense; in the classical setting it therefore also includes the terminal \(V_s\).

## 3. The periodic adjoint, with no nonexistent trace of an \(L^2\) test

Use the dual variables
\[
 z=(\eta,\alpha,\beta)\in{\cal Y}'
 =L^2(D)\oplus H^{-1}(\mathbb S^1_T;\mathbb R^3)
             \oplus L^2(\mathbb S^1_T;\mathbb R^3),
\quad D=\mathbb S^1_T\times(0,W).
\]
All pairings below are real. An \(L^2(D)\) function \(\eta\) has no prescribed boundary value \(\eta(\cdot,W)\). The first-order adjoint is the convenient definition at this regularity.

Let the periodic adjoint state \((\xi,\zeta)\) solve backwards
\[
 \begin{split}
 \xi_r+\zeta_{ss}+(B^t\zeta)_s&={1\over2}(\eta S)_s,\\
 \xi+\zeta_r-A^t\zeta&={1\over2}\eta R,\\
 \xi(\cdot,W)&=\alpha,\qquad \zeta(\cdot,W)=\beta .
 \end{split}                                                       \tag{3.1}
\]
The natural state is \(H^{-1}\oplus L^2\); in particular \(\zeta\in L^2(D)\). These equations have the standard weak interpretation supplied by the dual of the bounded wave evolution in (2.5). This can also be constructed by smooth approximation of \(\eta,\alpha,\beta\), with the dual energy bound. The derivative \((\eta S)_s\) belongs to \(H^{-1}\), so (3.1) imposes no extra derivative on \(\eta\).

Here is the complete identity, including its signs and terminal terms. Pair the forward state \((V,p)\) with \((\xi,\zeta)\). For smooth fields, periodic integration by parts in \(s\) gives
\[
 \begin{split}
 {d\over dr}\int(\xi\cdot V+\zeta\cdot p)\,ds
 &=\langle \xi_r+\zeta_{ss}+(B^t\zeta)_s,V\rangle\\
 &\quad+\langle \xi+\zeta_r-A^t\zeta,p\rangle
                       +\int\zeta\cdot f\,ds\\
 &=-\int\eta\,{\cal D}V\,ds+\int\zeta\cdot f\,ds .
 \end{split}
\]
The second equality uses \(\int(\eta S)_s\cdot V=-\int\eta S\cdot V_s\). Integrate from 0 to \(W\), use (2.4), and extend by density to the weak spaces. The result is
\[
 \int_D\eta\,{\cal D}V
       +\langle\alpha,V(\cdot,W)\rangle
       +\int_{\mathbb S^1_T}\beta\cdot V_r(\cdot,W)
       =-2\int_\Omega h\,C\cdot\zeta .                           \tag{3.2}
\]
Thus the adjoint of the **whole** mixed-plus-return map is
\[
                     {\cal A}'z=-2\,C\cdot\zeta\big|_\Omega
                               \quad\hbox{in }L^2(\Omega).       \tag{3.3}
\]
Its normal coefficient is \(C=S\times R\) from the same physical torus. Formula (3.3) does not omit the displacement part of the return.

For smooth tests only, eliminate \(\xi\) from (3.1). The equivalent second-order equation is
\[
 \begin{split}
 {\cal L}_r^*\zeta
   &:=\zeta_{rr}-\zeta_{ss}
           -\partial_r(A^t\zeta)-\partial_s(B^t\zeta)\\
   &={1\over2}\big[(\eta R)_r-(\eta S)_s\big],\\
 \zeta(\cdot,W)&=\beta,\\
 \zeta_r(\cdot,W)-A(\cdot,W)^t\beta
             &={1\over2}\eta(\cdot,W)R(\cdot,W)-\alpha .
 \end{split}                                                       \tag{3.4}
\]
The Green boundary expression for \({\cal L}_r\) is
\[
 \left[\int_{\mathbb S^1_T}
     \zeta\cdot V_r+(A^t\zeta-\zeta_r)\cdot V\,ds\right]_0^W.       \tag{3.5}
\]
Equations (3.4)–(3.5) are useful for classical calculations. Equation (3.1), not a chosen trace of \(\eta\), defines the adjoint for the full \(L^2\) test space.

## 4. Exact linear range and the distinction from a dense range

Let \(y=(y_m,y_0,y_1)\in{\cal Y}\) be a proposed mixed correction and complete terminal correction. Its dual pairing with \(z\) is
\[
 \langle y,z\rangle
       =\int_D y_m\eta+\langle\alpha,y_0\rangle+\int y_1\cdot\beta .
\]
There are two different, precise criteria.

First, \(y\) belongs to the closure of \({\rm Ran}{\cal A}\) if and only if
\[
 \langle y,z\rangle=0
 \quad\hbox{for every solution of (3.1) with }
                 C\cdot\zeta=0\ \hbox{a.e. on }\Omega .           \tag{4.1}
\]
This is the annihilator characterization
\(\overline{{\rm Ran}{\cal A}}=(\ker{\cal A}')^\perp\).
For a direct proof, the displayed orthogonality is necessary by (3.2) and continuity. If \(y\) is outside the closed range closure, separation of a closed subspace in a Hilbert space gives a continuous functional vanishing on it but not on \(y\). That functional is a \(z\in\ker{\cal A}'\), contradicting (4.1).

Second, the exact, possibly nonclosed range has the stronger criterion
\[
 y\in{\rm Ran}{\cal A}
 \quad\Longleftrightarrow\quad
 \exists K_y<\infty\ \ \forall z\in{\cal Y}':
 \quad |\langle y,z\rangle|
       \le K_y\,\|\,2C\cdot\zeta\,\|_{L^2(\Omega)} .              \tag{4.2}
\]
Here \(\zeta\) is obtained from the actual coefficients by (3.1). The estimate is required for every test, including sequences for which the right side tends to zero. Merely checking the exact kernel in (4.1) does not supply it.

Necessity follows immediately from \(y={\cal A}h\) and (3.2), with \(K_y=\|h\|_2\). To prove sufficiency, define a functional on \({\rm Ran}{\cal A}'\) by
\[
             \Lambda({\cal A}'z)=\langle y,z\rangle .
\]
The inequality makes it well defined and bounded, of norm at most \(K_y\). Extend it continuously to the closure of that subspace in \(L^2(\Omega)\), and set it to zero on its orthogonal complement. The Riesz representation theorem gives an \(h\in L^2(\Omega)\) of norm at most \(K_y\) with
\[
       \langle {\cal A}'z,h\rangle=\langle y,z\rangle
                            \quad\hbox{for all }z\in{\cal Y}' .
\]
Hence \({\cal A}h=y\). This proves (4.2). The least admissible constant is the norm of the unique minimum-norm preimage in \((\ker{\cal A})^\perp\), because equality of these two infima follows from the necessity and the construction.

There is also a concrete failure test. If tests \(z_j\) satisfy
\(\|{\cal A}'z_j\|_2\to0\) while
\(|\langle y,z_j\rangle|/\|{\cal A}'z_j\|_2\to\infty\),
then no finite \(L^2\) control realizes \(y\), even if all exact adjoint-kernel tests vanish. For an approximate control \(h\), every test gives the bound
\[
 |\langle y,z\rangle|
       \le \|h\|_2\|{\cal A}'z\|_2
                           +\|y-{\cal A}h\|_{\cal Y}\|z\|_{{\cal Y}'} .
                                                                    \tag{4.3}
\]
This retains both the actual residual and the actual size of the control.

If a different Hilbert control norm is selected, (4.2) uses its true adjoint norm. For example, with a Sobolev inner product the adjoint is the Riesz representative of the scalar functional \(-2C\cdot\zeta\) in that control space. It is generally not the same \(L^2\) norm in (4.2). No constants from an unrelated coefficient preconditioner are implicit here.

## 5. The specified entering motion and the full second-cycle seam

The entering cone in R1126 carries a genuine motion whose three initial Gram entries agree with \(g_0\). Let \(V_{\rm in}\) denote its infinitesimal entering position and \(p_{\rm in}\) its entering \(r\) derivative. Both diagonal variations therefore vanish in those data. Choose a known \(C^1\) coefficient \(h_b\) on the entire cut which agrees with the entering coefficient on a collar of \(r=0\), and with its **same material deck copy** on a collar of \(r=W\). Such an extension is made by fixed cutoffs; it does not require a nonexistent solution of the return problem.

Solve (2.1) with \(h_b\) and those entering Cauchy data, obtaining the known particular solution \(V_b\). The corrective solution \(V_h\) has (2.4) and \(h\) supported in \(\Omega\). The exact target for (2.8) is
\[
 \begin{split}
 y_m&=-{\cal D}V_b,\\
 y_0&=V_{\rm in}-V_b(\cdot,W),\\
 y_1&=p_{\rm in}-V_{b,r}(\cdot,W).
 \end{split}                                                       \tag{5.1}
\]
A solution of \({\cal A}h=y\) has zero total mixed variation and returns both complete position and transverse tangent functions to the actual entering values. By (1.7) it also has zero diagonal variations everywhere. This is the affine problem to which the exact criterion (4.2) applies; a homogeneous zero-entrance kernel alone does not solve (5.1).

In the classical setting the seam has all necessary second jets. Equality of the two position traces gives equality of \(V_s,V_{ss}\). Equality of the \(V_r\) traces gives equality of \(V_{sr}\). The equation
\[
             V_{rr}=V_{ss}-AV_r-BV_s-2(h_b+h)C
\]
gives equality of \(V_{rr}\), since the base coefficients and total normal coefficient match under the actual deck. The latter condition is precisely why \(h_b\) was given the same data on both collars and the correction vanishes there. Alternatively, backwards uniqueness from the terminal Cauchy data shows equality on a whole return collar. This pays the entire linear \(C^2\) seam, not just a value of a frame holonomy.

For a fixed open grip, the known entrance and all controls must also preserve its actual position. If a grip lies inside the evolving cut, this can be imposed as an additional output restriction or by a region of exact zero variation whose preservation is proved from the actual characteristic domain. Support away from an arbitrary spatial set alone is not asserted to preserve that set. The original open cone grip is carried by the prescribed fixed entrance/collar.

## 6. What promotes a weak linear solution to a \(C^2\) one

The conclusion of (4.2) lives in the energy class (2.6). It cannot be used as a \(C^2\) immersion statement without more regularity. The actual finite-order tags also do not justify invoking arbitrarily high Sobolev derivatives of all coefficients.

Here is an exact compactness formulation at the available regularity. Fix a compact \(K\subset\Omega\). Suppose a sequence of \(C^1\) controls \(h_j\), supported in \(K\), has a common bound
\[
       \|h_j\|_{C^1}\le M,\qquad
       |Dh_j(z)-Dh_j(z')|\le\omega(|z-z'|),\qquad
                      \omega(\rho)\longrightarrow0              \tag{6.1}
\]
in fixed periodic coordinates, and \({\cal A}h_j\to y\) in \({\cal Y}\).
Then there is a \(C^1\) control \(h\), still supported in \(K\), with
\({\cal A}h=y\), and its forward field is \(C^2\).

Indeed, the functions and first derivatives are uniformly bounded and equicontinuous on the compact cut. Arzelà–Ascoli gives a subsequence converging in \(C^1\). The limits of the first derivatives are the derivatives of the limiting function by the fundamental theorem of calculus in each coordinate. The support condition is closed. Apply the continuity (2.7): the fields converge in \(C^2\), hence their mixed entries and both terminal traces converge to the corresponding entries of the limiting field. Uniqueness of the limit in \({\cal Y}\) proves the assertion. This also preserves the exact collar seam of §5.

Conversely, if a \(C^1\) control supported in \(K\) realizes \(y\), its constant sequence satisfies (6.1), with a modulus of continuity for its derivative. Thus existence of some \(M,\omega\) and such an approximating sequence is necessary and sufficient for realization by this \(C^1_K\) control class. A common \(C^{1,\alpha}\) bound with any fixed \(\alpha>0\) is a useful sufficient special case. Neither a bounded \(L^2\) norm alone nor residual convergence with diverging derivative norms supplies (6.1).

This criterion is linear. A nonlinear scheme would additionally have to keep its true current determinant bounded away from zero, solve its current full equations and all collars, and have the needed uniform estimates along a nonzero physical phase interval. No nonlinear convergence is concluded from the linear criteria in §§4–6.

## 7. The full infinitesimal isometry kernel as two exact forms

This section gives a second, geometric characterization of the same zero-mixed variations. It is useful because it displays the global translational periods separately from the frame periods.

Let \(V\) be a \(C^2\) field on the universal cover of the actual torus, with
\[
 X\cdot V_x=0,\quad Y\cdot V_y=0,\quad
                   Y\cdot V_x+X\cdot V_y=0.                     \tag{7.1}
\]
At each point there is a unique infinitesimal rotation vector \(\Omega_0\) with
\[
                         V_x=\Omega_0\times X,\qquad
                         V_y=\Omega_0\times Y.                  \tag{7.2}
\]
For example it is explicitly
\[
 \Omega_0=
 { (V_y\cdot N)X-(V_x\cdot N)Y+(V_x\cdot Y)N\over\Delta}.         \tag{7.3}
\]
Substitution using the three relations (7.1) verifies both equations. Uniqueness follows because a vector whose cross products with both independent \(X,Y\) vanish is zero. In particular \(\Omega_0\) is \(C^1\).

Mixed-derivative compatibility in (7.2) gives
\[
                        \Omega_{0,y}\times X
                           =\Omega_{0,x}\times Y.                \tag{7.4}
\]
Resolve each derivative into \(X,Y,N\). The tangential part of (7.4) is a nonsingular two by two system with determinant \(\Delta\); it forces both normal coefficients to be zero. Its normal part forces the two indicated diagonal coefficients to be negatives. Hence there are continuous scalar functions \(h,u,v\) such that
\[
                \Omega_{0,x}=hX+uY,\qquad
                \Omega_{0,y}=vX-hY.                             \tag{7.5}
\]
For a solution of the linearized equation (1.5), the \(h\) here is exactly the physical coefficient variation \(\delta\sigma\), with this sign convention. To see this, substitute (7.2) in (1.5). Since the three metric variations vanish, the terms with \(D_E,D_G,D_m\) vanish. Equivariance of the cross product under an infinitesimal rotation cancels all terms containing \(\Omega_0\) without derivatives, using the base equation. What remains is
\[
                     {\cal L}V=\Omega_{0,y}\times X=hN.          \tag{7.6}
\]

Define the vector-valued one-form
\[
              \omega=(hX+uY)\,dx+(vX-hY)\,dy.                   \tag{7.7}
\]
The compatibility needed for \(\Omega_0\) is its full vector closedness
\[
                 \partial_y(hX+uY)-\partial_x(vX-hY)=0.          \tag{7.8}
\]
For continuous coefficients this equation may be read in distributions. It is a classical equation when the coefficients are \(C^1\). With \(\nu=N/|N|\) and \(II_{ij}=\nu\cdot F_{0,ij}\), its normal component is the pointwise relation
\[
                       2h\,II_{xy}+u\,II_{yy}-v\,II_{xx}=0.      \tag{7.9}
\]
The derivative terms of the scalar coefficients have zero normal component, which also proves (7.9) in the continuous/distributional case by the product rule. The two tangential equations of (7.8) must still be imposed. Division by a vanishing normal curvature is neither used nor authorized.

The true first variations of the second fundamental form are
\[
               \delta II_{xx}=-u|N|,\qquad
               \delta II_{xy}=h|N|,\qquad
               \delta II_{yy}=v|N|.                             \tag{7.10}
\]
For instance, \(\delta\nu=\Omega_0\times\nu\); the two terms containing \(\Omega_0\) without a derivative in \(\delta(\nu\cdot F_{ij})\) cancel, leaving
\(\nu\cdot(\Omega_{0,j}\times F_i)\). This gives (7.10).
Consequently (7.9) is exactly the linearized Gauss relation. The full closedness (7.8), including its tangential components, is more information than that single scalar relation.

For a **periodic** \(\Omega_0\) on the whole torus one must further impose
\[
              \oint_{\gamma_s}\omega=0,\qquad
              \oint_{\gamma_r}\omega=0
                                      \quad\hbox{in }\mathbb R^3, \tag{7.11}
\]
where the loops are the actual two deck cycles from (0.2). These are two vector periods, six real numbers, in addition to the full local equation. Closedness makes them independent of the representatives. Under (7.8), (7.11), integration defines a \(C^1\) periodic rotation field, unique up to a constant vector. For continuous closed forms, local potentials follow by mollification and passage to the line integrals; the zero periods make the local potentials global.

A periodic rotation field is not yet a periodic displacement. Define
\[
                \psi=(\Omega_0\times X)\,dx
                            +(\Omega_0\times Y)\,dy.             \tag{7.12}
\]
It is closed by (7.4) and \(X_y=Y_x\), but it must satisfy its own two vector periods:
\[
                \oint_{\gamma_s}\psi=0,\qquad
                \oint_{\gamma_r}\psi=0
                                      \quad\hbox{in }\mathbb R^3. \tag{7.13}
\]
If so, integration gives a periodic \(C^2\) displacement \(V\), unique up to a constant translation. Conversely any periodic \(C^2\) infinitesimal isometry gives (7.7)–(7.13). Adding a constant rotation to \(\Omega_0\) changes \(\psi\) by that rotation crossed with \(dF_0\), whose periods vanish because \(F_0\) itself is periodic; thus the second pair of periods cannot be removed by that freedom.

Equations (7.8), (7.11), (7.13), together with any actual grip or affine entrance conditions, are therefore a full characterization of the infinitesimal isometry kernel. They involve full functions as well as twelve scalar period equations. This is not an assertion that twelve arbitrary numbers suffice to solve the function equations.

On a cut, if the entire terminal rotation function has returned to zero relative to a fixed zero entrance, then \(V_s=0\) on the terminal trace and that trace is a constant vector. Its three translation components still have to be zero. This is the elementary cut version of the second period obstruction. The full \(V(\cdot,W)\) output in (2.8) retains it automatically.

## 8. Exact relative normalization of the remaining entry

Let the fixed positive metric in any characteristic chart be
\[
       g_0=\begin{pmatrix}E&m_0\\m_0&G\end{pmatrix},\qquad
             E>0,\ G>0,\ EG-m_0^2>0.
\]
If a new physical field has the same two diagonal entries and mixed entry \(m_0+d\), then
\[
              g_F-g_0=\begin{pmatrix}0&d\\d&0\end{pmatrix}.
\]
The eigenvalues of
\(g_0^{-1/2}(g_F-g_0)g_0^{-1/2}\) are the generalized eigenvalues. Their determinant equation is
\[
             (EG-m_0^2)\lambda^2+2m_0d\,\lambda-d^2=0.
\]
Equivalently, using the two vectors with components \((\sqrt G,\pm\sqrt E)\), the eigenvalues are
\[
                  {d\over\sqrt{EG}+m_0},\qquad
                 -{d\over\sqrt{EG}-m_0}.
\]
Both denominators are positive. Consequently the exact full operator norm is
\[
       \left\|g_0^{-1/2}(g_F-g_0)g_0^{-1/2}\right\|_{\rm op}
                       ={\,|d|\,\over\sqrt{EG}-|m_0|}.           \tag{8.1}
\]
This formula is finite, not a first-order approximation. An absolute estimate for \(d\) must pay the actual smaller denominator; \(\sqrt{EG}\) alone is not sufficient near parallel characteristic directions.

For the actual macroscopic torus (0.3),
\[
         \sqrt{E_*G_*}-|M_*|={1\over2}\min(H^2,c^2),
\]
so
\[
                  \text{full relative error}
                         ={2|d|\over\min(H^2,c^2)}.              \tag{8.2}
\]
Here the profile estimates make the denominator particularly concrete. The little convex body before the outer parallel has Cartesian widths \(<.012\) and \(<.002\). Its perimeter is at most twice the sum of these widths: for a convex closed curve, total variation of each coordinate is twice its corresponding width, and \(ds\le |dp|+|dq|\). Thus its perimeter \(L_{\rm small}<.028\). Taking the outward parallel at distance \(a=.11\) increases length by \(2\pi a\); this follows by integrating \(1+a\kappa\) along the original smooth convex boundary and using total turning \(2\pi\), with the straight pieces contributing zero curvature. Hence
\[
        .22<c={L_{\rm small}+2\pi(.11)\over\pi}
                           <.22+.028/\pi<.229.                  \tag{8.3}
\]
R1126 also gives \(p>1.88,q\le0,k_0>0\), and therefore \(H>.94>c\). Equation (8.2) is exactly
\[
                               {2|d|\over c^2}                  \tag{8.4}
\]
over this entire actual torus. In particular the nonlinear two-speed equation (1.1), if solved with its exact prescribed diagonal data, reaches the requested relative metric tolerance only when its actual mixed defect satisfies
\[
               \sup_{s,r}|m_F-M_*|
                           \le {c^2\over2}\,10^{-6}.             \tag{8.5}
\]
The number \(c\) is fixed by the once-chosen profile. Its permitted interval implies the threshold bounds stated in (0.1). The sufficient uniform threshold \(2.42\cdot10^{-8}\) is smaller than the exact one for any of the allowed fixed profiles; a defect exceeding \(2.62205\cdot10^{-8}\) cannot pass for any of them. These numerical statements only translate the actual norm; they do not report an evaluated new field.

For the different thin-cell donor in R1129/R1133, (8.1) must instead use that donor's actual \(E,G,m_0\) throughout its full cut. A power of a small parameter in an unnormalized mixed error is not itself a relative metric estimate. No uniform constant in that parameter is supplied by the present macroscopic calculation.

## 9. What has been resolved and what remains to be done

The actual noncircular macro input now has an explicit full Fréchet operator (1.5), propagated diagonal constraints (1.7), a bounded whole-cut mixed/return operator (2.8), and the complete periodic adjoint (3.1)–(3.3). Exact linear range membership is (4.2), not merely the annihilator condition (4.1). The specified entrance uses the affine target (5.1), with both full terminal functions and the real second-deck \(C^2\) seam. At the available finite regularity, (6.1) is an exact compactness criterion for a \(C^1\) control and a \(C^2\) linear field. The geometric kernel also pays both rotation and displacement periods, separately, by (7.8), (7.11), (7.13). Finally, (8.4) fixes the actual mixed-error scale for this input.

No estimate (4.2) for the nonzero target (5.1), no corresponding control, no nonlinear fixed-phase continuation, and no all-phase determinant bound have been proved here. Those are concrete remaining equations. A numerical or analytic next attempt can now test the actual adjoint, solve for this exact affine target, or modify the physical input when the range/geometry blocks it. It cannot replace this work with a constant-speed auxiliary adjoint, a dense-range statement without a bound, or periodic frame data without the displacement period.

The topic remains incomplete. The same initial metric, actual material charts, complete closed field, all-phase reach and held-image requirements, and fixed-input refinement obligations remain in force.
