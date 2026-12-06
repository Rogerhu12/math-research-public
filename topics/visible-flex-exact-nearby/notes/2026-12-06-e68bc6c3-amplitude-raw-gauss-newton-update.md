# Updating the original Gauss residual directly from the R501 self-adjoint step

Use the actual $(v_b+c,g_b)$ of [R501](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md), $|c|\le10^{-8}$. At each specified width require the R501 scalar jet norm of $z$ there, with physical derivatives. Put $\gamma=(\int c_1)\delta\eta+h\delta\lambda$, $q=\gamma_{\tau\tau}/w^2$, and let $\epsilon\le10^{-5}$ bound this scalar norm and $|\gamma|,|\gamma_\tau|/w,|q|$. The target is the unaugmented physical equation. A step obtained with an auxiliary multiplier must retain its contribution in the actual linear defect $d$.

Write $H=\nabla^2z$, $W_1=2z-2\nabla v\cdot\nabla z$, $W_2=-|\nabla z|^2$, $d_s=F+W^{3/2}\widetilde Lz$. Directly from $\widetilde Lz=DN[z]-w^{-2}\partial_\theta(\chi N z_\theta/C)$,
$$
 F(v+z,g)=d_s+\det H-KW_2+
 {3F\over2W}W_1+
 {\chi W^{3/2}\over w^2}\partial_\theta\!\left({F z_\theta\over W^{3/2}C}\right).
$$
The true fixed-metric quadratic cost is at most $21.164\epsilon^2$. The two remaining terms are old-residual-weighted and priced below.

For both metric controls take $g'=e^{2\gamma}g$ and the complete R501 normalized metric columns multiplied by $W^{3/2}$:
$$
 d=d_s+\dot F_g+F(2\gamma-3\dot W_g/(2W)-\chi\dot C_g/C).
$$
Set $\delta=e^{2\gamma}-1$, $e=\delta-2\gamma$ and
$$
 D(f)={\gamma_\tau\over w^2}
 \begin{pmatrix}-f_\tau&-f_\theta\\-f_\theta&f_\tau\end{pmatrix},\qquad
 T_1=H+D(v)-2\gamma I,\quad T_2=D(z)-eI.
$$
The physical Hessian, curvature and gradient terms give the exact update
$$
 e^{4\gamma}F(v+z,g')=
 \det(B+T_1+T_2)-(K-q)(W+W_1+W_2+2(v+z)\delta).
$$
The first-order part on the right is $D_vF[z]+\dot F_g+4\gamma F$. Thus the error after subtracting $d$ is the last two old-residual-weighted terms in the fixed-metric identity, plus
$$
 F(2\gamma+3\dot W_g/(2W)+\chi\dot C_g/C)
 +\operatorname{cof}B:T_2+\det(T_1+T_2)
 -K(W_2+2ve+2z\delta)+q(W_1+W_2+2(v+z)\delta).
$$
This retains all mixed scalar and metric terms. The positive exponential series gives $|e|\le2.0001\epsilon^2$, $|\delta|\le2.00003\epsilon$. Use $|W_1|\le6.046\epsilon$, $|W_2|\le2\epsilon^2$. In $T_1$ each diagonal has size at most $4.511\epsilon$ and the off-diagonal at most $1.512\epsilon$. For $T_2$ these bounds are $3.0001\epsilon^2$ and $\epsilon^2$. Substitution using $|A|<8.152$, $|M|<1.141$, $|C|<7.525$, $|K|<9.582$ gives the width-dependent quadratic prices in the table. The earlier common $229.123$ was obtained from an unproved $|v|\le2.212$ even on the real axis and is withdrawn. The R489/R494 radius bounds give $v_b\le(2.103375+.000007623)^2/2<2.21210924$, hence $|v_b+c|<2.21212$ on real angles. For the true material Möbius inverse, $|d\theta/dy|\le(1-a^2)/[3(1+a^2-2a\cosh(.045))]<.84$, $a$ the dyadic $.43$. Integrating vertically in $y$, the complete bound $|v_\theta|\le.512w$ yields $|v_b+c|\le2.21212+.84(.512)(1.722)r$ at Möbius width $r\le.045$. At width $.045$ the resulting quadratic price is $230.539\epsilon^2$.

In each column below the remaining linear fee is $(a+b|c|)\epsilon$. Add the fixed metric column to $21.164\epsilon^2$, or the simultaneous column to the last tabulated constant times $\epsilon^2$.

| $|\Im y|$ | Scalar $a$ | Scalar $b$ | Scalar and metric $a$ | Scalar and metric $b$ | Joint quadratic |
|---:|---:|---:|---:|---:|---:|
| real | $.000002771$ | $23140$ | $.000002888$ | $24326$ | $229.128$ |
| $.004$ | $.000005609$ | $35016$ | $.000005770$ | $36256$ | $229.254$ |
| $.035$ | $.000113651$ | $138938$ | $.000114663$ | $140557$ | $230.225$ |

Write $f_r=\|F_b\|_r$, $f_{1,r}=\|(F_b)_y\|_r$ and $J=7.54\ge|y_\theta|$. The R497 whole-radial majorants give these by summing the 195 coefficients with weights $e^{rj}$ and $je^{rj}$. At real angles use the tighter per-slice moments. Adding $c$ increases only the zeroth derivative bound, by at most $19.164|c|$. R499 gives the half-plane lower bounds $m_W,m_C$ for $\Re W,\Re(-C)$ from those on the real line $(.63157,.38823)$ and outer width $.045$ $(.56890,.24325)$. The scalar fee is bounded by
$$
 \epsilon\left[{J f_{1,r}\over m_C}
 +(f_r+19.164|c|)\left({9.069\over m_W}+{2.001\over m_C}+L_r\right)\right],
 \qquad
 L_r\ge\left\|{(3/2)W_\theta/W+C_\theta/C\over C}\right\|_r.
$$
Indeed $z_{\theta\theta}/w^2=H_{\theta\theta}-uz_\tau/w^2$. With $J_0=J\pi/[.09\cos(\pi r/.09)]$, the R499 half-plane derivative inequality permits $L_r=2.5J_0/m_C$. On the real line use
$$
 L_0=J_0\left({2.5-1.5(.56890)/7.002\over .38823}
                   -{.24325\over .38823^2}\right).
$$
The expression evaluated at the actual $-C=d$ instead of $.38823$ decreases for $d\ge.38823$, and $W\le7.002$. For the joint metric fee add $(f_r+19.164|c|)[2+1.5(5.091)/m_W+18.562/m_C]\epsilon$, since $\dot W_g=2\gamma|\nabla v|^2$ and $\dot C_g=-2\gamma(C+1)+\gamma_\tau p/w^2$. The [directed checker](2026-12-06-e68bc6c3-amplitude-raw-gauss-newton-update.mjs) consumes the previously certified whole residual. Its [short receipt](2026-12-06-e68bc6c3-amplitude-raw-gauss-newton-update-receipt.json) records the new prices. For $F(v+z,g')$ itself multiply the resulting bound including $\|d\|$ by $e^{4\epsilon}$. Contraction still requires a controlled actual solution of the bordered linearized equation.
