# R533. A quantitative thin physical metric column for the second phase

**已证明。** Use the same actual field, metric, constant-displacement window and northern turning circle as R516/R517. Put \(t=\tau_N-\tau\) in the negative band and \(\delta=2^{-24}\). Define the smooth compact radial log-metric direction
$$
 e_\delta(t)=\delta^{9/2}\psi(t/\delta),\qquad
 \psi(y)=
 \begin{cases}
 \exp\!\left(4-\dfrac1{(y-1)(2-y)}\right),&1<y<2,\\
 0,&\text{otherwise}.
 \end{cases} \tag{1}
$$
This direction leaves both turning germs, both positive caps and both old metric controls unchanged. The following bounds are for its differential at the actual reference, uniformly for \(|c|\le8.95940\cdot10^{-11}\), with the scalar field and \(\eta\) fixed:
$$
 \boxed{.0002148710659885<D b[e_\delta]<.012556968921041.} \tag{2}
$$
Here \(b\) is the complete physical material finite part of R515/R529. This is an actual interval enclosure, not a limiting sign.

In the physical phase convention of R528, including both true feet and their endpoint transport,
$$
 |D\Phi[e_\delta]|<627.613\,\delta^3<1.330\cdot10^{-19}. \tag{3}
$$
For the physical Gauss residual \(F=\det B-KW\), its entire first source and first two material-time derivatives satisfy
$$
 \|\delta F\|_\infty<2.47436\cdot10^{-16},\quad
 \|\partial_t\delta F\|_\infty<1.796224\cdot10^{-7},\quad
 \|\partial_t^2\delta F\|_\infty<217.647. \tag{4}
$$
The last two bounds are recorded even though they are much larger than the undifferentiated source. A small source does not justify replacing them by a small derivative bound.

Equations (2)–(4) concern a direct physical column. The full low-field and \(\eta,\kappa\) response, the frozen output-row normalization, and a finite nonlinear parameter change must be added when this column is used in a simultaneous border. They are not supplied by the positive number in (2).

[Physical double-shell mechanism](R529-two-physical-annuli-prescribe-the-rotation-and-the-complete-signed-phase.md) · [True radial and phase border](R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md)

## The complete physical coefficient and its compact variation

All \(B\) components in this proof are in the orthonormal material frame:
$$
 S=\frac{v_{\tau\tau}-uv_\tau}{w^2}-1,\quad
 C=\frac{v_{\theta\theta}+uv_\tau}{w^2}-1,\quad
 M=\frac{v_{\tau\theta}-uv_\theta}{w^2}.
$$
Write \(p=v_\tau\), \(a=v_\theta\), \(W=2v-(p^2+a^2)/w^2\), \(q=-k>0\), and
$$
 Q=-\frac{wC}{\sqrt W},\qquad
 g=-u+\frac{2p\det B}{WC}.
$$
The actual R529 finite-part integrand, with \(L=-q_t/(2q)\), is
$$
 d=\frac{Q(L+g)^2}{8\sqrt q}
   -\frac{w^3WV}{2\sqrt q}
   -\frac{\sqrt q\,(\partial_\theta\log W)^2}{8Q},
 \qquad V=\frac{2K}{W^{3/2}}+\frac{3F}{W^{5/2}}. \tag{5}
$$
No on-shell simplification \(F=0\) is imposed. Since \(K=-q/w^2\),
$$
 d=Aq_t^2q^{-5/2}+Bq_tq^{-3/2}+C_0q^{-1/2}+D_0q^{1/2}, \tag{6}
$$
where
$$
 A=Q/32,\quad B=-Qg/8,\quad
 C_0=Qg^2/8-\frac{3w^3\det B}{2W^{3/2}},\quad
 D_0=-\frac{w}{2\sqrt W}-\frac{(\partial_\theta\log W)^2}{8Q}.
$$
The symbol \(B\) in (6) is its scalar coefficient; \(\det B\) still denotes the determinant of the material Hessian tensor above.

