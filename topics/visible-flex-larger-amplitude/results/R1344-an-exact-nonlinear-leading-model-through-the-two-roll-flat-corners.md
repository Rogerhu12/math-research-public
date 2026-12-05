# R1344. An exact nonlinear leading model through the two-roll flat corners

Take meridian arclength $s$ increasing from the flat R1324 rim and signed tangential arclength $t=R_*(q-q_*)$ at one of its four double threshold points. The R1339 interior change leaves this rim untouched. We construct a $C^2$ scalar height through the whole corner for the leading nonlinear Darboux equation, including its characteristic curves. A separate residual estimate below locates precisely what this pays for the actual shoulder.

## Exact corner problem

Given $k>0$ and nonzero signed $c_+,c_-$, set $G(t)=c_\pm |t|^5/20$ on the two half-lines. There exists a $C^2$ function equal to $G$ for $s\le0$ and satisfying
$$
U_{ss}U_{tt}-U_{st}^2=-k s^3\quad(s>0).
$$
It has the exact weights $U(s,t)=s^{25/8}F(t/s^{5/8})$ for $s>0$. The profile correction $f=F-G$ satisfies $f(\xi)\sim-k/(20c_\pm|\xi|^3)$ at either end. A simultaneous change of both $c$ signs negates $U$.

Write $d=\sqrt{k}\,s^{3/2}$, $\tau=2ds/5$ and take expectation in $z\in(-1,1)$ with density $(1-z^2)^{-7/10}/\mathrm B(1/2,3/10)$. Where $p=U_t$ is invertible, put $V=U-pt$. Then $V_{ss}=k s^3 V_{pp}$, or $V_{\tau\tau}+3V_\tau/(5\tau)=V_{pp}$. Define $V(s,p)=\mathbb E V_0(p+\tau z)$. Integration by parts using $(1-z^2)^{3/10}$ gives this equation, first on smooth data, then in distributions by convolution. It has initial value $V_0$ and zero $\tau$ derivative at zero wherever $V_0$ is differentiable.

Orient height so $c_+>0$, and set $C_j=(4/5)(4/|c_j|)^{1/4}$. For $c_->0$ use $V_0(p)=-C_+(p_+)^{5/4}-C_-((-p)_+)^{5/4}$. The continuous strictly increasing function $t=-V_p$ covers the real line, so $U=V+pt$ is single-valued. For $c_-<0$, use $V_0(p)=-C_+(p_+)^{5/4}$ for the positive branch. It gives $t>0$ exactly for $p>-\tau$, with $t\downarrow0$ at $p=-\tau$. On $t<0$ take the negative of the positive-branch solution at $-t$ with $C_+$ replaced by $C_-$. Each datum is the partial Legendre transform of its required $G$ on the corresponding half-line. The powers of $\tau$ in $V$ and $-V_p$ give the exact weights.

