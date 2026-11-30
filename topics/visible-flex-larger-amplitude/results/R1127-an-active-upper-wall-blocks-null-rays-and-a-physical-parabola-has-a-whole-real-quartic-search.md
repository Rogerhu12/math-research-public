# R1127. An active upper Gram wall blocks every null straight ray; a physical parabolic coefficient path and a whole-real quartic exchange

Session: Astra-larger-e4e2a2bf-20261126. Date: 2026-11-30.

This result concerns the **actual shared Cartesian position coefficients**, with their material chart and target metric fixed. It explains a concrete failure of the proposed use of the R1122 negative pair curvature: killing every active first derivative and then searching a straight line can forbid every improving real step. It gives the correct second-order conditions, including a repeated two-by-two eigenvalue, an explicit finite-grid descent interval, the precise acceleration feasibility alternative, and a whole-real quartic replacement for the R1120 quadratic exchange. A separate positive-upper-wall dual identity can certify a floor on an entire specified affine coefficient space.

No numerical six-row Riesz matrix, active sign list, negative eigenvalue, feasible acceleration, or accepted field is reported here. Run138 stopped before its new solver, as recorded in its original terminal. Run139 is the separate, unchanged-budget attempt to recover the specified Run137 parent and execute that solver. The formulas below are for its successor and cannot be retroactively counted as Run139 measurements.

## 1. Actual source and fixed quantities

The original Run137 field is bound by source
08da3184f0dbbeab30044e039dd610e0d2f056dc, run 46348673087, job 141616891703.
Its background is
97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad,
target metric
fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7,
and complete material chart
f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23.
The recorded 96-span physical field is
7901ae16a7b63d52c26d195f2170e2e0ce113fb12e4c5fbaf6a4f5f5945941ff.
[R1122](R1122-the-original-marked-pair-imposes-a-physical-step-and-a-rank-six-quadratic-constraint.md)
uses two actual material observations of that field, not a pair fabricated from hashes.

The unchanged production kernels are:

| Complete source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| run138_continuous_ray.py | 6606 | 60fb3b109394d7ca407a2bc4147660fa3807513a | 80e5a1e2394f89f7ebf5a2dcce2143997718d29e7712c9e3cdeb32960e1c4171 |
| run138_spectral_exchange.py | 8381 | dbd5e55479a51d2b673631ef15a8b3dcfc56c5ce | 34345f0b67e52bb68d8cab62662b90a658e2e241a1a933837b3e5d0895c13793 |

Their original publication is source
984eff5e0a4812fd23eb23845e96b55032a305db. Run139's exact-parent production source is
f7de30e211a972f0b0b784141b13cc447d4e49f4, original run 46365051426.
The two kernels above are retained byte-for-byte there. See the
[Run139 request](../computations/run139-exact-parent-spectral-minimax-request.json)
for its complete source and fixed budget.

In those kernels the common-grid peak is divided by its own original peak, while every other original grid is divided by the largest of the original grid peaks. Thus each actual marked node has a fixed positive weight during a candidate search. The maximum over all nodes of all five original grids is exactly the joint normalized objective. The following notation permits any fixed positive weights and in particular these actual ones; it does not replace the five grids by the R1122 pair.

Fix one allowed finite real coefficient space \(V\), already incorporating its original boundary clamps, coordinate components, Fourier modes and radial spans. In a frozen orthonormal material frame for the fixed \(g\), write the true two tangent columns at node \(i\) as
\[
 A_i(C)\in{\mathbb R}^{3\times2},\qquad
 A_i(C_0+z)=A_i+L_i z.                                      \tag{1}
\]
The whitening, world frame, node and chart in (1) stay fixed. It is not a different material identification at each candidate. A real Cartesian correction in the stated space makes (1) affine; all occurrences of \(L_i z\) below use that same physical correction.

Put
\[
 Q_i(z)=(A_i+L_i z)^T(A_i+L_i z)-I,\qquad
 E(z)=\max_{i,\,s=\pm1}\lambda_{\max}\bigl(w_i sQ_i(z)\bigr),
 \quad w_i>0.                                               \tag{2}
\]
This is the full two-eigenvalue relative Gram operator on the specified node sets. At the original normalized starting point \(E(0)=1\); we write \(E_0=E(0)>0\) to keep the proofs general. Repeated marked sites in different groups retain their actual weights.