For a log-metric variation \(\gamma(t)\), with \(v\) fixed,
$$
 \delta w=w\gamma,\quad \delta u=-\gamma_t,\quad
 \delta q=\gamma_{tt},\quad
 \delta W=2(2v-W)\gamma.
$$
The exact remaining tensor variations are
$$
 \delta S=-2(S+1)\gamma+p\gamma_t/w^2,\quad
 \delta C=-2(C+1)\gamma-p\gamma_t/w^2,\quad
 \delta M=-2M\gamma+a\gamma_t/w^2. \tag{7}
$$
Also \(W_\theta=-2(pM+aC)\). Thus the four smooth coefficients in (6) each have a variation
\(\delta H=H_0\gamma+H_1\gamma_t\).
These are calculated by ordinary product, inverse and square-root rules, retaining their radial derivatives.

Put
$$
\begin{aligned}
 U_0={}&A_0q_t^2q^{-5/2}+B_0q_tq^{-3/2}
                       +(C_0)_0q^{-1/2}+(D_0)_0q^{1/2},\\
 U_1={}&A_1q_t^2q^{-5/2}+B_1q_tq^{-3/2}
                       +(C_0)_1q^{-1/2}+(D_0)_1q^{1/2},\\
 U_2={}&-\tfrac52Aq_t^2q^{-7/2}-\tfrac32Bq_tq^{-5/2}
                       -\tfrac12C_0q^{-3/2}+\tfrac12D_0q^{-1/2},\\
 U_3={}&2Aq_tq^{-5/2}+Bq^{-3/2}.
\end{aligned}
$$
For every smooth compact \(\gamma\) in this shell the exact derivative is
$$
 D b[\gamma]=\frac1{3\pi}\int
       \left\langle \mathcal E(t,\theta)\right\rangle_\theta\gamma(t)\,dt,
 \qquad
 \mathcal E=U_0-\partial_tU_1+\partial_t^2U_2-\partial_t^3U_3. \tag{8}
$$
All boundary terms vanish. The actual turning germs and finite-part subtraction coefficients agree before and after the variation, so (8) is an ordinary integral over the shell. There is no omitted moving-root or endpoint finite-part term for this direction.

For the radial leading model \(q=\kappa t\), \(Q\) constant, the \(Aq_t^2q^{-5/2}\) term gives
$$
 t^{11/2}\mathcal E=\frac{315Q}{256\kappa^{3/2}}.
$$
The implemented Taylor arithmetic was also checked against this independent algebraic value. The actual estimate below retains every term of (8).

## Closed-cell calculation on the unchanged physical germ

The temporary input files have SHA-256
$$
\begin{array}{ll}
 \text{meta.json}:&
 \texttt{ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b},\\
 \text{jets.bin}:&
 \texttt{55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5}.
\end{array}
$$
They represent the previously verified field state
27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203
and time array
86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8.
No new field or interpolated fit is constructed.

The true Q160 root enclosure, exact metric germ and narrow physical radius are used. On this northern open metric panel \(u\) is its actual cubic, and \(q=-u_t\) has its exact simple zero at \(t=0\). The whole shell lies strictly inside the original scalar panel. Scalar values and all needed derivatives through radial order five are evaluated from that one original polynomial; angular differentiation is the actual material differentiation rule, before the closed angular evaluation.

There are 32 closed radial cells covering \([\delta,2\delta]\) and 512 closed angular cells covering the entire circle. Each angular cell includes the full Lipschitz remainder of every finite Fourier coefficient vector. The existing outward ball operations enclose the value and three normalized radial derivatives of each coefficient in (8). The \(w\) germ is obtained from \(w_t=-uw\) and the certified root radius; the small exponential uses a finite Taylor series with an explicit remainder. A constant interval of radius \(8.95940\cdot10^{-11}\) is added to \(v\).

The actual complete enclosure is
$$
 .15865778556260<t^{11/2}\mathcal E(t,\theta)
                                  <.55718419280373. \tag{9}
