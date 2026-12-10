# A bounded output with the complete type-fixed derivative and the raw augmented zero set

Work at the *actual* [R607 anchor](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) \(A=(v_A,w_A,0)\), with the physical multiplier removed from the trial. Use the [R594 output cutoff](2026-12-08-e68bc6c3-R594-compact-output.md) and the original frozen column \(b_b=-w_b^2\sqrt{W_b}Z/(4v_b^2)\). The cutoff of \(Z\) is its own. Put \(u=(\log w)_\tau,\ P=v_\tau/w,\ a=v_\theta/w,\ W=2v-P^2-a^2,\ J=W^{-3/2},\ C=(v_{\theta\theta}+uv_\tau)/w^2-1\), and \(F=\det_g(\nabla_g^2v-g)-KW\). Write
\[
 R=-w^2JF+\kappa b_b,\qquad z=v-v_A,\qquad \gamma=\log(w/w_A).
\]
All operators below act on the **whole** physical angular circle at each material time. No new angular projection is imposed on the equation, solution, forcing or test.

**Result.** The output below has exactly the R594/R607 value and first derivative at \(A\), with the fixed column and the complete signed angular divergence, including both metric directions. On the real tube it is zero if and only if \(R=0\). Its derivative and second derivative are bounded on the *same* angular Wiener width .00114, with no extension of the unknown field. This changes the nonlinear equation away from its zero set and preserves the linearization only at the specified anchor. It does not transfer a Newton inverse at other states.

## Construction

**Coordinate correction to 00c0ade5.** The 96 modes of [R497](../results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md) use its Möbius angle, not physical angle. The original assertion \(P_{708}F_A=F_A\) is withdrawn. Use the following rational projection throughout. This replacement preserves the stated first and second prices and improves the real output inverse.

