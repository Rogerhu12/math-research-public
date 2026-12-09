# Local compensation for the actual Darboux test term

This note supplies exact identities and estimates for the localized ordinary-coordinate test-Hessian term in [the complete R628 second variation](2026-12-09-e68bc6c3-R628-two-complete-darboux-second-variations.md). It also gives the corresponding identity for its original weak flux. The projected equation can replace the expensive second radial derivative of the field without discarding its angular return. The identities do not certify a numerical nonlinear ball or a zero of the remaining physical matching equations.

All integrals below use the original normalized angular measure. The parameter along the Gauss Taylor segment is fixed while each identity is applied; integration in that parameter, including the factor \(1/2\) for a second derivative, remains separate.

## 1. Fixed material coordinates and the two distinct starting terms

Work on a material cylinder \(I\times\mathbb T\), with coordinates \((\tau,\theta)\). Let \(A=A^T\) be the **actual** coefficient matrix on this region. Require \(A\in W^{1,\infty}\), \(|\det A|\ge\delta>0\), and use smooth functions first. Piecewise smooth tests with the trace conditions below are also allowed. No positivity of the full matrix \(A\) is assumed. The assumption \(A\in W^{1,\infty}\) does not follow merely from a proposed \(C^2\) neighborhood for an unknown field whose Hessian defines \(A\). One may use a separately verified, fixed base matrix and price its true equation differences; otherwise this coefficient regularity must itself be justified. Put
\[
 g=\nabla h,\qquad p=Ag,\qquad e=\tfrac12 g^TAg,\qquad
 b_i=\sum_j\partial_jA_{ji},\qquad
 c_i=\tfrac12g^T(\partial_iA)g,\qquad
 L_Au=\operatorname{div}(A\nabla u).
\]
In particular \(e\) may be negative. Let \(j\) be the scalar density of the ordinary Hessian term, let \(\chi\in C^1_c(I)\), and put
\[
 d=\frac{\chi j}{\det A},\qquad
 H_\chi(h,q)=-\int\chi j\,g^T\operatorname{cof}(D^2q)g,\qquad
 W_\chi(h,q)=-\int\chi j\,\nabla q\cdot\operatorname{cof}(D^2h)g .
\]
The local cutoff \(\chi\) in this note is independent of any cutoff used earlier to define a typed operator.

In the original conformal coordinates the ordinary-coordinate density is \(j=J/w^2\). The Christoffel part of the covariant Hessian, the other scalar terms, metric terms, original free normals and complete polar rows retain their separate prices from the preceding calculation.

Neither \(H_\chi\) nor \(W_\chi\) is, by itself, the weighted strong determinant \(\int\chi j q\det D^2h\). For example that determinant need not vanish for constant \(q\) and varying \(\chi j\); both terms defined here do. No derivative of a varying density is to be dropped by replacing one starting expression with another.

Two pointwise two-dimensional identities are
\[
 p\otimes p-2eA=-\det A\,g^\perp\otimes g^\perp,\qquad
 (L_Ah)p-A\nabla e
       =\det A\,\operatorname{cof}(D^2h)g+(b\cdot g)p-Ac.
 \tag{1}
\]
Here \(g^\perp=(-h_\theta,h_\tau)\). The first follows by multiplying out a symmetric two-by-two matrix. For the second, use
\(\nabla e=(D^2h)p+c\) and
\((A:D^2h)A-A(D^2h)A=\det A\,\operatorname{cof}(D^2h)\).
These are algebraic identities at each point; they do not invoke an approximate equation or require differentiating \(A\) twice.

## 2. Compensation of the test-Hessian term

For a smooth cell \(\Omega\),
\[
 H_\chi
 =-\int_\Omega d(p\cdot\nabla q)L_Ah
   -\int_\Omega de\,L_Aq+\int_\Omega R_H+B_H,
 \tag{2}
\]
where
\[
\begin{aligned}
 R_H={}&-(p\cdot\nabla d)(p\cdot\nabla q)
 -d\,\nabla q\cdot\big((p\cdot\nabla A)g-Ac\big)\\
 &+e\,\nabla d\cdot A\nabla q
 +2de\,b\cdot\nabla q,\\
 B_H={}&\int_{\partial\Omega}
 d\big((p\cdot n)(p\cdot\nabla q)-e\,A\nabla q\cdot n\big).
\end{aligned}
\]
The notation \((p\cdot\nabla A)g\) means
\(\sum_i p_i(\partial_iA)g\).

For a direct proof, the first identity in (1) writes the left side as
\(\int d(p^TD^2q\,p-2e A:D^2q)\).
Integrate the derivative in \(p\cdot\nabla(p\cdot\nabla q)\).
The remaining derivative of \(p\) is
\((p\cdot\nabla)p=(p\cdot\nabla A)g+A\nabla e-Ac\).
Integrating the \(A\nabla e\) term once gives (2). This proves every sign and every boundary term in (2) using only first derivatives of \(A,d\).

