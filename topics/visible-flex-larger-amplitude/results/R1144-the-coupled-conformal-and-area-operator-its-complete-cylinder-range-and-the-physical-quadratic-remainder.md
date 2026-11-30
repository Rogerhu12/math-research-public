# R1144. The coupled conformal and area operator on the actual closed return, its complete cylinder range, and a physical correction with its full quadratic remainder

The remaining scalar in R1139 and R1143 can be changed by physical normal motion. Its normal coefficient has already entered the two conformal equations, however. The three equations must be solved together. We derive that operator on the same closed surface, including its principal type on the actual positive, negative and zero curvature pieces. On every genuine product cylinder of this construction we solve its entire periodic Cauchy problem explicitly. With both end collars held, its exact range is specified by two angular functions of radial moments. These are conditions on whole functions, even after the rectangular modulus and its one angular constant have been fixed.

The formulas also give actual supported Cartesian corrections of the closed surface, with both material periods and all seam jets. They do not change the initial metric used for comparison. Their finite metric is computed exactly, including the quadratic term. Thus a linear conformal and area correction is not counted as an exact finite correction, and the two original grip-transition bands of the macroscopic R1139 registration remain part of that registration's error.

## 1. One initial metric and one physical variation

Use the closed R1139 material torus and its initial immersion. In the unspliced rectangular registration, write
\[
 g_t=\Lambda_t\gamma,\qquad g_0=\Lambda_0\gamma,\qquad
 \gamma=da^2+db^2,\quad (a,b)\bmod(1,2R_*).
 \tag{1}
\]
Its exact relative metric error is \(|\Lambda_t/\Lambda_0-1|\). R1139's pointwise-held registration has the actual additional \(DK_t\) terms on two upper-cylinder bands. All formulas below involving a general \(g\) include those terms if that registration is used. Statements using (1) apply everywhere to the unspliced family, or to R1143's genuinely corrected family on the positive small phase interval proved there. They apply away from the two transition bands to the entire macroscopic pointwise-held family of R1139. These are separate choices of an actual immersion; their metrics are not interchanged.

Fix any such actual phase and call its immersion \(F\), induced metric \(g\), chosen unit normal \(n\), and second fundamental form
\[
 II_{ij}=n\cdot F_{ij},\qquad S=g^{-1}II,\qquad
 H=\tfrac12\operatorname{tr}S,\qquad B=II-Hg.
\]
The additional variation parameter below is \(\tau\). No differentiability of the original resistance root with respect to the external phase is used. An arbitrary Cartesian variation has the unique decomposition
\[
 W=dF(V)+fn,
 \qquad
 \dot g={\cal L}_Vg-2fII=2\operatorname{sym}\nabla V-2fII .
 \tag{2}
\]
Here covariant tensors and their contractions use the current actual \(g\). To verify the sign, differentiating \(n\cdot F_i=0\) gives \(n_i\cdot F_j=-II_{ij}\); differentiating \(F+\tau fn\) then contributes \(-2fII\). The tangential contribution is the Lie derivative.

Preserving the current conformal class to first order, with prescribed logarithmic area variation \(q\), is exactly
\[
 \operatorname{sym}_0\nabla V=fB,\qquad
 \operatorname{div}V-2Hf=q .
 \tag{3}
\]
Indeed these equations are equivalent to the complete tensor equation
\[
                         \dot g=qg.                                 \tag{4}
\]
For (1), \(q=\dot\Lambda/\Lambda=\partial_\tau\log dA_g\). If \(q=0\), (3) is precisely the linearized full isometry equation. If \(r=\Lambda/\Lambda_0\), the linear Newton target for equality with this same \(g_0\) is \(q=r^{-1}-1\) for a unit correction parameter. It is not an independently selectable normal displacement after the conformal equations have been solved.

On a pointwise-held open grip, (2) has \(W=0\), hence \(V=f=0\). A supported correction has to satisfy the same condition on every other collar it is intended to leave fixed. Integrating the second equation on the closed surface gives the necessary identity
\[
                      \int_M q\,dA_g=-2\int_M Hf\,dA_g.              \tag{5}
\]
The divergence has no period or boundary contribution for a genuine global vector field. This is only one integrated consequence of (3); the full equations remain pointwise.

