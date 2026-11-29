# R981. The torsion is a true constrained action gradient, and removing the three translations costs no power of the metric error

Fix one sufficiently small positive \(\epsilon\) in R973 and its actual embedded \(F_0\). Use the entire negative-curvature material cylinder \(M=S^1\times[u_-,u_+]\) and the exact two-row embedding family \(\widehat F_\theta\) of R975. For each genuine compact normal-area registration on this cylinder let \(n,\alpha=R\,dF_0,\mathcal P\) be the actual normal map, parallel lift coframe and three Cartesian translation integrals of R977. Every \(\alpha\) has the prescribed three inner products at the original material label. The scalar obstruction to its being a differential is the normal two-form \(\tau=n\cdot d\alpha\). We show that it is the differential of a real scalar functional in the precise Hamiltonian sense below. On the actual full cylinder, any constrained critical point on the nondegenerate three-translation level solves all three metric and both-rim conditions. We then construct an entire phase branch on this exact level with \(\|\tau\|_\infty=O(\epsilon^5)\); the original R977 construction gave \(O(\epsilon^3)\) there. The construction measures the small directional errors which make the improvement possible. A critical point on every phase of that branch has not been obtained.

## What is closed before solving the scalar equation

Use the orientation of R977 so \(n^*d\sigma\) is the same positive area form for all the registrations. All target calculations take place on the *material sheet* of the initial normal map with its pulled-back round metric and orientation. Maps may overlap as maps to the unit sphere. The sheets for these calculations stay distinct; the small registrations are genuine diffeomorphisms of \(M\). Each equals the identity in both collars, as does its parallel lift. The exterior surface is unchanged. In an orthonormal tangent frame at the current target write
\[
           \alpha=A\,dn,\qquad A_{ij}=\langle \alpha((dn)^{-1}e_j),e_i\rangle .
\]
The matrix \(A\) generally lacks symmetry. The exterior covariant derivative \(D\alpha\), its tangent-plane component, vanishes because \(R\) intertwines the initial and actual target tangent connections and \(D^0 dF_0=0\). The ordinary ambient exterior derivative \(d\alpha\) can still be nonzero. In round-metric coordinates the first identity is
\[
       \nabla_i A_{kj}=\nabla_j A_{ki}.
\]
From differentiating \(n\cdot\alpha=0\) one gets
\[
        \tau=q\,n^*d\sigma,\qquad q=A_{21}-A_{12}.
\]
Here \(q\) on the right is evaluated at the current target. Define \(C=\operatorname{cof}A=(\operatorname{tr}A)I-A^T\), including for nonsymmetric \(A\). Then
\[
      \nabla_j C_{ij}
           =\nabla_i A_{jj}-\nabla_j A_{ji}=0,\qquad
      C-C^T=qJ,\qquad Jv=n\times v .                                  \tag{1}
\]
These assertions are tensorial. Taking a positively oriented orthonormal frame parallel at the single point in question proves them from the two preceding identities.

For a smooth compactly supported Hamiltonian \(h\) on the target sheet use \(X_h=-J\nabla h\), so \(\iota_{X_h}d\sigma=dh\). Postcompose the normal registration by its local flow with parallel fiber lift equal to the identity at the lower end. The ambient angular velocity is \(\Omega_h=\nabla h+hn\), as in R977. The two fibers on both collars stay fixed. At fixed old labels,
\[
 \dot n=\Omega_h\times n,\quad
 \dot\alpha=\Omega_h\times\alpha,\quad
 \dot\tau=n\cdot (d\Omega_h\mathbin{\wedge_{\times}}\alpha)
           =[C:(\nabla^2h+hI)]\,n^*d\sigma.                            \tag{2}
\]
Indeed the terms involving \(\Omega_h\times d\alpha\) cancel the variation of the unit normal, whereas \(d\Omega_h=(\nabla^2h+hI)\,dn\). Evaluate the two cross products on the ordered columns \(e_1,e_2\) to get the contraction in (2). The area form remains fixed. This identity is valid at current nonclosed coframes, so the full nonlinear scalar of R977 is being differentiated.