Suppose the true \(h,\nabla h,A,d,q,q_\theta\) have common traces at an internal radial circle, while
\([q_\tau]=q_\tau^{\rm right}-q_\tau^{\rm left}\).
The sum of the two cell boundary terms in (2) is
\[
 -d(p_\tau^2-eA_{\tau\tau})[q_\tau].
 \tag{3}
\]
The original twice-integrated weak flux already contributes
\(-\chi j\,h_\theta^2[q_\tau]\). When localizing that original interface term by the same \(\chi\), its sum with (3) is exactly
\[
 -de A_{\tau\tau}[q_\tau],
 \tag{4}
\]
because \(p_\tau^2-2eA_{\tau\tau}=-\det A\,h_\theta^2\).
Thus the old radial jumps have not vanished. They have a different explicit coefficient. If a coefficient or a first field trace is allowed to jump, retain its full two one-sided boundary expressions instead; (3) then cannot be used.

The outer expression \(B_H\) is retained whenever the cutoff or field reaches an actual outer boundary. Choosing \(\chi\) to vanish near the ends of \(I\) removes those local outer terms, without altering the original free-cut and polar contributions on the complement.

## 3. The weak-flux form and the cutoff account

Applying the second identity in (1) directly gives
\[
\begin{aligned}
 W_\chi={}&-\int d(p\cdot\nabla q)L_Ah-\int de\,L_Aq\\
 &-\int e\,\nabla d\cdot A\nabla q
   +\int d(b\cdot g)(p\cdot\nabla q)
   -\int d(Ac)\cdot\nabla q+B_W,\\
 B_W={}&\int_{\partial\Omega}de\,A\nabla q\cdot n .
\end{aligned}                                                     \tag{5}
\]
Its internal boundary is directly (4). This formula can be cheaper than (2), but it must replace the weak flux, not the already integrated Hessian term alone.

For comparison, the exact conversion with \(\omega=\chi j\) is
\[
 W_\chi
 =H_\chi-\int(g^\perp\cdot\nabla\omega)(g^\perp\cdot\nabla q)+B_0,
 \qquad
 B_0=\int_{\partial\Omega}
 \omega\big(h_\theta^2q_\tau-h_\tau h_\theta q_\theta\big)n_\tau .
 \tag{6}
\]
The angular boundary vanishes by periodicity. This formula includes the term with \(\nabla\chi\). In particular, if the part with \(\chi\) is evaluated by (5) and the part with \(1-\chi\) by (6), their combined **transition** quadratic is
\[
 \frac{j}{\det A}
 \left(e\,\nabla\chi\cdot A\nabla q
       -(p\cdot\nabla\chi)(p\cdot\nabla q)\right).
 \tag{7}
\]
It can be priced as one signed quadratic form on its real transition region. It must not be omitted, or added once in each of two incompatible decompositions. Formula (2) applied to the already localized \(H_\chi\) avoids changing the earlier separate \(\nabla j\) term; its own \(\nabla d\) still includes the derivative of the cutoff.

## 4. A legal projected equation and the full angular return

Let \(E_N\) be the real span of \(1,\cos(3n\theta),\sin(3n\theta)\), \(1\le n\le N\), and let \(\Pi=\Pi_N\) be its ordinary angular \(L^2\) projection. Suppose \(h(\tau,\cdot)\in E_N\), and set \(a=A_{\tau\tau}\). On the actual support assume
\(0<a_{\min}\le a\le a_{\max}\). Define
\[
 T=\Pi a|_{E_N},\qquad Cw=T^{-1}\Pi(aw).
 \tag{8}
\]
Thus \(C\) is the orthogonal projection in \(L^2(a\,d\theta)\).
The full \(A\) may still be indefinite. If the physical sign convention gives \(A_{\tau\tau}<0\), replace \(A\) everywhere by \(-A\), and replace its equation source by \(-f\). Both identities (2) and (5) are unchanged by this simultaneous sign reversal; \(p,e,b,c,L_A\) all reverse sign and \(\det A\) does not. This makes the positive weight in (8) unambiguous. Write
\[
 R(h)=2A_{\tau\theta}h_{\tau\theta}+A_{\theta\theta}h_{\theta\theta}
                  +b_\tau h_\tau+b_\theta h_\theta .
\]
Then \(L_Ah=ah_{\tau\tau}+R(h)\) and
\[
 \langle L_Ah,w\rangle
 =\langle\Pi L_Ah,Cw\rangle+\langle R(h),w-Cw\rangle.
 \tag{9}
\]
Indeed \(h_{\tau\tau}\in E_N\), and \(a(w-Cw)\) is orthogonal to that entire space. This retains every frequency generated by multiplying the full coefficient and the fields. It is not a replacement of \(A\) by its finite Fourier truncation.

