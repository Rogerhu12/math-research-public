# A boundary connection with the true R433 position jets and Gauss curvature, within 0.695 ppm of the original metric

The actual R433 Cartesian field has SHA-256 `47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596`. Put \(b=q(v_b)\) at its inner edge, where \(dq=\sqrt e\,dv\), \(v_b=1261007895663739/2251799813685248\). The original comparison metric throughout is \(g=dq^2+f(q)^2du^2\). This note constructs a positive definite auxiliary metric on the complementary side that agrees with the true first-form boundary data to first order and gives the correct intrinsic Gauss curvature at that boundary. It differs from \(g\) by less than \(6.941\,10^{-7}\) throughout the collar. An immersion of that metric through the collar or the rest of the complement remains open.

## First-order data of the actual opening

Write \(D(q)=\operatorname{diag}(1,f(q))\) and
\(H=D^{-1}I_XD^{-1}-I_2\), using the actual R433 position on its side of the opening. The previously certified bound gives \(\|H_b\|\le\eta=5.756\,10^{-7}\). In the boundary frame from the existing collar estimate, put \(v=X_q=e_1+d_1,\ w=X_u/f-e_2\). Then \(|w|\le 5.372665\,10^{-7}/1.58\). Also,
\[
 v_q=L_0 n+d_2,\qquad
 (X_u/f)_q=M_0 n+e,\qquad
 |e|\le {3.868954\,10^{-7}+9.600707\,10^{-9}+.375|w|\over1.58}.
\]
Indeed, \(X_{qu}=(e_1)_u+(d_1)_u\) and
\((e_1)_u=f'e_2+fM_0n+\text{angular frame defect}\). The bounds \(f>1.58,\ |f'|<.375\) hold on the full collar. Both actual tangent columns are orthogonal to \(n\). With the certified \(|d_2|\le2.054491\,10^{-6}\) this gives
\[
 J=\|H_{q,b}\|
 \le 2\sqrt{1+\eta}\sqrt{|d_2|^2+|e|^2}
 <4.164\,10^{-6}.
\]
At this single radius each component of \(H_b,H_{q,b}\) is a trigonometric polynomial of degree at most 330. The denominators in their definition are target radial scalars. Bernstein's inequality bounds their first angular derivatives by \(330\eta,330J\), and \(H_{b,uu}\) by \(330^2\eta\). [Actual boundary PVA and frame enclosures](2026-12-01-3f95-r433-actual-full-angle-meridian-frame-collar.md)

## Two radial widths

For \(s\in[0,1]\) use
\[
 \chi=1-10s^3+15s^4-6s^5,\quad
 \psi=s(1-s)^3(1+3s),\quad
 \omega=s^2(1-s)^3/2.
\]
Extend all three by zero past 1. Their endpoint jets at 0 are respectively \((1,0,0),(0,1,0),(0,0,1)\), and all three jets vanish at 1. With \(\ell=1/50,\ \lambda=1/2000\) put \(s=(b-q)/\ell,\ t=(b-q)/\lambda\). First set \(\check H=\chi(s)H_b-\ell\psi(s)H_{q,b}\). Then \(\check g=D(I_2+\check H)D\) agrees with \(I_X\) and all its first derivatives at the rim. It may differ in the boundary curvature. The following scalar corrects exactly that discrepancy.

Let \(\check R=\check R_{ququ}(b,u)\), \(R_X=\det(II_X)(b,u)\) in the coordinates \((q,u)\), computed from the actual two spatial derivatives of \(X\). Put
\[
 S(u)=2(\check R-R_X)/f(b)^2,\qquad
 \widetilde g=D\big(I_2+\check H+\lambda^2\omega(t)S\,e_2^{\rm coord}(e_2^{\rm coord})^\top\big)D ,
\]
where \(e_2^{\rm coord}=(0,1)^\top\). For a general first form with coordinate entries \(E,F,G\),
\[
 R_{ququ}=F_{qu}-(E_{uu}+G_{qq})/2
   +c_{qu}^\top g^{-1}c_{qu}-c_{qq}^\top g^{-1}c_{uu}.
\]
The three vectors of Christoffel symbols of the first kind are
\(c_{qq}=(E_q/2,F_q-E_u/2),\
c_{qu}=(E_u/2,G_q/2),\
c_{uu}=(F_u-G_q/2,G_u/2)\).
The last bump changes only \(G_{qq}\) in this boundary expression, by exactly \(f(b)^2S(u)\). Consequently \(\widetilde R_{ququ}=R_X\). At the boundary the given \(X\), its two tangent vectors and its true \(II_X\) reproduce its three second derivatives by the Gauss formula, because all three Christoffel vectors are the actual ones. A radial development satisfying the corresponding equations can therefore start from the literal position and six-jet. This boundary compatibility does not establish solvability of the nonlinear equations in the interior.

