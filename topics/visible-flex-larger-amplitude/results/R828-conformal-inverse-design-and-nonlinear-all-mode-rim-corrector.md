# R828. Nonlinear conformal inverse design with an all-frequency rim corrector and finite-angle end controls

Let \(t\) denote the increasing, intrinsic conformal meridian coordinate (the physical bending phase is a separate variable). A radial metric may be written \(r(t)^2(dt^2+d\phi^2)\), \(r>0,\ \eta=r_t/r>0\). In circumference radius \(r\) this is \(E(r)dr^2+r^2d\phi^2\) with \(E=\eta^{-2}\). This result constructs a single such metric together with the shape coefficients of R821; a subsequent material-rotation orbit uses the final metric and field at every physical phase. No choice of the radial metric is made along the physical orbit.

## The mean equation as an ordinary initial-value problem

In these coordinates the complete Gauss–Codazzi equations are
\[
 b_t=\eta a+y_\phi,\qquad y_t=a_\phi-\eta y,\qquad ab-y^2=-\eta_t .\tag{1}
\]
Indeed \(t_x=e,\ \eta=1/e\) in R821, and \(H=-\eta_t\). Choose an angularly mean-zero real periodic potential \(V\), even in \(\phi\) if the usual reflection is desired. Write \(y=V_\phi,\ a=a_0+V_t+\eta V,\ b=m+B\), \(\langle B\rangle=0\). Prescribe a real radial angle \(\Gamma(t)\), set
\[
 \eta=\rho\cos\Gamma,\qquad m=\rho\sin\Gamma,\qquad
 S=\langle V_\phi^2-(V_t+\eta V)B\rangle .
\]
Then solve
\[
 \rho_t=\cos\Gamma\,S,\qquad
 B_t=V_{\phi\phi}+\eta V_t+\eta^2V,\qquad
 a_0=\Gamma_t+\rho^{-1}\sin\Gamma\,S,\qquad r_t=\eta r .           \tag{2}
\]
For \(\rho>0\), these equations are precisely both Codazzi equations and the full angular mean of Gauss. To check the mean, \(\eta_t=-a_0m+S,\ m_t=\eta a_0\); equivalently \((\eta+im)_t=ia_0(\eta+im)+S\). Conversely (2) gives all four identities directly. For prescribed \(V\in C^1_t H^{s+2}_\phi,\ s>3/2\) and \(C^1\) prescribed \(\Gamma\), the ordinary initial-value problem for \((\rho,B)\in\mathbb R\times H^s\) is locally Lipschitz on bounded sets. It differentiates the prescribed \(V\), never the unknown \(B\). It continues through zeros of the reference meridian slope; the actual positivity requirements are \(\rho>0,\cos\Gamma>0\). Smooth data give the corresponding higher regularity.

The actual unmatched equation on this single metric is
\[
 G={\mathsf P}_{\ne0}\{(a_0+V_t+\eta V)(m+B)-V_\phi^2\}=0.        \tag{3}
\]
It has not been imposed in (2). At a clamped rim with \(\Gamma=\Gamma_t=V=V_t=B=0,\rho=1\) one obtains exactly \(\eta=1,\ \eta_t=a=b=y=0\), hence the genuine flat polar two-jet. For an exact solution of (3) the periodic world frame and the capped surface follow from R821. With a nonzero residual its connection curvature is one skew block of norm \(|G|\), so the two-ended error estimates there hold in conformal \(t\) with \(F_t=rC\). In a numerical representation residuals of the two Codazzi equations and the mean must be paid as well if values and derivatives were interpolated.

## Matching two full angular data by a scalar consistency equation

