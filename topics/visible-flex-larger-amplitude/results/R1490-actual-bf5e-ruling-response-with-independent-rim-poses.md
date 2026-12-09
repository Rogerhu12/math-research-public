# R1490 — the actual BF5E straight rulings detect radial metric changes, even with independent rim poses and clocks

**Status.** On the original BF5E collar, no nonzero compact radial metric variation preserves both rim shapes, even with independent infinitesimal rigid placements and clocks. Its signed ruling response is injective but can be very weak. Changed boundary shapes and the finite mixed boundary-value problem remain open.

## 1. Fix the physical input and its actual rulings

Use the finite Fourier joint word **7495004dc5de6fb997c3d194d0a11fac1e899d1c**, with canonical SHA256
**bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9**.
The exact original dyadics are
\[
R={5314247560297185\over18014398509481984},\qquad
W={2304076008151647\over36028797018963968},\qquad S=\sqrt{1+W^2}.
\]
The unscaled material metric is \(ds^2+r(s)^2dq^2\), with \(r_s=-1/S\). Work in any nondegenerate annulus \(R\leq r_i<r_o\) in the established regular Frenet extension; the original experiment used \(r_i=.50\), \(r_o=.6156127417091892\). The theorem also allows arbitrary real cuts in this regular domain.

For each fixed original raw Fourier argument \(\xi\), R295 gives an orthonormal pair \(A_0,T_0\), a scalar \(b=b(\xi)\), and the actual spatial straight generator
\[
Y(t)=Y(0)+St(A_0+bT_0),\quad
r(t)^2=(R+t)^2+b^2t^2,\quad
q(t)=q(0)+S\operatorname{atan2}(bt,R+t),\quad t\geq0.
\]
Let \(c=(R+t)/r,\ d=bt/r\). In the original outward second-form convention,
\[
m={C(bc-d)\over J}={CbR\over rJ},\qquad
n={Cr(c+bd)\over J},\qquad L=m^2/n.
\]
Consequently intrinsic flatness \(r_{ss}=0\) does not make the material meridians straight spatial rulings and does not imply \(m=L=0\).

The next argument proves nonradiality directly on the exact finite word, without relying on sampled curvature values.

## 2. An exact finite-word witness that \(b^2\) varies

For the raw Fourier curve \(\gamma\), write
\[
p=\gamma',\quad v=\gamma'',\quad j=\gamma''',\quad
P=p\cdot p,\quad H_F=|p\times v|^2,\quad T_F=(p\times v)\cdot j,
\]
\[
A=3P'H_F-PH_F',\qquad Q=S^2\mu^2H_F-P^3>0,
\]
where \(\mu\) is its constant mean speed. Its Frenet formula is
\[
b=-{S\mu P^{3/2}\over H_F}
\left({T_F\over\sqrt Q}-{A\over2Q}\right).
\]
If \(b=0\) at an angle where \(T_F\neq0\), squaring gives the necessary identity
\[
S^2\mu^2={4T_F^2P^3+A^2\over4T_F^2H_F}.
\]
At \(\xi_k=2\arctan(1/k)\), all Fourier harmonics and their first three derivatives are rational: use powers of
\((k^2-1+2ki)/(k^2+1)\) and the exact dyadic coefficients. Integer arithmetic proves \(T_F\neq0\) for \(k=3,5\), and encloses the two right sides by
\[
{[87208009017089278,87208009017089279]\over10^{18}},\qquad
{[87162247383244408,87162247383244409]\over10^{18}}.
\]
They are disjoint, so \(b\) cannot vanish at both angles. On a mirror axis \(b=0\) by the original odd-cosine/odd-sine/even-cosine symmetries. Hence the continuous function
\[
z(\xi)={R^2b(\xi)^2\over1+b(\xi)^2}
\]
has a nontrivial interval in its image, inside \([0,R^2)\). No quadrature approximation of \(\mu\) enters this argument.

## 3. Exact first variation along the true generator

Let \(V\) solve the actual linearized metric equation
\[
\delta g=2r\,a(s)\,dq^2
\]
for continuous radial \(a\). A spatial variation differentiable in first derivatives is one case. Existence for arbitrary \(a\) is not assumed.