For a direction \(d\) define
\[
 B_i=L_i d,\quad
 J_i(d)=A_i^TB_i+B_i^TA_i,\quad K_i(d)=B_i^TB_i.               \tag{3}
\]
These are respectively its true tangent change, first Gram variation and positive-semidefinite quadratic Gram term. An active signed eigenvector is a unit \(v\) with
\[
          w_i s\,v^TQ_i(0)v=E_0.                            \tag{4}
\]
At a repeated eigenvalue every unit vector in the corresponding eigenspace matters. Sampling just one arbitrarily selected eigenvector is insufficient.

## 2. The exact obstruction to a null straight ray

Suppose (4) holds for the **positive upper wall** \(s=+1\), and its first variation in direction \(d\) is zero:
\[
               \ell_{i,v}(d)=2w_i(A_i v)\cdot(B_i v)=0.      \tag{5}
\]
Then for every real \(\alpha\), without a small-step assumption,
\[
 \begin{split}
 E(\alpha d)
 &\ge w_i v^TQ_i(\alpha d)v\\
 &=E_0+w_i\alpha^2|B_i v|^2
 \ge E_0.                                                  \tag{6}
 \end{split}
\]
The original vector \(v\) is a legitimate Rayleigh test at the new point even when the new eigenvector rotates. This is why a changing active eigenvector cannot evade (6).

Consequently a construction that projects \(d\) into the common nullspace of *all* active first-order rows cannot give a strictly improving straight ray whenever those rows include one genuine active upper wall. If \(B_i v=0\), (6) still gives equality as a lower bound and still excludes strict improvement. Neither a negative sign of \(\alpha\), a larger magnitude of \(\alpha\), nor the whole-real search of R1120 changes this conclusion.

This is conditional on an actual active positive wall. We have not measured that condition at the requested Run137 parent. A positive wall merely near the maximum is not enough for (6) with baseline \(E_0\). With a true margin \(m>0\) below \(E_0\), its lower bound is instead \(E_0-m+w_i\alpha^2|B_i v|^2\).

The R1122 signed-pair quadratic can be negative on the same \(d\). That only improves its necessary pair inequality; (6) shows why this does not imply improvement of the full objective. No conflict exists between the two statements.

For a concrete algebraic illustration, take two nodes, weight one, and positive definite initial Grams with diagonal entries \((3/2,1)\) and \((1/2,1)\). At each node let the sole change of the first tangent be normal to the initial tangent plane, with squared lengths \(\alpha^2\) and \(2\alpha^2\), respectively. Such tangent matrices are obtained from orthogonal coordinate columns in \(\mathbb R^3\). All first Gram variations vanish. The lower wall at the second node decreases initially from \(1/2\), but the first node gives the exact upper wall \(1/2+\alpha^2\). This is an algebraic example explaining the mechanism, not a substituted production input or a test gate.

## 3. A stronger, full affine-space upper-wall identity

There is a useful distinction between the null-ray obstruction and a true floor for the entire chosen space. Let finitely many actual upper Rayleigh walls be active at \(z=0\), indexed by \(a\), with physical data \(i_a,v_a,w_{i_a}\). Suppose
\[
 \lambda_a\ge0,\quad\sum_a\lambda_a=1,\quad
             \sum_a\lambda_a\ell_a=0\quad\hbox{as a linear functional on }V.
                                                                  \tag{7}
\]
Then for **every** \(z\in V\),
\[
 \begin{split}
 E(z)&\ge\sum_a\lambda_a w_{i_a}v_a^TQ_{i_a}(z)v_a\\
 &=E_0+\sum_a\lambda_a w_{i_a}|L_{i_a}z\,v_a|^2
 \ge E_0.                                                        \tag{8}
 \end{split}
\]
Each scalar wall is a convex quadratic, and its exact linear terms cancel by (7). The proof does not use a local approximation, a finite search interval or an assumed choice of path. Even a parabolic path in this same affine space cannot improve (8).

