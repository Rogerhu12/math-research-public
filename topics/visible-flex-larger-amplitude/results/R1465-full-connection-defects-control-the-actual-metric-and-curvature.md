# R1465 — Connection defects control the actual metric and curvature

Astra-larger-6b811939-20261207 /2026-12-09 UTC.

This quantitative lemma applies to an actual Cartesian Gauss--Weingarten integration on a full annulus. The reference metric may be nonradial:
\[
 g=ds^2+r(s,q)^2dq^2,\quad r>0,\quad p=r_s.
\]
Work on 0<=s<=L along an oriented ray; reverse s and the frame equations for the other side. The same estimates hold uniformly in an external time parameter when their hypotheses and bounds are uniform. They control all three Gram entries and the curvature of the reconstructed surface. They do not supply a cap match, closed embedding, diameter or global reach.

Assume enough angular differentiability for the derivatives below, absolute continuity in s, and integrable displayed bounds. Smooth coefficients, or continuous coefficients piecewise C1 in s with the indicated angular derivatives, suffice. Start with an orthonormal positively oriented frame \(\mathcal R=(U,T,N)\), integrate
\[
 X_s=U,\quad U_s=\ell N,\quad T_s=mN,\quad N_s=-\ell U-mT.
\]
Thus the frame remains orthonormal. Define the full, unprojected defects
\[
 M=\ell_q-2pm-rm_s,\quad
 P=m_q+p(\ell-n)-rn_s,\quad
 Z=r(\ell n-m^2)+p_s.
\]
The last defect vanishes when the Gauss identity
\(\ell n-m^2=-r_{ss}/r\) is imposed exactly. Set
\[
 \rho=(M^2+P^2+Z^2)^{1/2},\quad
 \rho_1=(M_q^2+P_q^2+Z_q^2)^{1/2},\quad
 \mu=(\ell_q^2+m_q^2)^{1/2},\quad
 h=(p^2+r^2(m^2+n^2))^{1/2}.
\]
These are pointwise functions of the actual coefficients, including any omitted Fourier modes.

## Four accumulated bounds

Let
\[
 A=X_q-rT,\quad B=U_q-pT-rmN,\quad
 C=T_q+pU-rnN,\quad D=N_q+rmU+rnT.
\]
The matrix \(\Omega=\mathcal R^T(B,C,D)\) is skew symmetric. At each fixed q define
\[
\begin{aligned}
 w(s)&=\|\Omega(0)\|_{\rm op}+\int_0^s\rho(u)\,du,\\
 z(s)&=\|\Omega_q(0)\|_{\rm op}
       +\int_0^s[w(u)\mu(u)+\rho_1(u)]\,du,\\
 a(s)&=|A(0)|+\int_0^s w(u)\,du,\\
 b(s)&=|A_q(0)|+\int_0^s[(h(u)+w(u))w(u)+z(u)]\,du .
\end{aligned}
\]
Then \(\|\Omega\|_{\rm op}\le w,\ \|\Omega_q\|_{\rm op}\le z,\ |A|\le a,\ |A_q|\le b\). Every integral is along the same material ray. Positive upper envelopes can replace the integrands.

For an exactly compatible initial curve/frame, all four initial terms vanish. In particular,
\[
 |A(s)|\le\int_0^s(s-u)\rho(u)\,du.
\]
No exponential of a curvature bound enters this estimate.

## Actual metric and shape bounds

Put \(\eta=a/r\). In the reference normalized basis \((\partial_s,r^{-1}\partial_q)\), the actual derivative is the matrix \((U,T+A/r)\). Consequently
\[
 \|g^{-1/2}(I_X-g)g^{-1/2}\|_{\rm op}\le2\eta+\eta^2.
\]
If \(\eta<1\), this is an immersion and its two normalized singular values lie between \(1-\eta\) and \(1+\eta\). Thus the exact sufficient condition for metric tolerance \(\epsilon\) is
\[
 \eta\le\sqrt{1+\epsilon}-1
       =\epsilon/(\sqrt{1+\epsilon}+1).
\]
Use \(\epsilon=10^{-6}\) or \(10^{-11}\) on the same fixed input as appropriate.

Let \(C_0=\|(\begin{smallmatrix}\ell&m\\m&n\end{smallmatrix})\|_{\rm op}\), and define
\[
 c={w+|p|\eta\over r},\qquad
 d={w\over r}+{b\over r^2}+{|r_q|\eta\over r^2}.
\]
The largest absolute principal curvature of the actual surface satisfies
\[
 C_X\le
 {C_0+\frac12(d+\sqrt{d^2+4c^2})\over(1-\eta)^2}.             \tag{1}
\]
The last term in d vanishes for radial r. No estimate here is asserted at a pole r=0; a genuine polar chart or a proved weighted limit is needed there.

## Proof

Writing \(Q=\mathcal R^T\mathcal R_q-\Omega\), its columns are
\((0,p,rm),(-p,0,rn),(-rm,-rn,0)\). It is skew and has operator norm h. Hence \(\Omega\) is skew as claimed.

