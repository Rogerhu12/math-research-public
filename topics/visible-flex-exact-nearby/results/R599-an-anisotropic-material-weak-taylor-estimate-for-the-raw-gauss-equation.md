# R599. An anisotropic material weak Taylor estimate for the raw Gauss equation

Fix the actual regular Cauchy-matched field \(A\) of R596 and its metric. Let
\[
 {\cal R}(v,\kappa)=-w^2F(v)/W(v)^{3/2}+\kappa b_b
\]
be the raw physical output, with the original frozen \(b_b\). Use the two original complete raw polar primitives of R597 and the same affine material gauges. This result gives a second-order estimate that retains the actual \(L^2\) and \(H^1\) sizes of the field increment. It does not replace them by a uniform second-jet bound.

Write \(\Omega=[0,T]\times S^1\), with normalized measure \(d\tau\,d\theta/(2\pi)\). For a real C2 increment \(h\), let
\[
 E_0=\|h\|_{L^2(\Omega)},\qquad E_1=\|\nabla_{\rm mat}h\|_{L^2(\Omega)}.
\]
Let \(e\le .001\) bound the same eight scalar jets as R595, namely value, both first derivatives divided by \(w\), both first derivatives divided by \(w^2\), and all three Hessian entries in the fixed metric. Let \(\epsilon_{\rm cap}\le .0005\) independently bound the full fixed-center input norm at each cut from R597, including the mean and the free annular slope. This is a weighted Wiener trace norm, not a consequence of a real pointwise C2 estimate alone.

For the complete field weak functional, comprising the raw bulk output and both raw cap outputs acting on the free \(H^1_{\rm mat}\) cut traces, its Taylor remainder after the actual differential satisfies
\[
 \boxed{\quad
 \|Q_{\rm complete}(h)\|_{(H^1_{\rm mat})^*}
 \le e\sqrt{(181E_1)^2+(2551E_0)^2}
       +.112e^2+.00546\,\epsilon_{\rm cap}^2 .
 \quad}
\tag{1}
\]
The auxiliary increment has no second or mixed derivative because \(b_b\) is fixed. Affine gauges add no second-order term. The metric is fixed in (1); a metric or phase-control increment requires its actual additional mixed terms. The fixed and joint metric pointwise formulas of R595 remain available separately.

A more useful six-component version is proved below. It keeps a small first derivative separate from a larger second derivative, and permits genuine cellwise integration. This new material weak estimate consumes the existing R595 coefficient enclosure and R596 common-anchor inclusion. It does not rerun their field or interval computations.

## 1. The full raw derivative and its boundary term

Put
\[
 B=\operatorname{Hess}_g v-g=
 \begin{pmatrix}X&M\\M&C\end{pmatrix},\quad
 J=W^{-3/2},\quad
 P=J\operatorname{cof}B,\quad
 V=2K_gW^{-3/2}+3F W^{-5/2}.
\]
Exactly, at any admissible field and fixed metric,
\[
 D_v{\cal R}[h]=-\operatorname{div}_{\rm mat}(P\nabla_{\rm mat}h)+w^2Vh .
\tag{2}
\]
This is the raw identity, before subtracting the R501 angular type correction. To check every first-order term, on a surface
\(\operatorname{div}_g(\operatorname{cof}B)=-K_g\nabla_gv\) and
\(\nabla_g W=-2B\nabla_gv\). Hence
\[
 \operatorname{div}_g(J\operatorname{cof}B)
 =(2K_gW^{-3/2}+3F W^{-5/2})\nabla_gv .
\]
Differentiating \(F/W^{3/2}\) gives exactly this drift and the negative potential \(-V\). Multiplication by \(-w^2\) gives (2), since the material metric is conformal.

Along \(v_t=v_A+th\), \(0\le t\le1\), suppose
\[
 \|\dot P_t\|_{\rm op}\le a(\tau,\theta),\qquad
 |\dot V_t|\le b(\tau,\theta).
\tag{3}
\]
For a free test \(\phi\), the bulk remainder has the exact expression
\[
\begin{split}
 \langle Q_{\rm bulk},\phi\rangle
 ={}&\int_0^1\int_\Omega
  [(P_t-P_0)\nabla h\cdot\nabla\phi+w^2(V_t-V_0)h\phi]\,d\mu_{\rm mat}\,dt\\
 &-\sum_{e=S,N}\int_0^1\int_{S^1}
       \nu_e\cdot(P_t-P_0)\nabla h\ \phi_e
                         \,\frac{d\theta}{2\pi}\,dt ,
\end{split}
\tag{4}
\]
where \(\nu_S=(-1,0)\), \(\nu_N=(1,0)\). Thus the first line costs at most
\[
 \frac12\left[
 \int_\Omega a^2|\nabla h|^2+w^4b^2h^2\,d\mu_{\rm mat}
 \right]^{1/2}\|\phi\|_{H^1_{\rm mat}} .
\tag{5}
\]
The two endpoint terms in (4) are retained below. In particular a Dirichlet-test estimate has not been declared to be the free \(H^1\) dual estimate.

