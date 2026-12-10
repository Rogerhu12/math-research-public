# The two annular one-sided jets and the full polar conormal of the selected response

At the original south and north cuts, all eight real slots of the **annular** response are below .000156238 and .000509174, respectively. The corresponding regular-disk bounds are .000172522375 and .000560988651. These are measurements of the same prescribed Gauss response in the original meridian enlarged by the two closed material fields. Both physical controls, both gauges and the phase are included. The annular normal field has material harmonics \(0,\ldots,354\). The exterior cap field has all physical harmonics. The full, unnormalized physical conormal jump at each cut has Wiener norm below \(2.381\,10^{-13}\) and \(1.396\,10^{-13}\), respectively. Its retained projection vanishes exactly. The estimates leave the omitted conormal equations and strong recovery in the open annular elements to be satisfied.

| Real physical annular observation | South | North |
|---|---:|---:|
| \(\lvert h\rvert\) | \(4.270\,10^{-9}\) | \(3.958\,10^{-9}\) |
| \(\lvert h_\tau\rvert/w\) | \(7.391\,10^{-7}\) | \(1.282\,10^{-6}\) |
| \(\lvert h_\theta\rvert/w\) | \(6.986\,10^{-7}\) | \(1.212\,10^{-6}\) |
| \(\lvert H_{ss}\rvert\) | .000156238 | .000509174 |
| \(\lvert H_{s\theta}\rvert\) | .000155350 | .000506419 |
| \(\lvert H_{\theta\theta}\rvert\) | .000154277 | .000502921 |
| \(\lvert h_\tau\rvert/w^2\) | .000040223 | .000131122 |
| \(\lvert h_\theta\rvert/w^2\) | .000038018 | .000123934 |

Use the two actual unweighted cut data \(U<.000035937466,.000184206648\) and \(m<1.098486\,10^{-12},6.153486\,10^{-12}\) from [the two regular disks](2026-12-10-e68bc6c3-R633-observations-on-both-complete-physical-polar-disks.md). Here \(D=w_c\rho_c|d_A|,\ m=|\langle h\rangle|/d_A^2\); \(U\) bounds the physical absolute sum of \(n(n-u)h_n/D\). The southern scale is fixed and the full northern \(|\gamma|<8.461\,10^{-14}\). Write \(q=\rho/w\), and let \(P\) be the original material projection and \(Q=I-P\). The annular and cap heights agree, and their angular jets agree. Both added high fields vanish through order two at these cuts, and the original pulse and shape control are compactly supported away from them. Thus the normal boundary identity for the original Gauss source has zero extra mismatch. With outward radial signs on both fields let \(p_A\) and \(p_C\) denote the two slopes. [The original meridian cut identity](2026-12-08-e68bc6c3-R618-material-cut-pressure-and-hessian.md) gives \(P[M(p_A-p_C)]=0\), where \(M=M_0(1+e),\,M_0=q/|d_A|^2,\ \|e\|_{1.01}\le\epsilon=.003041408\). In particular \(\|e_\theta\|_1\le112\epsilon\). Multipliers, both slopes and \(P\) here are in the physical cut angle, before any frame change.

## The part of the true slope beyond harmonic 354

In the unweighted real Wiener norm the full cap differential satisfies
\[
 \|p_C\|_1/D\le b=.529U+1.002m+4.53|\gamma|,\qquad
 \big\||\partial_\theta|(p_C^\circ-|\partial_\theta|h^\circ)\big\|_1/D
 \le r=.0431U+.00027m+.024533|\gamma|.
\]
For the fixed metric these are the full R484 slope and oscillatory derivative estimates. The scale contribution in the second inequality is the angular derivative of the differentiated full homogeneous response and is bounded by the cut estimate for the original input. The R484/R597 contraction and derivative bounds hold uniformly as the positive weight exponent tends down to zero. See [the derivative with the measured cut](2026-12-09-e68bc6c3-R618-refined-physical-cut-adjoints.md), [the northern scale derivative](2026-12-08-e68bc6c3-R618-material-cut-pressure-and-hessian.md), and [the unweighted physical-cap limit](2026-12-09-e68bc6c3-R628-directional-polar-response.md).

The known term \(|\partial_\theta|h^\circ\) has no omitted coefficients. Hence \(\|Qp_C\|_1/D\le r/1065\) and \(\|Q\partial_\theta p_C\|_1/D\le r\). Put \(d=1-\epsilon\). For any input \(z\), \(Tz=(P(1+e)P)^{-1}P((1+e)z)\) has \(\|Tz\|_1\le\|z\|_1\). It fixes the retained part, and the contribution of the disjoint omitted coefficients costs at most \((\epsilon/d)\|Qz\|_1\). Also \(\|Tz-z\|_1\le\|Qz\|_1/d\). Differentiate the original projected boundary identity once. With
\[
 d_p=\frac r{1065d},\quad c_\theta=\frac{112\epsilon\,r}{1065d^2},\quad
 d_t=\frac rd+c_\theta,\quad t=\tfrac32 U+r+c_\theta,
\]
one obtains \(\|p_A\|_1/D\le b,\ \|\partial_\theta p_A\|_1/D\le t\) and \(\|p_A-p_C\|_1/D\le d_p,\ \|\partial_\theta(p_A-p_C)\|_1/D\le d_t\).
Here \(\||\partial_\theta|^2h\|_1/D\le1.5U\) uses \(n\ge3,\ u\le1\). In the once-differentiated formula the extra term is \((P(1+e)P)^{-1}P[e_\theta(p_C-p_A)]\). Thus the derivative of the multiplier acts only on the physical slope discrepancy. The unnormalized full conormal costs at most \(q_+D_+(1+\epsilon)d_p/2.09^2\) and has zero retained projection.

