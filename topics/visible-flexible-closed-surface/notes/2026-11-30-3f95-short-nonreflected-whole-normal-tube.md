# Full normal tube for the non-reflected position with the exact 69d transverse metric

For the whole closed family in `2026-11-30-3f95-short-nonreflected-elliptic-witness.md`, one has
$$
\operatorname{reach}\ge .1107,\qquad D<1.106531406,\qquad
\operatorname{reach}/D>.10004234 .
$$
Its open fixed grip has diameter at least $.2219998$, the registered endpoint displacement exceeds $.05D$, and its endpoints have distinct enclosed volumes even allowing reflections. Its first form has $G=g_{yy}$ everywhere, and is exactly $g$ on the entire central strip and the static shell, for the original 48-phase metric $g$ of R407. At the marked R409 material point the signed transverse normal curvature stays strictly negative. This result supplies no full-domain $10^{-6}$ estimate for the other two metric entries of this new position.

The proof uses the rational checker `3f95_short_unequal_nonreflected_reach.cjs` together with its two precursor papers' moment, first-coordinate and closing-root bounds. Every decimal strict bound in the proof has room beyond the integer comparison. Write $b$ for the native speed compensator, $\psi=a\beta$ for the new closing angle, $v_0$ for the native dimensionless turning field and $v$ for its new compactly modified version. Angled brackets denote the normalized average over the full transverse circle of packets. Let $C=.0406$, $A=2$, $P=9.387$, and $\delta=.0008$.

## Complex regularity of the closing angle

Regard the real taper amplitude $a$ and its real derivative $\sigma=a_x$ as **independent complex variables**. Use $|a|\le A$ and $|\sigma|\le P$ and fix any real phase. Let $s_2=(1+r^2)/4$, $s_4=(1+r^4)/4$, $m=\int_0^1p^2$, $q_m=\int_0^1q$ and $q=4p(1-p)$. Each real trigonometric phase coefficient has absolute value at most one. Their mean square equals $s_2$, and their mean fourth powers do not exceed $s_4$. Throughout the disk $|\beta-C|\le\delta$, all sine, cosine and sinc estimates below follow from $\cosh(A(C+\delta))<1.004=:c$.

Let $D_a=\langle q\cos(aCv_0)\rangle$ and $n_a=\langle (1-\cos(aCv_0))/a^2\rangle$, with the removable value at zero. Then $b/a^2=n_a/D_a$. The modulus of $D_a$ is at least $d=q_m-(AC)^2s_2m c/2>0$, and $|b/a^2|\le b_h=C^2s_2mc/(2d)$. Set $d_a=q_m-(aC)^2\langle qv_0^2\rangle/2$. Both $\langle qv_0^2\rangle$ and $n_0=C^2s_2m/2$ are independent of phase. The two Taylor remainders in the quotient give
$$
\left|\frac b{a^2}-\frac {n_0}{d_a}\right|
 \le \frac{A^2 C^4 c s_4}{24}
 \left(\frac m d+\frac{n_0 A^2m}{d^2}\right)<8.069\,10^{-8}=:S_{\rm up}.
$$
Here the checker uses the displayed expression as $S$. We used both $\int p^4\le m$ and $\int qp^4\le m$. In particular the corresponding $b/a^2$ values at any two real phases differ by at most $2S$ at the same complex $a$. With $B=A^2b_h$, differentiation of $n_a a^2/D_a$ gives $|b_a/a|\le b_1=C^2c s_2(m+Bm)/d$.

Let $\gamma$ denote the two native transverse coordinates and set $W=-\sigma\gamma_a\cdot\gamma_y$, using the bilinear dot product before restricting back to real data. Since $\gamma_y=(1+bq)(\cos(aCv_0),\sin(aCv_0))$, integrating its amplitude derivative from the nearer of the two fixed outer rims yields
$$
 \big|\gamma_a\cdot\gamma_y/a\big|
 \le 4w(1+B)c^2\,[b_1+(1+B)C^2+C^2(A^2b_1+1+B)]
 <.000143070 .
