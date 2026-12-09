# R626. The constant field and the even phase of the type-fixed characteristics away from the lock

Fix a radial metric in the R607 material coordinates and a reflection-even scalar field. On its complete negative interval \((S,N)\), suppose \(W>0,\ C<0,\ k<0\), with the two simple metric turns at \(S,N\). Use the normalized angular coordinate \(X=3\theta\) of period \(2\pi\). Use the R501 type-fixed speeds of R609 and R619. Assume these real speeds are angularly \(C^1\), with integrable angular Lipschitz bounds through both turns. The R607 field satisfies these hypotheses. The following identity gives a scalar phase equation on nearby fields, including those whose physical return has a different rotation number. The explicit small-divisor estimate below is for the complementary angular equations at R607. [R607](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) · [R609](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [Hu, §7.5, equations (7.25)–(7.31)](https://hexagonmath.org/pdf/2611.00534v1)

## The mean on physical lifts

Write \(f_\pm\) for the two type-fixed maps in physical angles from the southern turn to the northern turn. Reflection \(\iota X=-X\) gives \(f_+=\iota f_-\iota\); choose their real degree-one lifts accordingly. Choose an odd orientation-preserving degree-one southern label \(h_S\) and a fixed \(T\). Define
\[
 g=R_{-T}h_S f_-^{-1},\quad o(y)=\tfrac12[g(y)-g(-y)],
 \quad e(y)=\tfrac12[g(y)+g(-y)],\quad
 h_N=o,\quad \epsilon=e\circ o^{-1}.
\]
Here \(R_t y=y+t\). The map \(o\) is an odd degree-one lift and \(o'=(g'(y)+g'(-y))/2>0\). Both \(e\) and \(\epsilon\) are periodic even functions. Whole turns in the choice of lift are fixed continuously. With \(\langle b\rangle=(2\pi)^{-1}\int_0^{2\pi} b(y)\,dy\), change of variables and periodic integration by parts give
\[
 \langle\epsilon\rangle=\langle e\,o'\rangle,\qquad
 d\langle\epsilon\rangle=\langle (de)o'-e'(do)\rangle
                         =\langle dg(y)\,g'(-y)\rangle .                 \tag{1}
\]
The last equality uses that \(o'\) is even, \(e'\) is odd and \(o'-e'=g'(-y)\). For a variation \(do\), its periodicity follows by differentiating the fixed degree; thus the integration by parts does not differentiate a discontinuous choice of argument. The derivative holds for differentiable families of these lifts in \(C^1\).

At the R607 lock take \(F=f_-^{-1}f_+\). A conjugacy to the irrational rotation may be chosen odd: in any conjugated coordinate the original reflection reverses the rotation, so its sum with the identity is constant modulo \(2\pi\) by density of its irrational orbit. Translate the label to put the image of the southern reflection center at zero. Choose \(2T\) as the real translation of \(h_S Fh_S^{-1}\), with \(2T=2\pi\alpha\bmod 2\pi\) in the indicated orientation. The relation \(h_S f_-^{-1}=R_{2T}h_S f_+^{-1}\) now makes \(g\) odd and \(\epsilon=0\). For a general neighboring pair, in the labels \(h_S,h_N\) the two forward maps are \((I+\epsilon)^{-1}R_{-T}\) and \((I-\epsilon)^{-1}R_T\). Hence the return is
\[
 R_T(I+\epsilon)(I-\epsilon)^{-1}R_T .
\]
Its first variation at the lock is \(2\,d\epsilon(u+T)\). In cycles the derivative of rotation is therefore \(\langle d\epsilon\rangle/\pi\). Indeed, integrate the lift displacement against an invariant probability of the varied return. Any weak limit of these probabilities is invariant for the irrational limiting rotation and is Haar. The derivative is unchanged by the choice of circle labels. Reversing the return reverses the sign of the cycle convention. This proves the factor \(\pi\) and identifies only the constant Fourier coefficient with the phase observation. [Physical phase in the complete original system](R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md)

## Uniform bracketing with one physical scalar

Keep \(g_{\rm metric}\) and \(h_S\) fixed and put \(v_a=v+a\), with \(W_a=W+2a>0\). The Hessian coefficients \(X_{\rm Hess},C,M\) stay fixed; \(X_{\rm Hess}\) here denotes the meridional Hessian slot, distinct from the angular coordinate \(X\). Write \(t_a=\sqrt{-k}\sqrt{W_a}/w\). The minus speed in normalized angle and its derivative are
\[
 c_-^X=3(-M-t_a)/C,\qquad
 \partial_a c_-^X={3\sqrt{-k}\over w(-C)\sqrt{W_a}}>0.                \tag{2}
\]
The metric turns stay fixed. The derivative in (2) vanishes at a simple turn and is integrable there. For the angular flow \(\phi^a_{\tau N,-}\), variation of constants gives
\[
 \partial_a f_-^a(x)=\int_S^N
      (\phi_{\tau N,-}^a)'(x_\tau)
      \,\partial_a c_-^X(\tau,x_\tau)\,d\tau>0 .
\]
The positive Jacobian is the derivative from the intermediate physical angle to the northern physical angle. At fixed northern \(y\), \(d_ag(y)=-g'(y)(\partial_a f_-^a)((f_-^a)^{-1}y)\). Substitution in (1) proves strict decrease of the even mean throughout every interval of admissible \(a\), with exact derivative
\[
 \partial_a\langle\epsilon\rangle
 =-\big\langle g'(y)g'(-y)\,(\partial_a f_-^a)((f_-^a)^{-1}y)\big\rangle .
                                                                    \tag{3}
\]
This uses the type-fixed speeds, before Hu’s auxiliary correction of their return. It requires no differentiability of a rotation number away from the lock.

For a closed common subinterval \(I\Subset(S,N)\), take lower bounds \(m_g\le\inf g'\) and \(m_I\le\inf_{\tau\in I}(\phi^a_{\tau N,-})'\), uniformly over the parameter range and a proposed family of fields. A measurable lower bound for minus (3) is
\[
 d_I=m_g^2m_I\int_I\inf_{a,X,\ {\rm field}}
       {3\sqrt{-k}\over w(-C)\sqrt{W+2a}}\,d\tau.                       \tag{4}
\]
There is also a sharper local bound which needs no northern derivative estimate. Write \(J_\tau(x)=(\phi_{S\tau,-}^a)'(x)\) and \(f=f_-^a\). Then
\[
 g'(f(x))={h_S'(x)\over J_N(x)},\qquad
 \partial_af(x)=J_N(x)\int_S^N{\partial_a c_-^X(\tau,x_\tau)\over J_\tau(x)}\,d\tau.
\]
The two final Jacobians cancel in (3), and the remaining positive density \(g'(-y)\) has mean exactly one. One may therefore replace (4) by
\[
 \int_I\inf_{a,x,\ {\rm field}}
 \left[{h_S'(x)\over J_\tau(x)}
       {3\sqrt{-k}\over w(-C)\sqrt{W_a}}(\tau,x_\tau)\right]\,d\tau . \tag{4a}
\]
In particular take \(I=(S,S+\delta)\) measured from each genuine turning time, with a common \(\delta>0\). If in that collar \(-k\ge\mu_* (\tau-S)\), \(w(-C)\sqrt{W_a}\le A_*\) and \(h_S'/J_\tau\ge d_*>0\), then (4a) is at least \(2d_*\sqrt{\mu_*}\delta^{3/2}/A_*\). All the required flow distortion is on the launch collar.

In fact the whole angular distortion of the physical feet may be removed from the lower price. For fixed \(\tau\), change the integration variable in (3) to the intermediate angle \(x\), writing \(y=\phi_{\tau N,-}^a(x)\) and \(J=(\phi_{\tau N,-}^a)'(x)\). The contribution per unit \(\tau\) is
\[
 \big\langle g'(y)g'(-y)\,J^2\,\partial_a c_-^X(\tau,x)\big\rangle_x
 \ \ge\ (\inf_x \partial_a c_-^X)
          \big\langle J\sqrt{g'(y)g'(-y)}\big\rangle_x^2.
\]
The last mean equals \(\langle\sqrt{g'(y)g'(-y)}\rangle_y\). Set \(u=o(y)\), so \(g'(\pm y)=o'(y)(1\pm\epsilon'(u))\). Thus the following uniform price on any common material subinterval, or on collars measured from the corresponding turns, replaces (4):
\[
 -\partial_a\langle\epsilon\rangle\ \ge\
 \big\langle\sqrt{1-\epsilon'(u)^2}\big\rangle_u^2
       \int_I\inf_x {3\sqrt{-k}\over w(-C)\sqrt{W_a}}\,d\tau .        \tag{4b}
\]
The same last factor can be bounded with the material boxes of (4a). The squared mean is one at the lock. It is positive for every admissible pair of monotone lifts, since \(g'(\pm y)>0\) implies \(|\epsilon'(u)|<1\). If \(\|\epsilon'\|_\infty\le d<1\), it is at least \(1-d^2\); if only \(\|\epsilon'\|_{L^2(du/(2\pi))}\le d<1\), it is at least \((1-d^2)^2\). Neither estimate requires control of a pointwise derivative along the rest of the northern foot.

If the bounds are positive on \([-a_0,a_0]\) and the initial mean has magnitude \(<a_0d_I\), there is a unique value in that interval giving zero mean, with \(|a|\le|\langle\epsilon(0)\rangle|/d_I\). Joint continuity and this uniform slope bound imply continuous selection. At the actual lock the two-gauge-free material constant has phase in \((-.484447,-.4665974)\) cycles per unit. Equations (1)–(3) then give an absolute mean slope \(>1.4658\) at that point. A uniform numerical value of (4) on a proposed strong neighborhood still has to be supplied. [Measured constant row and true material probes](../notes/2026-12-09-e68bc6c3-R623-original-probe-actions-and-two-measured-positive-energies.md)

The principal determinant of the raw equation before multiplication by its positive density is \(X_{\rm Hess}C-M^2=KW+F\). At nonzero \(F\) its characteristics can differ from the flows in (2). On the negative band the R501 correction replaces \(X_{\rm Hess}\) by \(X_{\rm Hess}-F/C\); its determinant is \(KW\). The angular coefficient difference is \(F/C\), with the actual weak density \(J=W^{-3/2}\) and the physical angular derivatives in its weak form. Under addition of a constant the unweighted raw Hessian matrix is unchanged. Equation (3) gives monotonicity of the type-fixed return used at R607. At an actual raw zero the two principal matrices agree. The raw/type comparison on the whole varying field and both cuts must still be paid when using this chart to solve the original equation. [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [R617 at the actual type-fixed lock](R617-the-infinite-frobenius-return-at-the-explicit-physical-rotation-lock.md)

Both original linear material gauge observations annihilate the global constant at fixed metric. On the physical unnormalized scalar equation the exact change, also on its original regular polar disks, is
\[
 F(v+a)=X_{\rm Hess}C-M^2-K(W+2a)=F(v)-2Ka.                           \tag{5}
\]
Thus only the radial mean of the raw residual changes for each fixed radial metric. Globally adding the same constant preserves the equality of the two traces and their derivatives at the original cuts. In the formulation with eliminated caps, one must carry the changed Dirichlet data and the radial load on both complete caps. In the normalized body one must retain \((F-2Ka)/(W+2a)^{3/2}\) with its original factors. The differential of the type correction, original parameter columns, auxiliary elimination and remaining angle conditions also stay in the complete system. Removing one scalar in (3) amounts to choosing a complement to the constant in the space of fields; it does not append a second copy of that direction.

## The other even coefficients at the lock

For a change \(dh_S=v_S\circ h_S\) with \(v_S\) odd, holding the physical maps fixed, \(d\epsilon=M_Tv_S\) where
\[
 M_Tv_S(u)=\tfrac12[v_S(u+T)-v_S(u-T)],\qquad
 M_T\sin(ju)=\sin(jT)\cos(ju).
\]
For fixed labels and variations of the type-fixed speeds in physical coordinates, write \(G_-(\tau,X)=h_N\phi_{\tau N,-}(X)\) at the anchor. Differentiating \(g\) and changing variables to \(u=G_-(\tau,X)\) gives each bulk cosine moment for \(j\ge0\),
\[
 \langle(d\epsilon)\cos(ju)\rangle_{\rm bulk}
 =-\int_S^N\!\!\int_{\mathbb T} (G_{-,X})^2\cos(jG_-)\,
                       dc_-^X(\tau,X)\,{dX\over2\pi}\,d\tau.            \tag{6}
\]
These are moments; the real cosine-series coefficient for \(j>0\) is twice the displayed moment. The factor \(\cos(jG_-)\) is constant along the minus characteristic. It introduces no \(j\) in the integration by parts of a total *characteristic* derivative used in the R619 three-slot velocity formula. Bounds for other derivatives of the test still require their Fourier factors. For moving turn times, add the start and end contributions from the flow variation. At a turn the common normalized drift is \(3(-M/C)\), odd by reflection. Consequently the northern contribution to \(d\epsilon\) vanishes after even projection. With \(w_S=(h_S' c^X(S))\circ h_S^{-1}\), the southern contribution is \(M_Tw_S\,dS\). Its inverse costs the actual odd function \(w_S\,dS\) directly. The same change-of-coordinate rule applies to any specified odd change of an endpoint's physical angle. Direct variations of the controls and all physical normalization factors must be included in (6). [Physical shooting and original velocity variation](R619-a-phase-bordered-material-inverse-coupled-to-the-canonical-optical-exterior.md)

For \(\alpha=(-1114+3\sqrt3)/1693\) and all integers \(j\ge1\),
\[
                  j\,|\sin(jT)|>3/10.                                  \tag{7}
\]
Here is an integer verification including the small indices. Put \(a=-\alpha\), \(d=\operatorname{dist}(ja,\mathbb Z)\). If \(j\sin(\pi d)\le .3\), concavity gives \(d\le .15/j\). For \(j<50\), enclose \(a\) between \(65493434588/10^{11}\) and \(65493434589/10^{11}\). The polynomial \(p(x)=1693x^2-2228x+733\) and the sign of \(p'\) select the smaller root; the following entire integer check bounds \(jd\) on each closed interval, including its endpoints.

~~~js
const q = 10n ** 11n, lo = 65493434588n, hi = lo + 1n
const p = x => 1693n*x*x - 2228n*x*q + 733n*q*q
if (!(p(lo)>0n && p(hi)<0n && 3386n*hi<2228n*q)) throw Error("root")
for (let j=1n; j<50n; ++j) {
  const left = j*lo, right = j*hi, k = left/q
  const gaps = [left-k*q, (k+1n)*q-right]
  const gap = gaps[0]<gaps[1] ? gaps[0] : gaps[1]
  if (10000n*j*gap <= 1055n*q) throw Error("small index")
}
~~~

The independent [integer verifier](../notes/2026-12-09-e68bc6c3-R626-phase-divisors.mjs) also checks the rational inequalities below. This gives \(jd>.1055\), while \(d\le .15\) and \(\sin(\pi d)\ge \pi d[1-\pi^2(.15)^2/6]>3.02d\) would give \(jd<.1\). For \(j\ge50\), the putative bound first gives \(d\le .003\); the same sine estimate with .003 in place of .15 gives \(jd<.0955\), hence \(d<.0955/50\). With \(n\) the nearest integer to \(ja\), the nonzero integer \(1693n^2-2228nj+733j^2\) has modulus at most \(1693d^2+6\sqrt3\,jd\), strictly below \(1693(.0955/50)^2+6(1.733)(.0955)<1\). This proves (7).

For a mean-zero even error \(\sum_{j\ge1} b_j\cos(ju)\) in the Wiener strip norm, the exact odd correction has coefficients \(b_j/\sin(jT)\). Across strip loss \(\delta>0\), its value norm costs at most \(10/(3e\delta)\) times the input norm, and its angular derivative at most \(40/(3e^2\delta^2)\) times that norm. Signed measurements in (6) may instead be divided by the actual \(\sin(jT)\) before summation. The real scalar bracket (4), these nonconstant moments, the corrected phase shift and the full boundary inverse serve distinct roles. An exact raw zero, a uniform nonlinear solve in the geometric tube and the two simultaneous open grips remain to be established.
