# R598. A quantitative Kazdan–Warner estimate away from a complete zero

Let \(v,w\) be a threefold-symmetric scalar and rotational metric on the full material annulus, completed by the two genuine regular R484 polar fillings. Require **both** Cauchy conditions at each cut. Retain the original frozen physical auxiliary
\[
 b_b=-w_b^2R_bZ/4,\qquad R_b=\sqrt{W_b}/v_b^2,\qquad
 Z=-a_0\chi_ZF_0,\quad 1.99947<a_0<2.
\]
Here \(F_0\) is exactly the continued, smoothed profile of R503; \(\chi_Z\) is its original cutoff. Neither is the freely chosen output cutoff. Put
\[
 r=\sqrt{2v},\quad W=2v-|\nabla_gv|^2>0,\quad
 F=\det(\operatorname{Hess}_gv-g)-K_gW,\quad
 \mathcal R=-w^2F/W^{3/2}+\kappa b_b.
\tag{1}
\]
This result concerns the raw physical output (1), with no frozen multiplier or angular output change.

Assume the scalar, first derivatives, metric and true cap traces lie in the already priced R503 boxes, and the additional explicit bounds below hold:
\[
\begin{gathered}
 \operatorname{Var}_\gamma(F_0)>.59809448,\quad
 \mathcal D_\gamma(F_0)<1.64342564,\quad
 \mu_\gamma(S^2)<2.090094,\\
 \mu_\gamma(\{\chi_Z\ne1\})<.000186,\qquad
 r<2.106,\quad W>.630,\quad w<1.723,\quad T<11.971,\\
 .95\le K_\gamma\le1.05,\qquad
 \left|\log\frac{w_b^2R_b}{w^2R(v)}\right|<.0002,
 \quad \gamma=(g-dr^2)/r^2,\quad R(v)=\sqrt W/v^2 .
\end{gathered}
\tag{2}
\]
The measures are \(d\mu_\gamma=dA_\gamma/(2\pi)\). Material \(H^1\) has squared norm
\(\int_0^T\int(u^2+u_\tau^2+u_\theta^2)d\tau\,d\theta/(2\pi)\), with free cut values. Then
\[
 \boxed{\quad |\kappa|<33.1\,\|\mathcal R\|_{(H^1_{\rm mat})^*}.\quad}
\tag{3}
\]
For a zero residual (3) is read as \(\kappa=0\). No smallness assumption on \(\kappa\) is needed independently of (2). All angular modes and both whole caps enter the assertion. In the reflection-even space used by R596 the same estimate holds.

In particular (3) applies at the [Cauchy-matched R596 point](R596-forty-seven-meridians-and-two-complete-polar-cauchy-conditions-at-a-rotation-lock.md) with the [common-anchor inclusions](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), with all the C1, metric and cap inputs in (2) verified there. The curvature and raw prefactor checks are given in section 5. It also applies to any subsequent Cauchy-matched field remaining in these boxes. The result supplies a residual-dependent control of the physical scalar border; it does not assert existence of a zero, an inverse for the remaining finite matching operator, or recovery of strong jets from a weak source.

## 1. The physical identity without a zero assumption

The scalar curvature identity of R483/R501 is exact without imposing a field equation:
\[
 K_\gamma-1=-4F/(R(v)W^{3/2})
 =\frac{4\mathcal R}{w^2R(v)}+\kappa Z_{\rm eff},
 \qquad Z_{\rm eff}=\frac{w_b^2R_b}{w^2R(v)}Z.
\tag{4}
\]
The sign follows directly from the definition of \(b_b\). The material area factor gives the particularly useful cancellation
\[
 \frac4{w^2R(v)}\,d\mu_\gamma
 =r\,\frac{d\tau\,d\theta}{2\pi}.
\tag{5}
\]
The raw residual vanishes on the full regular caps, where \(F=0\) and \(\chi_Z=0\).

