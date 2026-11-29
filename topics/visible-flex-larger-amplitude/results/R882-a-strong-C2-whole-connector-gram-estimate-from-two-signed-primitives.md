# R882. Whole-connector Gram bounds from two signed primitives at Cartesian C² regularity

For two spatial immersions of the complete R876 material connector, the signed cumulative difference of their tangent-frame rotation rates and the signed cumulative difference of their actual curvature determinants control the full relative metric. This uses only Cartesian two-jets and two actual boundary states. There is no angular third-derivative bound. In particular, rapid changes of sign along a material meridian can be retained inside both integrals. The estimate covers nonunit represented transverse speeds and normal-curvature zeroes.

## 1. The two real connections at general represented speed

Use one common material rectangle \([0,L]\times\mathbb R/2\pi\mathbb Z\). In the positive-packet application \(L=.96\) and the same two real rims are available at each macroscopic phase. Let \(F\) be an oriented \(C^2\) immersion, and let \(F_0\) be its actual initial comparison field in these material coordinates. For either field set
\[
 U=F_l,\quad V=F_\psi,\quad s=|U|,\quad T=U/s,\quad
 m=T\cdot V,\quad W=|V-mT|,\quad E=(V-mT)/W .
\]
Use \(n=T\times E\), \(A=n\cdot F_{ll}, M=n\cdot F_{l\psi}, C=n\cdot F_{\psi\psi}\).
Define
\[
              k=E\cdot T_l,\quad v=E\cdot T_\psi,\quad
              q=(AC-M^2)/s .
\]
Changing the sign of the unit normal leaves \(q\) unchanged. The coefficient \(q\) is the Cartesian determinant per actual represented speed, not the Gaussian curvature \(q/(sW^2)\). All these are continuous and are determined by one actual two-jet.

The connection obeys, with the last equality interpreted in distributions,
\[
          m_l=s_\psi+kW,\qquad W_l=sv-mk,\qquad
          v_l-k_\psi=-q/W .                                       \tag{1}
\]
Indeed \(V_l=U_\psi=s_\psi T+sT_\psi\). Differentiating \(m\) and \(W\) gives the first two equalities. For the third, \(v_l-k_\psi=T_\psi\cdot E_l-T_l\cdot E_\psi\). In the normal direction, the components of \(T_l,T_\psi,E_l,E_\psi\) are \(A/s,M/s,(M-mA/s)/W,(C-mM/s)/W\). Their products give the stated determinant. For \(C^2\) immersions this cancellation follows also by smooth approximation on compact coordinate strips, periodic in \(\psi\). Normals, frames and all quantities on the right converge uniformly on compact sets with a positive metric lower bound. Distributional differentiation of the continuous connection gives (1) with no third derivatives of \(F\).

Use \(\delta X=X-X_0,\ j=k-k_0\) and from an actual real starting end, temporarily denoted \(l=0\), put
\[
 \Phi(l,\psi)=\int_0^l j\,du,\qquad
 \Theta(l,\psi)=\int_0^l(s-s_0)\,du,\qquad
 I(l,\psi)=\int_0^l{q-q_0\over W}\,du,\qquad
 B={q_0\over W_0W}.
\]
The choice of the *current* \(W\) in \(I\) is important. Subtracting (1) gives exactly
\[
 \begin{split}
 \delta m_l&=k_0\delta W+jW+(\delta s)_\psi,\\
 \delta W_l&=s_0\delta v-k_0\delta m+\delta s\,v-jm,\\
 \delta v(l)&=\delta v(0)+\Phi_\psi(l)
                    +\int_0^l B\,\delta W\,du-I(l).
 \end{split}                                                       \tag{2}
\]
The last line can be read as an identity of periodic distributions for every \(l\). All terms except the written angular derivative are continuous, so this identity even determines a continuous representative of \(\Phi_\psi\). The proof below never needs to bound it by differentiating a sampled rotation rate.

## 2. An explicit whole-interval estimate