**Across a characteristic.** Away from $p=\pm\tau$, put $A=\mathbb E V_0''(p+\tau z)$ and $B=\mathbb E[zV_0''(p+\tau z)]$. On the increasing branch $A<0$. Ordinary differentiation gives
$$
U_{tt}=-1/A,\qquad U_{st}=-dB/A,\qquad U_{ss}=d^2(A-B^2/A).
$$
At a singular parameter the integrand meets an endpoint $z_0=\pm1$. When the singular branch is active, $|A|$ diverges with order $|p-p_c|^{-9/20}$ on approach from within the branch. Indeed the local integral has the powers $x^{-7/10}|x-\delta|^{-3/4}$ with the appropriate one-sided cut, and rescaling by $|\delta|$ gives exponent $1-7/10-3/4=-9/20$. The remaining endpoint moment $J=\mathbb E[(z-z_0)V_0'']$ is continuous and finite there. The extra power makes its local singular contribution vanish; away from that endpoint ordinary local integrability suffices. Thus
$$
A-B^2/A=-2z_0J-J^2/A,\quad U_{tt}\longrightarrow0,\quad U_{st}\longrightarrow-dz_0.
$$
These are common limits on the two physical sides at interior characteristics. At the opposite-sign joining front $p=-\tau$, $z_0=1$ and the active integration interval shrinks, so $J\to0$. Both halves have $U=U_s=U_{ss}=U_{tt}=0$, $U_t=-\tau$, and $U_{st}=-d$ there. The first derivatives extend continuously by $U_t=p$, $U_s=d\,\mathbb E[zV_0']$; the matching continuous Hessian limits give $C^2$ across each smooth front. In particular the determinant is still $-k s^3$ when $U_{tt}=0$.

At $s\downarrow0$, $|B/A|\le1$. The scaled function $\tau^{3/4}(A-B^2/A)$ is bounded for all $p/\tau$ on the physical branches: the preceding endpoint cancellation handles the finite singularities and the moments decay at infinity. Hence $|U_{ss}|\le C s^{9/8}$. On compact scaled sets $U_{tt}=O(s^{15/8})$; for $|p|/\tau\to\infty$ the moments approach their initial local power laws, giving $U_{tt}-G''(t)\to0$ locally uniformly as $s\downarrow0$. The data and first derivatives converge to those of $G$, proving $C^2$ at the entire flat seam. At fixed $t\ne0$ expansion of the expectation uses $\mathbb E z^2=5/8$. Inverting at that $t$ cancels the linear variation of $V_0(p)+pt$ (equivalently, $V_{0,p}+t=0$). The first correction is $-k s^5/(20 G''(t))$, which gives the stated far profile.

For normalized $k=c_+=c_-=1$, the even solution has $f(0)\simeq-.2512185$. At $s=1$, $p=\tau=.4$ occurs at $t\simeq.9672090$, $f\simeq-.05597724$, and $U_{st}=1$. The opposite-sign normalized branches pass through $t=0$, $U_{tt}=0$, $U_{st}=-1$. The companion Python evaluator implements the positive-weight integral and the endpoint cancellation and prints both returns.

## Residual on the specified polar shoulder

Here height is the Cartesian axial component of the physical surface. In the material coordinates above, $g=ds^2+\alpha(s)^2dt^2$, $\alpha=r/R_*$, $\alpha(0)=1$. By R1329, $r=R_*+s+a_rs^5+O(s^6)$ on $s>0$, so $K_g=-ks^3+O(s^4)$ with $k=20a_r/R_*$. Write $h_{\rm ext}$ for the genuine sum of the two R1324 roll heights extended by their original one-variable formulas beyond the rim, allowing the R1330 sign reversal. For a roll with curvature magnitude $\kappa$, ramp $d_0$ and tangential speed magnitude $\lambda$ in its developed coordinate, its signed rim coefficient is $c=\pm10\kappa\lambda^5/d_0^3$. The quintic ramp starts with $10x^3$. The two thresholds cross the rim transversally with $\lambda=b/R_*,a/R_*$ for the primary and transverse rolls respectively. The tangential second derivative on the active side is $c|t|^3+O(t^4)$. These statements concern the bare disk or a location away from the polar marks.

Keep the exact height on the flat disk. For $s>0$ set $h=h_{\rm ext}+U-G$ locally, with a fixed smooth cutoff on $U-G$ equal to one near the corner if needed. It preserves the complete cap two-jet. For each fixed $M$, uniformly on $|t|\le M s^{5/8}$,
$$
\det(\nabla^2_g h)-K_g\det(g)(1-|\nabla_g h|^2)=O_M(s^{13/4}).
$$
Here the determinant uses the matrix of the covariant Hessian in the coordinates $(s,t)$. Indeed $U_{ss},U_{st},U_{tt}$ have respective orders $s^{9/8},s^{12/8},s^{15/8}$ from the continuous weighted profile. The true thresholds differ from their linear tangential expressions by $O(s+t^2)$. Cubing the positive parts gives $\partial_{tt}(h_{\rm ext}-G)=O_M(s^{18/8})$, while its other second derivatives are $O_M(s^{15/8})$. The connection in the $tt$ entry adds $\alpha\alpha'h_s=O_M(s^{17/8})$, and in the $st$ entry it adds $-(\alpha'/\alpha)h_t=O_M(s^{20/8})$. Multiplication in the determinant gives the asserted error with $\det(g)=1+O(s)$. This removes the leading deficit in the actual shrinking angular sector, including its characteristic directions. The estimate is a scalar Darboux residual. Solving the remaining equation, developing a flat projected metric, matching the rest of the collar, and proving global thickness or a closed common-metric family require further work.
