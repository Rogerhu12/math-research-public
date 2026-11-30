# R1122. The original Run137 material pair imposes a physical step size and a rank-six quadratic condition

The completed Run137 already supplied a rigorous two-phase obstruction for its **unchanged** position: the two true squared tangent lengths cannot both be within \(10^{-6}\) of any common material metric. That lower bound is not new here and is not an obstruction to changing the physical field. This result turns the original, now exactly located pair into a necessary size of a genuine Cartesian correction and into an exact low-rank quadratic constraint on shared position coefficients. It also distinguishes a failure of first-order repair from the existence of a finite second-order repair in a specified affine position space.

## 1. Actual source and two marked evaluations

The original run is 46348673087, job 141616891703, ordinary main source 08da3184f0dbbeab30044e039dd610e0d2f056dc, science PID 2814, actual scientific exit 0. The numerical search accepted no new position. Its final W192 representation
\[
 76851d722b4bd997ba3567241f13cbeb03b5ffb18877500c75570a443c7a14b0
\]
is the exact nesting of actual W96
\[
 7901ae16a7b63d52c26d195f2170e2e0ce113fb12e4c5fbaf6a4f5f5945941ff,
\]
over the physical background 97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad. The target and material chart are respectively fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7 and f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23. These are identities of complete actual objects, not values with which to invent missing state. Their complete original reconstruction sources and parameters are in the Run137 request and terminal record. Run138 has its own actual original reconstruction and source, and is not presumed to have produced a child at the time of this result.

The complete correlated Gram report has 9089 bytes, SHA256 8de1f643064583ea1def0abb28a8365f070bc1da7a5077da3f3ac63c45514434 and Git blob 73905789a13dc4cf0b2a3ea6ced15115d3048335. The original writer's record in the original public job log was restored in its original order and matched those whole bytes. The log itself has 181840 bytes and SHA256 56a3fc19c374c47ed6cb66b9620f38af1d5b9172e02e81ac2101e4e88650c6c3. The large original log was read on its original host; the full report is below the text-size limit. The certificate and reproducible numerical arrays remain original runner output, rather than being copied into this topic.

Its last-depth common-material pair uses the exact normalized radial address
\[
 t_*=\frac{214506763968220055360839843288449}
             {10384593717069655257060992658440192},
\]
the literal physical material tangent
\[
 v=(175083/1048576,\ 1),
\]
and half-sector indices 151 and 331 with \(n=1024\). The actual half-sector rule is \(q_i=(i+\tfrac12)\pi/(3n)\), so these two angles are
\[
 q_A=303\pi/6144,\qquad q_B=663\pi/6144,\qquad q_B-q_A=15\pi/256 .
\]
Use the original common-material phase registration when evaluating this pair. In particular the two numbers are not unrelated different material points, nor are the two entries of \(v\) normalized Gram coordinates. The same original phase action and chart identify the two evaluated vectors with the images of a single material tangent in two phases; an ambient phase rotation does not change either length. A genuinely changed phase action would require its own checked identification.

Write these old world tangent vectors as \(A_0,B_0\), and their squared lengths as \(a_0,b_0\). The whole certificate gives
\[
 a_0\ge1.0686913331550272,\qquad b_0\le1.0679990592977027 .
\]
For all following arithmetic we deliberately weaken these to the unambiguous rational inequalities
\[
 a_0\ge L=\frac{10686913}{10000000},\qquad
 b_0\le U=\frac{10679991}{10000000}.                                \tag{1}
\]
Thus no interpretation of a displayed decimal as an outward endpoint is needed in the new bounds. The original pair's lower error was .0003239935274524454. The report's different full relative-Gram point lower bound .00032678321939306787 is not assigned these two addresses: its maximizing point was not recorded.

## 2. Necessary actual changes at one of the two phases