Work up to \(l=h\le L\). All constants in this section are suprema on the same physical strip and phase (or common suprema over phases). Let
\[
 \begin{array}{ll}
 P=\|\Phi\|_\infty,\quad R=\|\Theta\|_\infty,\quad U_I=\|I\|_\infty,
       &D_s=\|\delta s\|_\infty,\\
 S=\|s_0\|_\infty,\quad S_\psi=\|(s_0)_\psi\|_\infty,\quad
 V_*=\|v\|_\infty, & k_*=\|k_0\|_\infty,\quad B_*=\|B\|_\infty,\\
 M_*=\max(\|m\|_\infty,\|W\|_\infty),&
 M'_*=\max(\|m_l\|_\infty,\|W_l\|_\infty),\\
 C_1=\max(\|(\delta m)_\psi\|_\infty,\|(\delta W)_\psi\|_\infty),&
 E_0=\|(\delta m(0),\delta W(0))\|_{\infty,\max}
                             +hS\|\delta v(0)\|_\infty .
 \end{array}
\]
Here the two-vector norm is its maximum coordinate absolute value, also maximized over the circle. Uniform positive lower bounds for \(s,W,s_0,W_0\) are assumed. Every listed constant can be obtained from the two Cartesian two-jets or their physical integrals. For instance,
\[
 m_\psi=T_\psi\cdot V+T\cdot F_{\psi\psi},\qquad
 W_\psi=E\cdot(F_{\psi\psi}-mT_\psi),\qquad s_\psi=T\cdot F_{l\psi}.
\]