Let \(P_j\) select \(|k|\le j\) in \(e^{3ik\theta}\), let \(D=\partial_\theta\), and set \(d=3600,\ n=708\). Define the fixed **orthogonal** projection \(U\) on angular \(L^2\) as follows. Keep all modes through \(n\). On the positive tail, after factoring out \(\zeta^{709}\) with \(\zeta=e^{3i\theta}\), project onto
\[
 \left\{\frac{p(\zeta)}{(1-\bar a_*\zeta)^{196}}:\deg p\le195\right\},
\]
where \(a_*\) is the inner zero of the degree-one R497 circle automorphism (use its reciprocal convention if the angle is reversed); \(|a_*|<.431\). Use the conjugate space for the negative tail. In particular \(U\) preserves real data and the material parity, since the original warp is real. With multiplication understood on both sides of the inner projection, define
\[
 B=(I-P_d)J_A U J_A^{-1},\qquad \Pi=P_d+B.
\]
Only use these operators on the compact support of \(\chi\). Set
\[
 X=-\frac{\chi}{C_A}\frac{z_\theta}{w_A^2},\qquad
 Q=\chi\left[2\gamma(1+1/C_A)-\frac{\gamma'}{w_A}\frac{P_A}{C_A}\right],\qquad
 {\cal T}=(I+Q+D M_X\Pi)R.                                    \tag{1}
\]
Here \(M_X\) multiplies by \(X\), and \(D\) acts on the *whole product*. Off the support take \({\cal T}=R\). A physical force supported in the unchanged receiving collars can be subtracted on either side. No derivatives of this force enter (1). Retain the same two cap equations, conormals, gauges and actual phase.

On this support \(v_b\) has degree 96 in the Möbius angle, with inner and outer poles \(a_*,1/\bar a_*\), and is bounded at zero and infinity. The held pulse, \(t\) and the [narrow response](2026-12-08-e68bc6c3-R606-explicit-meridian-residual.md) use the low material harmonics through 354. A term through degree 46 in the same warped coordinate would also be covered. The two [nonpolynomial lifts](2026-12-08-e68bc6c3-R606-explicit-polar-family.md) live within \(2^{-16}\) of the cuts. Each angular derivative acts by \(3i\zeta\partial_\zeta\), increasing either nonzero pole order by at most one and preserving growth order at infinity and pole order at zero. Time differentiation does not change the warp. The metric is radial. Thus the rational numerator \(F_A\) has at most order \(2(96+2)=196\) at either nonzero pole and order at most \(2\cdot354\) at zero and infinity. By partial fractions the coefficients of its positive tail are a polynomial of degree at most 195 in the mode times \(\bar a_*^k\); shifting the start of the sequence leaves this form unchanged. The negative tail is its conjugate. Hence \(U F_A=F_A\) and **\(\Pi R_A=R_A\)**, with neither \(F_A\) nor \(R_A\) assumed polynomial. The projection acts only inside the correction to the full output.

The first variation of (1) is exactly
\[
 \dot R+Q(\dot\gamma) R_A+D(X(\dot v)R_A).
\]
For the scalar correction this is \(+D(\chi J_AF_A\dot v_\theta/C_A)\); for the metric it is \(-w_A^2 J_AF_AQ\). This is the negative-density orientation of the [two signed corrections](2026-12-08-e68bc6c3-R607-complete-raw-type-source.md), including the first-order term. In particular the held scalar is included in \(\dot v\); it is not subtracted from the metric column twice. Equivalently, differentiating the R501 output at the anchor gives \(-\chi\dot C/C_A+Y+X D\log(l_AJ_A)=DX+X D\log J_A+Q\), with \(l_A=(-C_A)^{-\chi}\). The \(\kappa\) derivative is exactly \(b_b\) because \(X=Q=0\) at the anchor. The requirement \(\kappa_A=0\) matters in the identity \(\Pi R_A=R_A\).

## Real invertibility of the output, not of the boundary problem

Use the eight scalar slots (value, two first derivatives divided by \(w_A\), three frame Hessians, two first derivatives divided by \(w_A^2\)) and the three metric slots \(\gamma,\gamma'/w_A,\gamma''/w_A^2\), each at most .001 in real supremum. The [R608 contour certificate](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) gives, on physical width .005 on this support,
\[
 -\Re C_A>.242,\quad |P_A|<1.530,\quad |J_A|<2.09,\quad
 |J_A^{-1}|<20 .
\]
Use \(|u_A|<5\) (the R607 clock bound 4.42 with the stated metric increments, or the R497 bound and the same two small radial controls). Write \(c=.242,\ e=.001\). Since \(1/(-C_A)\) lies in the disk of center and radius \(1/(2c)\), Cauchy's estimate after subtracting the center gives \(\|D(1/C_A)\|_{\infty,\mathbb R}\le 1/(.010c)\). Thus
\[
 \|X\|\le x=e/.388,\quad \|DX\|\le b=106e/c,\quad
 \|Q\|\le q=2e+3.53e/.388.
\]
For the first and last use the sharper real \(-C_A>.388\) from R501's .38823 and R608's .000010 change. For the second bound use \(z_{\theta\theta}/w_A^2=H_{22}(z)-u_A z_\tau/w_A^2\). All derivatives here are in physical angle.

At fixed time consider \(L_0=I+D M_X P_d\) on angular \(L^2\). Its compression on \(P_d\) has real part at least \(1-b/2\), by periodic integration by parts for real \(X\), also on complex tests. This finite square is invertible. Solving there for \(P_d r\) and then reconstructing \(r=f-D(X P_d r)\) gives
\[
 \|L_0^{-1}\|\le E=1+(b+10800x)/(1-b/2)<37.3.
\]

Here are simultaneous bounds for the true rational tail. In the positive tail space an orthonormal basis is
\[
 e_l(\zeta)=\frac{\sqrt{1-|a_*|^2}}{1-\bar a_*\zeta}
   \left(\frac{\zeta-a_*}{1-\bar a_*\zeta}\right)^l,\qquad 0\le l<196 .
\]
Indeed its squared first factor is the change of circle measure; the 196 functions have the required common denominator and are independent. On \(|\zeta|=1.3\) their first factor costs less than 3 and the ratio at most \((1.3-.431)/(1-1.3\cdot .431)<2\), by maximizing the squared ratio over the circle. For an input of \(L^2\) norm one, Cauchy's formula thus bounds the coefficient at index \(709+j\) by \(43\cdot2^{196}1.3^{-j}\), including the coefficient vector norm by orthogonality. Use the conjugate bound on the other side. In physical \(A_{.00114}\), the sum of both tails beyond 1450 costs below \(10^{-19}\) and the differentiated sum below \(10^{-15}\): start at \(j=742\), use \(e^{.00342\cdot1451}<150\) and ratio \(e^{.00342}/1.3<.78\). These prices work also in real \(L^2\). After \(J_A^{-1}\), \(J_A\) and one derivative the resulting cost is still below \(10^{-9}\), using 280, 30 and 5040 for their respective Wiener bounds (the last is for \(D J_A\)).

For \(P_{1450}U\) use cost one on real \(L^2\). On \(A_{.00114}\) use 501: the center through 708 costs one, and the other 1484 coefficients cost at most \(\sqrt{1484}e^{.00342(1450-709)}<500\) by orthogonality and the starting weight of their input. Thus for either \(L^2\) at \(\sigma=0\), or \(A_\sigma=\ell^1(e^{3|k|\sigma})\) at \(\sigma=.00114\), put \(t=3(.005-\sigma),\ y=\exp(-t),\ m=d-1450+1=2151\). In \((I-P_d)J_A P_{1450} U J_A^{-1}\) only \(J_A\) frequencies \(|k|\ge m\) survive. The corresponding bounds before adding the \(10^{-9}\) errors are
\[
 p=\frac{4.18\,y^m H}{1-y},\qquad
 p\left(10803+\frac{3y}{1-y}\right),
\]
for the operator and its angular derivative, where \(H=20\) for real \(L^2\) and \(H=280\cdot501\) for \(A_\sigma\). Multiplication by \(J_A^{-1}\) costs at most its real sup or 14 times its .005 contour sup by the two-line Parseval estimate below. Including both tails the pairs for \(B,DB\) are bounded by \((.000005,.031)\) and \((.011,66)\), respectively. In particular
\[
 \|Q+D M_XB\|_{2\to2}<\epsilon=q+.000005 b+.031x,\qquad
 \frac{E}{1-E\epsilon}<64.
\]
This proves the claimed pointwise-in-time equivalence on the real tube and preserves threefold parity. Even if a field is defined via a smaller analytic norm, its real zero determines all its angular coefficients. Invertibility as an operator on the same complex Wiener space is not needed for this implication.

## Same-width nonlinear costs

Now charge the eight and three slots above in \(A_{.00114}\), with their respective maxima \(S,M\). On this space \(P_j\) costs one and the complete analytic inputs have unrestricted frequency support. For any original coefficient of contour sup \(U\), the two Parseval inequalities followed by Cauchy–Schwarz give
\[
 \|f\|_{A_\sigma}<14U,\qquad
 \|Df\|_{A_\sigma}\le U\sqrt{36p_0(1+p_0)/(1-p_0)^3}<2410U,
 \quad p_0=y^2 .
\]
The first cost uses \(2/\sqrt{1-p_0}\); the derivatives in the second sum have physical weight \(3|k|\). Apply these to the known coefficients, never differentiating an input jet a third time. Subtract the disk center for \(-1/C_A\) before using them: the two bounds are \(15/(2c)<31\) and \(2410/(2c)<4980\). With \(s=381000,\ m_1=207\),
\[
 \|D M_X\Pi\|<s S,\qquad \|Q\|<m_1 M
\]
for nonzero corresponding input norm. More precisely, writing \(r_{22},r_\tau,r_\theta\) for the three prices \(H_{22}(z),z_\tau/w_A^2,z_\theta/w_A^2\), use
\[
 1.011[31(r_{22}+5r_\tau)+4980r_\theta]
     +10866\cdot31r_\theta.
\]
This keeps the large factor off the radial Hessian. For a weak test the new divergence contributes exactly \(-\langle X\Pi R,D\varphi\rangle\), so its angular coefficient is bounded by \(1.011\cdot31r_\theta\|R\|_{A_\sigma}\), without the factor 10866. There is no radial flux change from this divergence; the raw weak terms retain their original fluxes.

On \(S,M\le .001\), the [same-width raw computation](2026-12-10-e68bc6c3-R633-the-complete-Gauss-density-at-fixed-angular-width.md) gives strong second derivatives \(197420,1006524,2007295\) in SS, SM, MM. Its first entries give \(6184,54858\) for S,M: in the linked integer reader, read `decimal(14n*N[1])` immediately after the construction of \(N\), for \((sh,sk,alg)=(1,1,1),(0,0,1)\). The outward values are 6183.942386136226 and 54857.662173425654. The fixed column costs at most \(14\cdot66=924\) by R608. Let \(a_i=(s,m_1,0)\), \(d_i=(6184,54858,924)\), for scalar, metric, multiplier; put the undisplayed raw second entries equal to zero. Since the prefactor in (1) is **affine**, a complete second price is
\[
 [1+sS+m_1 M]R''_{ij}+a_i d_j+a_j d_i .
\]
Consequently the SS, SM, MM, Sκ, Mκ, κκ prices can be taken as
\(4788000000,\ 21287000000,\ 790000000,\ 352045000,\ 191269,\ 0\).
Taylor's integral remainder uses one half of this symmetric quadratic form. These are conservative strong bounds, not a contraction verdict. In particular neither a .000021 strip supremum nor a real .001 jet bound implies this Wiener hypothesis.

[Integer checks](r508_physical_material_integral/r633_bounded_output_gates.mjs) use only rational arithmetic and upper bounds on negative exponentials by reciprocal positive Taylor sums. Formula (1) removes angular width loss from the **output retyping** at this specific R607 Newton center. The full inverse, the cap and moving-phase solution maps, regularity and the nonlinear fixed point require their own estimates.