## Directed size and the comparison with the original metric

On the 128 closed cells in the previous note, the positive quantity \(f'^2-f f''\) lies strictly between \(2.92489\) and \(4.41188\). Thus \(|(f^2)''|=|4f'^2-2(f'^2-ff'')|<9\). Together with \(2.5<f^2<2.63,\ |f'|<.375\), the estimates for \(H,H_q,H_u,H_{qu},H_{uu}\) bound every entry in the curvature formula. The following integer interval computation uses an inverse-matrix operator bound \(1/(1-\eta)\). The actual \(R_X\) satisfies \(|R_X|\le(100/37)^2\,2.63(1+\eta)^2\) by R437's tube for this same retained archive.

| Quantity | Outward upper numerator, denominator \(2^{48}\) |
|---|---:|
| \(J\) | 1172006264 |
| \(|\check R|\) | 1381298008549988 |
| \(|R_X|\) | 5407450993124026 |
| \(|S|\) | 5430999201339241 |
| Entire auxiliary metric error against \(g\) | 195367719 |

In particular \(|S|<19.295\). The elementary bounds \(\|\chi\|_\infty=1,\ \|\psi\|_\infty\le27/64,\ \|\omega\|_\infty=54/3125\) give
\[
 \sup_{q,u}\big\|D^{-1}\widetilde gD^{-1}-I_2\big\|
 \le\eta+\tfrac{27}{64}\ell J+\tfrac{54}{3125}\lambda^2\|S\|_\infty
 <6.941\,10^{-7}.
\]
Both supports fit in the paid \(v\) interval starting at .52 by \(\sqrt E>1.3\). Past \(b-\ell\) the connection uses the original \(g\). For the moving family the auxiliary coefficients are evaluated at the same shifted angle as the actual opening. The fixed target of the full surface remains \(g\). If a later physical solution has relative error \(w\) against \(\widetilde g\), its error relative to \(g\) on this collar is at most \(\varepsilon+(1+\varepsilon)w\), with \(\varepsilon=6.941\,10^{-7}\). In particular the remaining collar tolerance for such a solution exceeds \(3.05\,10^{-7}\) before the one-ppm cut. Its global immersion, tube, material displacement and image estimates require their own verification.

~~~sh
node scripts/3f95_short_waist_high_mode_codazzi_collar.cjs --auxiliary 128
~~~

[Original fixed metric](../results/R395-single-outer-wall-all-phase-thick-held-family.md) · [Retained physical field and tube](../results/R437-closed-complement-retaining-the-sub-ppm-equatorial-annulus.md) · [Directed meridian bounds](2026-12-01-3f95-r433-high-mode-codazzi-moment-collar.md)

## Actual local isometric continuation at the noncharacteristic angular points

Let \(\Gamma(u)\) be the actual spatial opening curve of 4788, \(s=|\Gamma_u|\) and \(T=\Gamma_u/s\). In its actual tangent plane let \(V_\perp\) be the unit normalization of \(X_q-(F/G)X_u\). The matching first-order boundary data give
\[
 |T_u\cdot V_\perp|=
 {|F_u-G_q/2-(F/G)G_u/2|\over \sqrt{\det I_X}}<.39.
\]
For the numerical inequality use \(|F_u|\le1.63(330\eta)\), \(|G_q|\le 2(1.63)(.375)(1+\eta)+2.63J\), \(|G_u|\le 2.63(330\eta)\), \(|F/G|\le1.63\eta/[2.5(1-\eta)]\), and \(\sqrt{\det I_X}\ge1.58(1-\eta)\).

The true normal component \(T_u\cdot n\) cannot vanish identically. One direct proof uses only Fourier orthogonality. At fixed \(q=b\), \(s^2=f^2(1+H_{22})\), so \(|s_u|/f\le330\eta/(2\sqrt{1-\eta})\). The integral of \(\Gamma_u\) vanishes. Its real Fourier series gives \(\int|\Gamma_{uu}|^2du\ge\int|\Gamma_u|^2du\). If the normal component of \(T_u\) were everywhere zero, the identity \(\Gamma_{uu}=s_u T+sT_u\) and the previous bound would give
\[
 {1\over2\pi f^2}\int|\Gamma_{uu}|^2du
 \le{(330\eta)^2\over4(1-\eta)}+(1+\eta)(.39)^2
 <.153
 <1-\eta\le {1\over2\pi f^2}\int|\Gamma_u|^2du .
\]
Consequently \(\det(X_v,X_u,X_{uu})\) is a nonzero real trigonometric polynomial of degree at most 495. The true \(II_{uu}\) can vanish at no more than 990 distinct material angles, by multiplication with \(e^{495iu}\) and the root count for an ordinary polynomial of degree at most 990.

At each angle outside this finite set, the metric \(\widetilde g\) is analytic in a one-sided collar neighborhood. Its cutoffs there are polynomials in \(q\), and all angular boundary entries have positive analytic Gram denominators. Write \(h_{ij}\) for the second form in the same material coordinates. The Gauss equation uniquely supplies
\[
 h_{qq}=(\widetilde R_{ququ}+h_{qu}^2)/h_{uu}.
\]
The two covariant Codazzi equations put \(\partial_q h_{uu},\partial_q h_{qu}\) in Cauchy–Kowalevski form in \(u,h_{qu},h_{uu},\partial_u h_{qu},\partial_u h_{uu}\), with analytic known metric coefficients. The actual \(h_{uu},h_{qu}\) on the opening are analytic and \(h_{uu}\ne0\) on a neighborhood of the angle. This gives a true analytic solution on a positive neighborhood toward the complement. At the rim the supplied \(h_{qq}\) agrees with the actual normal component by the scalar Gauss correction above. Integration of the Gauss–Weingarten equations with the actual boundary frame and point then gives a local physical immersion realizing \(\widetilde g\). Its tangents and all three second derivatives on the opening are the literal R433 ones. The exact surface therefore joins \(C^2\) to the retained 4788 band there. Its Gram discrepancy from the original target is bounded by the auxiliary metric estimate above.

For any closed subarc avoiding the exceptional set, uniqueness of the analytic Cauchy development and compactness give a common positive width on that subarc. Rotation of the material data gives the corresponding patches for every family phase. This argument does not give a certified numerical width, continue through any actual characteristic points, or join the full inner complement.

A quantitative noncharacteristic subarc follows from the same inequalities. Put \(B_n=T_u\cdot n\). The Fourier integral and the tangential bound give
\[
 {1\over 2\pi}\int B_n^2du
 \ge {1-\eta-(330\eta)^2/[4(1-\eta)]\over1+\eta}-.39^2
 >.8478988 .
\]
The polynomial \(Q=\det(X_q,X_u,X_{uu})/f^2\) equals \(B_n\sqrt{\Delta C}\), where \(C=|X_u/f|^2\) and \(\Delta=\det(D^{-1}I_XD^{-1})\). At an angle \(u_*\) of maximum \(|Q|\), \(Q'(u_*)=0\). Since \(\|Q''\|_\infty\le495^2\|Q\|_\infty\), throughout the closed arc \(|u-u_*|\le1/495\),
\[
 |B_n|\ge\tfrac12\sqrt{.8478988}
       \bigl[(1-\eta)/(1+\eta)\bigr]^{3/2}>.4604 .
\]
In particular \(|II_{uu}|=s|B_n|>.727\) there, and this explicit-length material arc has a common positive, as yet unevaluated, meridian continuation width. Also \(|B_n|\le(100/37)1.63\sqrt{1+\eta}\). The squared integral then gives measure greater than \(0.0312(2\pi)\) for the set \(|B_n|\ge.5\). These bounds do not locate \(u_*\) or decide the sign on the entire rim.