For every \(0<\eta\le\pi\),
\[
\begin{split}
 \sup_{0\le l\le h}\|(\delta m,\delta W)(l)\|_{\infty,\max}
 \le {}& e^{(k_*+hSB_*)h}\bigg[E_0
       +(M_*+hM'_*+h S_\psi)P+h S U_I+h V_*D_s\\
       &\hspace{40mm}+{C_1\eta\over2}
                    +{R+h S P\over\eta}\bigg].                 \tag{3}
\end{split}
\]
This bound uses only the signed primitives from the specified starting end. In particular \(P,U_I\) can be small with locally large \(j\) or \(q-q_0\).

To prove it write \(\mathcal A_\eta f=(2\eta)^{-1}\int_{-\eta}^{\eta} f(\psi+x)\,dx\). For Lipschitz \(f\),
\(\|f-\mathcal A_\eta f\|_\infty\le\eta\|f_\psi\|_\infty/2\). For continuous \(p\), \(\|\partial_\psi\mathcal A_\eta p\|_\infty\le\|p\|_\infty/\eta\), by the endpoint difference. Both statements extend through the periodic cut.

Integrate the first two lines of (2) and insert the third into the second. The terms \(\int jW,\int jm\) become \(\Phi(l)W(l)-\int\Phi W_l\) and \(\Phi(l)m(l)-\int\Phi m_l\). Each costs at most \((M_*+hM'_*)P\). The first equation contains \(\Theta_\psi(l)\). In the second one the only remaining angular differentiation of a primitive occurs in
\[
 \int_0^l s_0\Phi_\psi\,du
          =\partial_\psi\int_0^l s_0\Phi\,du-\int_0^l(s_0)_\psi\Phi\,du .
\]
Consequently their **averaged** costs are at most \(R/\eta\) and \(hSP/\eta+hS_\psi P\), respectively. The remaining direct integrals have costs \(hS U_I\) and \(h V_*D_s\). Let \(Z(l)=\max_\psi\max(|\delta m(l,\psi)|,|\delta W(l,\psi)|)\). The averaged integral terms containing the unknowns cost at most
\[
 k_*\int_0^l Z(u)\,du+
 S B_*\int_0^l (l-u)Z(u)\,du
       \le(k_*+h S B_*)\int_0^l Z(u)\,du .
\]
This estimate is applied to the actual products inside the average. No variable curvature coefficient or angular initial data have been commuted with the average. Recover \(Z(l)\) from the average using \(C_1\eta/2\). The resulting integral inequality and Gronwall give (3).

With \(D=R+hSP\), the last two terms have infimum at \(\eta=\min\{\pi,\sqrt{2D/C_1}\}\) if \(D,C_1>0\). Use the actual endpoint value \(C_1\pi/2+D/\pi\) if the unconstrained minimizer is larger than \(\pi\). If \(D=0\), let \(\eta\downarrow0\). If \(C_1=0\), \(\eta=\pi\) is available; the average then has exactly zero derivative, so the derivative cost vanishes altogether at this full-period average. This last observation can also improve the full-period endpoint bound when \(C_1>0\).

At the opposite end reverse arclength. Then \(m,v\) change sign, \(s,W,k,q\) stay unchanged, and each signed primitive must be formed **from that end**. This gives the better of the two valid pointwise bounds from the genuine upper and lower rims. Every material point of the .96 connector then has a bound with \(h\le.48\). For the R873 matched incident curves all three initial differences in \(E_0\) are zero at either end in the continuum model. Formula (3) also accepts actual nonzero endpoint differences of a finite representation.

## 3. A direct pointwise two-source bound for unit-speed fields

When \(s=s_0=1\) identically, let \(J=\|k-k_0\|_\infty\), \(D_Q=\|AC-M^2-(A_0C_0-M_0^2)\|_\infty\) and \(w_*\le\inf W\). Integrate (2) directly, keeping \(jW,jm\) as source integrals. The double integral containing \(j_\psi\) is the angular derivative of \(\int_0^l(l-u)j(u)\,du\). The same proof gives
\[
 \sup_{0\le l\le h} Z(l)\le e^{(k_*+hB_*)h}
 \left[E_0+hM_*J+{h^2D_Q\over2w_*}
                    +{C_1\eta\over2}+{h^2J\over2\eta}\right].    \tag{4}
\]
For \(0<h\sqrt{J/C_1}\le\pi\) choose that half-width and the two angular costs sum to \(h\sqrt{C_1J}\). The zero or full-period cases are as in Section 2. This proves the sufficiency of uniform **zeroth-order** agreement of the two physical source scalars under a uniform Cartesian \(C^2\) bound and metric nondegeneracy. In contrast with a pointwise derivative estimate, (4) does not demand any control of \(j_\psi\). Formula (3) can also use sign cancellation before taking a supremum.

## 4. Conversion to the true initial Gram and scope

The initial orthonormal coframe is \((s_0\,dl+m_0d\psi,W_0d\psi)\). Set \(r=s/s_0,\ y=(W-W_0)/W_0,\ u=(m-rm_0)/W_0\). The exact relative error matrix and its operator norm are
\[
 E=\begin{pmatrix}r^2-1&r u\\ru&u^2+2y+y^2\end{pmatrix},\qquad
 \|E\|={|\operatorname{tr}E|+
             \sqrt{(E_{11}-E_{22})^2+4E_{12}^2}\over2}.
\]
One may conservatively substitute the bounds for \(Z\), the positive \(W_0\), and \(|r-1|\) directly into the entries. Specifically with \(w_0=\inf W_0,\ e_r=\sup|r-1|,\ m_*^0=\sup|m_0|\), put \(e_y=Z/w_0,\ e_u=(Z+e_rm_*^0)/w_0\), \(a=e_r(2+e_r),\ b=(1+e_r)e_u,\ c=e_u^2+2e_y+e_y^2\). Then
\[
                     \|E\|\le {a+c+\sqrt{(a-c)^2+4b^2}\over2}.
\]
For any unit test vector this follows by bounding the quadratic form with the nonnegative comparison matrix on its componentwise absolute values.

For a sequence of closed candidates, suppose the two immersions used in each comparison have uniform \(C^2\) bounds in these common material coordinates and uniform metric lower bounds. Those conditions bound all coefficients in (3), even if the candidates have high angular third derivatives. If the two end defects, the speed difference and the two signed primitive norms \(P,U_I\) tend uniformly to zero for all phases, then \(R\le hD_s\); the optimized estimate and the matrix conversion give uniform convergence of all three Gram entries relative to the same initial field in each comparison. For a requested numerical threshold, the actual constants and source bounds must be inserted. This argument supplies an error implication for an existing periodized Cartesian field. It does not construct a mixed-type solution with small sources, prove convergence of position/second jets of a fixed numerical input, or provide the full surface reach.