## 2. The principal equation changes type on this particular return

At a nonumbilic point \(B\ne0\), the normal scalar is fixed algebraically by the first equation of (3):
\[
 f=\frac{\langle\operatorname{sym}_0\nabla V,B\rangle}{|B|^2}.
\]
The two remaining equations for the two tangential components are
\[
 \begin{split}
 \Pi_{B^\perp}(\operatorname{sym}_0\nabla V)&=0,\\
 \operatorname{div}V-\frac{2H}{|B|^2}
       \langle\operatorname{sym}_0\nabla V,B\rangle&=q .
 \end{split}                                                        \tag{6}
\]
At an orthonormal principal frame with curvatures \(\kappa_1\ne\kappa_2\), their principal parts can be written
\[
 \partial_2 V^1+\partial_1 V^2=0,\qquad
 \kappa_2\partial_1V^1-\kappa_1\partial_2V^2
                          =-\tfrac12(\kappa_1-\kappa_2)q .
 \tag{7}
\]
For the second formula, subtract the two diagonal equations
\(\partial_iV^i-\kappa_i f=q/2\) to solve for \(f\), then substitute. The characteristic determinant, up to a nonzero scalar factor, is
\[
                      -\kappa_2\xi_1^2-\kappa_1\xi_2^2.             \tag{8}
\]
Consequently this coupled problem is elliptic where \(K>0\), hyperbolic where \(K<0\), and degenerate where exactly one principal curvature vanishes. Eliminating only the trace-free normal coefficient, as in the two-equation problem of R1143, does not remove this third equation or its principal type.

These alternatives occur on the physical R1139 surface. Each of its two inserted passages has
\[
                K=-H_{\rm warping}''/H_{\rm warping}
                  =-\beta^2/H_{\rm warping}^2<0
\]
in its open negative-curvature part. The following conical exits and the true central product cylinders have \(K=0\) and nonzero rank-one second form. The total curvature of the two known negative passages is \(-2Lh_e\). The closed torus has total curvature zero, so the complementary actual return has total curvature \(2Lh_e>0\), including its actual seam repairs. This also follows by the boundary calculation of R1141, which here uses the same warping function and the reflected planar input of R1139. In particular some positive-curvature portion is required.