The identity is limited to the stated true space, chart, nodes, metric and active walls. It says nothing about an enlargement of \(V\), a physically different input, or an altered target fixed anew before a different experiment. It is not an unrestricted rigidity theorem. If it is eventually established for one original space, work must proceed in a larger actual space or a new actual input rather than claim the topic complete.

An approximately balanced floating multiplier is not (7). If its exact residual functional is \(r=\sum\lambda_a\ell_a\) and the positive physical Riesz form is \(S\), (8) gives only
\[
        E(z)\ge E_0+r(z)\ge E_0-\rho\|r\|_{S^{-1}}
                 \quad\hbox{when }\|z\|_S\le\rho.                \tag{9}
\]
For approximate activity, subtract also the weighted true activity gaps. A small printed residual without a true coefficient radius and numerical-error control is not a global floor certificate.

## 4. The actual parabolic coefficient path

To escape the obstruction in (6) one can use a real, independently chosen coefficient acceleration:
\[
              z(\sigma)=\sigma d+\sigma^2 a,\qquad Z_i=L_i a.    \tag{10}
\]
The symbol \(a\) is an allowed coefficient vector, not an independently adjustable value at each node. It obeys the same actual clamps and mode restrictions as \(d\). Its full Gram is exactly
\[
 \begin{split}
 Q_i(z(\sigma))={}&Q_i(0)+\sigma J_i(d)
       +\sigma^2\{J_i(a)+B_i^TB_i\}\\
 &+\sigma^3(B_i^TZ_i+Z_i^TB_i)+\sigma^4 Z_i^TZ_i.                \tag{11}
 \end{split}
\]
In particular the mixed cubic term and the positive quartic term cannot be dropped in the actual line search or saved-child reconstruction.

For a simple active eigenvalue of \(M_0=w_i sQ_i(0)\), let \(v\) be its top unit eigenvector, \(v_\perp\) its other unit eigenvector, and
\[
 \gamma=\lambda_{\max}(M_0)-\lambda_{\min}(M_0)>0.
\]
Set
\[
 H=w_i sJ_i(d),\quad V_2=w_i s\{J_i(a)+B_i^TB_i\},\quad
 T_3=w_i s(B_i^TZ_i+Z_i^TB_i),\quad T_4=w_i sZ_i^TZ_i.
\]
An elementary expansion of the two-by-two characteristic equation gives
\[
 \lambda_{\max}(M(\sigma))
       =E_0+\sigma h+\sigma^2\beta+O(\sigma^3),                  \tag{12}
\]
where
\[
 h=v^THv,\qquad
 \beta=v^TV_2v+\frac{|v_\perp^THv|^2}{\gamma}.                  \tag{13}
\]
For completeness, write the eigenvector as \(v+\sigma b v_\perp+O(\sigma^2)\). The perpendicular first-order equation is
\(\gamma b=v_\perp^THv\). Substitution into the top equation gives (13). Simplicity makes the characteristic root smooth on a neighborhood; section 6 below gives a direct finite inequality instead of relying on the remainder notation.

If \(\Delta_i\) is the gap of the unweighted \(Q_i(0)\), (13) is
\[
 \boxed{\displaystyle
 \beta=w_i\left[
 s\{2(A_iv)\cdot(Z_iv)+|B_iv|^2\}
 +\frac{|v_\perp^TJ_i(d)v|^2}{\Delta_i}\right].}                \tag{14}
\]
The spectral rotation term has a **positive sign for both signed walls**. Its sign is not changed with \(s\). The weight in its denominator is already accounted for in (14).

Thus the simple-wall quadratic costs before acceleration are
\[
 c_{i,+}(d)=w_i\left[|B_iv|^2+
                 \frac{|v_\perp^TJ_i(d)v|^2}{\Delta_i}\right]\ge0,
 \qquad
 c_{i,-}(d)=w_i\left[-|B_iv|^2+
                 \frac{|v_\perp^TJ_i(d)v|^2}{\Delta_i}\right].   \tag{15}
\]
The lower-wall cost may be negative, but a negative \(-|B_iv|^2\) alone is not enough; its true spectral rotation term must be paid. The acceleration contributes its original first-order row
\(\ell_{i,s,v}(a)=2w_i s(A_iv)\cdot(Z_iv)\).