In (2) or (5) use the actual \(w=d(p\cdot\nabla q)\).
If the projected equation is \(\Pi L_Ah=f\), the first term of (9) is the action of the **complete actual** \(f\) on \(Cw\). Its forcing, potential, true parameter columns, high-field coupling, gauge or phase distribution and any residual of an approximate solve must all remain in that \(f\). A scalar volume source can be priced by an \(L^2\) pairing; a merely weak source requires \(Cw\in H^1\). The equality remains valid by density whenever these pairings and the displayed terms are defined. A radial \(H^1\) estimate alone does not supply this test regularity.

For the original conforming tests with jumps in \(q_\tau\), the function \(w=d(p\cdot\nabla q)\), and usually \(Cw\), also has radial jumps. A cellwise derivative estimate does not make it a legal global \(H^1\) test. In that case use a smooth replacement with its full price, or the actual cellwise source together with all its physical interface terms. A broken test must not be inserted into the original global \(H^{-1}\) bound.

For \(i=\tau,\theta\), differentiation of (8), using that \(\Pi\) commutes with both derivatives and \(E_N\) is closed under angular differentiation, gives
\[
 T\,\partial_i(Cw)
   =\Pi\!\left(a\,\partial_iw+(\partial_i a)(w-Cw)\right).
 \tag{10}
\]
Put \(\ell_i=\|\partial_i\log a\|_\infty\), and write \(\|\cdot\|_a\) for the angular weighted norm. Consequently
\[
 \|Cw\|_a\le\|w\|_a,\qquad
 \|\partial_i(Cw)\|_a
       \le\|\partial_iw\|_a+\ell_i\|(I-C)w\|_a .
 \tag{11}
\]
When \(w\in H^1\), after integration in \(\tau\) one useful ordinary estimate is
\[
 \|Cw\|_{H^1}
 \le\sqrt{a_{\max}/a_{\min}}\!
  \left(\|w\|_{H^1}
       +\sqrt{\ell_\tau^2+\ell_\theta^2}\,
                  \|(I-\Pi)w\|_{L^2}\right).
 \tag{12}
\]
The weighted projection minimizes the weighted distance, so
\(\|(I-C)w\|_a\le\|(I-\Pi)w\|_a\), which proves (12).
There is also
\(\|Cw\|_{L^2}\le\sqrt{a_{\max}/a_{\min}}\|w\|_{L^2}\).
No fixed maximal angular-frequency factor is needed in these estimates.

The angular return in (9) has the exact further reduction
\[
 \langle R(h),w-Cw\rangle
 =\langle a(I-\Pi)(R(h)/a),w-Cw\rangle .
 \tag{13}
\]
In particular,
\[
 |\langle R(h),w-Cw\rangle|
 \le a_{\max}\|(I-\Pi)(R(h)/a)\|_2\,
                   \|(I-\Pi)w\|_2 .
 \tag{14}
\]
Thus an angularly constant multiplier in any of
\(2A_{\tau\theta}/a,\ A_{\theta\theta}/a,\ b_\tau/a,\ b_\theta/a\)
creates no return. For a threefold periodic multiplier \(m\), an integer
\(0\le r\le N\), and \(u=u_{\rm low}+u_{\rm edge}\in E_N\), where the low part has
orders at most \(N-r\), a valid bound is
\[
 \|(I-\Pi)(mu)\|_2
 \le\left(\sum_{|k|>r}|\widehat m_k|\right)\|u_{\rm low}\|_2
       +\|m\|_\infty\|u_{\rm edge}\|_2 .
 \tag{15}
\]
This follows because the product of orders at most \(r\) and \(N-r\)
stays in \(E_N\). Apply it separately to the actual four differentiated
fields in \(R(h)/a\). The edge term remains even when it is large.
For the original 355 nonnegative angular modes, \(N=354\); neither the
full test nor the actual field is replaced by just its soft band.

## 5. Direct usable bounds and the limits of this result

For explicit bounds let
\[
 D=\|d\|_\infty,\quad D_1=\|\nabla d\|_\infty,\quad
 M=\|A\|_{\mathrm{op},\infty},\quad
 M_1=\left(\sum_i\|\partial_iA\|_{\mathrm{op},\infty}^2\right)^{1/2},
 \quad B=\|b\|_\infty,\quad
 Q_1=\|\nabla q\|_\infty,\quad Q_L=\|L_Aq\|_\infty .
\]
Use the actual coefficient bounds on the support, or keep a finer
cellwise integral. The non-equation volume terms in (2) cost at most
\[
 \left(\tfrac12DMQ_L
       +\tfrac32M^2D_1Q_1
       +\tfrac32DMM_1Q_1+DMBQ_1\right)\|\nabla h\|_2^2 .
 \tag{16}
\]
For (5), the corresponding coefficient is
\[
 \tfrac12DMQ_L+\tfrac12M^2D_1Q_1
                 +\tfrac12DMM_1Q_1+DMBQ_1.                         \tag{17}
\]
They follow from \(|p|\le M|g|\), \(|e|\le M|g|^2/2\) and
\(|c|\le M_1|g|^2/2\); no sign of \(e\) or \(\det A\) is used.
The equation term is then bounded by
\(\|f\|_{H^{-1}}\|Cw\|_{H^1}\) or, for a true volume source,
\(\|f\|_2\|Cw\|_2\), plus (14), with the boundary terms still added.
Taking the smaller of independently valid prices is allowed.