Along the unperturbed ruling the unit spatial tangent
\(e=(A_0+bT_0)/\sqrt{1+b^2}\) is constant. Consequently
\[
{d(V\cdot e)\over d\ell}=\tfrac12\delta g(\partial_\ell,\partial_\ell)
=r\,a(s)(dq/d\ell)^2 .
\]
The actual generator formulas give
\[
{dq\over d\ell}={bR\over r^2\sqrt{1+b^2}},\qquad
{d\ell\over dr}={S\over\sqrt{1-z/r^2}}.
\]
Thus its two actual material endpoints satisfy
\[
[V(s_o,q_o)-V(s_i,q_i)]\cdot e
=\mathcal J_a(z)
:=Sz\int_{r_i}^{r_o}{a(s(r))\over r^3\sqrt{1-z/r^2}}\,dr. \tag{1}
\]
The two values of \(q\) are usually different. A common infinitesimal Euclidean motion of both boundaries contributes zero.

If all signed differences vanish, divide (1) by \(Sz\) on a nontrivial positive interval in the image of \(z\). The resulting transform is real analytic for \(|z|<r_i^2\). Its Taylor coefficients are positive nonzero multiples of
\(\int a(s(r))r^{-3-2k}dr\). Analytic uniqueness makes all these moments zero. Under \(y=r^{-2}\), they are polynomial moments of the continuous signed density \(a(s(1/\sqrt y))\,dy\), up to a fixed nonzero factor. Polynomial density on this compact interval implies \(a\equiv0\). This proves injectivity of the stated observation, without asserting a quantitative inverse bound.

## 4. Independent rigid rim placements and arbitrary clocks do not remove the obstruction

Assume \(a=0\) at both boundaries, and allow
\[
V_i=K_i(X_i)+\alpha_i(q)X_{q,i},
\]
where the two \(K_i\) are independent Euclidean Killing fields and the \(\alpha_i\) are C¹ periodic functions. These are fixed-shape, constant-material-speed rims; they need not be round Euclidean circles.