On an interior window \([0,T]\) of local conformal time take \(\Gamma=\gamma\) constant, \(\eta_0=\rho_0\cos\gamma\in(0,1)\), a smooth clamped bump \(\chi\ge0\), and \(C=\int\chi>0\). Given incoming \(B^0\) and desired outgoing \(B^1\), both real and mean zero, put \(D=B^1-B^0\). Try \(V=\chi(t)g(\phi)\). For a trial scalar \(A\), set
\[
 g_n=\frac{D_n}{A-Cn^2}\quad(n\ne0),\qquad g_0=0.                \tag{4}
\]
Let \(h(t)=\int_0^t\chi,\ k(0)=0\). Then the genuinely nonlinear correction reduces exactly to the following *two real ordinary differential equations*:
\[
\begin{split}
 k_t&=\eta\chi_t+\eta^2\chi,\qquad \eta=\rho\cos\gamma,\\
 \rho_t&=\cos\gamma\{\chi^2L_1-(\chi_t+\eta\chi)
                         (L_B+k L_0-h L_1)\},\\
 L_0&=\langle g^2\rangle,\quad L_1=\langle g_\phi^2\rangle,\quad
 L_B=\langle gB^0\rangle .
\end{split}                                                        \tag{5}
\]
Indeed \(B=B^0+kg+h g_{\phi\phi}\); substituting this in (2) gives (5), with no frequency truncation. The condition \(k(T)=A\) makes \(B(T)=B^1\) coefficient by coefficient for every integer. All rim moments are satisfied in this one operation. When \(A/C\le1-\lambda,\ 0<\lambda<1\), the bound \(|A-Cn^2|\ge C\lambda n^2\) gives two full angular derivatives of gain; powers or a fixed analytic angular weight commute with (4).

Here are explicit sufficient conditions for a finite, potentially non-small incoming core to admit this correction. Choose \(u>0\) with \(\eta_0^2+u<1\), set \(\lambda=1-\eta_0^2-u\), and restrict \(A\) to \(C[\eta_0^2-u,\eta_0^2+u]\). Let \(\delta=\|D\|_{L^2(d\phi/2\pi)}\), \(d_0=\|B^0\|_{L^2}\), \(P=\delta/(C\lambda)\), \(J=\int|\chi_t|\), \(J_2=\int\chi^2\). For \(0<v<\eta_0\) write \(M=\eta_0+v,\ K=MJ+M^2C\). On an interval where \(|\eta-\eta_0|\le v\), Parseval gives \(L_0,L_1\le P^2,\ |L_B|\le Pd_0\), and \(|k|\le K\). Therefore
\[
 |\eta-\eta_0|\le D_0:=
 \cos^2\gamma\{J_2P^2+(J+MC)[Pd_0+(K+C)P^2]\}.
\]
If \(D_0<v\), a first-exit argument extends these estimates to the whole window. Moreover
\[
 |k(T)-C\eta_0^2|\le D_0[J+(2\eta_0+v)C].
\]
If this is at most \(Cu\), the continuous scalar map \(A\mapsto k(T)\) maps the closed trial interval to itself and has a fixed point. These are conditions on the actual mismatch and actual incoming field; they impose no smallness restriction on the entire previously traversed core. Positivity of \(\eta,\rho\) holds throughout this correction. For small \(\delta\) and bounded \(d_0\) the fixed point near \(C\eta_0^2\) is locally unique and smooth in the data, by the implicit-function theorem. At \(D=0\) the map is the constant \(C\eta_0^2\), so its \(A\)-derivative is zero. Uniformly on a fixed interval with the displayed spectral gap that derivative is \(O(\delta d_0+\delta^2)\) by differentiating (4) and the smooth two-dimensional ODE; this gives uniqueness on the whole interval when this derivative is less than one. The finite invariant-interval argument alone asserts existence.

## Signed restoration of the flat radial endpoint