Let \(A_1,B_1\) denote the vectors in a new actual field at these same marked evaluations. Suppose a single positive material metric \(g\), whether the old target or another one, has relative operator error at most \(\varepsilon<1\) at both events. For \(d=g(v,v)>0\),
\[
 (1-\varepsilon)d\le |A_1|^2,|B_1|^2\le(1+\varepsilon)d .
\]
Consequently
\[
 (1-\varepsilon)|A_1|^2-(1+\varepsilon)|B_1|^2\le0.                 \tag{2}
\]
Subtracting (2) from the old contrast and using (1) proves
\[
 (1-\varepsilon)(a_0-a_1)+(1+\varepsilon)(b_1-b_0)
 \ge (1-\varepsilon)L-(1+\varepsilon)U.                            \tag{3}
\]
For \(\varepsilon=10^{-6}\), the right side is exactly
\[
 R=\frac{6900633096}{10^{13}}=.0006900633096 .
\]
Since the two positive weights in (3) sum to two, at least one of
\[
 a_0-a_1,\qquad b_1-b_0
\]
is at least \(R/2=.0003450316548\). This is a required signed change in a genuine physical squared tangent length. Replacing a target metric, a normalization or a certificate threshold does not supply it.

There is also a metric-independent necessary Cartesian derivative change. Set
\[
 \kappa_\varepsilon=\sqrt{\frac{1+\varepsilon}{1-\varepsilon}},\quad
 e_A=|A_1-A_0|,\quad e_B=|B_1-B_0|.
\]
The triangle inequality and (2) give
\[
 \sqrt L-e_A\le |A_1|
 \le\kappa_\varepsilon |B_1|
 \le\kappa_\varepsilon(\sqrt U+e_B).
\]
Therefore
\[
 \max(e_A,e_B)\ge
 \frac{\sqrt L-\kappa_\varepsilon\sqrt U}{1+\kappa_\varepsilon}.       \tag{4}
\]
At \(10^{-6}\) this is strictly greater than .000165. An elementary rational check is enough: \(\sqrt L>1.033775\), \(\sqrt U<1.033441\), and \(\kappa_\varepsilon<1.000002\). Hence the numerator in (4) exceeds .000331933118, whereas
\(.000165(2.000002)=.00033000033\). The quantity is a world derivative applied to the specified physical material tangent; it is not a displacement norm, not a curvature norm, and not a normalized reach ratio.

No new field is produced by these inequalities. In particular they do not say that the needed changes are too large to make. They locate a real amount which a successful new field must pay.

## 3. The full coefficient condition, without a first-order substitution

Fix any actual affine family of clamped Cartesian position fields based at this parent,
\[
 F_z=F_0+\sum_{j=1}^N z_j P_j.
\]
The spatial and material phase maps in this statement are fixed to their true original meanings. If the two original evaluations of the derivatives of the basis fields are the real \(3\times N\) matrices \(L_A,L_B\), then
\[
 A(z)=A_0+L_Az,\qquad B(z)=B_0+L_Bz .
\]
The necessary contrast (2) is exactly
\[
 C(z)=c_0+\ell^\mathsf T z+z^\mathsf T Qz\le0,                      \tag{5}
\]
where
\[
 \begin{split}
 c_0&=(1-\varepsilon)|A_0|^2-(1+\varepsilon)|B_0|^2\ge R,\\
 \ell&=2[(1-\varepsilon)L_A^\mathsf T A_0
                     -(1+\varepsilon)L_B^\mathsf T B_0],\\
 Q&=(1-\varepsilon)L_A^\mathsf T L_A
                     -(1+\varepsilon)L_B^\mathsf T L_B .
 \end{split}                                                       \tag{6}
\]
The exact rank of \(Q\) is at most six. It need not be positive semidefinite. Discarding its negative part changes the feasible set; using only \(\ell^\mathsf T z\) changes it again. This constraint is in addition to the three relative-Gram entries at both events and all other points, all physical boundary jets and the complete geometry constraints.

