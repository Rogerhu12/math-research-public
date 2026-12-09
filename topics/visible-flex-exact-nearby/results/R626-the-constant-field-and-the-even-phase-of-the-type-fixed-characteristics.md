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

The principal determinant of the raw equation before multiplication by its positive density is \(X_{\rm Hess}C-M^2=KW+F\). At nonzero \(F\) its characteristics can differ from the flows in (2). On the negative band the R501 correction replaces \(X_{\rm Hess}\) by \(X_{\rm Hess}-F/C\); its determinant is \(KW\). The angular coefficient difference is \(F/C\), with the actual weak density \(J=W^{-3/2}\) and the physical angular derivatives in its weak form. Under addition of a constant the unweighted raw Hessian matrix is unchanged. Equation (3) gives monotonicity of the type-fixed return used at R607. At an actual raw zero the two principal matrices agree. The raw/type comparison on the whole varying field and both cuts must still be paid when using this chart to solve the original equation. [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [R617 at the actual type-fixed lock](R617-the-infinite-frobenius-return-at-the-explicit-rotation-lock.md)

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

## Selecting the true type-fixed rotation throughout a field family

For this selection keep \(h=h_S\) fixed while varying the physical constant; it need not conjugate the initial return. Put \(F_a=(f_-^a)^{-1}f_+^a\), and \(\widehat F_a=hF_a h^{-1}\) in consistent real lifts. Define \(q_a=\partial_a c_-^X=-\partial_a c_+^X\) as in (2), and \(J_{\sigma,\tau}=(\phi^a_{S\tau,\sigma})'\). On each forward trajectory set
\[
 A_\sigma(x)=\int_S^N
    {q_a(\tau,\phi^a_{S\tau,\sigma}(x))\over J_{\sigma,\tau}(x)}\,d\tau>0.
\]
Then \(\partial_a f_-^a=(f_-^a)'A_-\) and \(\partial_a f_+^a=-(f_+^a)'A_+\). Differentiating \(f_-^a(F_a(x))=f_+^a(x)\) yields
\[
               -\partial_a F_a(x)=F_a'(x)A_+(x)+A_-(F_a(x)).
\]
After conjugation the second term is \(h'(F_a(x))A_-(F_a(x))\). Thus the launch-collar bound (4a) gives the **pointwise** inequality \(-\partial_a\widehat F_a(u)\ge d_I>0\) on the whole circle. The angularly averaged bound (4b) alone cannot replace this pointwise input.

The existing data give a strictly positive **pointwise** price at the R607 anchor. Put \(F_\tau=\phi_{S\tau,-}^{-1}\phi_{S\tau,+}\), \(z=\sqrt{-k}\) and \(Q=-wC/\sqrt W\). At fixed material time, \(Q(c_-^X-c_+^X)=6z\) and \(Qq_a=3z/W_a\). In the true southern label the two transported angle derivatives divided by \(Q\) obey \(m=.7369748<r_\pm<M=1.216867\). In particular \(|\partial_\tau h(F_\tau(x))|=6z\,r_-(\tau,\phi_{S\tau,+}(x))\). The lift at \(N\) has displacement of magnitude at least \(2\pi\operatorname{dist}(\alpha,\mathbb Z)>2.16805\). Hence
\[
 \int_S^N z\,d\tau\ \ge {2\pi\operatorname{dist}(\alpha,\mathbb Z)\over6M}
 >.29694 .
\]
The R607 field has \(W<7.278\); at the lock \(\widehat F'_0=1\). Each of the two terms in its constant derivative after conjugation is at least \(3m\int z/7.278\). Uniformly over the entire normalized real angle this gives
\[
  -\partial_a\widehat F_0(u)\ \ge\
   {m\,2\pi\operatorname{dist}(\alpha,\mathbb Z)\over M(7.278)}
       > .1804\quad\hbox{radians per unit of the physical constant}.     \tag{8a}
\]
This is distinct from the cycles-per-unit phase mean. The scalar integral is unchanged at a fixed metric. For a variable metric, if a common interval of length at most two contains both negative sets and \(\|k-k_0\|_\infty\le10^{-5}\) on it, its change is at most \(2\sqrt{10^{-5}}\) by the positive-part square-root inequality. It remains \(>.2906\). Under the additional neighborhood bounds \(W_a<7.4\) and \(\partial_X(h\phi_{S\tau,-}^{-1})/Q>.70\), just the second term gives a pointwise bracket rate \(>.082\). These last neighborhood hypotheses are stated as tests. The price (8a) is at the actual anchor. [Real transported densities, material-slice proof](../notes/2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md) · [R607 physical parameter boxes](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)

Suppose \(\|\widehat F_0-I-2T\|_{\infty,\mathbb R}\le b\) and (4a) holds uniformly for \(|a|\le a_0\), with \(b<a_0d_I\). At \(a=\pm b/d_I\) the two lifts bound the rigid rotation from below and above, respectively. Order and continuity of the rotation number of degree-one increasing lifts yield an \(a_*\) with \(|a_*|\le b/d_I\) and **the prescribed rotation number**. This bracket tests the full return. In contrast, solving (3) for one chosen \(h\) sets only the even mean to zero. The stronger conclusion uses the separate pointwise comparison just proved. It is a conclusion about the type-fixed characteristic equation. Equation (5) gives the exact raw load of the selected constant.

Here is a directly testable analytic input at the selected parameter. Use \(\|v\|_r=\sum_{j\in\mathbb Z}|\widehat v_j|e^{r|j|}\) in one fixed label, and write \(\Pi_\perp\) for removal of the constant. An increasing lift of rotation number \(2T/(2\pi)\) has a real point where it agrees with \(I+2T\): otherwise one of the two rigid translations with a strictly positive extra displacement or a strictly negative one bounds the lift everywhere. Thus for \(E_a=\widehat F_a-I-2T\),
\[
 \|E_{a_*}\|_r\le 2\|\Pi_\perp E_{a_*}\|_r
 \le 2\bigl(\|\Pi_\perp E_0\|_r+
             |a_*|\sup_{|a|\le a_0}\|\Pi_\perp\partial_a E_a\|_r\bigr). \tag{8}
\]
This estimate requires a genuine common strip for those Fourier inputs. It can be tested using a verified analytic return theorem such as R609 §4 on that theorem's own width and normalization. The present R607 label width by itself does not imply the .00155-wide return estimate used there.

There is also a reflected-circle test entirely in the even residual coordinates. This gives one explicit gate when the available common strip is narrower. At \(a_*\) form \(o,\epsilon\) as above. The full return displacement in the corresponding labels is \(2\epsilon((I-\epsilon)^{-1}(u+T))\), so \(\epsilon\) has a real zero. This continues to hold after every odd reparametrization. Set \(v=-M_T^{-1}\Pi_\perp\epsilon\), and replace \(h_S\) by \((I+v)h_S\). In the old northern label \(u=o(y)\) define
\[
 W=\operatorname{Odd}_u v(T+u+\epsilon(u)),\qquad
 B=\operatorname{Even}_u\{v(T+u+\epsilon(u))-v(T+u)\}.
\]
The new northern odd chart is \((I+W)o\), and exactly
\[
       \epsilon_{\rm new}\circ(I+W)=\langle\epsilon\rangle+B.           \tag{9}
\]
Since the new residual has a real zero, \(|\langle\epsilon\rangle|\le\|B\|_\infty\). In particular the first reparametrization removes the nonconstant first-order error, and its mean also costs only the quadratic remainder. The physical field, metric and constant \(a_*\) are held fixed in these reparametrizations.

For a numerical criterion, take \(0<\delta_0\le1\), \(r_0>7\delta_0\), and require \(\|\epsilon\|_{r_0}\le\delta_0^2/(8\cdot3.61)\) at the selected parameter. It suffices to certify twice the nonconstant Wiener mass there. At a step with width \(r\), loss \(\delta\) and \(E=\|\epsilon\|_r\), (7) gives \(\|v\|_{r-\delta}\le1.227E/\delta\), \(\|v'\|_{r-\delta}\le1.805E/\delta^2\). On \(s=r-2\delta\), Wiener composition and integration along the straight segment between \(u\) and \(u+\epsilon(u)\) give
\(\|B\|_s\le1.805E^2/\delta^2,\ \|W\|_s\le1.227E/\delta\) whenever \(E\le\delta\). If \(\|W\|_s\le\delta/4\), the inverse of \(I+W\) on \(s-\delta\) is \(I+\tilde W\), with \(\|\tilde W\|_{s-\delta}\le\|W\|_s\). Indeed the fixed point equation \(\tilde W=-W\circ(I+\tilde W)\) maps that ball to itself and has Lipschitz bound \(2\|W\|_s/(e\delta)<1\) there. Equation (9) then gives \(E_{\rm new}\le3.61E^2/\delta^2\).

Set \(\delta_n=2^{-n}\delta_0,\ r_{n+1}=r_n-3\delta_n,\ z_n=4\cdot3.61 E_n/\delta_n^2\). Then \(z_0\le1/2,\ z_{n+1}\le z_n^2\), which guarantees the preceding smallness and inverse gates. The sum of the individual upper shift bounds on either chart is at most \(1.227\,\delta_0/(4\cdot3.61)<.086\,\delta_0\), using \(z_n\le1/2\) and \(\sum\delta_n=2\delta_0\). Hence the forward chart compositions converge analytically on the original label strip \(r_0-7\delta_0\). Their real derivatives remain positive: the sum of the southern derivative errors is at most \(1.805/(4\cdot3.61)\) since \(\sum 2^{-2^n}<1\); the northern sum is at most twice this by \(|\epsilon'|<1\) on the real axis. Real inversion and passage to the limit in the two maps give the exact conjugated half-returns \(R_{\pm T}\). Once such a conjugacy exists, the selected \(a_*\) is unique in the pointwise bracket: in this chart every different \(a\) gives a lift uniformly strictly above or below the irrational rigid rotation.

For a field family satisfying these gates on common domains with uniform margins, continuity of rotation and the uniqueness just proved give continuous selection of the real constant by compactness of its bracket. The chart iterations converge uniformly on smaller strips, so the normalized charts vary continuously when the measured input maps do. These are sufficient gates with explicit strip loss. Each new field must supply the real bracket and the full complex Fourier or even residual input; in particular the 1944-element R618 bound on one projected displacement does not supply that Fourier measurement. Propagation of the complete boundary inverse, the compensated phase shift, polar equations, genuine grips and nonlinear geometry remains necessary for an exact physical family.


## A finite rotation bracket measured on one unshifted field

Keep a fixed radial metric, its two turns and an increasing southern label \(h\). Only the scalar constant in \(v+a\) varies. Use \(W=W(v)>0,\ Q_0=-wC/\sqrt W,\ z=\sqrt{-w^2K}\) on the negative band and take \(W+2a>0\). Let \(H_\sigma^0(\tau)=h\circ(\phi^0_{S\tau,\sigma})^{-1}\) and \(r_\sigma^0=\partial_XH_\sigma^0/Q_0\). The superscript denotes the *unshifted* field. On the real circle both factors in this ratio are positive. The normalized speeds in \(X=3\theta\) give
\[
 (c_\sigma^{X,a}-c_\sigma^{X,0})Q_0
   =-\sigma\,{6az\over\sqrt W(\sqrt{W+2a}+\sqrt W)} .
\]
In particular \(Q_a\partial_a c_-^{X,a}=3z/(W+2a)\) for \(Q_a=-wC/\sqrt{W+2a}\), and \(Q_0\partial_a c_-^{X,a}\) has a different denominator away from \(a=0\). The preceding finite difference follows directly by rationalizing the two square roots. Transport \(H_\sigma^0\) along the **shifted** real trajectory \(X_\sigma^a(\tau)\). Its change between the actual turns is exactly
\[
 H_\sigma^0(N,X_\sigma^a(N))-H_\sigma^0(S,X_\sigma^a(S))
 =-\sigma\,6a\!\int_S^N
 {z\,r_\sigma^0(\tau,X_\sigma^a(\tau))\over
  \sqrt W(\sqrt{W+2a}+\sqrt W)}\,d\tau.                    \tag{10}
\]
Here and below use the same periodic lifts as in (1). The integrand after the factor \(-\sigma a\) has a fixed sign. No derivative of a shifted characteristic enters this identity.

Write \(L_{\sigma,a}=H_\sigma^0(N) f_\sigma^a h^{-1}\). Its input and output are in the unshifted southern label of *that branch*. Then \(L_{\sigma,0}=I\), and direct composition gives
\[
    \widehat F_a=L_{-,a}^{-1}\,\widehat F_0\,L_{+,a}.
\]
Suppose \(r_\sigma^0\ge m>0,\ W\le W_*\) on a common real subinterval \(I\) of the negative band and \(\int_I z\,d\tau\ge Z_*>0\). Outside \(I\) only positivity is needed. Set
\[
 c_*={12m Z_*\over\sqrt{W_*}(\sqrt{W_*+2a_0}+\sqrt{W_*})}.
\]
For \(0<a\le a_0\), (10) bounds both \(L_{+,a}\) and \(L_{-,a}^{-1}\) above by \(I-c_*a/2\). For \(-a_0\le a<0\) each is bounded below by \(I+c_*|a|/2\). If \(\|\widehat F_0-I-2T\|_{\infty,\mathbb R}\le e\), it follows that \(\widehat F_a\le I+2T+e-c_*a\) for \(a>0\) and \(\widehat F_a\ge I+2T-e+c_*|a|\) for \(a<0\). Thus \(e\le c_*a_0\) brackets the prescribed rotation at real endpoints \(\pm e/c_*\). Continuity in the physical constant gives an actual parameter with that rotation. This proof prices the two measured feet of just one unshifted scalar at the given metric. It makes no uniform assumption about the Jacobians of the shifted feet.

At R607 the full negative interval has \(m=.7369748,\ W_*<4.426,\ Z_*>.29694\). The first two numbers are the true material-label and real-field bounds; the last follows from (8a) before division by \(W\). For \(|a|\le.01\), the fixed unshifted state is therefore a finite bracket with rate \(c_*>.2963271\) radians per unit of constant. In particular every nonzero constant in that range moves the real rotation off the R607 value in the prescribed direction, by at least \(.2963271|a|/(2\pi)\) cycles. At another field the sufficient test above uses that field's unshifted data. [True negative interval and \(W\)](../notes/2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Real labels and optical length](../notes/2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md)

There is also a common complex estimate on the measured R607 state. At each \(\tau\) use the unshifted holomorphic coordinate \(u=H_\sigma^0(\tau,X)\). At the northern turn this is the true northern label up to a real translation. Its inverse curvature map has derivative modulus below 1.292846 on normalized width .00084. Transporting curvature angles backwards from the north costs \(e^{.267336}\) in ordinate. Consequently for \(|\Im u|\le.00028\) the corresponding unshifted curvature ordinate at *any* \(\tau\) is less than \(.00028(1.292846)e^{.267336}<.000473\). This fits the full .000475 curvature strip on which \(|r_\sigma^0|<1.739095\). The material angle is in the physical negative-field strip and \(\Re W>.647\) there. This continuation applies to each branch, with the same normalized period and only real endpoint translations. [Curvature transport and the two complex densities](../notes/2026-12-08-e68bc6c3-R617-effective-matching.md) · [Complex material field](../notes/2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md)

In the \(u\) coordinate (10) is an ordinary differential equation with its right side evaluated at \(X=(H_\sigma^0(\tau))^{-1}(u)\). For \(|a|\le.01\) the analytic square roots have positive real part. The denominator has modulus at least \(\sqrt{.647}(\sqrt{.627}+\sqrt{.647})\). The optical leaf satisfies \(f_\tau=2zr_+r_-/(r_++r_-)\ge .7369748z\) on the real axis, and \(1/S_{\rm opt}>.63\). Integrating from \(f=0\) to \(f=S_{\rm opt}\) gives \(\int z<1/(.63\cdot.7369748)\). Hence each forward or reverse unshifted-label flow moves by at most \(d=17.505|a|\), on every initial strip of width less than \(.00028-d\). The bound follows by the first-exit argument for this nonautonomous holomorphic equation. At the anchor \(\widehat F_0=R_{2T}\), so
\[
 \|\widehat F_a-I-2T\|_{\infty,\ |\Im u|\le r}\le 35.010|a|,
 \qquad r+35.010|a|<.00028.                                 \tag{11}
\]
Thus the real bracket holds on a finite physical interval while the complex strip is priced according to the size of the selected shift. More generally, with single-leg bound \(d\), unshifted label tube \(R\), and unshifted complex residual of supremum \(E\) there, the same composition costs at most \(E+2d\) on \(r+E+2d<R\).

To use the even Wiener criterion (9) with a *single* full return, put \(E_T(u)=\widehat F_a(u-T)-(u-T)-2T\). The exact reflected return formula preceding (2) gives
\[
 \epsilon=(E_T/2)\circ(I+E_T/2)^{-1}.                        \tag{12}
\]
Indeed \(u=y-\epsilon(y)\) gives \(E_T(u)=2\epsilon(y)\). If the full return has Wiener error at most \(\delta\) on width \(r>\delta>0\), periodic inverse iteration on width \(r-\delta\) gives the even error at most \(\delta/2\) there. For \(w=- (E_T/2)\circ(I+w)\) the closed ball of radius \(\delta/2\) is invariant and its Lipschitz bound is \(1/e_{\rm nat}<1\) by the remaining width \(\delta/2\), where \(e_{\rm nat}=\exp(1)\). This conversion still requires the stated Wiener measurement or a contour-to-Wiener estimate on a narrower strip. The physical half-map is needed to reconstruct the northern material chart. The finite bracket and (11) concern the type-fixed return; the radial raw load (5), the actual polar equations and the nonlinear closure remain separate.