Use \(\{h,k\}=J\nabla h\cdot\nabla k\). Define the one-form on the local compact Hamiltonian registration space by
\[
                       \eta_z(h)=\int_M (h\circ n)\,\tau .            \tag{3}
\]
The notation \(h\circ n\) here and below means evaluation at the target label, with its actual sheet. In particular \(\int_M(h\circ n)\tau=\int hq\,d\sigma\) after registration. For two fixed target functions put
\[
             I(k,h)=\int k\, C:(\nabla^2h+hI)\,d\sigma .
\]
Integrate by parts in the second index of \(C\) using (1); the symmetric zero-order term cancels in the difference. Thus
\[
 I(k,h)-I(h,k)
    =-\int \nabla h^T (C-C^T)\nabla k\,d\sigma
    =\int q\,\{h,k\}\,d\sigma .                                      \tag{4}
\]
No boundary terms enter for compact Hamiltonians. Meanwhile the derivative of \(k\) evaluated on the moving normal along \(h\) is \(X_h k=-\{h,k\}\). The bracket of the two fields of postcomposition is represented by \(-\{h,k\}\): Cartan's identity gives \(\iota_{[X_h,X_k]}d\sigma=d(X_h k)\), and on maps the fields act by evaluation at the current image, giving this same bracket. Equations (2)–(4) yield
\[
 d\eta(h,k)=-2\int q\{h,k\}\,d\sigma
               +I(k,h)-I(h,k)+\int q\{h,k\}\,d\sigma=0 .              \tag{5}
\]
One may restrict the proof throughout to any smooth finite-parameter family of registrations and apply (5) to its ordinary pullback one-form. Thus there is no need to assume a general infinite-dimensional Poincaré theorem with unspecified regularity.

For precision, use the small generating-function chart (4)–(5) of R977. For the path \(t z\), \(0\le t\le1\), let \(h_t\) be its uniquely normalized compact target Hamiltonian. To see compactness directly, at the old fixed \((s,p)\) choose the new mixed coordinate \(P_t\) from \(p=P_t+t z_s(s,P_t)\). At an arbitrary variation \(\dot z\), direct differentiation of \(p=P+z_s,\ S=s+z_P\) gives
\[
           h(S,P)=\dot z(s,P).
\]
In fact \(d h(\partial_S)=\dot z_s/(1+z_{sP})=-\dot P\), and the derivative at fixed \(S\) in the \(P\)-direction is \(\dot z_P-\dot z_s z_{PP}/(1+z_{sP})=\dot S\). Thus the displayed formula uses the zero constant on both collars. Define the actual functional
\[
      {\cal I}(z)=\int_0^1\eta_{t z}(h_t)\,dt .                       \tag{6}
\]
For a smooth curve of generators with variation represented by \(h\), applying (5) on its homotopy square \(t z(\lambda)\) proves \(d{\cal I}(h)=\eta_z(h)\). The zero edge of that square is constant. Finite spatial regularity with at least the derivatives in (1)–(5) suffices by direct differentiation or compact interior smoothing in these explicit generating-function coordinates. In particular all differentiations against smooth tests below are classical for the R975 branch. Formula (6) is defined on actual registrations in a chart, without taking a formal series in \(\epsilon\).

Fix one station \(s_*\). The derivative \(D{\cal P}\) of the translation integral is supported on the target image of its transverse trace. It is exactly R977 (12). At a near-identity point where \(D{\cal P}\) maps onto \(\mathbb R^3\), consider its zero level. A test \(h\) in the kernel is the tangent to a true curve in the level: add three fixed smooth compact flows with invertible real \(3\times3\) derivative there and use the ordinary implicit function theorem for their finite parameters. If \({\cal I}\) is critical on this level, (3) vanishes on all such tests. In particular it vanishes on every test supported outside the indicated trace. The trace is one compact regular curve in the material sheet. Its complement is dense. The continuous density \(q\) must be zero there and hence everywhere, including on the curve and in both boundary collars. Conversely \(q=0\) makes every first variation vanish. R977 then gives the full position and both fixed collars by integrating the closed one-form using the three zero translations. Alternatively, writing the constrained derivative as three translation multipliers, the smooth density equals a distribution supported on that one curve; it must be zero, and surjectivity kills all multipliers. These are sufficient and necessary conditions at an actual constrained critical point. The functional is generally indefinite since the principal symbol in (2) is hyperbolic at a solution.

## Quantitative registration that respects the actual transverse direction

