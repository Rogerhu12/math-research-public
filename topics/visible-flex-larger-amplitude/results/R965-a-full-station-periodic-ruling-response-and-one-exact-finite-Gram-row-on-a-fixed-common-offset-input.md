# R965. A full station-periodic ruling response and one exact finite Gram row on a fixed common-offset input

We add one phase-independent Cartesian field to the R963 surface before fixing its initial metric. The added field occupies an optical reserve strictly outside the entire original moving window. With that single field the homogeneous profile corrections can produce every sufficiently regular radial station function compatible with zero angular response, including all of its Fourier modes. Three additional fixed cells handle the three incompatible moments at a displayed angular cost. Applied to the actual fourth-order source, this pays its entire radial part at every phase. The mixed part can be paid at the same order, leaving a single known fourth-order longitudinal tensor. A final scalar adjustment closes the radial metric exactly at finite positive \(\epsilon\) and preserves the claimed mixed order. The longitudinal tensor and exact nonlinear convergence on the one initial metric remain open.

## Three necessary moments from the left edge of the whole characteristic equation

Maintain the R961–R963 symbols. Let \({\cal A}D(s)=\int D_{uu}(s,u)\,du\), \(C(s,u)=\frac12\int_{u_-}^uD_{uu}(s,v)\,dv\), and \(P_x/p=\sum_{i=0}^2 p_i(s)x^i\), where \(p=1/r\). For any symmetric tensor \(D\) supported on an interior optical window, integration about one full orbit in R957 (7) gives
\[
 {\cal G}[D](x)=\frac12\oint
 \frac{D_{ss}+2\dot u D_{su}+\dot u^2D_{uu}}{u^2}\,ds
                              +\oint P_x C(s,u(s,x))\,ds .
\]
This identity needs no preliminary zero radial integral. On any open interval immediately to the left of the optical support, \(D=0\) and \(C={\cal A}D/2\), since optical \(x\) decreases with increasing \(u\). Therefore vanishing of the complete angular response implies exactly the three tail conditions
\[
            \oint p_i(s)\,\frac{{\cal A}D(s)}{r(s)}\,ds=0,
                                      \qquad i=0,1,2.                \tag{1}
\]
They express only the polynomial tail. Conditions inside the optical support must be imposed independently.

Add a common displacement \(U_R=u b(s,y) B(s)\) with material optical label \(y\) on a new reserve interval. Its angular response to a profile \(Y_h\) is R963 (1), with kernel \(M(x,y)=\oint(y+c)(P_x/p)b(s,y)\,ds\). Its radial response divided by \(r\) is
\[
             {\cal D}_b(h)=
                  \int b_y(s,y)[h'(y)-(y+c(s))h''(y)]dy .           \tag{2}
\]
We call a reserve component angularly invisible when all three coefficients of \(M(x,y)\) are zero for all \(y\). The complete response in R963 (1) to a profile in such a component is zero, even at other components of the complete physical \(b\): if \(x\) lies outside that profile's supporting interval, the contribution involving \(M(y,x)\) either integrates over none of its support or over the full support, where the degree at most two in \(y\) has zero pairing with \(h'''(y)\). If the interval is split into cells one can use this argument on each cell. Convergence of the series below in the physical differentiability norms justifies the same statement for their sum.

## A fixed infinite reserve and estimates in physical coordinates

Let \({\cal P}\) be the \(L^2(ds)\) orthogonal projection onto the complement of the six smooth independent functions \(p_i,cp_i\) from R963. Choose a real orthonormal Fourier basis \(e_n\) of the **whole** station circle, including a constant and both sine and cosine modes, enumerated with frequency comparable to \(n+1\) apart from the constant. Write \(m_n=1+n\). The projection preserves smoothness, and the suprema of the first \(j\) derivatives of \({\cal P}e_n\) are bounded by \(C_j m_n^j\), with fixed constants depending on the physical circle and its six weights.