Identity (2) and (4) hold distributionally for C2 fields. They follow by smooth approximation; the third derivatives in the two displayed geometric identities cancel. The original annulus and the R596 lift are C2 up to either cut. Internal C2 knots introduce no extra flux. Possible second-normal-derivative jumps to the polar fillings occur at the two actual cuts already present in (4).

## 2. Six independent jets and a usable coefficient formula

At a given point or on a certified cell, let
\[
 (z,p,q,h_{11},h_{12},h_{22})
\]
be nonnegative upper bounds for
\[
 |h|,\quad |h_\tau|/w,\quad |h_\theta|/w,\quad
 |(\operatorname{Hess}_g h)_{ss}|,\quad
 |(\operatorname{Hess}_g h)_{s\theta}|,\quad
 |(\operatorname{Hess}_g h)_{\theta\theta}|.
\]
Use the actual common coefficient envelope
\[
 |X|<8.153,\ |M|<1.142,\ |C|<7.526,\quad
 W>.5688,\quad |v_\tau|/w<1.512,\quad |v_\theta|/w<.513,
 \quad |K_g|<9.583,\quad |F|<.001 .
\tag{6}
\]
It holds on the real annulus because it holds on the entire R595 physical .005 strip and was included at the R596 point. Denote these upper numbers by \(X_*,M_*,C_*,d,P_*,Q_*,K_*,F_*\). Define
\[
\begin{gathered}
 B_*=\max(X_*+M_*,C_*+M_*)=9.295,\qquad
 H_*=\max(h_{11}+h_{12},h_{22}+h_{12}),\\
 L_W=2z+2P_*p+2Q_*q,\quad Q_W=p^2+q^2,\quad
 d_*=d-L_W-Q_W>0,\quad D_W=L_W+2Q_W,\\
 L_F=C_*h_{11}+X_*h_{22}+2M_*h_{12}+K_*L_W,\\
 Q_F=h_{11}h_{22}+h_{12}^2+K_*Q_W,\quad
 D_F=L_F+2Q_F,\quad F_{\max}=F_*+L_F+Q_F .
\end{gathered}
\tag{7}
\]
Then valid bounds in (3) are
\[
 a=d_*^{-3/2}H_*+\tfrac32d_*^{-5/2}D_W(B_*+H_*),
\tag{8}
\]
\[
 b=3K_*d_*^{-5/2}D_W+3d_*^{-5/2}D_F
                  +\tfrac{15}{2}F_{\max}d_*^{-7/2}D_W .
\tag{9}
\]
These involve only the specified first and second jets. Indeed
\(W_t=W_0+tW_1-t^2((h_\tau/w)^2+(h_\theta/w)^2)\), so
\(W_t\ge d_*\) and \(|\dot W_t|\le D_W\).
Likewise \(|\dot F_t|\le D_F\), \(|F_t|\le F_{\max}\).
The cofactor is linear on two-by-two matrices:
\(\|\operatorname{cof}B_t\|_{\rm op}\le B_*+H_*\) and
\(\|\frac{d}{dt}\operatorname{cof}B_t\|_{\rm op}\le H_*\).
Differentiating \(P_t,V_t\) gives (8)–(9).

One may use different valid numbers (7) on different actual cells in (5). Their characteristic functions are not differentiated. In particular this retains the small measure of the two outer lift supports and the possible disparity between \(E_0\) and \(E_1\). It also retains the product \(h_{11}h_{22}+h_{12}^2\); no \(h_{11}^2\) has been added.

## 3. Uniform prices and the two free cut traces

Set all six jet bounds to \(e=.001\). The exact directed calculation gives
\[
 d_*=.562748,\quad L_F=.07594015,\quad Q_F=.000021166,\quad
 |\dot P_t|_{\rm op}<.360116480566,\quad
 |\dot V_t|<1.718271526653.
\]
After dividing by \(2e\), and multiplying the potential term by \(w_{\max}^2\) with \(w_{\max}=1.723\), this yields
\[
 a/(2e)<180.058241<181,\qquad
 w_{\max}^2b/(2e)<2550.541256<2551.
\tag{10}
\]
Every divided majorant is nondecreasing with \(e\) as long as \(d_*>0\): all its numerator coefficients are nonnegative and its denominator reserve decreases. Therefore (10) holds for all \(0<e\le.001\), with the zero case obtained by continuity. Formula (5) gives the first term in (1).