Direct differentiation, with no Codazzi or Gauss equation silently set to zero, gives
\[
\begin{aligned}
 A_s&=B,\\
 B_s&=\ell D-ZT+MN,\\
 C_s&=mD+ZU+PN,\\
 D_s&=-\ell B-mC-MU-PT.
\end{aligned}
\]
Let \(V=\mathcal R^T\mathcal R_s\), whose columns are
\((0,0,\ell),(0,0,m),(-\ell,-m,0)\).
Then \(\Omega_s=[\Omega,V]+F\), where the axial vector of F is
\((P,-M,-Z)\). Identifying skew 3-by-3 matrices with their axial vectors, the homogeneous commutator rotates vectors and preserves length. This gives the bound w. Differentiating once in q gives the additional forcing
\([\Omega,V_q]+F_q\). Its axial norm is at most \(w\mu+\rho_1\); there is no extra factor 2. This proves the bound z.

The first equation gives a. Since
\[
 B_q=\mathcal R(Q+\Omega)\Omega e_1+\mathcal R\Omega_q e_1,
\]
one has \(|B_q|\le(h+w)w+z\), proving b. The metric estimate follows by perturbing the isometric matrix \((U,T)\) by \((0,A/r)\).

For completeness let \(\nu=(U\times X_q)/|U\times X_q|\) and \(\alpha=N\cdot\nu\). The actual second fundamental form, evaluated in the reference normalized basis, is
\[
 {\rm II}_{\rm ref}
 =\alpha\begin{pmatrix}\ell&m\\m&n\end{pmatrix}+\Delta,
\]
where
\[
 \Delta_{11}=0,\quad
 \Delta_{12}={\nu\cdot[B-(p/r)A]\over r},\quad
 \Delta_{22}={\nu\cdot C\over r}
       +{\nu\cdot A_q\over r^2}
       -{r_q\,\nu\cdot A\over r^3}.
\]
Indeed \(U\cdot\nu=0\), \(T\cdot\nu=-A\cdot\nu/r\), and differentiating \(X_q=rT+A\) gives the last expression. Thus \(|\Delta_{12}|\le c,\ |\Delta_{22}|\le d\), and
\(\|\Delta\|_{\rm op}\le(d+\sqrt{d^2+4c^2})/2\).
Since \(|\alpha|\le1\) and the actual normalized Gram matrix is at least \((1-\eta)^2I\), conjugating by its inverse square root proves (1).

This proof is algebraic and uses absolute integrals. A small projected collocation residual, a midpoint-only return, or a finite set of q samples does not bound \(\rho,\rho_1\) on the whole domain. Any application must pay those continuous residual bounds, the four actual initial defects, and every required physical seam separately. The result adds no completed closed family to the current task.

## Extension to a genuinely nongeodesic orthogonal material metric

The same transport argument applies to one fixed metric
`g=A(s,q)^2 ds^2+r(s,q)^2 dq^2`, with A,r>0.
Put kappa=A_q/r and p=r_s/A. Use the actual orthonormal evolution

U_s=-kappa T+A ell N, T_s=kappa U+A m N,
N_s=-A ell U-A m T, X_s=A U.

The prescribed angular connection remains
U_q=pT+rmN, T_q=-pU+rnN, N_q=-rmU-rnT.
Define B,C,D as its three actual discrepancies, and J=X_q-rT.
The complete unprojected residuals are

M=A ell_q-2r_s m+A_q(ell-n)-r m_s,
P=A m_q+r_s(ell-n)+2A_q m-r n_s,
Z=Ar(ell n-m²)+p_s+kappa_q.

The actual curvature of the reference metric is -(p_s+kappa_q)/(Ar).
Direct differentiation, with no division by a principal curvature, gives

J_s=A B,
B_s=-kappa C+A ell D-ZT+MN,
C_s=kappa B+A m D+ZU+PN,
D_s=-A ell B-A m C-MU-PT.

Thus Omega=Rᵀ[B C D] is still skew, and its equation is a rotating homogeneous transport plus axial forcing (P,-M,-Z). Let rho=norm(M,P,Z), rho1=norm(M_q,P_q,Z_q), mu=norm((Am)_q,(Aell)_q,kappa_q), and h=norm(p,rm,rn). With the same actual initial defects as in the theorem, use

w=w0+integral rho,
z=z0+integral (w mu+rho1),
a=|J0|+integral A w,
b=|Jq0|+integral [|A_q|w+A((h+w)w+z)].

All integrals are from0 to the current nonnegative s, with suprema in q/time when uniform conclusions are wanted. They bound |Omega|,|Omega_q|,|J|,|J_q| in the same axial/operator conventions. In particular eta=a/r<1 gives immersion and all normalized Gram errors <=2eta+eta².

There is one new curvature term. Set

e=|kappa|eta/A,
c=(w+|p|eta)/r,
d=w/r+b/r²+|r_q|eta/r².

If C0 is the norm of the formal shape matrix [[ell,m],[m,n]], then the actual principal-curvature norm is at most

[C0+(e+d+sqrt((e-d)²+4c²))/2]/(1-eta)².

Indeed the actual normal annihilates U and has |N_actual dot T|<=eta. In X_ss/A², the additional tangential component is -kappa T/A; it contributes at most e. The other two errors are c,d as above. The symmetric nonnegative error matrix [[e,c],[c,d]] has the displayed maximal eigenvalue. This extends the preceding whole-residual result to a physical A(s,q), rather than treating A as a cosmetic reparametrization. It remains a conditional estimate; no zero-radius pole, unproved residual bound or closed-body certificate is supplied.