$$
The apparent division by $a$ is removable. The horizontal amplitude derivative vanishes at $a=0$ and the vertical part of $\gamma_y$ vanishes there. Denote the displayed bound times $P$ by $\eta$. The fixed transverse length $L=\sqrt{\operatorname{mean}_{48}[(1+bq)^2+W_j^2]-W_t^2}$ has a single analytic square-root branch. Indeed $|L^2-1|\le Z=A^2[(2+B)b_h+2\eta^2]<1$, giving $|L-1|\le l=Z/(2-Z)<.000716$. The identities for the native packet speed $\lambda_t=1+b_t q$ give
$$
 |(L-\lambda_t)/a^2|
 \le \frac{4(1+B)S+2\eta^2}{2-l-B}.
$$

Define $\mathcal F(\beta)=\langle L\cos(a\beta v)-1\rangle/a^2$, with analytic continuation to $a=0$. The original width closure is $\langle\lambda_t\cos(aCv_0)\rangle=1$. The compact change $v-v_0$ has magnitude at most $\Delta=2kh(32/35)$, supported on a fraction $b_s$ of the full strip where both profiles have magnitude at most $m_s=k(1-u_0+h)+\Delta$. Therefore the preceding speed difference, multiplied by $c$, plus $(1+l)C^2c b_s m_s\Delta$ bounds $|\mathcal F(C)|$ by $1.975\,10^{-6}$. The real moment $J=\langle v^2\rangle$ is at least $s_2m-b_s\Delta[2k(1-u_0+h)+\Delta]$. From $\mathcal F'=-\beta\langle L v^2\operatorname{sinc}(a\beta v)\rangle$ one has on the whole disk
$$
 |\mathcal F'+CJ|
 \le \delta(1+l)c+C[lc+A^2(C+\delta)^2c/6]=D_1.
$$
The rational checker shows $\delta(CJ-D_1)>3.634\,10^{-6}$. Thus on the boundary the difference between $\mathcal F(\beta)$ and $-CJ(\beta-C)$ has modulus strictly less than $CJ\delta$. Rouché's theorem gives a unique simple zero. The implicit theorem and uniqueness glue its analytic continuations into a single holomorphic function of $(a,\sigma)$, with $|\beta-C|<\delta$. On real data it equals the narrower real root already proved in the earlier note.

For any real taper point, the polydisk of radii 1 in $a$ and 4 in $\sigma$ lies in the above region. If $|f|\le M$ on that polydisk, the chain rule and Cauchy estimates along $(a,a_x)$ give
$$
 |f_x|\le M(A_1+A_2/4),\qquad
 |f_{xx}|\le M(2A_1^2+A_1A_2/2+A_2^2/8+A_2+A_3/4),
$$
where $A_1=5.387,A_2=169,A_3=13761$ are the original real derivative bounds. Apply this to $\beta-C$, $L-1$ and $X-x=-\sigma\mathcal U$, the last bounded on the polydisk by $P\,(4w)A\sup|\gamma_a\cdot\gamma_y/a|$. Together with the earlier real bounds this gives $|\psi_x|<.257150$, $|\psi_{xx}|<13.437$, $|L_x|<.001941$, $|L_{xx}|<5.505$, $|X_x|<1.004965$ and $|X_{xx}|<.802$. The previous real inequality gives $X_x>.999$.

## Normal curvature and radial support

On the first compact modifying pulse, the dimensionless turn slope is $-k$ times a convex combination of $\cos t$ and $.2+.8\cos^2t$. On the return pulse its absolute value divided by $k$ is at most $z^2(3-2z)+2h/h_1<.782$, where $z=(1-u_1+h_1)/(.476\cdot.015)$. Outside these two pulses the derivative is the original one, hence $|v_y|\le k/w$ everywhere.

