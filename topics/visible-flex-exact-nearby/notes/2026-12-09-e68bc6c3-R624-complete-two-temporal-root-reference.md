# Both temporal carriers in the actual northern root reference

The complete two-carrier root correction has a strict negative sign. This includes the off-temporal entries and every cross term between positive and negative angular orders.

Use the actual R607 northern root function C_N from [R624](../results/R624-signed-root-resolvents-and-the-true-jost-core.md), and the full signed leading function C_N^full from [R625](../results/R625-the-signed-turning-profiles-and-both-finite-core-corrections.md). Section 6 adds the designated pure third-radial term to define C_N^all, the entire physical root-leading coefficient. In the common root circle these are genuine whole angular functions, not their sampled Fourier centers. On the common inward collar

\[
 0<s\le s_0=.0000038249
\]

use the original finite-interval Jost amplitudes and both carriers. For any Fourier mask P supported on |j|≥J, put D=P|−i∂u|P and define

\[
 {\cal H}_a(s)(f_+,f_-)
 =\sum_{\rho=\pm1}e^{i\rho3Ds}a_{\kappa,\rho}(s)f_\rho,\qquad
 \kappa=3D/\Omega,\quad \Omega<4.59 .
\]

The output is a function on the common root circle with normalized angular measure. The plane map H_1 is the same expression with amplitudes one. For any of these specified root coefficients C define

\[
 {\cal R}_{C}(s_0)=
 \int_0^{s_0}s^{-2/3}
 \{{\cal H}_a(s)^*M_C{\cal H}_a(s)
       -{\cal H}_1(s)^*M_C{\cal H}_1(s)\}\,ds,\qquad
 {\cal D}=\operatorname{diag}(D,D).
 \tag{1}
\]

The compression of M_C is taken only at its input and output. The following are strict lower bounds on the negative margin: Dcal^(1/6) R_C Dcal^(1/6) is less than minus the displayed number times the identity.

| J | Original reference C_N | Full regular leading C_N^full | Entire physical leading C_N^all |
|---:|---:|---:|---:|
| 2^21 | .1121 | — | — |
| 2^22 | .8540 | .4667 | .4704 |
| 2^24 | 1.6070 | 1.4874 | 1.4253 |
| 2^26 | 1.9023 | 1.8505 | 1.7747 |

This is the full two-temporal first root-reference correction, in the natural angular order-1/6 form norm. The second coefficient includes the H, D_0H and metric terms listed in R625. The third also includes the designated pure third-radial term. Every column remains a coefficient frozen at the actual root. The difference between the physical potential away from the root and this frozen reference, all later ordered insertions, the original endpoint maps and the remaining finite matching operator are separate quantities. No such difference has been set to zero.

The carrier convention is the actual rho times |j|, as established in the [true Jost dictionary](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md). The two spatial signs do not change that convention. At the north, reversing the inward clock conjugates the fixed two-carrier matrix below. The fixed original root phase factors are unitary Fourier diagonals and commute with Dcal; their conjugations preserve the displayed form inequalities.

## 1. Exact off-temporal Mellin coefficient

Write

\[
 \nu=1/6,\quad
 a(x)=\sqrt{\pi x/2}\,H^{(1)}_{1/3}(x)e^{-i(x-5\pi/12)},\quad
 C_B=\frac{3\Gamma(2/3)^2}{2^{2/3}\pi},\quad
 C_P=2^{-1/3}\Gamma(1/3).
\]

R624 proved the diagonal integral

\[
 \int_0^\infty x^{-2/3}(|a(x)|^2-1)\,dx=-C_B.
 \tag{2}
\]

For the off-temporal entry the exact new identity is

\[
 \int_0^\infty x^{-2/3}a(x)^2e^{2ix}\,dx
       =C_Be^{i\pi/6},\qquad
 \int_0^\infty x^{-2/3}e^{2ix}\,dx=C_Pe^{i\pi/6}.
 \tag{3}
\]

The second integral is an improper Dirichlet integral, equivalently its Abel limit. Its value follows from the gamma integral by sending the positive damping to zero. For the first identity, substitute the definition of a and rotate the contour x=iy. The connection formula gives