In particular, when \(h=0\) for an upper wall, a feasible acceleration has to compensate a nonnegative cost. This is the specific coefficient coupling absent from a null straight ray. The path (10) is a search through candidate complete physical fields; \(\sigma\) is not the topic's physical flex parameter. No differentiability in that physical time is assumed by this optimization argument.

## 5. A repeated initial eigenvalue is a matrix condition

If the signed wall is active and \(M_0=E_0 I\), expansion at just one unit vector is invalid. Write its same matrices \(H,V_2,T_3,T_4\) as above. Its right first directional derivative is \(\lambda_{\max}(H)\).

If \(H\) has a positive eigenvalue, this wall increases to first order for positive \(\sigma\). If \(H\prec0\), it strictly decreases to first order and requires no critical second-order condition. In the remaining case \(H\preceq0\) with nonzero kernel \(K\), its critical second coefficient is
\[
           \lambda_{\max}\left((P_KV_2P_K)|_K\right).           \tag{16}
\]
Here \(P_K\) is the actual orthogonal projection onto the entire kernel. A sufficient strict second-order condition is negativity of this compressed form. It is not necessary to force \(H=0\) on the negative eigenspace.

To prove (16) in the only nontrivial two-dimensional case, diagonalize \(H\) as \(\operatorname{diag}(0,-\gamma_1)\), \(\gamma_1>0\), and divide \(M(\sigma)-E_0I\) by \(\sigma>0\). The resulting matrix is
\[
        H+\sigma V_2+\sigma^2T_3+\sigma^3T_4.
\]
Its simple top eigenvalue has first derivative \(v^TV_2v\) on the kernel of \(H\). Multiplying back by \(\sigma\) gives (16); the off-diagonal coupling to the negative first eigenspace contributes at order \(\sigma^3\), not at order \(\sigma^2\). If \(H=0\), the second coefficient is the largest eigenvalue of the full \(V_2\), exactly as (16) states.

For implementation, a merely small printed spectral gap is not mathematically zero. A small-gap branch may use a direct matrix inequality from (11), or a proved interval classification. It must not divide an uncertain near-zero gap, silently impose a finite tolerance as an exact degeneracy, or select a single vector from a two-dimensional critical eigenspace and declare the other paid.

## 6. A complete finite-grid local descent theorem with explicit control

Assume that \(d,a\) have been obtained in the actual common space. At every simple active signed wall require \(h\le0\), and require \(\beta<0\) wherever \(h=0\). At every repeated active wall require \(H\preceq0\), and negativity of (16) if \(H\) has kernel. These are sufficient conditions for constants \(\eta>0,\epsilon>0\) such that
\[
           E(z(\sigma))<E_0-\eta\sigma^2
                   \quad(0<\sigma\le\epsilon).                \tag{17}
\]
This theorem includes **all** active branches on **all** original grids. The inactive branches are protected by their own actual positive margins, not discarded on the assumption that one reported extremizer is representative.

Here is a fully finite bound. All matrix norms in this section are operator norms. For a simple active branch work in its initial eigenbasis and put
\[
 k=|H_{12}|,\quad U=\|V_2\|+\|T_3\|+\|T_4\|,\quad
 T=\|H\|+U+\eta,
\]
\[
 C=\|T_3\|+\|T_4\|
       +\frac{2kU+U^2}{\gamma}
       +\frac{2T(k+U)^2}{\gamma^2}.                            \tag{18}
\]
For \(0<\sigma\le1\) with \(\sigma T\le\gamma/2\), the lower-right entry of
\[
               S_\sigma=(E_0-\eta\sigma^2)I-M(\sigma)
\]
is at least \(\gamma/2\). Its off-diagonal magnitude is at most
\(\sigma(k+\sigma U)\). The elementary inequality
\[
       \frac1{(S_\sigma)_{22}}\le
                   \frac1\gamma+\frac{2\sigma T}{\gamma^2}
\]
then gives the exact Schur-complement lower bound
\[
 (S_\sigma)_{11}
       -\frac{|(S_\sigma)_{12}|^2}{(S_\sigma)_{22}}
 \ge -\sigma h-\sigma^2(\beta+\eta)-\sigma^3 C.                 \tag{19}
\]
Every term through degree four in (11) is included. For a critical branch choose \(\eta\) with \(\beta\le-4\eta\), and require \(\sigma C\le\eta\). Its Schur complement is then at least \(2\eta\sigma^2>0\). For \(h<0\), it suffices instead to require
\[
             \sigma(|\beta+\eta|+C)\le-h/2.                    \tag{20}
\]
The Schur complement is then positive. Zero denominators in bounds with a zero numerator impose no restriction.