The absolute value of the signed primitive of the *unmodified* dimensionless turn, integrated from the nearer rim to any $y$, is at most $wm_1\sqrt{2}r$ with $m_1=.524$. The successive complex vertices after division by $wm_1$ are $0,-r,-r+ir,-r-i(1-r),(1-r)(1-i)$, with a straight line between consecutive vertices. Their moduli are at most $\sqrt2r$. The negative half follows by reflection. Thus $|\int v|\le wm_1(.953)+4wb_s\Delta<.004845$. Integrating $\partial_x[L(\cos(\psi v),\sin(\psi v))]$, retain this cancellation in its vertical term $\psi_x\int v$. The difference between $L\cos(\psi v)$ and one is at most $l_R+(1+l_R)\psi^2/2$, with $l_R=b_H+\eta_R^2$ from the preceding real bounds. One obtains
$$
 |Y_x|<.000482,\quad |Z_x|<.001259,\quad |Z|<.000198.
$$
For the last inequality integrate $L\sin(\psi v)$ and use $|\sin h-h|\le |h|^3/6$.

Write $e=(\cos(\psi v),\sin(\psi v))$ and $(Y_x,Z_x)=B_0e+A_0e_\perp$. In $(e_x,e,e_\perp)$ coordinates the unnormalized normal is $(-A_0L,A_0W,J_0)$, $J_0=X_xL-WB_0$. This bounds the upward unit normal's two Cartesian horizontal components by $.001280,.040662$. The length of the component of $P_x$ perpendicular to $P_y$ is at least $J_0/(L+|W|)>.998060$. Writing $\mathrm{II}$ in the orthonormal frame given by this perpendicular direction and $P_y/|P_y|$, the absolute values of its three entries are less than $.74221,.27132,8.94220$. Explicitly, with $F=P_x\cdot P_y$, $G=P_y\cdot P_y$ and unit normal $\nu$, use
$$
 |\mathrm{II}_{22}|\le \frac{L|\psi|\,k/w+|A_0|(|W|\,|L_y|+L|W_y|)/J_0}{G},
 \quad |\nu\cdot P_{xy}|\le |\nu_x|\,|W_x|+|L_x|+L|\psi_x|,
$$
$$
 |\nu\cdot P_{xx}|\le |\nu_x|\,|X_{xx}|+
 4w[|L_{xx}|+L_{\max}(\psi_x^2+|\psi_{xx}|)+2|L_x|\,|\psi_x|].
$$
For the mixed entry subtract $(F/G)P_{yy}$ before dividing by the two frame lengths. For the first entry use $P_{xx}-2(F/G)P_{xy}+(F/G)^2P_{yy}$. The printed bounds leave both signed Sylvester matrices positive at $K=9.025$.

The support about $(0,0,-h)$ is bounded below by
$$
 (1-\nu_x^2-\nu_y^2)(h_{\min}-|Z|)-.425|\nu_x|-.04|\nu_y|>.11138404.
$$
The whole moving graph lies inside the original top rectangle, and matches the static shell in both jets. The shell has curvature below $8.950406421$ and support above $.1139403454$ by R407. Thus on the entire closed sphere the support exceeds $.1107$ and every principal curvature has magnitude below $9.025<1/.1107$. The degree-one radial projection and ordered normal-offset argument of R397 (equivalently R10) proves the claimed reach. The previous note's bound $D<1.106523579+2c_0$ for the same material position finishes the diameter normalization.

## Actual physical calculation

Run 46447007028, job 141947007025, froze `ff1b3050c0e1a7b7072cdcfb07beb8b64aa5a0f6`. At $(.252,.0096)$ the native two endpoint transverse normal curvatures were $-6.6369383136,+6.6369383136$. The new ones were $-6.6369727854,-6.6369670845$ and the 65 sampled values lay in $[-6.636973,-1.327394]$. The all-phase sign proof uses the preceding paper's directed estimate. The two order-10/14 physical six-jets differed by at most $2.665\,10^{-15}$, the independently differenced jets by $4.208\,10^{-8}$ and the two registered holding sets by less than $3.470\,10^{-18}$. The $44\times127\times34$ material grid gave $9.6086064898\,10^{-7}$ for the native and $9.6086127681\,10^{-7}$ for the non-reflected position. The latter three component maxima were $9.608627\,10^{-7}$, $1.971761\,10^{-8}$ and $1.333\,10^{-15}$, and its sampled curvature was below $8.927152$. These are finite observations for the metric alongside the independent whole-family geometric inequalities above.
