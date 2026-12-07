# The complete first normal derivative of the physical turning potential

Use the [signed physical coordinates](2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md) for the R516 locked field. The common equation is $Y_{XX}-XY_{zz}+\mathcal V Y=0$. At both physical turning circles the full function $\mathcal V_1(z)=\partial_X\mathcal V(0,z)$ has the following enclosures. The optical column uses physical radians before passing to integer threefold modes.

| Turn | $\mathcal V_1$ in R498 curvature angle | $\mathcal V_1$ in the locked optical angle | Constant term of the R518 residual potential |
| --- | --- | --- | --- |
| South | $(-13.975626,3.327867)$ | $(-1688.980,1658.232)$ | $(-1689.951,1657.260)$ |
| North | $(2552.174129,2571.623294)$ | $(1570.626267,3631.595084)$ | $(1569.654878,3630.623695)$ |

The [directed physical observer](r508_physical_material_integral/turn_wave_normal_derivative.py) covers 16384 complete angular cells per turn with the same physical scalar, roots, parameter interval and curvature-angle labels used for the face-value certificate. Its [receipt](2026-12-07-e68bc6c3-amplitude-turn-normal-derivative-receipt.json) concerns the face derivative itself. A modulus of continuity over a specified window still requires a separate enclosure.

## Calculation in the curvature angle

Let $y$ denote the common-drift material angle, $y=\theta$ on the face. Let $H(y)$ be the initial curvature angle in physical radians, so that $H'=Q/q_0$, $bH'=\sqrt{\varkappa}/q_0$ is constant there, and $\Phi(0,y)$ in the signed chart is also constant. It follows from $z_t=t^2 b\Phi_y$ that $z=H+O(t^4)$. In particular, differentiation to order three in $t$ at fixed $z$ agrees at the face with differentiation at fixed $y$.

Set $E_i=(\log\Phi)^{(i)}$, $C_i=(\frac14\log\varkappa-\frac12\log(wW))^{(i)}$ and $a_i=C_i-E_i/6$, all evaluated at $t=0$. Differentiating the weighted integral formula for $\Phi$ up to the third order gives
$$
 E_1=\frac{3b'}{5b},\quad E_2=\frac{3b''}{7b}-E_1^2,\quad
 E_3=\frac{b'''}{3b}-\frac{9b''E_1}{7b}+2E_1^3 .
$$
Here $b=\sqrt{\varkappa}/(QL)$ with $L=\partial_y\theta$ the Jacobian of the common drift. Differentiation of $\log L$ along the drift starts with $\epsilon c_\theta$ for signed material time $\epsilon t$. In the notation of the two-sided chart, $a_i$ are the logarithmic derivatives of $f$ and $g_0^3=\varkappa/q_0^2$. Put $A=4E_1/3$, $B=2E_2+4E_1^2/3$, $f_2=a_2+a_1^2$, $f_3=a_3+3a_1a_2+a_1^3$. These $A,B$ are respectively $X_{tt}/X_t$ and $X_{ttt}/X_t$.

Write $v_p=p/M=w^3(2KW+3F)/(QW^{3/2})$ for the complete physical zeroth-order coefficient divided by its radial flux coefficient in the material equation. Direct differentiation of $\mathcal V=p/(D f^2)-f_{XX}/f+X f_{zz}/f$ now gives
$$
 \mathcal V_1=\frac{
 v_p'-2A v_p-f_3+3A f_2-(3A^2-B)a_1+(f_2-Aa_1)a_1}{g_0^3}
 +\left(\frac{q_0}Q\right)^2
 \left[-\tfrac12(\log W)_{\theta\theta}
 +\tfrac14(\log W)_\theta^2+\tfrac12(\log Q)_\theta(\log W)_\theta\right].
$$
Indeed the denominator of the physical $p/M$ term in normal coordinates is $X_t^2-t b^2 X_y^2$, and $X_y=0$ on the face. The last bracket is $f_{zz}/f$ at $X=0$. The calculation includes the derivative of the physical curvature contribution $2KW$ and evaluates $F'$ from the actual full Hessian determinant before narrowing its undifferentiated value. The material mixed derivatives used by the checker are ordinary rectangular Taylor jets at the true root in its original scalar element.

## Change to the true optical labels

Let a new face label be $H(x)=h(3x)/3$, where $x$ is the curvature angle in radians and $h$ is the R516 map in normalized coordinates. The two increasing characteristic labels imply $\hat x\pm\hat s=H(x\pm s)$ near the face. The scalar wave potential transforms by the reciprocal of $H'(x+s)H'(x-s)$. Its singular part is $P/s^2$, with $P=5/36$, followed by a multiple of $s^{-2/3}$. Expanding $\hat s=H's+H'''s^3/6+O(s^5)$ and $\hat x=H(x)+H''s^2/2+O(s^4)$ shows that the $s^{-2/3}$ term contributes no constant. Consequently
$$
 \widehat{\mathcal V}_1(H(x))=H'(x)^{-2}
 \left[\mathcal V_1(x)-\frac{5}{54}
 \left(\frac{H'''}{H'}-\frac32\frac{(H'')^2}{(H')^2}\right)\right].
$$
This is exactly the change used in the receipt, with the Schwarzian derivative in physical radians equal to nine times the normalized one. The constant term of the whole negative-band residual after subtracting the R518 cosecant comparison is $\widehat{\mathcal V}_1-5\omega^2/108$, $\omega=3/|\alpha|$. In particular the positive normal slope in the northern curvature chart belongs to both sides of the turn. No radial singular derivative estimate may replace it by a constant of order one.