For a repeated active branch with \(H\prec0\), write \(\lambda_{\max}(H)=-h_0<0\); the sufficient bound
\[
             \sigma(U+\eta)\le h_0/2                          \tag{21}
\]
gives strict positivity of \(S_\sigma\). For rank-one negative semidefinite \(H\), diagonalize as in section 5, choose the common \(\eta\) with \( (V_2)_{11}\le-4\eta\), and require
\[
 \sigma(U+\eta)\le\gamma_1/2,\qquad
 \sigma\left(\|T_3\|+\|T_4\|+\frac{2U^2}{\gamma_1}\right)\le\eta.
                                                                  \tag{22}
\]
Apply the Schur complement to
\(-H-\sigma(V_2+\eta I)-\sigma^2T_3-\sigma^3T_4\).
Its top Schur complement is at least \(2\eta\sigma>0\), which proves the required inequality after multiplying by \(\sigma\). If \(H=0\), choose \(V_2\preceq-4\eta I\) and
\(\sigma(\|T_3\|+\|T_4\|)\le\eta\). These cover every repeated case.

Finally an inactive signed branch has actual margin
\(m=E_0-\lambda_{\max}(M_0)>0\). With
\(T_0=\|H\|+\|V_2\|+\|T_3\|+\|T_4\|\), the condition
\[
                   \sigma(T_0+\eta)\le m/2                    \tag{23}
\]
ensures its largest eigenvalue remains strictly below \(E_0-\eta\sigma^2\).
There are finitely many nodes and two signs per node. Take the minimum of all these positive bounds and 1. Choose \(\eta>0\) below one quarter of every required strict critical quadratic margin; if there are no critical branches, choose any positive \(\eta\) and reduce \(\epsilon\). Equations (18)–(23) prove (17) without an unspecified exchange of limits or a uniformity assumption across unexamined nodes.

These are mathematical sufficient inequalities, not an instruction to insert a new eligibility test before the original science. A successor may construct candidates with them and still evaluate the full original objective directly. Approximate floating satisfaction has to be reported as such.

## 7. What it means to find one common acceleration

For simple critical branches, (14) has the form
\[
                  \beta_b(d,a)=\ell_b(a)+c_b(d).              \tag{24}
\]
Here \(b\) ranges over all actual simple active branches with zero first variation. Once \(d\) is fixed, the strict acceleration problem is a **single coupled system**
\(\ell_b(a)+c_b(d)<0\) in \(a\in V\). It is not a separate choice of a tangent acceleration at each marked site.

For this finite scalar system define
\[
 {\cal D}=\{\mu_b\ge0:\ \sum_b\mu_b=1,\
                         \sum_b\mu_b\ell_b=0\text{ on }V\}.    \tag{25}
\]
If \({\cal D}\) is empty, the strict system is solvable. If it is nonempty, the strict system is solvable if and only if
\[
                     \max_{\mu\in{\cal D}}\sum_b\mu_b c_b(d)<0.
                                                                  \tag{26}
\]
Necessity follows by multiplying (24) by any \(\mu\) and summing. For sufficiency, the finite linear program
\(\inf_a\max_b(\ell_b(a)+c_b)\) has dual (25). When (25) is nonempty, a bounded linear-program value is attained and equals the displayed maximum; strict negativity supplies a common negative margin. If (25) is empty, the strict homogeneous alternative gives an \(a_0\) with every \(\ell_b(a_0)<0\), and a sufficiently large positive multiple dominates the finite \(c_b\). Equivalently, both conclusions follow by separating the finite affine image \(\{\ell(a)+c\}\) from the open negative orthant; its nonnegative separating normal is precisely (25). This also covers dependent or zero rows.