There are actual nonumbilic positive-curvature portions as well. Before the fixed \(O(\epsilon^2)\) repair, parameterize a curved section of the real return by arclength \(l\), with
\[
 F=C(s)+q(l)\nu(s)+p(l)e_z,\quad
 h=1+\kappa(s)q(l)>0,\quad
 p'=\cos\theta,\quad q'=-\sin\theta .
\]
Here \(\nu\) is the horizontal outward normal, \(T'=-\kappa\nu\), and the convex section has \(\theta'\ge0\). With normal \(p'\nu-q'e_z\), its principal curvatures are
\[
                  \kappa_1=-\kappa p'/h,\qquad \kappa_2=-\theta'.
 \tag{9}
\]
At the initial departure from its upper straight part, \(p'>0\). By continuity one can choose an actual point in the beginning of the smooth turn with \(0<\theta'<\frac12\min_s(\kappa p'/h)\): the turn starts with \(\theta'=0\) and eventually turns by a positive angle. Fix such an interior point with a positive strict margin. The actual oval has positive minimum curvature, and the phase interval is compact. The section point can be chosen sufficiently early so that the indicated bound holds uniformly in phase. Its curvatures in (9) are both negative and unequal. The single sufficiently small positive design \(\epsilon\) allowed in R1139 preserves these strict inequalities under its actual \(C^2\) repair. This choice fixes an input once; it does not shorten the macroscopic phase interval. This is an additional bound that may be included in the one-time small-parameter choice of R1139. If a numerical value of that design parameter has already been fixed independently, its positive-patch margin must instead be checked for that value; no change of the prescribed initial metric is authorized by this argument. The coupled operator and the cylinder range below hold for any admitted fixed value, and the positive total return curvature already proved above does not require this extra patch check. A treatment covering the construction therefore has to allow the change of type in (8).

No division by \(B\) is made at an umbilic. There (3) instead requires \(\operatorname{sym}_0\nabla V=0\), with \(\operatorname{div}V-2Hf=q\) still to be imposed. At a flat planar point \(II=0\), normal motion makes no first-order metric change. These cases are already covered by (2)–(4).

## 3. Complete solution on a genuine marked product cylinder

Take one of the actual open product cylinders
\[
 F(s,p)=C(s)+p e_z,\quad
 s\bmod L,\quad a\le p\le b,\quad \kappa(s)>0.
 \tag{10}
\]
For the lower cylinder use its own true arclength and period; this is a genuine change of coordinates on that physical cylinder. All calculations are in its actual intrinsic Euclidean metric \(ds^2+dp^2\). Choose the outward planar normal \(\nu\), and put
\[
                     W=uT+v e_z+f\nu.
\]
Since \(T_s=-\kappa\nu,\ \nu_s=\kappa T\), equation (4) becomes exactly
\[
              u_s+\kappa f=q/2,\qquad v_p=q/2,\qquad u_p+v_s=0.
 \tag{11}
\]
The same positive \(\kappa(s)\) appears at every height; it is the actual noncircular oval curvature, not a constant-circle replacement.

For periodic functions \(u_a(s),v_a(s)\), define
\[
 \begin{split}
 A(s,p)&=\int_a^p q(s,r)\,dr,\\
 I(s,p)&=\int_a^p(p-r)q(s,r)\,dr .
 \end{split}
\]
The unique solution of (11) with \(u(s,a)=u_a,\ v(s,a)=v_a\) is
\[
 \begin{split}
 v(s,p)&=v_a(s)+\tfrac12 A(s,p),\\
 u(s,p)&=u_a(s)-(p-a)v_a'(s)-\tfrac12 I_s(s,p),\\
 f(s,p)&=\frac{\tfrac12q(s,p)-u_a'(s)
                   +(p-a)v_a''(s)+\tfrac12 I_{ss}(s,p)}{\kappa(s)} .
 \end{split}                                                        \tag{12}
\]
This is obtained by two ordinary integrations of the second and third equations of (11); the first then fixes \(f\). Conversely direct differentiation verifies all three equations. Hence no other Cartesian solution with those two entrance components can alter the resulting normal component or the exit traces.

For \(\ell=b-a\), put
\[
 Q_0(s)=\int_a^b q(s,p)\,dp,\qquad
 Q_1(s)=\int_a^b(b-p)q(s,p)\,dp.
\]
The actual terminal displacement is
\[
 \begin{split}
 v_b&=v_a+\tfrac12 Q_0,\\
 u_b&=u_a-\ell v_a'-\tfrac12 Q_1',\\
 f_b&=\big(\tfrac12 q_b-u_a'+\ell v_a''
                                      +\tfrac12 Q_1''\big)/\kappa .
 \end{split}                                                        \tag{13}
\]
In particular prescribing an independent normal trace at either end requires its equality with (12) or (13). Merely matching the angular period does not impose these three actual spatial traces.

Suppose now that \(q\) is smooth, periodic and identically zero on neighborhoods of both end circles, and that \(W\) is to be zero on both such collars. Its entrance data are \(u_a=v_a=0\). Equations (12)–(13) show that a solution exists if and only if
\[
                          Q_0(s)=0,\qquad Q_1'(s)=0
                          \quad\hbox{for every }s.                    \tag{14}
\]
The second condition allows a constant \(Q_1\). Under (14), near the upper end \(A=0\) and \(I=Q_1\) is constant in both variables, so every component in (12) and all its derivatives vanish there. Near the lower end the same fact follows from the empty integrals. The constructed field therefore has a zero extension with all orders of spatial jets. This proves sufficiency for the full supported problem, as well as necessity. The physical position and its first and second derivatives match the unmodified rest of the torus at both interfaces.

All quantities in (12) are genuinely periodic. The Cartesian vectors \(T,\nu,e_z\) themselves have the original physical period, so \(W\) has a zero translational deck difference as a Cartesian function. No rotation-period calculation is substituted for that displacement assertion.

The conditions in (14) are two angular function conditions, with the harmless constant in the second. For example, a radial scalar \(q(p)\ge0\) with positive integral fails the first condition, even though it is completely periodic and has no nonzero angular Fourier mode. If one fixes only the entrance collar, (13) gives its nonzero axial displacement at the other end. More generally, two inputs with the same total integral of \(q\) over the cylinder can have different \(Q_0(s)\) and \(Q_1'(s)\). A single resistance parameter or one constant angular shift cannot cancel these arbitrary functions.


## 4. Whole-function controls, and the actual derivative cost

There is an infinite-dimensional explicit supported class in (14). If \(\phi(s,p)\) is any smooth periodic function supported away from the two end collars, set
\[
 \begin{split}
 q&=\phi_{pp},\\
 u&=-\tfrac12\phi_s,\qquad
 v=\tfrac12\phi_p,\qquad
 f=\frac{\phi_{ss}+\phi_{pp}}{2\kappa(s)} .
 \end{split}                                                        \tag{15}
\]
These are real Cartesian normal and tangential motions on (10). All three equations in (11) hold for every \((s,p)\), and the field is supported on the same cylinder. The whole angular function of \(\phi\) is free; no Fourier truncation is involved. If \(\phi=\chi(p)\) is a nonzero compactly supported radial bump, \(f=\chi''/(2\kappa)\) is nonzero somewhere, so this freedom genuinely changes the physical image to first order. More general \(\phi(s,p)\) gives a two-dimensional scalar and physical normal control. If desired one can support it in a proper angular interval as well.

For an arbitrary smooth periodic scalar \(q_{\rm raw}\) supported away from the end collars, there is also a complete explicit splitting into an attainable part and two actual compensating functions. Choose two fixed smooth radial bumps \(\rho_0,\rho_1\) in disjoint interior bands, with
\[
 \int_a^b\rho_j\,dp=1,\qquad
 \mu_j=\int_a^b(b-p)\rho_j(p)\,dp,\qquad \mu_0\ne\mu_1.
\]
For the actual moments \(Q_0,Q_1\) of \(q_{\rm raw}\), put
\[
 \alpha_0=\frac{Q_1-\mu_1Q_0}{\mu_0-\mu_1},\qquad
 \alpha_1=\frac{\mu_0Q_0-Q_1}{\mu_0-\mu_1},\qquad
 q_{\rm att}=q_{\rm raw}-\alpha_0(s)\rho_0(p)-\alpha_1(s)\rho_1(p).
 \tag{16}
\]
Both moments of \(q_{\rm att}\) are zero. Formula (12) gives its actual supported solution. Off the two compensating bands \(q_{\rm att}=q_{\rm raw}\) exactly. On the bands, the complete costs are the displayed two functions in (16). They cannot be omitted when taking a full-domain supremum. Here we set the permitted constant first moment to zero just to obtain a fixed linear splitting; (14) describes the slightly larger exact range. All constants in estimates for (16) depend on the fixed bump widths and their separated first moments. Shrinking those bands supplies no free uniform norm bound.

On a fixed cylinder, positive \(\min\kappa\) and bounded derivatives of \(1/\kappa\) give from (12), for every fixed integer \(k\ge0\),
\[
 \|W\|_{C^k}\le C_k\bigl(\|q\|_{C^{k+2}}
             +\|u_a\|_{C^{k+1}}+\|v_a\|_{C^{k+2}}\bigr).             \tag{17}
\]
The radial integrations are over the fixed physical interval. The two angular derivatives in \(I_{ss}\) are part of the real normal displacement. There is a corresponding anisotropic estimate using only the derivatives actually present in (12).

For zero entrance data, this two-angular-derivative loss is attained. Fix a nonzero smooth radial bump \(\chi\) in the interval, put \(k_n=2\pi n/L\), and prescribe
\[
                    q_n(s,p)=\chi''(p)\cos(k_n s).
\]
Both moments vanish. The unique solution is
\[
 u_n=\tfrac12 k_n\chi\sin(k_n s),\quad
 v_n=\tfrac12\chi'\cos(k_n s),\quad
 f_n=\frac{\chi''-k_n^2\chi}{2\kappa(s)}\cos(k_n s).                 \tag{18}
\]
For every fixed \(k\), \(\|q_n\|_{C^k}\le C_kn^k\), whereas
\(\|W_n\|_{C^k}\ge c_kn^{k+2}\) for all sufficiently large \(n\).
For the latter, multiply the last expression by the fixed \(\kappa\), evaluate at an interior height where \(\chi\ne0\), and differentiate \(k\) times in \(s\). Multiplication by the fixed smooth frame and by \(\kappa\) is bounded in \(C^k\), so the same lower bound follows for the Cartesian field. Formula (12) proves uniqueness, so another supported solution cannot avoid this cost. In particular a bound on the scalar's supremum alone does not bound even the size of the required normal displacement. This fact does not rule out estimates with derivative loss or a justified nonlinear scheme with additional regularity.

The potential used in the two-equation conformal problem is visible in (15). With the present outward normal convention it satisfies \(q=\phi_{pp}\). Its normal term has not remained an extra independent scalar once the potential has been selected.

## 5. Intrinsic curvature and all cylinder compatibility tests

A second derivation checks that (11) has retained the physical Gauss equation. For a smooth piece of the actual surface, under (2) the curvature variation is
\[
 \dot K=V\cdot\nabla K+\operatorname{cof}S:\nabla^2f+2HKf .
 \tag{19}
\]
Indeed normal motion has
\(\dot S=\nabla^2f+fS^2\) after identifying tangent bundles by the variation; the tangential part gives the Lie derivative of the scalar \(K\). Differentiating the determinant gives (19), since
\(\operatorname{tr}(\operatorname{cof}S\,S^2)=2HK\).
For (4), the two-dimensional conformal curvature formula gives
\[
                         \dot K=-qK-\tfrac12\Delta_gq.              \tag{20}
\]
It can also be checked by differentiating the Levi-Civita connection for \(\dot g=qg\). Thus every coupled solution obeys the actual linearized Darboux relation
\[
 \operatorname{cof}S:\nabla^2f+
       V\cdot\nabla K+2HKf=-qK-\tfrac12\Delta_gq .                   \tag{21}
\]
On the physical cylinder (10), \(S=\operatorname{diag}(-\kappa,0)\), so it reads
\[
                         f_{pp}=\frac{q_{ss}+q_{pp}}{2\kappa}.
 \tag{22}
\]
Differentiating (12) verifies (22) including the variable \(\kappa(s)\). On these true pieces the curvature formula therefore has the same principal degeneracy as (8).

The scalar Gauss equation by itself misses an end displacement. For example, for a radial \(q(p)\) of compact support with nonzero integral, \(f=q/(2\kappa)\) satisfies (22) and vanishes on both collars. Nevertheless the full solution has
\(v_b=\frac12\int q\,dp\ne0\); it cannot be zero on the terminal collar. This is an actual missing spatial condition, even on this simplest entire marked annulus.

There is a coordinate-invariant form of the remaining compatibility tests. A symmetric contravariant stress \(A^{ij}\) on a domain \(\Omega\) satisfies, for a variation zero on its boundary,
\[
 \frac12\int_\Omega A^{ij}\dot g_{ij}\,dA_g
     =-\int_\Omega(\operatorname{div}A)_jV^j\,dA_g
       -\int_\Omega f(A:II)\,dA_g .
 \tag{23}
\]
This follows directly by integration by parts in (2). If
\(\operatorname{div}A=0,\ A:II=0\), a necessary condition for (4) is
\[
                         \int_\Omega q\,\operatorname{tr}_gA\,dA_g=0.
 \tag{24}
\]
The same statement holds on the closed torus, or with support away from the fixed grip, with the boundary term included wherever the variation is not actually zero. A stress defined on only one piece cannot be silently extended through an interface without its traction term. This is why (24) must use the actual chosen free domain.

For the whole cylinder with held ends, all its moment conditions can be obtained with genuine stresses. Given arbitrary smooth periodic functions \(a_1(s),b_1(s)\), set
\[
 A^{ss}=0,\qquad A^{sp}=A^{ps}=a_1(s),\qquad
 A^{pp}=b_1(s)-(p-a)a_1'(s).
 \tag{25}
\]
Its divergence is exactly zero and \(A:II=0\), since \(II_{ss}=-\kappa\) is the only nonzero entry. Substitution in (24) yields
\[
 \int_0^L\left[b_1Q_0-a_1'(\ell Q_0-Q_1)\right]\,ds=0 .
 \tag{26}
\]
Arbitrary \(b_1\) gives \(Q_0=0\); then arbitrary \(a_1\) gives \(Q_1'=0\). Formula (12) proves these tests are also sufficient on this cylinder. This supplies its complete supported range, not just necessary zero-average conditions.

For a closed-surface correction on the curved return, (23) still uses the actual \(g,II\) there. The cylindrical stresses above provide exact tests for clamped cylinders. They are not asserted to be whole-torus stresses. In particular this calculation does not establish a global obstruction for the entire R1139 family, nor does it supply a full-return inverse. It identifies precisely what must be transported to the neighboring pieces if those end collars are freed.


## 6. The finite Cartesian field and its exact remaining Gram matrix

Let \(W\) be any supported solution of (12) on a true cylinder, extended by zero on the rest of the actual closed surface, and form the real immersion candidate
\[
                              F^\tau=F+\tau W .
\]
This changes the physical positions; it is not a declaration of new material coordinates. Direct multiplication, without omitting any quadratic term, gives
\[
                g^\tau=(1+\tau q)g+\tau^2(DW)^TDW .                 \tag{27}
\]
Write
\[
                  P=g^{-1/2}(DW)^TDWg^{-1/2}\ge0 .
\]
The full relative tensor with respect to the current \(g\) is
\((1+\tau q)I+\tau^2P\). In two dimensions the exact area ratio obeys
\[
 \frac{\det g^\tau}{\det g}
      =(1+\tau q)^2+\tau^2(1+\tau q)\operatorname{tr}P
                                   +\tau^4\det P .                 \tag{28}
\]
Unless its trace-free part happens to vanish, \(\tau^2P\) is also a new anisotropic error. Equations (27)–(28) show precisely why the linear range statement is not an exact finite solution of the conformal and area equations.

On a portion where the original \(g=rg_0\) is conformal to the *same fixed* initial metric, (27) is equivalently
\[
 g_0^{-1/2}g^\tau g_0^{-1/2}-I
                  =[r(1+\tau q)-1]I+\tau^2 rP .                    \tag{29}
\]
For example, choose a fixed interior band and set \(q_{\rm raw}=r^{-1}-1\) there, cut it off away from the end collars, and use (16) with compensating bumps outside that interior band. This is a fully specified physical correction determined by the actual scalar \(r\). On that band (29) becomes
\[
                 (1-\tau)(r-1)I+\tau^2 rP .                        \tag{30}
\]
Thus on any compact subset of it on which \(|r-1|\ge\delta>0\), the actual full operator norm strictly decreases for a sufficiently small positive \(\tau\). More precisely, if \(r\|P\|\le M\) there and
\(0<\tau\le\min(1,\delta/(2M))\), with the evident interpretation when \(M=0\), its new error is at most
\[
                           |r-1|-\tfrac12\tau\delta .
\]
This is a direct consequence of (30). The existence of such a nonzero-error subset is a condition on the actual \(r\); no unmeasured value of \(r\) on a particular lower collar is assumed. If it vanishes there, this particular target correction is zero there. Both functions in (16) and the complete remainder (29) still have to be measured on the compensating bands. A strict interior decrease does not imply a decrease of the supremum on the whole closed surface.

The same construction can be performed continuously throughout the actual macroscopic phase interval while preserving its initial metric and its pointwise grip. Use R1139's *pointwise-held* material registration and select a closed band inside its other true central product cylinder, away from all upper grip-transition corrections. This band exists with one common positive width. Use the true arclength of its actual inward parallel oval and its common circumference; the parallel remains strictly convex. Pull the field (12) back through the real material chart of that band, not through an independently imposed label at its two ends. The required chart, curvature and their finite derivatives depend continuously on phase on this smooth product region. Its angular period is common to the phases.

For definiteness one can choose
\[
                 \phi_t(s,p)=\sigma(t)\zeta(s)\chi(p)
\]
in (15), where \(\chi\) is a fixed smooth interior radial bump, \(\zeta\) is any fixed smooth periodic function, and \(\sigma\) is continuous, zero at \(t=0\), and nonzero on a specified later phase interval. The field is zero near both boundaries, so it defines one strong \(C^2\) family of Cartesian fields \(W_t\) on the entire fixed material torus. It has a nonzero normal component for, for example, nonzero constant \(\zeta\) and nonzero \(\chi\). More generally the actual target choice preceding (30), with the fixed splitting (16), also has \(W_0=0\) because \(r_0=1\). The local holomorphic charts on a smaller common true cylinder give the finite derivative continuity needed for this latter choice, as in R1139/R1143.

In either case use one sufficiently small, fixed, positive \(\tau\) and set
\[
                         F_t^\tau=F_t+\tau W_t.
\]
The original initial position is unchanged: \(F_0^\tau=F_0\). All comparisons are therefore still with its original \(g_0\). Both material periods and the full two-jets at the support boundaries agree with the original field, and the pointwise open grip is unchanged. The original upper transition bands are also unchanged, with their actual original errors still present. This construction does not extend R1143's small-phase globally conformal conclusion to a macroscopic interval.

Here the geometric stability is on the whole physical surface. R1139 supplied, at every phase, an embedded signed normal product through radius .153, with \(D_0<5.06\). For any fixed \(\rho=.1525<.153\), the normal products of \(F_t^\tau\) are uniformly \(C^1\)-close to the original ones as \(\tau\to0\), since \(W_t\) has uniform \(C^2\) bounds. Uniform local inverse boxes and the positive separation of all pairs outside those boxes, over the compact phase interval, preserve both immersion and global injectivity of this signed product for a common sufficiently small \(\tau\). Every nearest point to a compact smooth surface has a normal displacement, so the actual two-sided reach is then at least .1525, still greater than \(.03D_0\). This includes pairs of different cylinders and both sides of the surface.

If \(\tau\sup_t\|W_t\|_\infty<.00025\), the unaligned full-image held separation at the original endpoint remains greater than \(1.98-.00025\), and the original quotient separation under all Euclidean motions, including reflections, remains greater than \(.0005-.00025\). These follow from the Hausdorff triangle inequality and the unchanged initial image. The grip still has physical diameter greater than 2.3. One may satisfy this displacement bound and the normal-product bound with the same fixed \(\tau\). Its size is a genuine choice in this additional Cartesian correction, not a reduction of the original endpoint phase. Thus the complete formulas produce real new closed macroscopic fields on the original initial metric, with their entire Gram cost explicitly given by (27)–(29).

## 7. What is now determined for further correction

On the actual fixed geometry, the full conformal and area differential is (3), and its principal symbol is (8). It includes the genuine elliptic, hyperbolic and parabolic regions of the constructed return. On a full marked product cylinder, (12)–(14) give its exact supported range, the entire outgoing Cartesian trace, and genuine all-mode controls. The stress tests (25) recover exactly the same two functional conditions. A compact normal correction there has a real two-angular-derivative cost, as witnessed by (18), and its finite Gram cost is the exact nonnegative quadratic tensor in (27).

Consequently a whole-return solution still has to solve this coupled system through the actual curved regions with their real periods, grip and boundary data, and then control the finite remainder. A nonlinear iteration must keep the moment/traction conditions and the derivative bounds at its successive states; they do not follow from matching the original scalar modulus or from a bound on the current scalar's supremum. None of these local range calculations excludes a different physical return with sufficient controls. They also do not identify an actual whole-return right inverse or a convergence scheme to the required full metric tolerance.

### Sources within this topic

- [R1139: both marked returns, common modulus, true grip registration and whole geometry](R1139-a-joint-return-of-the-two-marked-exits-at-one-rectangular-conformal-modulus-with-a-pointwise-grip-on-the-same-closed-images.md).
- [R1141: actual cone-exit curvature integral, affine deck motion and oriented rulings](R1141-the-actual-cone-exit-curvature-debt-affine-holonomy-and-complete-oriented-ruling-data.md).
- [R1143: the real two-equation conformal correction and its local nonlinear scope](R1143-a-physical-correction-restores-both-conformal-equations-and-the-complete-held-circle-flux-on-the-doubled-curved-return.md).