One may freeze the density at the base field \(j_A\) and retain the
separate difference \(j_t-j_A\) from the original segment estimate.
For the original typed matrix, when its exact determinant identity is
\(\det A=K/W_A^2\), the frozen value gives
\(d=\chi\sqrt{W_A}/(w_A^2K)\). This choice is only used away from true
turning points and with the actual matrix identity verified. It does
not assert that the raw Gauss residual is zero or remove the typed-to-raw
angular transfer. If \(j_t\) is used instead, its full derivatives enter
\(D_1\). All estimates must hold uniformly on the proposed field box.

There are two useful coefficient checks. Write the chosen typed matrix as \(A=\begin{pmatrix}a&u\\u&v\end{pmatrix}\), with \(\Delta=\det A\) and \(a\) bounded away from zero. Then
\[
 v=(u^2+\Delta)/a,\qquad
 \partial_i v=(2u\partial_i u+\partial_i\Delta-v\partial_i a)/a.
 \tag{18}
\]
Thus, when \(a,u,\Delta=K/W_A^2\) are separately verified fixed coefficients, their first derivatives suffice. There is no need to infer an independent third pure radial derivative of an unknown field from its \(C^2\) bound. The raw matrix would instead carry the actual residual in its determinant; changing to the typed matrix still requires its original equation transfer.

For the conformal coordinate conversion, put \(\sigma=\log w\). If \(A_{\rm raw}=sJ\operatorname{cof}B\) in the orthonormal frame, \(s\in\{1,-1\}\), its flat divergence is
\[
 \operatorname{div}_{\rm flat} A_{\rm raw}
 =s(2KJ+3FW^{-5/2})\nabla_{\rm flat}v
   +(\operatorname{tr}A_{\rm raw}\,I-2A_{\rm raw})\nabla\sigma .
 \tag{19}
\]
Indeed the covariant divergence is the first term in its covariant frame, and \(A:\Gamma=2A\nabla\sigma-(\operatorname{tr}A)\nabla\sigma\). Any typed change adds its **flat** divergence to (21). For a change only in the angular-angular entry this is \((0,\partial_\theta\delta A_{\theta\theta})\). The sign \(s\) applies to all raw and transferred coefficients. The covariant Codazzi formula cannot be substituted for the flat \(b\) in (1) without this connection term.

Finally replacing \(q\) by a smooth \(V\) costs
\[
 |{\cal N}(h)[q-V]|
       \le \|{\cal N}(h)\|_{H^{-1}}\|q-V\|_{H^1}.
 \tag{20}
\]
The norm in (18) must be uniform over that same box when proving a
uniform conclusion. A previously measured single-direction remainder
does not supply it. If \(q-V\) vanishes at both radial ends of a cell
of length \(l\), a radial cutoff obeys
\[
 \|\partial_\tau(\chi(q-V))\|_2
 \le\left(\|\chi\|_\infty+\frac{l}{\pi}\|\chi'\|_\infty\right)
                         \|\partial_\tau(q-V)\|_2 .
 \tag{21}
\]
This is the ordinary interval Poincare inequality applied at each
angle. The value and angular terms retain their own
\(\|\chi\|_\infty\) factors. A local replacement therefore has an
explicit, potentially smaller price, but its real cutoff and any
remaining jumps are still included.

The preceding formulas only reorganize a specified scalar second
variation or weak flux and a legal projected equation. They do not
remove the other fixed-metric terms, metric cross terms, phase or
control feedback, complete caps, the independent finite matching
coordinates, or the need for a uniform strong Gauss solution.


The preceding R628 source was read at blob `f37e821d466a9f838ba53871cf2c7e2843887679`. The local identities, the full internal-boundary sign, constants (16)–(17), and the projection estimates were derived independently by the root and full-matching workers before this note was committed. No numerical use of a still-running spectral certificate is made here.

The post-limit actual partial checkout and `git pull --rebase` at 2026-12-09 17:32:02.580411 UTC reached `35237f4f125b0c89c456229ef7f1436458e206d0` in run 48227060959, job 148513511415. Both instruction blobs were personally read and unchanged: `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`.