For general bounds (3), set
\[
 J_e=\tfrac12\,\|a|_{\tau=e}\,\nabla_{\rm mat}h|_{\tau=e}\|_{L^2(S^1)},\qquad e=S,N .
\tag{11}
\]
The complete two-endpoint evaluation operator satisfies
\[
 (\|\phi_S\|_2^2+\|\phi_N\|_2^2)^{1/2}
 \le \sqrt{\coth(T/2)}\,\|\phi\|_{H^1_{\rm mat}}<1.26\|\phi\|_{H^1_{\rm mat}} .
\tag{12}
\]
This is the actual free trace constant used in R597; \(T>1.5\), and nonzero angular frequencies only decrease it. The second line of (4) is consequently bounded by
\(1.26(J_S^2+J_N^2)^{1/2}\|\phi\|_{H^1}\).

For the uniform eight-jet ball,
\[
 \|\nabla_{\rm mat}h|_{\tau=e}\|_2\le\sqrt2\,w_e^2 e,\qquad
 w_S<.01831565,\quad w_N<.009733305 .
\]
Using the unrounded gradient coefficient in (10), the total free-cut price is
\[
 1.26\sqrt2(180.058240283)
       \sqrt{(.01831565)^4+(.009733305)^4}\,e^2
 <.111842177\,e^2<.112e^2 .
\tag{13}
\]
These are the actual outer material cuts, not the two turning circles. Their normal orientations affect the sign in (4) but not the stated upper bound.

## 4. The original full nonlinear polar outputs

At the Cauchy-matched anchor \(A\), the physical raw polar output is
\[
 {\cal B}_e(V,p)=\int_{{\cal P}_e(V)}^p
     [-C(V,q)W(V,q)^{-3/2}]\,dq ,
\]
with the opposite outward convention accounted for at the north. Its full first variation and its second-order remainder are precisely those of R597. For the two complete polar trace norms at most \(\epsilon_{\rm cap}\), the latter result gives
\[
 \|Q_{{\cal B}_S}\|_2<.004259\,\epsilon_{\rm cap}^2,\qquad
 \|Q_{{\cal B}_N}\|_2<.000765\,\epsilon_{\rm cap}^2 .
\]
Combining with the same free trace operator (12) costs less than
\(.00546\,\epsilon_{\rm cap}^2\). Adding it to the body and to the already retained body boundary flux proves (1).

The boundary flux in (4) is not itself the polar primitive. They have been charged separately, so the proof does not assume a cancellation away from a matched point. If individual cut constants are available, the more precise complete bound is (5) plus
\[
 1.26\left[
 \bigl(J_S+.004259\,\epsilon_S^2\bigr)^2+
 \bigl(J_N+.000765\,\epsilon_N^2\bigr)^2
 \right]^{1/2}.
\tag{14}
\]
In particular all polar angular modes and the scalar means remain present. A replacement of the regular caps by gripped caps still needs the corresponding nonlinear chart and the actual perturbed solution.

## 5. Role in the nonlinear equation

Equations (5), (7)–(9), (11), and (14) are the quantitative anisotropic form. Their inputs are the actual strong jet and weak energy sizes of the proposed correction. A high angular derivative does not force replacing its small scalar \(L^2\) norm by the same number. The exact raw derivative is being used in this Taylor identity.

If a step is instead computed with the R501 type-fixed derivative, its difference from (2) must also be included. R598 controls the physical scalar auxiliary by the raw residual at a complete Cauchy-matched state, but does not make that derivative difference disappear. Likewise preserving the prescribed irrational rotation during a full iteration requires its genuine phase condition and control column. This theorem proves the nonlinear remainder estimate and no inverse or existence assertion.

[Actual R595 coefficient and joint pointwise formulas](R595-the-complete-nonlinear-output-flow-at-the-forty-seven-mode-root.md) · [R596 common-anchor inputs](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) · [R597 complete polar rows](R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md) · [Directed source](../notes/2026-12-08-e68bc6c3-R599-material-weak-raw-remainder.mjs) · [Exact endpoint receipt](../notes/2026-12-08-e68bc6c3-R599-material-weak-raw-remainder-receipt.json).