After such a window has returned \(B\) to zero, take a smooth radial control interval with a reference \(\Gamma\) and start amplitude \(\rho_*>0\). For zero \(V\) one has \(\rho=\rho_*\), \(\eta_*=\rho_*\cos\Gamma\). Arrange a subinterval where \(c_*'=(\eta_*^2-\eta_{*,t})_t\) has a strict prescribed sign, and reserve a constant positive-angle window as above afterwards. Such intervals can be prescribed away from the two rims: for instance take \(\eta_*\) affine with small nonzero slope there, inside a compact subinterval of \((0,\min(1,\rho_*))\), and join smoothly. Take \(n^2>\sup c_*\) on the support of a smooth nonzero compact \(J_*(t)\). Set
\[
 F=J_*'/(c_*-n^2),\qquad V=d F(t)\cos(n\phi).
\]
The linear contribution to the outgoing \(B_n\) vanishes because \(J_*\) is clamped. The mean state changes by \(O(d^2)\), the actual remaining \(B_n\) is \(O(d^3)\), and (4)–(5) closes it exactly in the reserved window. These assertions follow by smooth dependence of (2), whose scalar right hand side is quadratic in \(V,B\), and from the displayed linear moment.

For the sign and normalization there is also a nonlinear identity valid through any complete clamped excursion \(V=B=0\) at both ends. Set \(J=B-\eta V,\ c=\eta^2-\eta_t\), so \(J_t=(c+\partial_\phi^2)V\). Since \((\rho^2)_t=2\eta S\), two integrations by parts give
\[
 \rho_{\rm out}^2-\rho_{\rm in}^2=-2\int\langle J_\phi V_\phi\rangle dt.       \tag{6}
\]
In detail, integration of the \(-\eta B V_t\) term, the equation for \(B_t\), and \(\int\eta^2VV_t=-\int\eta\eta_t V^2\) reduce \(\int\eta S\) to \(-\int c\langle J V\rangle\). The endpoint term from \(JJ_t\) then vanishes. For the real cosine packet above, including its exact return, (6) yields
\[
 \rho_{\rm out}^2-\rho_*^2
 =-\frac{n^2d^2}{2}\int
     \frac{c_*' J_*^2}{(c_*-n^2)^2}\,dt+O(d^4).                  \tag{7}
\]
Here the return correction is cubic and its effect on the radius on that separate window is of sixth order. The full scalar map is smooth and even in \(d\) under \(V\mapsto-V,\ B\mapsto-B\). The leading coefficient of (7) is strictly negative or positive at the two opposite-sign choices of \(c_*'\). Consequently one can restore any sufficiently small scalar radius-amplitude error of either sign. This step pays the *actual nonlinear* condition \(\rho_{\rm out}=1\) by a scalar root in \(d^2\), not by setting the linearized fee to zero.

## Two physical angles, whole rims and the circumference budget

Reflection gives signed spoke angles \(A_0=\int a(t,0)dt,\ A_\pi=\int a(t,\pi)dt\), directly from \(C_t=aN,\ T_t=yN\) in the conformal coordinate. With \(V^\pm\) the half-turn parity components, their half-sum and half-difference are
\[
 A_{\rm even}=\int a_0\,dt+\int\eta V^+(t,0)dt,\qquad
 A_{\rm odd}=\int\eta V^-(t,0)dt.                                \tag{8}
\]
These are the actual plane rotations along the two individually developed meridians even before the remaining Gauss equation is solved. Once the whole sphere is exactly closed, \(A_{\rm even}=\pi k\) for the winding in R824. On the zero-winding branch the finite target is \(A_{\rm even}=0,\ A_{\rm odd}=\theta\).

In separate returnable windows use the preceding packet with an odd \(n\) and an even \(n\). At first order its response in the appropriate angle is
\[
 L_n=\int\eta_* F\,dt=-\int(\eta_* /(c_*-n^2))'J_*\,dt .
\]
Choose a support where this derivative is nonzero. One can do so on an affine nonconstant interval by choosing \(n\) sufficiently large in the required parity. A one-signed compact bump there gives \(L_n\ne0\). The opposite-parity response and the modulus \(\rho^2\) have zero first derivative. The return window does not change these first derivatives. Normalize the two independent packets if desired.

For the signed modulus packet (7), impose the one extra linear condition \(\int\eta_* F=0\). Smooth compact functions on its open sign-definite interval have infinite dimension, so a nonzero \(J_*\) still exists, and the quadratic coefficient in (7) retains its strict sign. Its angular effects are \(O(d^2)\); the contribution odd in \(d\) is \(O(d^3)\). For fixed small \(d\), use the ordinary two-dimensional inverse theorem on the two independent angle amplitudes to hit both requested angles exactly. At the zero control their linear Jacobian is diagonal with entries \(L_{\rm even},L_{\rm odd}\). This adjustment leaves the signed first derivative of the modulus in the variable \(d^2\) unchanged, since derivatives of the modulus in both angle variables vanish there. The two sign choices of (7) therefore bracket any sufficiently small remaining modulus error on this angle level set. A precise local statement follows by taking the two smooth one-sided branches in \(s=d^2\ge0\): after angle correction each has a nonzero and opposite derivative at zero; these inequalities persist for sufficiently small angle offsets and nearby \(\rho_*\). Apply the intermediate value theorem on the correct side of the zero-amplitude value. Thus all three real endpoints can be matched together, as well as every angular rim coefficient.

These are local correction costs around the *exit state* of an arbitrary core. To apply them at a macroscopic angle the left core has to have already come sufficiently close to that finite angle and to the scalar and angular target states, with enough material length reserved for the windows. Nothing here turns a core of negligible angle into a large-angle realization at no error cost. The analysis also permits a prescribed small nonzero outgoing shape defect \(B^1\): use (4) with that target, or develop a chosen true outgoing dyadic cap germ backwards from its flat rim and match to its incoming state where \(V,V_t=0\). For a fixed small germ the final connector depends smoothly on the incoming \(\rho_*\) with derivative near the identity for its outgoing modulus; the two angle controls and signed correction apply after including these smooth offsets. This option retains genuinely nontrivial angular tails arbitrarily close to an original degenerate cap.

The circumference radius is \(r=r_i\exp\int\eta dt\). If the returning field ends at \(\rho=1,\ \Gamma=\Gamma_t=V=V_t=B=0\), with all conditions continued smoothly, and \(\int\eta dt<\log(r_o/r_i)\), append a flat annular interval of the positive difference in conformal time, where \(\eta=1,\ a=b=y=0\). It attains exactly the prescribed outer radius; equality needs no padding. A negative remaining metric length is a real failed design condition. In particular the entire final \(E(r)=\eta(t(r))^{-2}\), its height in space, and the cap radii are selected once for all physical rotations.

## The unresolved finite field equation and genuine position measurements

On both diameter rays put \(\beta_\pm(t)=\int_T^t a(s,0\text{ or }\pi)ds\) from the registered outer end, \(p=(\beta_++\beta_-)/2,\ q=(\beta_+-\beta_-)/2\). The real and imaginary parts of the required opposite-point closure remain
\[
 \int_0^T r(t)\cos p(t)\,e^{iq(t)}dt=r_o-r_i e^{-i\theta}.         \tag{9}
\]
They use the actual \(r\) constructed in (2). Paying (8) does not pay (9); (9) and the full \((t,\phi)\) residual (3) must be solved or controlled on the same field. The shape fee of a matching window can be assessed explicitly from (4)–(5): \(b=\rho\sin\gamma+B^0+kg+h g_{\phi\phi}\), \(a=(\sin\gamma/\rho)S+(\chi_t+\eta\chi)g,\ y=\chi g_\phi\). Substitute these in (3) and its angular derivative. A nonzero high-mode mismatch or an excessively short window can make the physical curvature fee large. The window restores period and rim data without hiding this cost. The resulting real Cartesian two-jet, its metric against the actual phase-zero field, global embedding, held motion and global reach still require their complete payments.