Repeated critical eigenspaces add the matrix inequalities of (16), not just one scalar row. In two dimensions these can be enforced as true negative-semidefinite constraints with a strict margin, or represented by their entire circle of Rayleigh tests. Formula (26) as written is the finite **simple-branch** alternative; it is not claimed to solve a finite scalar surrogate for an omitted repeated matrix constraint.

A coefficient-radius or geometry restriction on \(a\) adds a real constraint and changes the feasibility alternative. The unconstrained statement does not promise a small Riesz norm or a useful macroscopic step. In particular large \(a\) can make the valid interval in section 6 very small. That fact cannot be hidden by reporting only a favorable sign in (26).

The six actual Riesz rows of R1122 can seed a direction \(d\) with negative signed-pair curvature. They do not supply the \(\ell_b,c_b\) for every active spectral wall. A practical coupled search must compute the actual signs, gaps, tangent increments and these rows from the same field. It can also seek a first direction for which all critical upper walls already decrease strictly and only lower critical rows remain zero. It must not use the all-upper-null straight ray ruled out in section 2.

## 8. The whole-real quartic Rayleigh bound

For the same actual path (10), fix any node, sign and unit material vector. Write
\[
             u=A_i v,\quad b=B_i v,\quad c=Z_i v.
\]
Its exact signed weighted Rayleigh polynomial is
\[
 \begin{split}
 p_{i,s,v}(\sigma)=w_i s\{&
 |u|^2-1+2(u\cdot b)\sigma
 +(|b|^2+2u\cdot c)\sigma^2\\
 &+2(b\cdot c)\sigma^3+|c|^2\sigma^4\}.                       \tag{27}
 \end{split}
\]
For every real \(\sigma\), \(p_{i,s,v}(\sigma)\le E(z(\sigma))\).
At any fixed \(\sigma\), an actual maximum eigenvector and its actual sign attain equality for a controlling node. The negative sign, the cross cubic term and the acceleration contribution to the quadratic term are all necessary.

There is a finite, measured interval containing **every** potentially improving real step. If at one original node and unit vector \(c\ne0\), any step with \(E(z(\sigma))\le E_0\) satisfies the upper-wall inequality
\[
          |u+\sigma b+\sigma^2 c|\le
                         M=\sqrt{1+E_0/w_i}.
\]
The reverse triangle inequality gives
\(\sigma^2|c|-|\sigma||b|-|u|\le M\), hence
\[
 \boxed{\displaystyle
 |\sigma|\le R=
 \frac{|b|+\sqrt{|b|^2+4|c|(|u|+M)}}{2|c|}.}                   \tag{28}
\]
This argument does not require a positive discriminant in a lower-wall cut and does not arbitrarily restrict the search to positive or unit steps. A larger rigorously bounded radius is allowed.

If every \(Z_i\) vanishes on every original node but some \(B_i v\ne0\), the corresponding exact bound is
\[
                   |\sigma|\le (|u|+M)/|b|.                  \tag{29}
\]
If both \(B_i\) and \(Z_i\) vanish at every node, the finite-grid objective is constant along this path and gives no strict finite-grid descent. A field could still change between grid nodes, which is precisely why this statement must not be promoted to a whole-continuum result. In a floating implementation a nonzero \(Z_i\) that is merely small cannot simply be discarded; one must either bound its true quartic contribution or use (28).

## 9. Global minimization of a finite quartic envelope and exact exchange