At each rim \(X_q^2=r_i^2\) and \(X_q\cdot X_{qq}=0\). The \(qq\) equation gives \(2r_i^2\alpha_i'=0\), so each clock is a constant. Along one generator,
\[
X_q\cdot e={Rb\over\sqrt{1+b^2}},
\]
independently of radius. Also \(K_i(X_o)\cdot e=K_i(X_i)\cdot e\), since \(X_o-X_i\) is parallel to \(e\). Equation (1) becomes
\[
\mathcal J_a(z)=(K_o-K_i)(X_o)\cdot e
+(\alpha_o-\alpha_i){Rb\over\sqrt{1+b^2}}. \tag{2}
\]

The actual Fourier word and its Frenet extension are equivariant under the two vertical reflections \(\operatorname{diag}(-1,1,1)\) and \(\operatorname{diag}(1,-1,1)\), in the original possibly translated axial frame. The increasing-radius ruling maps to the increasing-radius ruling. Its signed angular momentum changes sign, while \(z\) stays fixed. Average (2) over this four-element symmetry group. The clock term vanishes. A Killing field \(t+\omega\times X\) transforms as \(t\mapsto Ot\), \(\omega\mapsto\det(O)O\omega\); the only simultaneous invariants are vertical translations. Therefore
\[
\mathcal J_a(z)=c\,e_z\cdot e. \tag{3}
\]

Both axial generators have \(b=0\), so the left side is zero. At an axis, \(e=A_0\), \(p\perp v\), and the Frenet relation is
\(A_0\cdot N_F=-1/(S\mu\kappa)\).
If this generator were horizontal, its direction would be the horizontal axial direction in its mirror plane. Squaring forces
\[
S^2\mu^2=P^2/v_h^2.
\]
At \(\xi=0,\pi/2\), the exact finite horizontal Fourier coefficients give the two disjoint bounds
\[
{[86846840292619853,86846840292619854]\over10^{18}},\qquad
{[87309323054965377,87309323054965378]\over10^{18}}.
\]
Both denominators are nonzero. At least one axial generator has nonzero vertical component. Equation (3) then gives \(c=0\), and the injectivity proof gives \(a=0\).

Thus independent first-order rigid placements and periodic clocks at both fixed-shape rims cannot realize a nonzero compact radial metric variation. Changed boundary shapes and different actual metrics remain available directions.

## 5. A finite one-sided comparison with fixed endpoint positions

Suppose a finite prescribed radial metric has \(0<\widetilde r(s)\leq r(s)\), with strict inequality on an open radial interval, while its two actual material rims retain their old spatial positions up to one common rigid motion. Choose an original ruling with \(b\neq0\). Its length in the new prescribed metric is strictly less than its original length, since its angular velocity is nonzero along the affected interval. But the original length equals the Euclidean chord of its fixed endpoints. Any realizing spatial curve has length at least that chord, a contradiction.

This finite argument uses the stated common boundary placement; the independent-pose result above is an infinitesimal theorem, not an asserted finite extension.

## 6. Why the injective response can still be extremely weak

The previously proved original angular Jacobian at native \(r=.62\) satisfies \(J>.769549\), with
\[
J=1+D(1-R/(ru)),\quad u\geq1,\quad D=S(\arctan b)'(\theta_0).
\]
When \(D<0\), \(1-R/(.62u)\geq1-R/.62\), giving \(D>-.440\). The original full-word Fourier bounds give
\(.294710<|\gamma'|<.295340\). The accompanying 200-bit integer norm checker verifies these bounds directly on the same joint word.

Use all 129 raw nodes \(\xi_j=2\arctan(j/128)\), \(0\leq j\leq128\). The canonical arclength-angle gap is at most \(2v_{\max}/(128v_{\min})\). The one-sided derivative bound controls a positive \(\arctan b\) by the right neighboring node and a negative one by the left neighboring node. Hence
\[
\sup|\arctan b|\leq\max_{\rm nodes}|b|
+.440\,{2v_{\max}\over128v_{\min}}.
\]
The node computation uses 128 fractional BigInt bits and exact rational harmonics. For \(\mu\), Parseval gives
\(\overline P=\frac12\sum_{\mathrm{axes},n}n^2c_n^2\). Jensen and Taylor give
\[
\sqrt{\overline P}-{(v_{\max}^2-v_{\min}^2)^2\over8v_{\min}^3}
\leq\mu\leq\sqrt{\overline P}.
\]
This is an enclosure of the true mean, not a sampled normalization.

The complete original computation returns, rounded upward to multiples of \(10^{-12}\),
\[
\max_{\rm nodes}|b|\leq.161920325543,\quad
\sup|\arctan b|\leq.168810022194,\quad
z_{\max}\leq.002479936074.
\]
The last bound uses \(\sin^2 a\leq a^2\). The minimum rational-node \(Q\) numerator is the strictly positive integer \(447637777678391279573763883784639\), divided by \(2^{128}\).

If the first \(m\) radial moments vanish, the binomial expansion of (1), with coefficients \(0<\binom{2j}{j}/4^j\leq1\), gives
\[
|\mathcal J_a(z)|\leq Sz\!\int_{r_i}^{r_o}|a(s(r))|r^{-3}dr\,
{\eta^m\over1-\eta},\qquad \eta=z_{\max}/r_i^2<1.
\]
Any four independent compact radial bump functions have a nonzero combination annihilating the first three moments. For \(m=3\), the upward rounded response factors are:

| Inner cut \(r_i\) | \(\eta^3/(1-\eta)\) upper bound |
|---:|---:|
| .50 | \(9.85896\cdot10^{-7}\) |
| .42 | \(2.818219\cdot10^{-6}\) |
| .34 | \(1.0089419\cdot10^{-5}\) |

These bound only the scalar observation, not the other Cartesian components, six joining jets or waist-moment operator. Injectivity is unchanged.

## 7. Complete source and independent verification

Complete proof/input/kernel objects:

- **f7875b6b7fef8d11aa356d59a8017d471d975a44**, 8548 bytes: true ruling formula, moment injectivity, finite one-sided comparison and the two-angle integer test.
- **43fbb147511d07d8d5a3431e278ff0d1daf19631**, 4490 bytes: independent rim poses/clocks and the two axial integer constants.
- **80fd6a663c9f4ed2770794c774c830d239cc78da**, 6004 bytes: the quantitative moment bound and complete 128-bit, 129-node kernel/return.
- **8cb15d4c07f05c73ad3af5548a19fd68ae9e3704**, 55471 bytes: the original derivative/Jacobian argument and the 2269-byte 200-bit full-Fourier norm checker.
- **7495004dc5de6fb997c3d194d0a11fac1e899d1c**, 17591 bytes: the complete original joint input.

Root independently read all new proofs/kernels and ran both rational-constant tests, the full original 129-node/128-bit budget and complete 200-bit Fourier checker on the identical word. Every returned integer field matched.

The finite trials still fail their waist/joining targets. New boundary shapes and metrics require independent equations and geometry.