Inside the new interval put disjoint cells \(J_n\) of half-width \(d_n=d_*m_n^{-2}\), separated by gaps of comparable width, accumulating at one endpoint in the interior of the enlarged clamped window. The constant \(d_*>0\) can be chosen as small as needed, since \(\sum m_n^{-2}<\infty\). Fix one nonzero smooth real even bump \(\beta\) of support strictly inside \((-1,1)\), let \(\beta_n(y)=\beta((y-a_n)/d_n)\) for the true center \(a_n\), and put \(C_\beta=\frac32\int(\beta')^2>0\). The fixed component of the *input* is
\[
             b_\infty(s,y)=\sum_{n\ge0}m_n^{-32}({\cal P}e_n)(s)
                                                 \,\beta_n(y).       \tag{3}
\]
This series is independent of the residual, the phase, and the refinement level. The supports in \(y\) are disjoint. A derivative with \(j\) optical and \(k\) station derivatives has sup norm on its \(n\)-th cell bounded by a constant times \(m_n^{-32+2j+k}\). All such derivatives through total order 15 tend to zero at the accumulation point. Extension by zero there is \(C^{15}\), by successive applications of the fundamental theorem of calculus across that endpoint and the complementary gaps. The common true Cartesian field \(u b_\infty B\) has the same regularity in the original \((s,u)\) on the compact positive window. The new example does not presume \(C^\infty\) regularity of this common field.

Take \(g={\cal P}g\) and let \(\hat g_n=\int g e_n\,ds\). Define a single profile
\[
       h_\infty(y)=\sum_{n\ge0}
                \frac{d_n m_n^{32}}{C_\beta}\hat g_n\,\beta_n(y).
                                                                    \tag{4}
\]
For fixed \(j,k\), if a phase-dependent \(g\) is \(C^k\) into the physical Sobolev space \(H^{32+2j}(ds)\), (4) has a bound
\[
                  \|h_\infty\|_{C_\theta^k C_y^j}
                     \le C_{j,k}\|g\|_{C_\theta^k H_s^{32+2j}} .     \tag{5}
\]
Indeed each \(j\)-th optical derivative costs at most \(d_n^{-j}\), and a Fourier coefficient is bounded by \(C m_n^{-32-2j}\|g\|_{H^{32+2j}}\). The summands of the highest derivative still tend uniformly to zero, including after the specified phase derivatives, and extend across the accumulating endpoint as above. In this estimate \(C_{j,k}\) includes all true period and width scales. For a fixed smooth \(g\), the resulting profile is smooth, despite the finite regularity of the common coefficient in (3). Formula (5) does not assert a derivative-free inverse.

On each cell \(\int\beta_n'\beta_n''=0\), and
\[
 \int\beta_n'[\beta_n'-(y-a_n)\beta_n'']\,dy=C_\beta/d_n.
\]
It follows immediately that \({\cal D}_{b_\infty}(h_\infty)=\sum\hat g_n{\cal P}e_n=g\). The equality is for station functions, on the full circle, by the ordinary Fourier expansion and the fixed projection. If enough derivatives of \(g\) are available this series also converges uniformly by the elementary Sobolev coefficient bound. The complete angular response vanishes since \({\cal P}e_n\) is orthogonal to \(p_i,cp_i\) on each cell. There is no restriction to the even station modes.

## The finite complementary controls

Choose true smooth dual station weights \(\rho_i^0,\rho_i^1\) in the six-dimensional span so that
\[
 \langle p_j,\rho_i^0\rangle=\langle cp_j,\rho_i^1\rangle=\delta_{ij},
 \qquad \langle cp_j,\rho_i^0\rangle=\langle p_j,\rho_i^1\rangle=0.
\]
They exist by the strict physical six-weight rank in R963. At two distinct centers \(a,a'\) put separate even bumps, each of one fixed common width, for the field \(b=(\rho_i^0-y\rho_i^1)\beta_a(y)\). Its kernel \(M\) vanishes exactly by duality. If the profile chosen in (2) is \(\beta_a\), a direct integration gives
\[
      {\cal D}_b(\beta_a)=(C_\beta/d)
                                     [\rho_i^0-(2a+c)\rho_i^1] .     \tag{6}
\]
For verification, with \(z=y-a\) the terms of odd parity involving \(\beta'\beta''\) vanish. The remaining integrals are \(\int\beta'[\beta'-z\beta'']=C_\beta/d\) and \(\int(\beta+z\beta')\beta''=-C_\beta/d\). Differentiating the factor \(y\beta\) gives the indicated \(2a\) and \(c\) terms. Subtract the two profile responses in (6); the result is a nonzero prescribed scalar multiple of \(\rho_i^1\). Three such pairs of cells give all three \(\rho_i^1\) with zero angular cost. Combining with (3) gives **every** station function orthogonal to the \(p_i\): first subtract \(\sum_i\langle cp_i,g\rangle\rho_i^1\) and apply (4) to the remainder. These are exactly the necessary tail restrictions (1) for a zero angular response.

To be able to pay an arbitrary radial function before its original angular equation has been solved, reserve three more disjoint cells with \(b=\rho_i^0\beta_a\). Their responses to \(\beta_a\) divided by \(r\) are \((C_\beta/d)\rho_i^0\). Their angular cost is explicit: the isolated cell has \(M(x,y)=x^i y\beta_a(y)\), to be substituted with its sign and amplitude in R963 (1). On the left of the cell, the response equals its degree-at-most-two tail from (1). When acting on its cell profile, cross-cell angular contributions vanish by the polynomial moment argument above. Thus any given \(g\) splits uniquely as a sum of \({\cal P}g\) and the six dual directions with coefficients \(\langle p_i,g\rangle,\langle cp_i,g\rangle\). The full added physical coefficient consists of (3) and the nine fixed finite cells. Only the three \(\rho_i^0\) directions require a possibly nonzero angular response. The operator (4) and the six finite profile prescriptions are bounded from the norm on the right of (5) to its left, with the finite cell widths and positions fixed. This completely specifies the reserve *before* computing a quartic residual.

## Application to the actual fourth-order source on this same fixed surface

Let \(U_c,Y_\theta,R_\theta,V_\theta\) be the common field, the leading profile, and the two already constructed corrections from R963. Choose the reserve outside the whole window on which **any** of these corrections can be nonzero, allowing a larger positive band with two outer open collars. The construction is local in the positive optical window, so all the chosen intervals can be made to fit there. Fix
\[
      U=U_c+U_R,\quad W_\theta=U+Y_\theta,\quad
      g_\epsilon=I_{X+\epsilon W_0}.
\]
Although (3) need not share the station mirror when sine modes are included, the actual quadratic differences \(I_{W_0}-I_{W_\theta}\) are unchanged, point by point, from R963. In the reserve \(W_0=W_\theta=U_R\). Likewise \(S(W_\theta,R_\theta)\) is unchanged because \(R_\theta\) vanishes in the reserve. Both earlier corrections thus remain true for this revised input, and the uncorrected fourth-order tensor
\[
                      J_\theta= I_{R_\theta}+S(W_\theta,V_\theta)
\]
also vanishes on the reserve. It is measured on the actual fixed \(g_\epsilon\) above.

The station function \(g(s,\theta)=-{\cal A}J_\theta/r\) lies in the domain of (5) for every finite \(j,k\). Here is why the high station regularity used for this *particular* source is available even with the finite-order cell bump of R963. Use fixed optical coordinates on the compact main window, where all profile endpoints and all cell boundaries are fixed independently of \(s\). The two previously used right inverses, their finite integrals and derivatives, and the Cartesian quadratic sources express their coefficients as finite sums of smooth station functions times optical profiles or their fixed integrals and derivatives. Alternatively one can differentiate the formulas at fixed \(x\) any number of times in \(s\): no such derivative differentiates \(f_0(x-b)\). A conversion of a finite jet to physical \(\partial_s|_u\) introduces only a finite number of optical derivatives, already covered by \(m=40\). Station primitives at fixed \(x\) and optical integrals with fixed endpoints preserve all these fixed-\(x\) station differentiabilities. Integration in \(du\) contributes the smooth weight \(r/(x+\omega)^2\) on a compact nonsingular interval. Phase dependence is a finite polynomial in the original phase sine and cosine before the scalar adjustment below. All derivatives claimed in (5) for this \(g\) are therefore finite. No such smoothness assumption on arbitrary future unknown residuals follows merely from the \(C^{15}\) input (3).

Use the full inverse (4) and the finite complementary cells to obtain \(h_\theta\) with
\[
                {\cal A}S(W_\theta,Y_{h_\theta})
                                         =-{\cal A}J_\theta .
\]
Indeed the two fields meet only in the reserve, where the only leading field is \(U_R\), so (2) is their complete radial response. At the initial phase \(g=0\) and \(h_0=0\). The angular contribution is exactly that of the three specified finite cells with the computed coefficients; it vanishes entirely whenever \(g\) already satisfies (1). The field \(V_\theta+Y_{h_\theta}\) keeps the entire lower-order solution since \({\cal L}Y_{h_\theta}=0\).

Write \(D_\theta=-J_\theta-S(W_\theta,Y_{h_\theta})\). This compact physical tensor has zero ruling integral on every station. On the full optical window define \(E_\theta\) by
\[
       (E_\theta)_{uu}=(E_\theta)_{su}=0,\qquad
       (E_\theta)_{ss}=2u^2\,{\cal G}[D_\theta](x)/(2S),
                                                                    \tag{7}
\]
where \(2S\) is the full spherical arclength period as in R961. By (1) its angular function vanishes on the left exterior, and it vanishes on the right exterior directly from the lower-edge primitive. Thus this tensor is zero near the two actual outer collars. One has \({\cal G}[E_\theta]={\cal G}[D_\theta]\), including every point in every gap, by R957 (7). The true clamped periodic solution \(K_\theta=\mathcal R(D_\theta-E_\theta)\) therefore exists at this one geometry. The available regularity of the finite common field, the corrections and the profiles suffices for the two further derivative losses of the R957 right inverse and leaves \(C^2\) to spare. For the actual compact map
\[
  P_\theta=X+\epsilon W_\theta+\epsilon^2 R_\theta+
             \epsilon^3(V_\theta+Y_{h_\theta})+\epsilon^4 K_\theta
\]
the fourth-order error is exactly \(-\epsilon^4 E_\theta\), with the remaining terms \(O(\epsilon^5)\) uniformly over material and phase. These claims follow by expanding the Cartesian Gram tensor and use no mesh. In particular its whole physical radial and mixed rows have error \(O(\epsilon^5)\). It equals the actual initial \(X+\epsilon W_0\) at phase zero.

## A finite scalar closure of the radial metric without undoing the mixed estimate

On the band split \(P_\theta-X=B_\parallel N+Z_\perp\), where \(Z_\perp\perp N(s)\); the frame vector \(N\) is constant along each physical ruling. Both terms vanish in the outer collars. Keep a full ruling interval \([u_-,u_+]\) containing all these supports. For each \(s,\theta\) find \(a=a(s,\theta,\epsilon)\) from the actual single scalar condition
\[
  0=\chi(a):=\int_{u_-}^{u_+}
     \big(\sqrt{g_{\epsilon,uu}-
              |Z_{\perp,u}+\epsilon a\,Y_{\theta,u}|^2}-1\big)\,du .
                                                                    \tag{8}
\]
The radicand is uniformly near 1 for bounded \(a\) and small \(\epsilon\). Since \(P_\theta\) already matches the radial metric through degree four and \(\int B_{\parallel,u}=0\), rationalizing the two positive square roots gives \(\chi(0)=O(\epsilon^5)\). The derivative of \(\chi\) at \(a=0\) divided by \(\epsilon^2\) tends to
\[
                  -\int W_{\theta,u}\cdot Y_{\theta,u}\,du
                                 =-\int |Y_{\theta,u}|^2\,du .
\]
The orthogonality of the cross integral follows from the true full \(s\)-dependent cancellation for \(U_c\) in R963 and the disjoint support of \(U_R\). All the \(W_\theta\) and \(Y_\theta\) are perpendicular to \(N\). The pure integral is the common strictly positive ruling energy of the two leading profiles, bounded away from zero on the compact station circle. Division of (8) by \(\epsilon^2\) extends smoothly in \(\epsilon\) near zero, for example by Taylor expansion of the positive square root with its integral remainder. Uniform implicit inversion now gives one periodic \(a=O(\epsilon^3)\), with the finite station and phase derivatives needed for the embedding and Gram claims here. At \(\theta=0\) the root is zero.

Put \(\widehat Z=Z_\perp+\epsilon aY_\theta\), and \(\widehat B(s,u)\) equal to the lower-edge primitive, from \(u_-\) to \(u\), of the integrand in (8). Then
\[
    F_\theta=X+\widehat B N+\widehat Z,\qquad
                      |\partial_u F_\theta|^2=g_{\epsilon,uu}
\]
identically at the same actual material points of the band. Both \(\widehat B\) and \(\widehat Z\) match the original open collars to all available jets. Since \(\epsilon aY_\theta=O(\epsilon^4)\) and \(Z_\perp=O(\epsilon)\), rationalization also gives \(\widehat B-B_\parallel=O(\epsilon^5)\), including the finite derivatives used to compare the metric. The first variation \({\cal L}(aY_\theta)\) has identically zero \(uu,su\) rows for every station-dependent \(a\): \({\cal L}Y_\theta=0\), \(\partial_u a=0\), and \(N\cdot Y_\theta=0\). Its possible \(ss\) term is \(2a_s X_s\cdot Y_\theta\). Cross terms with \(P_\theta-X=O(\epsilon)\) are of order at least five. Accordingly the actual mixed metric error after (8) is still \(O(\epsilon^5)\), the radial row is exactly equal, and the longitudinal bound is \(O(\epsilon^4)\). The added longitudinal contribution from \(\epsilon a\) in (8) is included in this last bound. Where the chart is unchanged outside the active band the entire map is phase independent. The whole surface is a closed strong-\(C^2\) family of embeddings for sufficiently small fixed \(\epsilon\). The R963 first-order nonzero volume difference between endpoint images persists since the common reserve has the same leading value at both endpoints and all other changes are of higher order. A common positive normal radius follows as before from compact \(C^2\) closeness.

All physical reserve coefficients, including the sequence \(m_n^{-32}\), are frozen in the initial metric. Formula (5) has a scale loss and the spectral and station projections from R963 have not all been shown to vanish for the true longitudinal tensor (7). In particular (8) neither establishes the other two exact rows at a fixed positive input nor certifies the required normalized thickness, held movement, and grip diameter. A nonlinear iteration would have to control its later angular sources and their station and phase norms on this very same example.