\[
 H^{(1)}_{1/3}(iy)=\frac{2}{\pi i}e^{-i\pi/6}K_{1/3}(y).
\]

At zero the small circular arc is O(r^(2/3)). On the large quadrant arc the Hankel expansion bounds the integral by a constant times

\[
 R^{1/3}\int_0^{\pi/2}e^{-2R\sin\theta}\,d\theta
       =O(R^{-2/3}).
\]

Thus the rotation is valid without dropping an endpoint term. The complete phase from the Hankel normalization, dx and x^(1/3) is e^(iπ/6). Finally

\[
 \int_0^\infty y^{1/3}K_{1/3}(y)^2\,dy
       =3\,2^{-5/3}\Gamma(2/3)^2.
 \tag{4}
\]

For completeness, (4) also follows directly by applying the positive Schwinger representation of K twice, integrating y, and then setting t+u=v and t/(t+u)=q; this computation is repeated with unequal scales below. The only special-function identities used here are the [Hankel-to-K connection](https://dlmf.nist.gov/10.27.E8), the [positive integral for K](https://dlmf.nist.gov/10.32.E10), the [sector Hankel expansion](https://dlmf.nist.gov/10.17.E5), and the [gamma integral](https://dlmf.nist.gov/5.9.E1).

After subtracting the plane expression, the constant-coefficient two-carrier matrix is

\[
 -Q,\qquad
 Q=\begin{pmatrix}
 C_B &(C_P-C_B)e^{-i\pi/6}\\
 (C_P-C_B)e^{i\pi/6}&C_B
 \end{pmatrix}.
 \tag{5}
\]

Its eigenvalues are C_P and 2C_B−C_P. Directed integer bounds give

\[
 C_B<1.103057,\quad C_P<2.126275,\quad C_P>C_B,\qquad
 2C_B-C_P>.07983778 .
 \tag{6}
\]

In particular, the off-temporal entries are substantial. Discarding them would falsely replace the smaller positive eigenvalue by C_B.

## 2. Unequal angular orders: the complete multiplier error

Let C be any real angular function whose Fourier first absolute moment

\[
 M_1(C)=\sum_{k\in\mathbb Z}|k|\,|\widehat C(k)|
\]

is finite. Define the infinite-collar Bessel version R_C^B(∞) of (1). Then

\[
 \left\|{\cal D}^{1/6}{\cal R}_C^B(\infty){\cal D}^{1/6}
          +3^{-1/3}(Q\otimes T_C)\right\|
 <\frac{1.68\,M_1(C)}J,\qquad T_C=PM_CP.
 \tag{7}
\]

Here Q⊗T_C means the two-by-two block matrix with entries Q_rs T_C. No angular quadrant or opposite temporal block is omitted.

To prove (7), fix two retained orders m,n, put d_m=|m|, d_n=|n|, r=sqrt(d_n/d_m), and rescale x=3 sqrt(d_m d_n) s. After the two order-1/6 weights, the common scale factor is exactly 3^(−1/3). Interchanging the indices permits r≥1. Set δ=r−r^(-1).

The Euler representation from R624 gives |a|≤1 and

\[
 |x a'(x)|\le\min(\nu,c/x),\quad c=5/72,\qquad
 0\le1-|a(x)|^2\le\min(1,d/x^2),\quad d=385/5184 .
 \tag{8}
\]

For the last inequality, apply the second Taylor remainder to (1+it)^(−ν), take the gamma expectation, and use |a|²≥2 Re a−1. These are global real-axis bounds, including x=0 by continuity.

Let

\[
 C_a=\int_0^\infty x^{-2/3}\min(\nu,c/x)\,dx
       =\frac92\nu^{2/3}c^{1/3},
 \qquad
 C_t=\int_0^\infty x^{1/3}\min(1,d/x^2)\,dx
       =\frac94d^{2/3}.
\]

Integrating (8) along logarithmic dilation gives

\[
 \int_0^\infty x^{-2/3}
 \{|a(rx)-a(x)|+|a(x/r)-a(x)|\}\,dx
 \le3C_a(r^{1/3}-r^{-1/3})\le C_a\delta.
 \tag{9}
\]

For a same-temporal block, its phase relative to equal orders is e^(±iδx). Apply |e^(iδx)−1|≤|δ|x to the common factor |a(x)|²−1 and then use (9) for the two amplitude changes. The kernel differs from −C_B by at most (C_a+C_t)|δ|. In particular C_a+C_t<.96. The purely imaginary first amplitude correction has not been estimated as an independent nondecaying diagonal term.

For an opposite-temporal block, rotate the same quadrant contour as in (3), now with the two unequal Hankel scales. Its rescaled kernel is

\[
 e^{i\pi/6}\{B(r)-P(r)\},\quad
 B(r)=\frac2\pi\int_0^\infty y^{1/3}K_{1/3}(ry)K_{1/3}(y/r)\,dy,
 \quad P(r)=\Gamma(1/3)(r+r^{-1})^{-1/3}.
 \tag{10}
\]

The positive K representation and the changes t+u=v, t/(t+u)=q give the exact formula

\[
 B(r)=C_B\,\mathbb E\frac1{r^2(1-q)+r^{-2}q},
 \qquad q\sim\operatorname{Beta}(2/3,2/3).
 \tag{11}
\]

Indeed the remaining v-integral is Γ(1/3), while the q integral at r=1 is B(2/3,2/3). Cauchy–Schwarz in (10), with the two changes of scale, gives 0<B(r)≤C_B. Differentiation of the positive integrand in (11) gives |∂logr B|≤2B. Also P(r)≤C_P and |∂logr P|≤C_P/3. Since 2|log r|≤|δ|,

\[
 |B(r)-P(r)-(C_B-C_P)|
       \le(C_B+C_P/6)|\delta|.
 \tag{12}
\]

The other off-temporal block is its adjoint. The combination of the two diagonal and two off-diagonal prices satisfies

\[
 3^{-1/3}(C_a+C_t+C_B+C_P/6)<1.68 .
\]

Finally |δ|=|d_n−d_m|/sqrt(d_m d_n)≤|n−m|/J. Apply the row and column Schur bound to the absolute Fourier matrix |n−m||C_hat(m−n)|. It costs M_1(C) on every mask, finite or infinite, including pairs with opposite angular signs. This proves (7). Finite Fourier vectors first justify the formulas; the uniform bounds and density give the full weighted operator.

If C≥c_0>0, equations (5)–(7) imply

\[
 {\cal D}^{1/6}{\cal R}_C^B(\infty){\cal D}^{1/6}
 \preceq-\left[
 \frac{(2C_B-C_P)c_0}{3^{1/3}}-\frac{1.68M_1(C)}J
 \right]I .
 \tag{13}
\]

## 3. Both complete finite-collar fees

Let C_max=||C||∞ and L=||C'||∞. The signed-|j| interpolation from R624 gives

\[
 \|D^{\pm1/6}T_CD^{\mp1/6}\|\le C_H=C_{\max}+L/J .
\]

Because |a(3ds)−1|≤5/(216ds), splitting each product into its two amplitude differences and keeping both temporal blocks gives

\[
 \left\|{\cal D}^{1/6}
  \int_{s_0}^{\infty}s^{-2/3}
  ({\cal H}_B^*C{\cal H}_B-{\cal H}_1^*C{\cal H}_1)\,ds
  {\cal D}^{1/6}\right\|
 \le\frac{5C_H}{36(Js_0)^{2/3}}.
 \tag{14}
\]

For clarity, each individual block before integration costs at most
2(5/72) C_H J^(−2/3)/(3s). Integration multiplies by (3/2)s_0^(−2/3), and the two-by-two row sum contributes two. The free carrier factors are unitary and commute with D, so (14) does not assume any frequency diagonality of C.

For the original finite-interval amplitudes, R624 proves the uniform error |a_kappa,rho−a_B,rho|<.386/kappa. With g=.386(4.59)/3=.59058 the full two-carrier replacement fee is

\[
 \epsilon_\beta
 =6s_0^{1/3}gJ^{-2/3}(2+g/J)C_H.
 \tag{15}
\]

This is twice the single-temporal product fee, retaining the two off-diagonal blocks. Combining (13)–(15) gives the single strict criterion

\[
 \frac{(2C_B-C_P)c_0}{3^{1/3}}
 -\frac{1.68M_1(C)}J
 -\frac{5C_H}{36(Js_0)^{2/3}}
 -6s_0^{1/3}gJ^{-2/3}(2+g/J)C_H>0.
 \tag{16}
\]

The same estimate applies after reversing the inward temporal orientation.

## 4. Actual northern reference: all angular orders in M_1

Use R624's actual closed-circle bounds

\[
 C_N>37.84,\qquad C_N<55.34,\qquad |C_N'|<279.26.
\]

The same C_N is analytic on |Im u|≤a=.00056 and has modulus less than 120 there. Here is the complete domain and size check.

The actual [R629 chart](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md) has |ψ_N'|<1.16163 and Re ψ_N'>.87959 on this strip. The curvature-coordinate image stays within 1.16163 a/3<.000759; the [physical curvature inverse](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md) therefore keeps physical ordinate below 2.353704(1.16163)a/3<.00114. Thus the [complete complex root table](2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md), in particular |B_e|<3.852408, applies at every point.

In the original formula

\[
 C_N=A(u)Z_c(u),\quad
 A(u)=\frac23(3/2)^{1/3}
       \left(\frac{\bar Q_N\psi_N'(u)}{\sqrt{\mu_0}}\right)^{4/3},
 \qquad Z_c=B_e+\frac9{35}(\mu'_0/\mu_0)^2 ,
 \tag{17}
\]

the branch is the one positive on the real circle. Re ψ_N'>0 fixes it throughout the strip. The exact bounds Qbar_N<.919528, μ_0>2.273511263 give |A|<1/2, verified by cubing. The scalar metric term and |B_e| give |Z_c|<117.807162<118. The convenient conservative analytic bound 120 follows. No analytic continuation in material time is required.

For modes |k|≤40000, Parseval and Cauchy–Schwarz give

\[
 \sum_{0<|k|\le40000}|k||\widehat C_N(k)|
 \le\sqrt{80000}\,\|C_N'\|_2
 <283(279.26).
\]

Analytic continuation gives |C_hat(k)|≤120e^(−a|k|). The entire remaining first-moment tail is at most

\[
 240e^{-a(40001)}
 \left\{\frac{40001}{1-e^{-a}}
             +\frac{e^{-a}}{(1-e^{-a})^2}\right\}<4.
\]

The directed verifier uses 1/(1−e^(−a))≤(1+a)/a and e^(22.4)>5000000000. Consequently

\[
 M_1(C_N)<80000.
 \tag{18}
\]

This pays every Fourier coefficient of the true coefficient. It does not use the degree-64 center as the full input.

The same source verifies that s_0 lies strictly inside the common actual .0003 material collar, and Ωs_0<1/2. Substitution of (18) into (16) gives the first numerical column. At J=2^21, the leading negative size exceeds 2.0946873480; the angular, removed-tail and finite-beta fees are below .064086915, 1.918113818 and .000374358. The remaining strict margin exceeds .1121.

## 5. The complete signed leading coefficient

R625 identifies the actual full leading density by replacing Z_c in (17) with

\[
 Z_{\rm full}
 =Z_c-\frac37\frac{\mu''_0}{2\mu_0}
       -\frac6{35}H_e\frac{\mu'_0}{\mu_0}
       -\frac{11}{140}H_e^2-\frac1{14}D_0H_e .
 \tag{19}
\]

Its whole-circle bounds are

\[
 C_N^{\rm full}>37.3286809,\qquad
 C_N^{\rm full}<55.8219911.
\]

Every term in (19) is kept. At the same complex root domain the existing data give
|H_e|<.036445105, |D_0H_e|≤max(|D_+H_e|,|D_-H_e|)<1.823234824,
|q''|<95.719262 and |q'''|<.000001. Since q=tμ,
|μ'_0/μ_0|≤95.719262/(2·2.273511263) and
|μ''_0/(2μ_0)|≤.000001/(6·2.273511263).
Their full positive sum in (19) is less than .27. Equation (17) has |A|<1/2, hence

\[
 \Delta C=C_N^{\rm full}-C_N,\qquad
 |\Delta C|<.135\quad (|\Im u|\le .00056).
 \tag{20}
\]

Cauchy's estimate on a radius-a/2 disk gives
||(C_N^full)'||∞<279.26+.27/a<762. Its complete Fourier first moment obeys

\[
 M_1(C_N^{\rm full})
 <80000+.27\sum_{k=1}^\infty k e^{-ak}
 \le80000+.27\left(\frac{1+a}{a}\right)^2
 <950000.
 \tag{21}
\]

The factor .27 includes the two Fourier signs. In (16) use the outward rational inputs c_0=37.32868, C_max=55.822, L=762 and M_1=950000. At J=2^22 the full angular price is .380516053, the removed tail is below 1.218861380 and the actual beta replacement below .000237885; the complete remaining negative margin exceeds .4667. The larger rows follow from the same formula. This proves the second column without substituting the simpler reference for the full signed root limit.

## 6. The entire physical root-leading coefficient, including the pure term

In the original unsheared equation, [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md) identifies the remaining term as

\[
 U_3=\frac{a_0h_{\tau\tau\tau}}{q r_+r_-},\qquad
 a_0=-\frac{v_\tau}{Ww^2},\qquad
 h=t_{\rm quintic}-s_{\rm P6}.
 \tag{22}
\]

The symbol h in (22) is the actual added scalar field, distinct from the inward drift H_e in (19). R625's physical regular B_e removes exactly the additional third derivative in (22); it retains every other field term. Thus the following addition does not count a regular term twice.

Take all root quantities as their inward one-sided values. Put q=tμ(t) and r_+=r_-=r_0 at the common root. Along the original root ray,

\[
 s=\frac23 r_0\sqrt{\mu_0}\,t^{3/2}+o(t^{3/2}),\qquad
 \lim_{t\downarrow0}\frac{s^{2/3}}{q r_+r_-}
 =(2/3)^{2/3}(r_0\sqrt{\mu_0})^{-4/3}=A(u).
\]

Here (2/3)^(2/3)=(2/3)(3/2)^(1/3), so the factor is exactly (17). Consequently the entire physical root-leading coefficient is

\[
 C_N^{\rm all}=C_N^{\rm full}+C_3,\qquad
 C_3(u)=A(u)a_0(\theta(u))h_{\tau\tau\tau}(\theta(u)).
 \tag{23}
\]

The actual R630 .00002 root cores have |h_{τττ}|<1. Its angular degree in physical θ is at most 1062. R630 also records the actual complex bounds |v_τ|/w<1.531, w>.89 and Re W>.612 on physical θ-width .005, giving |a_0|<2.82 there. At the northern root the held pulse vanishes in an open neighborhood, as checked in R625; hence it contributes no omitted derivative. The one-sided polynomial trace suffices even if a C² material seam meets a limiting core.

On the real root circle, (23) gives |C_3|<1.41. On the full label strip a=.00056, section 4 keeps |Im θ|<.00114. The Laurent-polynomial bound used in R630 gives

\[
 |C_3|<\tfrac12(2.82)e^{1062(.00114)}<4.75,\qquad
 |C_N^{\rm all}|<120+.135+4.75<125 .
 \tag{24}
\]

No material-time continuation or deletion of a high Fourier tail is involved.

A direct real derivative bound avoids using the wide-strip bound alone to price the Fourier first moment. From [the northern real endpoint jets](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md), repeated in R629 section 1,

\[
 \psi_N'>.9015611125,\quad
 |\psi_N'|<1.139416560,\quad |\psi_N''|<3.364.
\]

The curvature inverse of section 4 gives
|θ'(u)|<2.353704(1.139416560)/3<.895.
The quantities Qbar_N and μ_0 in (17) are angular constants, whence

\[
 |A'|\le \frac23\frac{3.364}{.9015611125}.
\]

Cauchy's estimate on any physical θ-disk of radius less than .005, followed by the limit in the radius, gives |∂_θa_0|≤564. The real trigonometric Bernstein inequality gives
|∂_θh_{τττ}|≤1062. For completeness this latter inequality can be proved without a Fourier-coefficient norm loss: for a trigonometric polynomial T of degree n,

\[
 T'(x)=\frac1{4n}\sum_{r=1}^{2n}
 (-1)^{r+1}\csc^2\!\frac{(2r-1)\pi}{4n}\,
 T\left(x+\frac{(2r-1)\pi}{2n}\right).
 \tag{25}
\]

Its absolute weights sum to n. To verify (25), set m=2n and z_r=exp(i(2r−1)π/m), the roots of z^m=−1. The weights equal (2i/m)z_r^(n+1)/(z_r−1)^2. The logarithmic derivative of z^m+1 at 1 gives
Σ z_r/(z_r−1)^2=−m²/4; for 1≤j≤m,
Σ(z_r^(j+1)−z_r^j)/(z_r−1)^2=m/2.
Thus the weights act on z_r^k as ik for every −n≤k≤n. Finally
Σ csc²((2r−1)π/(4n))=4n², obtained by differentiating the finite cotangent sum, proves the stated norm. Applying this to the true physical polynomial gives the derivative estimate used here.

The product and chain rules now give the complete real bound

\[
 \begin{split}
 |C_3'|
 &\le \frac23\frac{3.364}{.9015611125}(2.82)
       +\frac12(.895)\{564+2.82(1062)\}\\
 &<1602,\qquad
 |(C_N^{\rm all})'|<762+1602=2364 .
 \end{split}
 \tag{26}
\]

The quantities in braces are derivatives in physical θ, followed by its actual root chart. These estimates do not identify u with 3θ.

The first 40000 signed Fourier orders can therefore be priced together:
Σ_(0<|k|≤40000)|k||C_all_hat(k)|<283(2364).
For the entire complement use (24). The tail formula of section 4 with 240 replaced by 250 is less than 5. We have the outward complete inputs

\[
 C_N^{\rm all}>35.91868,\quad
 \|C_N^{\rm all}\|_\infty<57.232,\quad
 L_{\rm all}<2364,\quad M_1(C_N^{\rm all})<669100 .
 \tag{27}
\]

At J=2^22 the four terms of (16), in order, have lower/upper bounds
1.9883299301, .268003464, 1.249656666 and .000243896.
The strict remaining negative margin is greater than .4704259054, hence greater than .4704. The rows 2^24 and 2^26 similarly give margins greater than 1.4253 and 1.7747.

The slightly larger first displayed margin than for C_N^full reflects the improved complete Fourier-moment bound (26)–(27); it makes no monotonicity assertion about adding C_3. The proof now includes the entire physical root limit. The full time-dependent pure term away from that limit, like the time-dependent regular remainder, still belongs in the original propagation estimate.

## 7. Reproduction and role in the remaining proof

The [standalone integer verifier](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.mjs) uses outward intervals with denominator 10^70. Gamma(2/3) is bounded by the odd/even exponential Taylor integrals on [0,27] and the full tail e^(−27)/3; π uses the alternating Machin formula. Integer square and cube roots check their defining inequalities. No floating special-function value enters a gate. All 41 scalar gates, including the entire physical leading coefficient, pass. The new exponential upper bound in (24) uses a positive finite Taylor sum with its full geometric tail.

The Mellin phase, unequal-scale K representation, logarithmic kernel bounds and the spatial-sign convention were independently checked. The first source write met an external-main CAS rejection. The subsequent actual partial checkout/pull at 2026-12-09 09:48:21.219376 UTC reached f409c01deece12310cfa4be3a2cc600fb97ae0f7 in run48227060959/job148200661873. Root personally read the unchanged root and topic instruction blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 before retrying; the original 23-gate reference source was then committed at d2d05c742986f4b6c187370b2e0bf91cde0846c8. The original 31-gate source was also independently run in 48276298576/job148206857661 after its exact blob ed924e054b9b49775301ffc8fe5fcc58b4d83f9d was checked. The present source adds ten directed gates for (24), (26), (27) and the entire-root margins. Before this extension the latest actual pull was 2026-12-09 10:10:01.636005 UTC, c03696bf15040d6dac58ef59d441a66f984f5081, pure job148213621268; both instruction blobs were unchanged.

Equation (1) is a complete angular and temporal reference insertion in a common root coordinate. The actual wave equation away from the root still contains the time-dependent difference of its entire potential, including (22), from the root limit. Passing from a physical foot-dependent reference to the common-root coefficient must keep that coefficient difference as well. A negative height-form correction is not by itself an inverse for the symplectic propagation or for its two-cap matching. These remaining terms stay in the original full problem; the result supplies their correctly signed two-temporal leading input.