Use the genuine two-pole conformal coordinate \(H+i\phi\) of the completed metric. Its angular period is \(2\pi\), the order-three action is multiplication by a cube root of unity, and
\[
 \gamma=e^{2f}(dH^2+d\phi^2),\qquad X=\partial_H,\qquad s=\operatorname{div}_\gamma X=2f_H .
\]
The axial field is smooth at the regular poles and zero there. The universal Kazdan–Warner identity and \(\int s\,d\mu_\gamma=0\) give
\[
 0=\int(K_\gamma-1)s\,d\mu_\gamma
   =\langle\mathcal R,rs\rangle_{\rm mat}
       +\kappa\int Z_{\rm eff}s\,d\mu_\gamma .
\tag{6}
\]
Thus a strictly nonzero pairing and an \(H^1_{\rm mat}\) bound on \(rs\) prove (3). If the scalar and metric have the material reflection, the two-pole reflection has the uniformized form \(z\mapsto a\bar z\), with \(|a|=1\). It preserves \(X\). Consequently \(rs\) is reflection-even and is an admissible test in the same cosine space.

## 2. A new full Green estimate for the wider curvature interval

The earlier [R502](R502-a-uniform-threefold-axial-field-and-two-energy-tests-for-the-physical-border.md) proves the conformal-cylinder Green representation and the positive-kernel level estimate. Here its small curvature neighborhood is **not** being reused as a conclusion. Set
\[
 k=.95,\qquad K_+=1.05,\qquad\delta=.05,\qquad
 A=\sup e^f,\quad m=\langle f\rangle_\phi,\quad g=f-m.
\]
The full source \(G=K_\gamma e^{2f}\) has integral \(2\) against \(dH\,d\phi/(2\pi)\). The mean is strictly concave, \(|m'|\le1\), and \(e^m\le k^{-1/2}\).

The nonmean Green kernel is
\[
 K(t,\phi)=\frac13\sum_{j\ge1}\frac{e^{-3j|t|}}j\cos(3j\phi).
\]
Its circle \(L^1\) norm is at most its circle \(L^2\) norm. Orthogonality, both signs of \(t\), and \(r=e^{-3|t|}\) give
\[
 \int_{\mathbb R}\|K(t,\cdot)\|_{L^1(d\phi/(2\pi))}\,dt
 \le\frac{\sqrt2}{9}\int_0^1\frac{\sqrt{\operatorname{Li}_2(r^2)}}r\,dr.
\]
Since \(\operatorname{Li}_2(r^2)\le r^2+(\zeta(2)-1)r^4\) and
\(\sqrt{1+x}\le1+x/2\), this is bounded by
\[
 c_\infty=\frac{\sqrt2}{9}\left(1+\frac{\zeta(2)-1}{6}\right)
 <.174025134<.175.
\tag{7}
\]
The rational enclosure \(\zeta(2)<(355/113)^2/6<1.644935\) suffices. This estimate concerns the full kernel, including its negative part.

For completeness the first large bound on \(A\) uses \(t_0=.03\) and
\(C=-\log(1-e^{-2t_0})/(3e^{-2t_0})\). If \(A\ge1.6\), the level-intersection time
\(\frac12\log(CK_+A^2/2)\) exceeds .15099, hence exceeds \(t_0\). The positive-level argument gives
\[
 A\le\frac{eCK_+}{2k^{3/2}}<1.551035,
\]
a contradiction. Starting with \(A<1.6\), fourteen substitutions into
\[
 A\le k^{-1/2}\exp(K_+A^2\zeta(2)/18)
\]
give \(A<1.169992182\). Now the source \(G-e^{2m}\) has modulus at most
\(A^2(\delta+2\|g\|_\infty)\). Formula (7) yields
\[
 b:=\|g\|_\infty
 \le\frac{.175\,\delta A^2}{1-2(.175)A^2},
 \qquad A\le k^{-1/2}e^b .
\]
The denominator is already positive at the preceding bound. Sixteen alternating substitutions give
\[
 A<1.041811933,\qquad b<.015314794.
\tag{8}
\]
The full first-derivative kernel bound \(\sqrt2\pi/6<.741\) of R502 is independent of the curvature interval. Consequently
\[
 \|g_H\|_\infty,\|g_\phi\|_\infty
 \le .741 A^2(\delta+2b)<.064847210,\qquad
 \|s\|_\infty<S:=2.129694420.
\tag{9}
\]

Let \(H_c\) be the unique maximum of \(m\), and set
\(Y=\tanh(H-H_c)\) and \(g_R=\operatorname{sech}^2(H-H_c)(dH^2+d\phi^2)\).
The mean curvature comparison, proved in R502 directly from the two endpoint slopes, uses
\[
 q=K_+(1+2e^{2b}b^2),\qquad \sigma=k/q,\qquad \xi=q/k-1 .
\]
It gives \(\gamma=e^{2d}g_R\) with
\[
 \|d\|_\infty
 \le b+\tfrac12\max(-\log k,\log q)+\xi\log2/\sigma^2
 <D:=.130632703 .
\tag{10}
\]
All these constants were evaluated anew on the wider interval, using directed 160-bit dyadic arithmetic.

## 3. The unsquared physical pairing via energy

This estimate avoids comparing the divergences pointwise. Dirichlet energy is conformally invariant, and variance obeys
\(V_R\ge e^{-2\|d\|_\infty}V_\gamma\). The order-three symmetry leaves only the axial degree-one spherical harmonic \(Y\); all higher degrees have eigenvalue at least six. The spherical-harmonic calculation therefore gives
\[
 \left|\int F_0Y\,d\mu_R\right|
 \ge\sqrt{(6e^{-2\|d\|_\infty}V_\gamma-E_\gamma)/6}.
\tag{11}
\]
Here \(E_\gamma=\mathcal D_\gamma(F_0)\), and \(\int Y^2d\mu_R=2/3\).
For \(I_\gamma=\int F_0s\,d\mu_\gamma\) and
\(I_R=\int F_0\operatorname{div}_{g_R}X\,d\mu_R=-2\int F_0Y\,d\mu_R\), integration by parts gives
\[
 |I_\gamma-I_R|
 =\left|\int(e^{2d}-1)dF_0(X)\,d\mu_R\right|
 \le(e^{2\|d\|_\infty}-1)\sqrt{\tfrac43E_\gamma}.
\tag{12}
\]
Indeed \(X=-\nabla_{g_R}Y\) and \(\int|X|_{g_R}^2d\mu_R=4/3\). No derivative of the coordinate comparison \(d\) appears.

The original cutoff loses at most \(S(.000186)\). Writing
\(j=\log(w_b^2R_b/(w^2R(v)))\), its prefactor loses at most
\(2(e^{.0002}-1)S(2.090094)\). Equations (11)–(12) consequently prove
\[
\begin{split}
 \left|\int Z_{\rm eff}s\,d\mu_\gamma\right|
 \ \ge\ &1.99947\left[
 2\sqrt{\frac{6e^{-2\|d\|_\infty}(.59809448)-1.64342564}{6}}
 -(e^{2\|d\|_\infty}-1)\sqrt{\tfrac43(1.64342564)}
 -S(.000186)\right]\\
 &-2(e^{.0002}-1)S(2.090094)
 >.8414939 .
\end{split}
\tag{13}
\]
The directed receipt uses the unrounded upper bounds from (8)–(10), and records the final lower endpoint \(>.8414939235\). The profile moments, complete cap energy and omitted-region mass are exactly the independent first-jet estimates in [R503](R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md) and R502. Their calculation never used a Gauss zero; only their earlier application to a narrower curvature neighborhood did.

## 4. The actual material test norm

The flat-cylinder Hessian identity, justified by exhaustion at the two regular poles, is
\[
 \int|D^2f|^2\,\frac{dH\,d\phi}{2\pi}
 =\int G^2\,\frac{dH\,d\phi}{2\pi}
 \le K_+A^2\int G\,\frac{dH\,d\phi}{2\pi}
 =2K_+A^2 .
\]
The endpoint Hessians decay and the first derivatives approach the constant slopes \(\pm1\), so there is no boundary term in this identity. Thus
\[
 \mathcal D_\gamma(s)\le8K_+A^2 .
\tag{14}
\]
In material coordinates the two eigenvalues of the conductivity tensor of
\(\gamma=(g-dr^2)/r^2\) are \(\sqrt W/r\) and its reciprocal. Its smaller eigenvalue is at least
\[
 a_{\min}=\sqrt{.630}/2.106 .
\]
Consequently \(\|\nabla_{\rm mat}s\|_2\le\sqrt{8K_+A^2/a_{\min}}\).
Also \(|\nabla_g r|\le1\), so
\(\|\nabla_{\rm mat}r\|_2\le1.723\sqrt T\).
The product rule, without any cutoff differentiation, now gives
\[
 \|rs\|_{H^1_{\rm mat}}\le
 \left[
 (2.106\,S\sqrt T)^2+
 \left(2.106\sqrt{8K_+A^2/a_{\min}}+S(1.723)\sqrt T\right)^2
 \right]^{1/2}<27.790433 .
\tag{15}
\]
Combining (6), (13), and (15), using their unrounded directed bounds, gives a quotient below \(33.025114\), hence (3).

## 5. Cauchy seams and the present input domain

The proof first applies to smooth completions. A Cauchy-matched trial need only be globally C1 and piecewise C2 before its full Gauss equation is solved. At either cut the value, its tangential derivatives, the normal first derivative, and the mixed derivative agree. A possible jump remains only in the second normal derivative. This does not justify claiming that the trial is already a globally C2 immersion.

It does justify the limiting argument used here. Smooth the scalar in a shrinking normal collar, retaining the material symmetries and leaving the fixed smooth metric and both remote polar germs unchanged. In a fixed material frame
\[
 F=XC-M^2-K_gW
\]
is affine in the normal Hessian entry \(X\); \(C,M,W\) are continuous across a Cauchy-matched seam. Normal smoothing therefore preserves their bounds up to \(o(1)\), while the value of \(F\) stays in the convex hull of its one-sided values up to \(o(1)\). Thus strict curvature bounds in (2) are preserved. Equivalently the seam has no curvature delta mass: the two tangential metric traces and the geodesic curvatures agree. Interior piecewise-smooth joins are handled by the same local approximation, or ordinary C2 approximation where all second jets agree.

The profile moments and the cutoff mass are continuous in the scalar and first metric jets. The smoothed raw residual converges to the original residual in L2 on the annulus, with any additional error confined to shrinking cut collars; all involved second jets remain bounded. Away from those collars the original caps still have \(F=0\). The tests constructed for each smoothed metric have the uniform bound (15), with \(T+o(1)\) in place of \(T\). Apply (3) to each smooth completion and pass to the limit in the error estimate. Strong convergence of the conformal Killing fields is unnecessary. This proves the same inequality for the Cauchy-matched class; strict inequalities at the input allow the stated rounded constant.

At the R596 point the common-anchor note explicitly records
\[
 |v-v_b|<3.74\,10^{-10},\quad
 |(v-v_b)_\tau|/w_b<1.173\,10^{-6},\quad
 |(v-v_b)_\theta|/w_b<9.85\,10^{-7},\quad
 |\log(w/w_b)|<4.293\,10^{-12}.
\]
Its complete physical R494 cut trace changes are below \(8.0\,10^{-11}\) and \(3.0\,10^{-11}\), with the independent means retained. The high lift is zero in cut height. These are explicit containments in the original R503 first-jet, moment, area and cap conductivity boxes, and leave the unused neighborhood allowances stated there. No exact Gauss equation is used in that containment.

Here are direct links between (2) and the current material inputs. R489/R494 give the radius bound from scalar values and the complete regular cap charts. The scalar/first-derivative boxes and cap traces of R503 give its displayed moments and omitted mass. In the C1 neighborhood of the [physical frozen-profile comparison](../notes/2026-12-07-e68bc6c3-R590-complete-exterior-profile.md), a conservative explicit bound on the new raw prefactor is
\[
 |j|\le
 2(8.5\,10^{-6}+5.1\,10^{-12})
 +\frac{.0001201}{2(.63144-.0001201)}
 +\frac{2(8.5004\,10^{-6})}{.5873-8.5004\,10^{-6}}
 <.000141066<.0002.
\tag{16}
\]
This is a raw prefactor, so no output-flow displacement or \(l\)-ratio has been inserted. For curvature the exact identity gives
\[
 |K_\gamma-1|=\frac{r^4|F|}{W^2}.
\]
At the actual R596 annulus the common-anchor envelope gives
\(|F|<.000879112\), \(W>.630\), and \(r<2.106\), whence
\(|K_\gamma-1|<.043570905<.05\); each exact cap has \(K_\gamma=1\).
Even the coarser \(|F|<.001\) fits this curvature gate. Subsequent increments must preserve the stated C1, trace and curvature boxes. The theorem does not replace checking them.

[Directed new-range source](../notes/2026-12-08-e68bc6c3-R598-off-shell-kazdan-warner.mjs) · [Short exact endpoint receipt](../notes/2026-12-08-e68bc6c3-R598-off-shell-kazdan-warner-receipt.json).