For a genuine direction \(z=\alpha d\), (5) is the exact scalar quadratic
\[
 c_0+\alpha\,\ell^\mathsf T d+\alpha^2 d^\mathsf TQd\le0.            \tag{7}
\]
All its permitted real intervals are found from its two roots or its linear and constant special cases. They include negative steps when applicable. Intersecting them with the bounded all-real search interval of R1120 provides a necessary filter for a candidate which is intended to reach the \(10^{-6}\) endpoint. It is not a reason to reject an intermediate field merely because that intermediate field has not yet reached the endpoint. Nor does satisfaction of (7) prove a decrease of the full maximum error.

For example, if \(\ell^\mathsf T d=0\) and \(d^\mathsf TQd<0\), the contrast is repaired along that line once
\[
 |\alpha|\ge\sqrt{c_0/(-d^\mathsf TQd)}.
\]
There was no first-order contrast improvement along either sign of the direction. Conversely if \(\ell=0\) and \(Q\) is positive semidefinite on the entire specified coefficient space, no field in that affine space can repair this pair. This last assertion is an exact algebraic obstruction for that space and those two frozen evaluations; it says nothing about another physical input or a larger, different position space. Neither case has been numerically asserted for Run138.

## 4. A necessary correction norm using the actual physical Riesz map

Let \(S\) be any specified positive definite matrix defining a physical coefficient norm \(\|z\|_S^2=z^\mathsf T Sz\), for instance the actual clamped Sobolev form already used by the numerical source. Define
\[
 L_*=\sqrt{\ell^\mathsf T S^{-1}\ell},\qquad
 \mu=\max\{0,-\lambda_{\min}(S^{-1/2}QS^{-1/2})\}.
\]
For \(\|z\|_S\le\rho\), Cauchy–Schwarz and the spectral bound give
\[
 C(z)\ge c_0-L_*\rho-\mu\rho^2\ge R-L_*\rho-\mu\rho^2.
\]
Thus any endpoint satisfying (2) necessarily has
\[
 \|z\|_S\ge
 \begin{cases}
 \displaystyle \frac{2R}{L_*+\sqrt{L_*^2+4\mu R}},&\mu>0,\\[6pt]
 R/L_*,&\mu=0,\ L_*>0 .
 \end{cases}                                                       \tag{8}
\]
If both \(L_*\) and \(\mu\) vanish, there is no such endpoint in this affine space. The rationalized first expression avoids subtracting nearly equal square roots.

Only six derivative representers are needed for the potentially negative spectral part. Let
\[
 {\cal L}=\begin{pmatrix}L_A\\L_B\end{pmatrix},\qquad
 J=\operatorname{diag}((1-\varepsilon)I_3,-(1+\varepsilon)I_3).
\]
Then \(Q={\cal L}^\mathsf T J{\cal L}\). With the actual Gram matrix
\(G={\cal L}S^{-1}{\cal L}^\mathsf T\), the nonzero spectrum of
\(S^{-1/2}QS^{-1/2}\) is that of \(G^{1/2}JG^{1/2}\) on its support. This follows from a singular-value decomposition of \({\cal L}S^{-1/2}\); zero singular directions are retained as zero eigenvalues. It is a real symmetric six-dimensional eigenproblem. The same physical inverse gives \(L_*\).

The numerical values of \(L_*,\mu\), the actual matrices \(L_A,L_B\), and any resulting correction remain to be evaluated on the reconstructed parent. A hash or a pair of tangent lengths cannot supply those derivatives. R1120's existing full-grid separation and actual entire-geometry consumer remain responsible for the other constraints. An observed positive directional gradient, a negative eigenvalue in (6), or a finite-model solution would each answer a different question; none by itself is a completion certificate.

The completed six directions and thirteen positive trial steps of Run137 keep exactly their old scope. Run138 continues its original all-real, full-grid production unchanged. These parent-specific conditions provide a concrete constraint and scale for a later actual solve or for interpreting its returned children, without relabeling a target metric or borrowing a different parent's geometric certificate.
