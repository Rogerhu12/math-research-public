# The defect of the original variational equation on the exact middle solution

Let $h=v-v_A$ on the negative annulus of the locked metric, where $v$ is the [exact physical Cauchy solution](2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md) with the two R607 middle data. Thus $h(m)=h_t(m)=0$. Differences below are taken at the same physical angle. Use the notations $\rho=\sqrt W$, $q=-wC/\rho$, $m_c=wM/\rho$, $a=-wX/\rho$, and $\delta z=(h_t/w,h_\theta/w,\rho-\rho_A)$. Write $e_i=s_i-s_{i,A}$ and $P_A=s_{+,A}s_{-,A}$. Use $\pi_A=(v_A)_t/w,\ \beta_A=(v_A)_\theta/w$.

The following are whole-leg $L^1_tL^\infty_\theta$ upper bounds. Denote by $L_A$ the derivative of $F=XC-M^2-KW$ at $v_A$ with the metric held fixed, and by $B_A$ the derivative of $N=w^2F W^{-3/2}$ there. The scalar curvature remainder in the first row drives both original signed conservation laws.

| Actual quantity | South | North |
|---|---:|---:|
| $q e_+e_-$ | $2.19\,10^{-7}$ | $7.15\,10^{-9}$ |
| $L_Ah+F_A$ | $3.52\,10^{-6}$ | $1.11\,10^{-7}$ |
| $B_Ah+N_A$ | $2.10\,10^{-5}$ | $6.60\,10^{-7}$ |

**An exact signed reduction.** The Gauss residuals of the reference and exact field give $a_A q_A-m_{c,A}^2+k=\rho_A N_A$ and $aq-m_c^2+k=0$. Put $b_A=\rho_A N_A/q_A$. Since $\delta m_c-s_{\pm,A}\delta q=q e_\pm$, division by the positive $q$ gives
$$
 \delta a=2c_A\,\delta m_c-P_A\delta q-b_A+q e_+e_-,
 \qquad \delta a\,\delta q-(\delta m_c)^2=-q_Aq\,e_+e_--b_A\delta q.
$$
In the two Codazzi equations the residuals of the linearized conservation system are thus $uR+\pi_A N_A$ and $\beta_A N_A-\partial_\theta R$ with $R=q e_+e_--b_A$. The middle data for $(\delta q,\delta m_c)$ also vanish. The derivative in the second equation acts weakly on the same scalar $R$; the quadratic part of the first source uses precisely the same $R$ with factor $u$.

For $T=\left(\begin{smallmatrix}a&m_c\\m_c&q\end{smallmatrix}\right)$ expand the two-by-two determinant as
$$
 \det(\rho T-\rho_A T_A)=\rho\rho_A\det(T-T_A)
             +(\rho-\rho_A)(\rho\det T-\rho_A\det T_A).
$$
Dividing by $w^2$ and using $k=-w^2K$ gives
$$
 \delta X\,\delta C-(\delta M)^2
 =-CC_A e_+e_-+K(\delta\rho)^2-F_A\,\delta C/C_A .
$$
Since the quadratic part of $W$ is $-|\nabla h|^2_g$, it follows that
$$
 L_Ah+F_A=CC_A e_+e_- -K|\delta z|^2 +F_A\delta C/C_A.
$$
Also $W'_A[h]=2\rho_A\delta\rho+|\delta z|^2$, which supplies the remaining density derivative in $B_Ah+N_A$. These identities use the same exact two-dimensional graph at all times; no small denominator involving a Hessian difference occurs at a turn.

**Integrated prices.** On each leg let $E_*,Z_*,D$ be its upper speed error, upper frame increment and positive lower bound of $d$, respectively, from the middle solution. Use $(.00034757,.00084456,.188413)$ and $(.00008681,.00011235,.191314)$. Let $E(t)$ be the maximum speed error on the real circle. The frame bound was obtained by adding nonnegative terms. Hence, with $H=1.726(1.142)/\sqrt{.630}$,
$$
 2.70\int\|q_A\|_\infty E(t)\,dt \le Z_*,
 \qquad 2.70(H+.16)\int E(t)\,dt\le Z_* .
$$
The second inequality uses $q_A>.898(.386)/\sqrt{4.426}>.16$. It bounds the first table entry by $E_* Z_*/[2.70D(H+.16)]$. By the first inequality and $w>.898$, $W_A<4.426$, the integral of $|CC_A e_+e_-|$ is at most
$$
 {(\sqrt{4.426}+Z_*)\sqrt{4.426}\over 2.70D(.898)^2}\,E_*Z_* .
$$
On the negative annulus $k=u'>0$ and $0<u<.391$, so the integral of $|K|\,|\delta z|^2$ is at most $.391 Z_*^2/(.898)^2$.

For the last term put $\omega=Z_*/\sqrt{.630}$. Pointwise away from the two roots,
$$
 |\delta C/C_A|\le \omega+(1+\omega)E_*/(D\sqrt k).
$$
Indeed $C/C_A=(\rho/\rho_A)(d_A/d)$, and $|\delta d|\le E_*/\sqrt{k}$. The real $I=\int\|F_A\|_\infty<3.121527\,10^{-8}$ and the [complete original material comparison](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) give
$$
 \int \|F_A\|_\infty/\sqrt{k}
 <67I+(1.532860\,10^{-10}+9.524792\,10^{-11})/\sqrt2 .
$$
Here $k>.000226$ off the two collars of depth .000145 and $k\ge2\,\mathrm{dist}(t,t_e)$ on the collars; the two displayed collar prices include the actual source and both possible root locations. The two $F_A\delta C/C_A$ charges are below $3.896\,10^{-9}$ and $9.537\,10^{-10}$. For the last line of the table add $(3\omega+1.5\omega^2)I$ to the preceding row before multiplying by $1.726^2/.630^{3/2}$.

The original positive receivers still require their boundary heights and conormals at both actual ends. The estimates here give the source of the original negative variational equation for the specific true Cauchy change. Together with its zero middle data they can be used in an adjoint calculation for those boundary functionals; they do not supply either elliptic boundary equation.