Return to the genuine finite-\(\epsilon\) R975 positions, writing \(\widehat F\) for a phase and using \(A,B,C,R,H,H_0\) now exclusively for the metric symbols in R977 (1). In particular \(A=|F_{0,u}|=|\widehat F_u|\), \(B=g_{su}/A\), \(C=B/A\), \(R=B_u-A_s\). Write \(T_0=F_{0,u}/A,\ \widehat T=\widehat F_u/A\) and complete the positively oriented tangent frames with \(E=n\times T\). If the orientation of the normal has to be reversed in passing from one convention to the other, the same fixed global sign multiplies both spin forms and leaves all following estimates unchanged. With the convention of R977 (1), the difference of their spin forms is
\[
 \delta\omega=\widehat\omega-\omega_0=a\,du+b\,ds,\quad
 a=R(1/H-1/H_0),\qquad b=(H-H_0)_u/A+C a .                          \tag{7}
\]
Take \(\delta=\|H-H_0\|_{C^3}\). The difference is zero on both true collars. On the fixed R975 phase family \(\delta=O(\epsilon^5)\), \(R=O(\epsilon)\) in \(C^2\), by the unchanged ruled geometry at order zero and the spatial norms of R975. Thus \(\|a\|_{C^2}\le C_1\epsilon\delta,\ \|b\|_{C^2}\le C_1\delta\). All norms in this calculation are on the fixed complete material cylinder.

Interpolate the two true connection covectors on the material by
\(\omega_t=\omega_0+t\delta\omega\). Its curvature \(d\omega_t\) is the convex combination of the two signed normal areas with their common sign and fixed uniform positive absolute lower bound. Define the genuinely supported vector field and its flow by
\[
       \iota_{V_t}d\omega_t=-\delta\omega,\qquad
                    \dot\phi_t=V_t\circ\phi_t,\qquad\phi_0=I .         \tag{8}
\]
This uses only the two given immersions; intermediate \(\omega_t\) need not be the connection of any intervening immersion. The scalar denominator in (8) and its needed spatial derivatives are uniformly bounded, including its inverse. In particular
\[
       \|V_t^s\|_{C^1}\le C_2\epsilon\delta,\qquad
       \|V_t^u\|_{C^1}\le C_2\delta .
\]
The flow fixes the collars, uses the full station period, and satisfies \(\phi_1^*d\widehat\omega=d\omega_0\). Moreover
\[
 \phi_1^*\widehat\omega-\omega_0=-d\lambda_1,\qquad
       \lambda_t=-\int_0^t[\omega_v(V_v)]\circ\phi_v\,dv .
\]
Indeed Cartan's formula and (8) cancel the nonexact terms in the derivative of \(\phi_t^*\omega_t\). The angle \(\lambda_t\) vanishes identically on both collars. Since the \(u\)-component of \(\omega_t\) is \(O(\epsilon)\) and its \(s\)-component is \(O(1)\), \(\lambda_t=O(\epsilon\delta)\) in \(C^1\).

Set \(n=\widehat n\circ\phi_1\), and define the target unit radial frame by the value at \(t=1\) of
\[
     U_t=\cos\lambda_t\,\widehat T(\phi_t)+
                               \sin\lambda_t\,\widehat E(\phi_t).
\]
The fiber isometry sending \(T_0\) of the original \(F_0\) to this final vector, and its companion to the corresponding final companion, preserves both connections and equals the identity in both collars. The moving vector starts at \(U_0=\widehat T\). Its normal map and lift therefore give a small compact R977 generator; no final constant needs to be cut off. For \(0\le t\le1\) the covariant angular velocity of the displayed transported vector is
\[
       (\widehat\omega-\omega_t)(V_t)\circ\phi_t
                    =(1-t)\delta\omega(V_t)\circ\phi_t=0 .             \tag{9}
\]
The last identity follows by applying (8) to \(V_t\). Thus its actual ambient derivative is purely normal,
\[
              \dot U_t=-[U_t\cdot d\widehat n(V_t)\circ\phi_t]\,
                                      \widehat n(\phi_t).              \tag{10}
\]
This exact cancellation is the reason the translations cost no power of the error.