$$
For reference the same closed cells give
\(q/t>2.20246109336\), \(W>1.14932786863\), and \(Q>.73629818684\).
The somewhat wider lower bound for \(q/t\) is retained; it results from independent interval division and is not replaced by its limiting value.

On \(7/5\le y\le8/5\), \(\psi(y)\ge e^{-1/6}\). Everywhere \(\psi\le1\). Hence
$$
 .01276402591877<
 \int_1^2\psi(y)y^{-11/2}\,dy
 <.21240129470575.
$$
The lower estimate uses
\(e^{-1/6}/[5(8/5)^{11/2}]\); the upper uses
\((2/9)(1-2^{-9/2})\).
Because \(\gamma=\delta^{9/2}\psi(t/\delta)\), the factors of \(\delta\) in (8) cancel exactly. Multiplying the positive endpoints of (9) and these moment bounds, then dividing by \(3\pi\), proves (2). This last endpoint product was recomputed outward at Q160. A broad centered-ball product lost positivity through excess radius; that broad product is not used for the positive lower bound.

[Directed observer](../notes/r508_physical_material_integral/thin_metric_euler.py) · [Q160 endpoint product](../notes/2026-12-07-e68bc6c3-R533-positive-endpoint-product.mjs) · [Completed short receipt](../notes/2026-12-07-e68bc6c3-R533-thin-metric-euler-receipt.json)

## Both physical feet and the actual Gauss source

For (1) the elementary whole-line bounds
$$
 \|\psi^{(j)}\|_\infty\le(1,16,416,18000,1300000)_j,\qquad 0\le j\le4,
$$
follow by differentiating \(e^{4-1/[x(1-x)]}\), with \(x=y-1\), and maximizing the resulting exponential times inverse powers. For example \(r=x(1-x)\), \(|1-2x|\le1\), \(1/r\ge4\); the second derivative is bounded by
\(e^{4-1/r}(r^{-4}+2r^{-3}+2r^{-2})\le416\).
For the next two derivatives the respective majorants are
\(X^6+6X^5+12X^4+12X^3\) and
\(X^8+12X^7+48X^6+96X^5+84X^4+24X^3\), multiplied by \(e^{4-X}\), \(X\ge4\).
Also \(\int|\psi'|=2\) and \(\int\psi\le1\).

Use the R528 exact footprint-flux variation. Its last-segment transport has logarithmic derivative bounded by .023, the true root \(Q_N>.74\), and the physical endpoint label has \(H_N'<2\). The latter bound follows from the actual R516 inverse-label bounds and the R498 \(Q_N/q_{0,N}\) conversion. Both legs are retained. With \(\kappa_{\min}\) from the new cells,
$$
 \frac{|D\Phi[e_\delta]|}{\delta^3}
 \le\frac4{.74}e^{2(.023)\delta}
 \left[
 \frac{416}{2\sqrt{\kappa_{\min}}}\,2(\sqrt2-1)
 +78\delta^{3/2}+109\delta^{5/2}
 \right]<627.613.
$$
The regular terms use the existing complete R528 coefficients 39 and 109. This proves (3) in its physical phase convention. No smoothness of the rotation number on a general open neighborhood is asserted.

The exact fixed-field physical source is
$$
 \delta F=\mathcal A\gamma_{tt}+\mathcal B\gamma_t+\mathcal C\gamma,\quad
 \mathcal A=W/w^2,\quad
 \mathcal B=-[p(S-C)+2aM]/w^2,\quad
 \mathcal C=-4F-2(S+C)+4qv/w^2. \tag{10}
$$
The same closed cells bound these three coefficients and their first two derivatives. Applying the product rule in (10), with the explicit bounds for \(\psi^{(j)}\), gives (4).

The frozen R517 strong row additionally multiplies the leading source by \(w^2/W^{3/2}\), which is below 2.1 on this shell, and includes the variation of its normalization against the existing nonzero residual. Its low-field response must therefore use that whole row. The source derivatives in (4) are not already prices for it. This result makes the second direct phase column quantitative at a specific real width; it does not yet produce a simultaneous nonlinear zero or the required closed fixed-metric family.