Start with any finite collection of the true polynomials (27), optionally also the constant zero, and define
\[
             m_N(\sigma)=\max_{1\le j\le N}p_j(\sigma),
                         \qquad -R\le\sigma\le R.              \tag{30}
\]
It is a lower bound for the true finite-grid objective throughout the interval. Its global minimum is attained at an endpoint, a real root of \(p_j'\), or a real root of \(p_j-p_k\) for two distinct polynomials, with a constant interval handled by its endpoints. The proof is complete: away from pair crossings one fixed polynomial supplies the upper envelope on each connected open interval. An interior minimum there is stationary unless that polynomial is constant. At a change of active branch two values coincide. Identical polynomials are identified and add no roots. Derivative degrees are at most three; crossing degrees are at most four.

This is a mathematical global minimizer statement, not an assertion that an arbitrary floating quartic routine has correctly isolated every root or ordered every envelope value. The original floating Rayleigh search and any finite-budget successor must keep that numerical scope explicit.

At an exact minimizer \(\sigma_N\) of (30), evaluate **all** original nodes and both true eigenvalues. Add a controlling polynomial (27), which is tangent in value to the true objective there. Put
\[
 L_N=\min_{[-R,R]}m_N,\qquad
 U_N=\min\{E(z(\sigma_k)):k\le N\text{ evaluated}\}.
\]
Then \(L_N\) is nondecreasing, \(U_N\) is nonincreasing, and
\[
        L_N\le\min_{\mathbb R}E(z(\sigma))\le U_N               \tag{31}
\]
once the starting value and the bound (28) or (29) have been included. Outside that interval a value below \(E_0\) is impossible, and the evaluated starting point already has value \(E_0\). This accounts for the entire real line, not a selected component around zero.

There is also a finite tolerance argument. On the compact interval, all polynomials (27), for all finitely many original nodes and all unit \(v\), have a common derivative bound \(L\). For example take the maximum of the absolute coefficient bound
\[
        |c_1|+2R|c_2|+3R^2|c_3|+4R^3|c_4|.
\]
The coefficient family is compact because the material unit circle is compact and the node set is finite. The true maximum is itself \(L\)-Lipschitz. If a prior cut was added at \(x\), then at \(y\)
\[
          E(z(y))-p_x(y)\le 2L|y-x|.                          \tag{32}
\]
Therefore, at an iteration for which \(U_N-L_N>\delta>0\), the current point has distance \(>\delta/(2L)\) from every point that has already supplied an exact controlling cut. Otherwise its point gap would be at most \(\delta\), contradicting \(U_N-L_N>\delta\). Only finitely many such separated points fit in \([-R,R]\); for \(L>0\) their number is bounded by \(1+\lfloor4LR/\delta\rfloor\), with an immaterial endpoint adjustment if equality is used. If \(L=0\), every polynomial and the objective are constant and the first evaluation resolves the problem.

Thus exact whole-grid separation with exact finite-envelope minimization terminates at every positive objective tolerance. It does not promise that 24 floating exchanges attain that tolerance. A repeated floating separator, a root-finding loss, an unresolved sign, a budget stop or a negative numerical lower/upper gap is a recorded numerical limitation, not an exact optimization certificate.

## 10. Saved coefficients, geometry and the remaining completion requirements

A candidate selected at a real \(\sigma\) must be saved as the **actual**
\(C_0+\sigma d+\sigma^2 a\). Replacing it by a straight coefficient update, omitting the cubic term during scoring, or evaluating a different interpolant afterward would invalidate (11) and (27). Its independent reread uses the same chart, target and original node sets. The unwhitened R1122 material pair must be reconstructed with its true material Jacobian rather than confuse its literal vector with a whitened eigenvector.

The strict finite-grid theorem gives a real mathematical descent when its true hypotheses hold. It does not prove a particular candidate satisfies them, establish convergence to \(10^{-6}\), or bound any point outside the finite grids. Continuous Gram certification, original whole-geometry certification on each accepted actual child, the all-time global reach, grip, whole-image held distance and full Euclidean quotient requirements remain separate obligations. Continuity of a strict geometric margin can justify a sufficiently small actual perturbation only when that margin is itself already established for the same full parent; it supplies no numerical certificate for an arbitrary selected larger step.

The immediate actionable change is precise. A successor should distinguish genuine active upper and lower walls, use the real six-row pair information only as a direction seed, solve the coupled acceleration problem when upper null walls require it, and evaluate the exact quartic path on all original grids before the original whole-geometry acceptance. Run139 retains its already published science unchanged. None of the present alternatives permits stopping the overall topic at a partial result or treating an affine-space obstruction as the README conclusion.