At fixed station \(s_*\) use the original donor axes \(T_{\rm d},B_{\rm d},N\) of R977. We have \(\widehat T\cdot\widehat n_u=O(\epsilon)\) since at the reference ruled surface \(X_{uu}=0\). Also \(|U_t-\widehat T(\phi_t)|=O(\epsilon\delta)\) and \(\widehat n_s=O(1)\). It follows from (8) that the magnitude in square brackets in (10) is \(O(\epsilon\delta)\). At every intermediate point starting on this station, the true normal has \(N(s_*)\)-component \(O(\epsilon)\). At \(X\) it is zero on this whole transverse curve, and variation of station in (8) is \(O(\epsilon\delta)\); variation of \(u\) does not change the leading great-circle plane at the original station. Using \(\widehat F_u=A\widehat T\) and integrating over the fixed \(u\)-interval, whose ends are the true prescribed positions, gives
\[
   |{\cal P}\cdot T_{\rm d}|+|{\cal P}\cdot B_{\rm d}|
                  \le C_3\epsilon\delta,\qquad
              |{\cal P}\cdot N|\le C_3\epsilon^2\delta.                \tag{11}
\]
Independently, the full coframe is \(O(\delta)\) from \(d\widehat F\) in \(C^1\): in the latter two true frames the only metric-row difference before registration is \(H-H_0\) times \(\widehat E\,ds\); registration and rotation change the frame by \(O(\delta)\) in \(C^1\). Thus its actual torsion is \(O(\delta)\) in \(C^0\).

The three compact Hamiltonians of R977 (12)–(14) are constructed on this actual registered transverse trace. Their same proof applies: the frame and trace differ from the true \(\widehat F\) data by \(O(\delta)\) in \(C^1\). For \(\delta=O(\epsilon^5)\), after using the first-order curved trace this changes none of the positive limiting matrix. In the fixed axes of (11), let \(D_\epsilon=\operatorname{diag}(\epsilon,\epsilon,\epsilon^2)\). The derivative of \(D_\epsilon^{-1}{\cal P}\) with respect to the three actual flow parameters has bounded inverse at zero, uniformly throughout the phase interval. Its second derivatives are bounded by \(C_4\epsilon^{-2}\) on a fixed small parameter neighborhood, from the bounded finite-parameter derivatives of the physical compact flows. Equation (11) means its value at zero has norm at most \(C_5\delta\), rather than \(C_5\delta/\epsilon^2\). The contraction using its inverse at zero therefore works on the radius \(C_6\delta\) ball as soon as \(C_7\delta/\epsilon^2<1/2\); this holds here. The correction is continuous in phase and zero for the initial phase. The corrected area-preserving registration fixes both collars with their physical lifts exactly. We have now proved, at the original fixed positive \(\epsilon\) and the original material labels,
\[
 {\cal P}=0,\quad
 \|R dF_0-d\widehat F_\theta\|_{C^1}
      +\|n-\widehat n_\theta\|_{C^1}
      +\|\tau\|_{C^0}\le C_8\delta,\qquad \delta=O(\epsilon^5).         \tag{12}
\]
In particular the three-row exact-metric coframe remains nontrivial at the terminal phase. Constants on this branch are fixed by the actual chosen donor and compact phase set. For any other branch the same estimate requires the uniform leading-edge rank of R977 and the listed bounds on the underlying data and their geometric frame; making a metric residual small alone does not establish those hypotheses.

## A further exact residual variation

There is also a simple diagnostic of attempts to find a critical point by lowering the squared scalar error. Put \({\cal E}=\frac12\int q^2\,d\sigma\). The area is fixed, so at any sufficiently regular current coframe its variation is \(I(q,h)\). The difference from \(I(h,q)\) by (4) is \(\int q\{h,q\}\,d\sigma=\frac12\int\{h,q^2\}\,d\sigma=0\). Consequently
\[
              D{\cal E}(h)=\int h\, C:(\nabla^2q+qI)\,d\sigma .        \tag{13}
\]
For a less regular residual the left-hand expression \(I(q,h)\) against a smooth test is well-defined; its distributional rewriting uses integration by parts, with the product \(q\,dq=d(q^2)/2\) at the present regularity. The displayed classical form applies whenever \(q\) has two continuous derivatives. A stationary squared residual can therefore satisfy a hyperbolic homogeneous equation; this criterion has a different conclusion from the exact variational statement (3). At a point where the action (6) is not stationary and \(q\ne0\), a test of one sign supported off the single station trace changes the actual action while exactly preserving the three translations along its compact flow. Indeed a flow identically the identity near that entire trace leaves its integral unchanged, and continuity of \(q\) supplies a neighborhood on which the first variation has strict sign. This is a finite variation of genuine all-row coframes. It does not give compactness of a minimizing sequence or a connected manifold of critical points.

The unresolved step is to obtain the required continuum of nontrivial constrained critical points, equivalently zero torsion throughout the band, at one fixed initial metric, and then to pay the macroscopic normalized inequalities. Formula (12) reduces a genuine error in the previous construction from order three to order five without changing \(\epsilon\), the physical metric or either rim. No numerical experiment was performed for this deduction.