## The radial slot on the annular side

The polar clock gives \(u'=-k,\ c=k/\rho^2\) and the metric \(w^2(d\tau^2+d\theta^2)\) has Gaussian curvature \(K=k/w^2\). Consequently \(K/q^2=c\) exactly. The actual cap clock bounds \(c\le1\) south and \(c\le1.000022\) north; a constant homothety rescales \(K\) and \(q^2\) by the same factor. This identity sharpens the coefficient of the angular Hessian in the original cut equation. [Full polar histories and metric](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md).

Write \(a_*=.003039,\ B_*=.0030945,\ D_*=.0000012\). The original Codazzi coefficients are \(A/M_0=1+e,\ X/C=(B^2+c)/(1+a)^2\). For the absolute normalized coefficients \(JM/M_0,JX/M_0,J/M_0\) use
\[
 j_M=\frac{B_*}{(1-D_*)^2},\quad
 j_X=\frac{B_*^2+c_+}{(1-a_*)(1-D_*)^2},\quad
 j_0=\frac1{2.09q_-(1-D_*)^3}.
\]
Here \(M\) in \(JM\) is the mixed Hessian coefficient of the original cut equation. It is distinct from the normal multiplier in the boundary identity above. In the formulas below \(L=2.12q_+\), \(K_+=q_+^2c_+\); take the same \(q_\pm,D_+,w_-\) as in the original cut proof. The first, mixed and angular slots cost
\[
 h_c=2.12^2m+D_+U/6,\quad s_t=L(t+U/2),\quad t_t=L(1.5U+b).
\]
The gradient pairing with the old field costs \(h_g=LD_+(1.7571b+.00296745U/4)\).
The true metric and frozen-column contributions are
\[
 f_\gamma=2|\gamma|[j_X+1.003042+2K_+j_0(2.12^2\, .502+D_+\, .00296745/6)],\quad
 f_\kappa=27(4.0001)2.12^2\,1.209013\,10^{-14}/q_- .
\]
Here \(27>\sqrt{709}\) and the full new \(\kappa\) bound comes from [the prescribed source](2026-12-10-e68bc6c3-R633-the-prescribed-source-on-the-two-closed-material-meridians.md). The retained equation for \(P(AH_{ss})\) bounds the radial slot by
\[
 [2j_Ms_t+j_Xt_t+2K_+j_0(h_c+h_g)+f_\gamma+f_\kappa]/d.
\]
The four gradient entries in the table use \(D_+b/w_-,D_+ U/(2w_-),Lb,LU/2\). All eight are in the original real orthonormal frame.

## Size of the unmatched curvature jets

The largest jump among the eight slots is below \(3.289\,10^{-6}\) south and \(1.0720\,10^{-5}\) north. More precisely, \(\|p_A-p_C\|_1/w^2\le Ld_p\) and the mixed Hessian jump is bounded by \(Ld_t\). The angular Hessian jump is at most \(Ld_p\) because \(h_{\theta\theta}\) is common and \(|u|\le1\). For the radial slot first bound the omitted part of the cap Hessian. Put \(r_X=[B_*^2+c_+(2a_*+a_*^2)]/(1-a_*)^2\), which bounds \(\|X/C-c\|_1\). In the unprojected cap equation the constant \(c\) acts on \(QH_{\theta\theta,C}\) with norm at most \(Lr/1065\). The remainder acts on the full \(H_{\theta\theta,C}\). Thus
\[
 B_Q=\frac{2j_M L(2U+r)}d+c_+Lr/1065+r_Xt_t+
      [2K_+j_0(h_c+h_g)+f_\gamma]/d
\]
bounds \(\|QH_{ss,C}\|_1\). The first term uses the full cap mixed Hessian, bounded by \(L(2U+r)\). The cap Jacobi field is determined by the common height and cap scale.

Subtract the projected cap equation from the projected annular equation. Their scalar heights and angular gradients agree. The old radial-gradient multiplier costs at most \(LD_+1.7571d_p\). Keeping both scale majorants and the annular frozen column gives the complete bound
\[
 \|H_{ss,A}-H_{ss,C}\|_1
 \le [B_Q+2j_MLd_t+j_XLd_p+2K_+j_0LD_+1.7571d_p+2f_\gamma+f_\kappa]/d .
\]
The \(B_Q/d\) term follows by applying \(T-I\) to the cap Hessian. The bounds are \(1.996\,10^{-6}\) south and \(6.355\,10^{-6}\) north. These are absolute radii around zero. Exact gluing requires the full omitted compatibility equations, even though both one-sided jets lie inside the real cut threshold.

The companion program [checks all 24 strict rational slot and interface gates](r508_physical_material_integral/r633_projected_polar_interfaces.mjs) from the published input bounds.
